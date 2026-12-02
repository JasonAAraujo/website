// The two conversations with Claude:
//   1. select: choose items and write summaries, with supporting passages
//   2. verify: a separate, fresh check of every sentence against its source
// The API key is read from the ANTHROPIC_API_KEY environment variable
// (a GitHub secret). It never appears in this code.

import Anthropic from '@anthropic-ai/sdk';
import { betaZodOutputFormat } from '@anthropic-ai/sdk/helpers/beta/zod';
import { z } from 'zod/v4';
import type { Candidate, Proposal } from './types';
import { VERIFY_SYSTEM_PROMPT } from './prompts';

const MODEL = 'claude-opus-5-5';
// If a request is declined by a safety classifier, the API retries it on a
// suitable model by itself, within the same call.
const FALLBACK = { betas: ['server-side-fallback-2026-07-01'], fallbacks: 'default' as const };

const client = new Anthropic();

const SelectionSchema = z.object({
  selected: z.array(z.object({
    id: z.string(),
    themes: z.array(z.string()),
    sentences: z.array(z.object({
      es: z.string(),
      en: z.string(),
      evidence: z.array(z.string()),
    })),
    reason: z.string(),
  })),
});

const VerificationSchema = z.object({
  items: z.array(z.object({
    id: z.string(),
    sentences: z.array(z.object({
      lang: z.enum(['es', 'en']),
      index: z.number(),
      supported: z.boolean(),
      passage: z.string(),
      problem: z.string(),
    })),
  })),
});
export type Verification = z.infer<typeof VerificationSchema>;

function stopIfUnusable(response: { stop_reason: string | null }, step: string) {
  if (response.stop_reason === 'refusal') throw new Error(`${step}: the request was declined (refusal).`);
  if (response.stop_reason === 'max_tokens') throw new Error(`${step}: the answer was cut off (max_tokens).`);
}

export async function selectItems(system: string, date: string, candidates: Candidate[]): Promise<Proposal[]> {
  const input = candidates.map((c) => ({
    id: c.id, headline: c.headline, outlet: c.outlet, language: c.headlineLang,
    published: c.published.slice(0, 10), source_text: c.sourceText,
  }));
  const response = await client.beta.messages.parse({
    model: MODEL,
    max_tokens: 16000,
    ...FALLBACK,
    output_config: { effort: 'medium', format: betaZodOutputFormat(SelectionSchema) },
    system,
    messages: [{ role: 'user', content: `Date: ${date}\n\nCandidates (JSON):\n${JSON.stringify(input, null, 1)}` }],
  });
  stopIfUnusable(response, 'Selection');
  if (!response.parsed_output) throw new Error('Selection: the answer could not be read.');
  return response.parsed_output.selected;
}

export async function verifyItems(items: { candidate: Candidate; proposal: Proposal }[]): Promise<Verification> {
  if (!items.length) return { items: [] };
  const input = items.map(({ candidate, proposal }) => ({
    id: proposal.id,
    source_text: candidate.sourceText,
    sentences: proposal.sentences.flatMap((s, index) => [
      { lang: 'es', index, text: s.es },
      { lang: 'en', index, text: s.en },
    ]),
  }));
  const response = await client.beta.messages.parse({
    model: MODEL,
    max_tokens: 16000,
    ...FALLBACK,
    output_config: { effort: 'medium', format: betaZodOutputFormat(VerificationSchema) },
    system: VERIFY_SYSTEM_PROMPT,
    messages: [{ role: 'user', content: `Check these items (JSON):\n${JSON.stringify(input, null, 1)}` }],
  });
  stopIfUnusable(response, 'Verification');
  if (!response.parsed_output) throw new Error('Verification: the answer could not be read.');
  return response.parsed_output;
}

export { Anthropic };
