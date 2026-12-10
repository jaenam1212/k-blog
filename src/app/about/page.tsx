import { Metadata } from 'next';
import Link from 'next/link';

export const metadata: Metadata = {
  title: 'About Us | K-Trend Archive',
  description:
    'Who writes K-Trend Archive, how Korean retail prices and release dates are verified, and how the archive is funded.',
};

export default function AboutPage() {
  return (
    <main className="max-w-3xl mx-auto px-4 sm:px-6 py-12">
      <h1 className="text-3xl font-bold tracking-tight text-zinc-900 dark:text-zinc-100">
        About K-Trend Archive
      </h1>
      <p className="mt-2 text-sm text-zinc-500 font-mono">소개 · Last updated: December 10, 2026</p>

      <div className="mt-8 space-y-6 text-sm leading-relaxed text-zinc-700 dark:text-zinc-300">
        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Our Mission
          </h2>
          <p>
            K-Trend Archive is an independent digital publication dedicated to chronicling and
            curating the fast-moving trends in South Korea. We cover convenience store culinary
            innovations, K-beauty skincare breakthroughs, seasonal Seoul street fashion and the
            consumer electronics Korean shoppers actually buy, in four languages (Korean, English,
            Japanese, and Simplified Chinese).
          </p>
          <p className="mt-2">
            The site exists because Korean retail moves faster than any single explainer can keep
            up with: a convenience-store dessert sells out in a morning, a sale deadline moves, a
            coat is restocked in one colour only. Our job is to write the narrow, dated, checkable
            version of what is happening on the shelf that day, in the reader&apos;s own language.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Who writes it
          </h2>
          <p>
            K-Trend Archive is written and edited by a small editorial desk based in Seoul, South
            Korea, and published continuously since October 2026. The desk handles the whole
            pipeline: choosing what to cover, reading the retail and brand sources, checking prices
            against the listing on the day, and editing the Korean original before it is translated
            into English, Japanese and Chinese. There is no freelance content farm behind the site —
            the same small team is accountable for every article, and the contact address in the
            footer reaches it directly.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Editorial Integrity &amp; Fact-Checking
          </h2>
          <p>
            Every product profiled on K-Trend Archive undergoes verification. We verify retail
            pricing, official ingredient breakdowns, fabric compositions, and release dates directly
            from manufacturers, press releases, and authorized Korean retail distributors. Each
            article shows the date its prices were checked, so a reader can tell how fresh the
            number is; when a price moves or a product sells out, the article is updated instead of
            being left to rot.
          </p>
          <p className="mt-2">
            The full method — sourcing, corrections, how comparisons are built, and what we do not
            claim — is written out in our{' '}
            <Link href="/editorial-policy" className="underline hover:no-underline">
              Editorial Policy
            </Link>
            .
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            How the site is funded
          </h2>
          <p>
            K-Trend Archive is free to read and supported by display advertising and by affiliate
            links to Korean retailers, which pay a small commission when a reader buys through
            them. Affiliate links are labelled next to the button, and neither advertising nor
            commission buys coverage, a ranking, or a favourable verdict. Brands cannot pay to have
            an article published, changed, or removed.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Global Accessibility &amp; AI Readiness
          </h2>
          <p>
            We believe cultural trends should be universally accessible. In addition to multilingual
            human-readable guides, our archive provides machine-readable structured feeds (Model
            Context Protocol / MCP and llms.txt) to assist global researchers and automated
            retrieval systems. Those feeds carry the same dated figures as the articles; they are
            not a separate, unverified data source.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Contact &amp; Inquiries
          </h2>
          <p>
            For editorial inquiries, corrections, partnership proposals, or licensing, contact the
            editorial desk at{' '}
            <a
              href="mailto:contact@k-trand.store"
              className="font-mono text-zinc-900 dark:text-zinc-100 underline hover:no-underline"
            >
              contact@k-trand.store
            </a>
            . The{' '}
            <Link href="/contact" className="underline hover:no-underline">
              Contact page
            </Link>{' '}
            explains what to include so a correction or a request can be handled in one round.
          </p>
        </section>
      </div>

      <nav className="mt-12 pt-6 border-t border-zinc-200/80 dark:border-zinc-800/80 flex flex-wrap gap-4 text-xs font-mono text-zinc-500 dark:text-zinc-400">
        <Link href="/editorial-policy" className="hover:text-zinc-900 dark:hover:text-zinc-100">
          Editorial Policy
        </Link>
        <Link href="/contact" className="hover:text-zinc-900 dark:hover:text-zinc-100">
          Contact
        </Link>
        <Link href="/privacy" className="hover:text-zinc-900 dark:hover:text-zinc-100">
          Privacy Policy
        </Link>
        <Link href="/terms" className="hover:text-zinc-900 dark:hover:text-zinc-100">
          Terms
        </Link>
      </nav>
    </main>
  );
}
