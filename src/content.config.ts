// Describes the kinds of content the site has, and which details each
// file must include at the top (between the --- lines).
import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

// Simple pages: Acerca, Comunidad, Contacto, ...
const pages = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/pages' }),
  schema: ({ image }) => z.object({
    key: z.enum(['research', 'researchClosing', 'journal', 'events', 'news', 'about', 'community', 'support', 'contact', 'podcast']),
    label: z.string().optional(),   // small lowercase label above the title
    title: z.string(),
    description: z.string(),        // one sentence, shown in search results
    photo: image().optional(),      // optional wide photo shown under the title
    photoAlt: z.string().optional(),// what the photo shows, for screen readers
    illustration: z.enum(['hero', 'program', 'journal', 'events', 'news', 'about', 'podcast']).optional(), // one of the design's drawings, under the title
  }),
});

// The 2027-2028 research program: a central question and four axes.
const program = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/program' }),
  schema: z.object({
    key: z.string(),      // the same in both languages, pairs ES with EN
    order: z.number(),    // position in the list (1 to 5)
    title: z.string(),
    summary: z.string(),  // one line, shown in lists
    central: z.boolean().optional(), // the program's central question, shown first and larger
  }),
});

// Events: one file per event, both languages in the same file.
const events = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/events' }),
  schema: z.object({
    date: z.coerce.date(),
    place: z.string(),
    title: z.object({ es: z.string(), en: z.string() }),
  }),
});

export const collections = { pages, program, events };
