// =====================================================================
// Words used around the site (menus, buttons, labels), in both
// languages, plus the address of every page in each language.
// Page TEXT lives in src/content/ as Markdown files, not here.
// =====================================================================

export type Lang = 'es' | 'en';

// The address of each page in each language. To rename an address,
// change it here and nowhere else.
export const routes = {
  home:     { es: '/',                     en: '/en/' },
  research: { es: '/investigacion/',       en: '/en/research/' },
  journal:  { es: '/revista/',             en: '/en/journal/' },
  podcast:  { es: '/podcast/',             en: '/en/podcast/' },
  events:   { es: '/eventos/',             en: '/en/events/' },
  news:     { es: '/noticias/',            en: '/en/news/' },
  about:    { es: '/acerca/',              en: '/en/about/' },
  community: { es: '/comunidad/',          en: '/en/community/' },
  support:  { es: '/apoyar/',              en: '/en/support/' },
  contact:  { es: '/contacto/',            en: '/en/contact/' },
} as const;

export type RouteKey = keyof typeof routes;

// Where each research-program section lives, inside /investigacion/ or /en/research/.
export const researchBase = { es: '/investigacion/', en: '/en/research/' } as const;

export const ui = {
  es: {
    siteName: 'IdEA',
    fullName: 'Instituto de Estudios Avanzados de Montevideo',
    fullNameLines: ['Instituto de Estudios', 'Avanzados de Montevideo'], // beside the logo in the header
    cities: 'Montevideo · Los Ángeles',
    announcement: 'Pregunta central del programa 2027-2028:',
    announcementLink: '¿Qué significa ser humano en la era de la inteligencia artificial?',
    navLabel: 'Principal',
    nav: { research: 'Investigación', journal: 'Revista IdEA', events: 'Eventos', news: 'Noticias', about: 'Acerca' },
    footerResearch: 'Investigación',
    footerInstitute: 'Instituto',
    footerContact: 'Contacto',
    footerLinks: {
      program: 'Programa 2027-2028', sections: 'Ejes del programa', journal: 'Revista IdEA', podcast: 'Diálogos IdEA (podcast)', events: 'Archivo de eventos',
      about: 'Acerca', community: 'Comunidad', council: 'Consejo Científico', support: 'Apoyar al Instituto', contact: 'Contacto',
    },
    copyright: '© 2026 Instituto de Estudios Avanzados de Montevideo',
    councilAnchor: '#consejo-científico',   // the Council heading on the Comunidad page
    // Homepage
    heroTitle: 'Pensar los problemas de nuestro tiempo.',
    heroSubtitle: 'Una comunidad internacional de investigación.',
    whatLabel: 'qué hacemos',
    whatTitle: 'Diálogo interdisciplinario sobre temas contemporáneos fundamentales',
    whatText1: 'El Instituto de Estudios Avanzados de Montevideo promueve redes de investigación y la internacionalización de la investigación, con apertura hacia el ámbito local y atención a los problemas globales que tienen impacto nacional.',
    whatText2: 'Busca formar una comunidad que favorezca el diálogo y el intercambio a escala multicultural, y está conformando un Consejo Científico que orientará su agenda de investigación y de actividades científicas y artísticas.',
    whatLink: 'Conocer el Instituto',
    featuredLabel: 'destacado',
    featuredProgramLabel: 'Programa 2027-2028',
    featuredProgramTitle: 'Inteligencia artificial y cultura',
    readProgram: 'Leer el programa',
    // Podcast: band on the homepage and note on the research page
    podcastLabel: 'podcast',
    podcastText: 'El podcast del Instituto: investigadoras e investigadores de distintas disciplinas conversan, cada cual en su propia lengua, sobre las preguntas del programa.',
    podcastLink: 'Próximamente · Conocé el podcast',
    podcastNoteTitle: 'Estas preguntas, en conversación',
    podcastNoteText: 'En Diálogos IdEA, el podcast del Instituto, investigadoras e investigadores conversan sobre los ejes del programa.',
    podcastNoteLink: 'Próximamente · Diálogos IdEA',
    featuredJournalTitle: '[Título del número más reciente]',
    featuredJournalText: '[Una línea sobre el número]',
    readMore: 'Leer más',
    nextEvent: 'Próximo evento',
    recentEvent: 'Evento reciente',
    eventImage: '[Imagen del evento]',
    moreInfo: 'Más información',
    programLabel: 'programa de investigación 2027-2028',
    eventsLabel: 'eventos próximos y recientes',
    eventsArchive: 'Archivo de eventos',
    allArticles: 'Todos los artículos',
    articleAuthor: '[Autor]',
    articleTitle: '[Título del artículo]',
    newsletterTitle: 'Recibí las novedades del Instituto y de la Revista IdEA',
    newsletterText: 'Programas, convocatorias y eventos, una vez al mes.',
    newsletterButton: 'Suscribite por correo',
    newsletterSubject: 'Suscripción a las novedades',
    // Other pages
    sectionLabel: 'eje del programa',
    centralLabel: 'pregunta central',
    sectionsTitle: 'Ejes del programa',
    backToProgram: '← Programa 2027-2028',
    noEvents: 'Todavía no hay eventos publicados.',
    switchTo: 'English',
    comingSoon: 'Próximamente.',
    newsOf: 'selección del',
    newsArchive: 'días anteriores',
    newsNote: 'Resúmenes del Instituto basados únicamente en el texto publicado por cada medio. Los titulares se muestran en su idioma original.',
    pending: 'Pendiente',
  },
  en: {
    siteName: 'IdEA',
    fullName: 'Institute for Advanced Studies of Montevideo',
    fullNameLines: ['Institute for Advanced', 'Studies of Montevideo'],
    cities: 'Montevideo · Los Angeles',
    announcement: 'Central question of the 2027-2028 program:',
    announcementLink: 'What Does It Mean to Be Human in the Age of Artificial Intelligence?',
    navLabel: 'Main',
    nav: { research: 'Research', journal: 'IdEA Journal', events: 'Events', news: 'News', about: 'About' },
    footerResearch: 'Research',
    footerInstitute: 'Institute',
    footerContact: 'Contact',
    footerLinks: {
      program: '2027-2028 program', sections: 'Program sections', journal: 'IdEA Journal', podcast: 'Diálogos IdEA (podcast)', events: 'Event archive',
      about: 'About', community: 'Community', council: 'Scientific Council', support: 'Support the Institute', contact: 'Contact',
    },
    copyright: '© 2026 Institute for Advanced Studies of Montevideo',
    councilAnchor: '#scientific-council',
    heroTitle: 'Thinking through the problems of our time.',
    heroSubtitle: 'An international research community.',
    whatLabel: 'what we do',
    whatTitle: 'Interdisciplinary dialogue on fundamental contemporary questions',
    whatText1: 'The Institute for Advanced Studies of Montevideo fosters research networks and the internationalization of research, with openness to the local sphere and attention to global problems that have a national impact.',
    whatText2: 'It seeks to build a community that encourages dialogue and exchange on a multicultural scale, and is forming a Scientific Council that will shape its agenda of research and of scientific and artistic activities.',
    whatLink: 'About the Institute',
    featuredLabel: 'featured',
    featuredProgramLabel: '2027-2028 program',
    featuredProgramTitle: 'Artificial Intelligence and Culture',
    readProgram: 'Read the program',
    // Podcast: band on the homepage and note on the research page
    podcastLabel: 'podcast',
    podcastText: 'The Institute’s podcast: researchers from different disciplines discuss the program’s questions, each in their own language.',
    podcastLink: 'Coming soon · About the podcast',
    podcastNoteTitle: 'These questions, in conversation',
    podcastNoteText: 'In Diálogos IdEA, the Institute’s podcast, researchers discuss the axes of the program.',
    podcastNoteLink: 'Coming soon · Diálogos IdEA',
    featuredJournalTitle: '[Title of the latest issue]',
    featuredJournalText: '[One line about the issue]',
    readMore: 'Read more',
    nextEvent: 'Next event',
    recentEvent: 'Recent event',
    eventImage: '[Event image]',
    moreInfo: 'More information',
    programLabel: '2027-2028 research program',
    eventsLabel: 'upcoming and recent events',
    eventsArchive: 'Event archive',
    allArticles: 'All articles',
    articleAuthor: '[Author]',
    articleTitle: '[Article title]',
    newsletterTitle: 'Get news from the Institute and the IdEA Journal',
    newsletterText: 'Programs, calls and events, once a month.',
    newsletterButton: 'Subscribe by email',
    newsletterSubject: 'Newsletter subscription',
    sectionLabel: 'program section',
    centralLabel: 'central question',
    sectionsTitle: 'Program sections',
    backToProgram: '← 2027-2028 program',
    noEvents: 'No events have been published yet.',
    switchTo: 'Español',
    comingSoon: 'Coming soon.',
    newsOf: 'selection of',
    newsArchive: 'earlier days',
    newsNote: 'Summaries by the Institute, based solely on text published by each outlet. Headlines are shown in their original language.',
    pending: 'Pending',
  },
} as const;

