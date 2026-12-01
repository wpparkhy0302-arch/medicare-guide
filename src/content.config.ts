import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const source = z.union([z.string(), z.object({ label: z.string(), url: z.string().url() })]);

const guides = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/guides' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    author: z.string().default('Jinsoo Park'),
    datePublished: z.string().optional(),
    dateModified: z.string(),
    category: z.string().optional(),
    takeaways: z.array(z.string()).optional(),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).optional(),
    related: z.array(z.string()).optional(),
    sources: z.array(source).optional(),
  }),
});

export const collections = { guides };
