'use client';

import { useEffect } from 'react';

/**
 * AdSense placement.
 *
 * A slot only renders when a real numeric ad-unit slot id is configured in the
 * environment (AdSense → Ads → By ad unit → the numeric id). Until then the
 * component renders nothing at all: an empty "SPONSORED" box on every page
 * looks like a broken template to both readers and reviewers, and
 * `adsbygoogle.push()` with a non-numeric slot id fails in the console.
 *
 * Configure the ids as NEXT_PUBLIC_ADSENSE_SLOT_* once the account is approved.
 */
const SLOT_IDS: Record<string, string | undefined> = {
  'home-feed-banner': process.env.NEXT_PUBLIC_ADSENSE_SLOT_HOME_FEED,
  'category-bottom-banner': process.env.NEXT_PUBLIC_ADSENSE_SLOT_CATEGORY_BOTTOM,
  'post-top-content': process.env.NEXT_PUBLIC_ADSENSE_SLOT_POST_TOP,
  'post-middle-content': process.env.NEXT_PUBLIC_ADSENSE_SLOT_POST_MIDDLE,
  'post-bottom-content': process.env.NEXT_PUBLIC_ADSENSE_SLOT_POST_BOTTOM,
};

interface AdSenseSlotProps {
  /** Placement key, see SLOT_IDS. */
  placement?: string;
  /** Legacy alias for placement. */
  slotId?: string;
  format?: 'auto' | 'fluid' | 'rectangle';
  className?: string;
}

function resolveSlot(placement?: string, slotId?: string): string | null {
  const key = placement || slotId || '';
  const configured = SLOT_IDS[key];
  const candidate = configured && /^\d+$/.test(configured.trim()) ? configured.trim() : null;
  return candidate;
}

export function AdSenseSlot({
  placement,
  slotId,
  format = 'auto',
  className = '',
}: AdSenseSlotProps) {
  const numericSlot = resolveSlot(placement, slotId);

  useEffect(() => {
    if (!numericSlot) return;
    try {
      if (typeof window !== 'undefined') {
        ((window as any).adsbygoogle = (window as any).adsbygoogle || []).push({});
      }
    } catch (err) {
      console.error('AdSense push error:', err);
    }
  }, [numericSlot]);

  if (!numericSlot) return null;

  return (
    <aside
      className={`my-10 overflow-hidden text-center ${className}`}
      aria-label="Advertisement"
    >
      <div className="text-[10px] uppercase font-mono tracking-wider text-zinc-400 mb-2">
        Advertisement
      </div>
      <ins
        className="adsbygoogle"
        style={{ display: 'block' }}
        data-ad-client="ca-pub-9313918070358284"
        data-ad-slot={numericSlot}
        data-ad-format={format}
        data-full-width-responsive="true"
      />
    </aside>
  );
}