// Illustration descriptions for screen readers, in each language.
export const illustrationLabels = {
  hero: {
    es: 'Dibujo en perspectiva de la torre del Palacio Salvo que se dibuja a sí mismo',
    en: 'Perspective drawing of the tower of the Palacio Salvo that draws itself',
  },
  program: {
    es: 'Tarjeta perforada con el texto Inteligencia artificial y cultura 2027-2028',
    en: 'Punched card with the text Inteligencia artificial y cultura 2027-2028',
  },
  journal: {
    es: 'Líneas de contorno que se vuelven rectas, de lo orgánico a la infraestructura',
    en: 'Contour lines that become straight, from the organic to infrastructure',
  },
  events: {
    es: 'Mesa de seminario vista desde arriba, con sillas alrededor y líneas de diálogo entre los participantes',
    en: 'A seminar table seen from above, with chairs around it and lines of dialogue between the participants',
  },
  news: {
    es: 'Páginas de periódico con pasajes marcados que se reúnen en un único resumen',
    en: 'Newspaper pages with marked passages that come together in a single summary',
  },
  about: {
    es: 'Montevideo desde el Palacio Salvo: la Plaza Independencia, la ciudad, el puerto y el Cerro, en un dibujo de líneas',
    en: 'Montevideo from the Palacio Salvo: Plaza Independencia, the city, the port and the Cerro, in a line drawing',
  },
  podcast: {
    es: 'Varias voces como líneas que vienen de los dos lados, se entrelazan en el centro y vuelven a separarse',
    en: 'Several voices as lines coming from both sides, weaving together in the middle and parting again',
  },
} as const;
