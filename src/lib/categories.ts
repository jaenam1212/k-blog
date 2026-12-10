/**
 * Category normalisation.
 *
 * Posts in Supabase were written by several upload scripts over time, so the
 * stored `category` value is not always one of the four canonical section
 * slugs ("fashion" instead of "k-fashion", "food" instead of
 * "convenience-food", ...). Those posts used to link to a category page that
 * returned 404, which breaks both navigation and crawl quality. Every surface
 * now maps a raw value through `normalizeCategory` before building a URL.
 */

export const VALID_CATEGORIES = [
  'convenience-food',
  'k-beauty',
  'k-fashion',
  'tech',
] as const;

export type CategoryKey = (typeof VALID_CATEGORIES)[number];

const ALIASES: Record<string, CategoryKey> = {
  'convenience-food': 'convenience-food',
  convenience: 'convenience-food',
  'convenience-store': 'convenience-food',
  convenience_store: 'convenience-food',
  food: 'convenience-food',
  'cvs-food': 'convenience-food',
  'k-beauty': 'k-beauty',
  beauty: 'k-beauty',
  cosmetics: 'k-beauty',
  skincare: 'k-beauty',
  'k-fashion': 'k-fashion',
  fashion: 'k-fashion',
  style: 'k-fashion',
  apparel: 'k-fashion',
  tech: 'tech',
  technology: 'tech',
  gadget: 'tech',
  gadgets: 'tech',
  market: 'tech',
};

/** Canonical section slug for a raw value, or null when it is unknown. */
export function normalizeCategory(raw: string | null | undefined): CategoryKey | null {
  if (!raw) return null;
  const key = raw.trim().toLowerCase().replace(/^\/+/, '');
  return ALIASES[key] ?? null;
}

/** Canonical slug, falling back to the technical section for unknown values. */
export function categoryOrFallback(raw: string | null | undefined): CategoryKey {
  return normalizeCategory(raw) ?? 'tech';
}

export function isCategorySlug(raw: string | null | undefined): raw is CategoryKey {
  return !!raw && (VALID_CATEGORIES as readonly string[]).includes(raw);
}
