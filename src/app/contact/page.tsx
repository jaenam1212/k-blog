import { Metadata } from 'next';
import Link from 'next/link';

export const metadata: Metadata = {
  title: 'Contact | K-Trend Archive',
  description:
    'How to reach the K-Trend Archive editorial desk for corrections, licensing, partnership or reader questions.',
};

export default function ContactPage() {
  return (
    <main className="max-w-3xl mx-auto px-4 sm:px-6 py-12">
      <h1 className="text-3xl font-bold tracking-tight text-zinc-900 dark:text-zinc-100">
        Contact
      </h1>
      <p className="mt-2 text-sm text-zinc-500 font-mono">문의 · Last updated: December 2026</p>

      <div className="mt-8 space-y-6 text-sm leading-relaxed text-zinc-700 dark:text-zinc-300">
        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Email
          </h2>
          <p>
            Every message goes to the same editorial inbox:{' '}
            <a
              href="mailto:contact@k-trand.store"
              className="font-mono text-zinc-900 dark:text-zinc-100 underline hover:no-underline"
            >
              contact@k-trand.store
            </a>
            . K-Trend Archive is an independent publication written and edited from Seoul, South
            Korea. We answer in Korean or English, usually within two or three working days.
          </p>
          <p className="mt-2 text-zinc-600 dark:text-zinc-400">
            문의는 위 메일 주소로 보내 주세요. 한국어 또는 영어로 답장하며, 보통 2~3영업일 안에
            회신합니다.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Price corrections
          </h2>
          <p>
            If a price, release date, ingredient list or specification we published is wrong, send
            the article link together with a screenshot or the retailer page you are looking at.
            Corrections that check out are applied to the article itself, and the “prices checked”
            date at the top of the article is updated. We would rather fix a number than be quoted
            as having said it.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Brands, retailers and publicists
          </h2>
          <p>
            Product information, launch schedules and review samples can be sent to the same
            address with the subject line “PR”. We publish what we can verify independently and we
            do not accept payment for coverage, ranking, or a favourable verdict. Paid placement is
            not offered on this site.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Data, syndication and licensing
          </h2>
          <p>
            Our structured feeds — <Link href="/llms.txt" className="underline hover:no-underline font-mono">llms.txt</Link>,{' '}
            <Link href="/api/mcp" className="underline hover:no-underline font-mono">/api/mcp</Link> and{' '}
            <Link href="/api/products" className="underline hover:no-underline font-mono">/api/products</Link> —
            are free to read. Reuse of an article beyond short quotation and a link needs written
            permission; write to the address above with the article and the intended use.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Privacy requests
          </h2>
          <p>
            Questions about analytics cookies, advertising cookies, or a request to remove a
            comment or a mention can go to the same address; see the{' '}
            <Link href="/privacy" className="underline hover:no-underline">
              Privacy Policy
            </Link>{' '}
            for what the site collects and how to opt out of personalised advertising.
          </p>
        </section>
      </div>

      <nav className="mt-12 pt-6 border-t border-zinc-200/80 dark:border-zinc-800/80 flex flex-wrap gap-4 text-xs font-mono text-zinc-500 dark:text-zinc-400">
        <Link href="/about" className="hover:text-zinc-900 dark:hover:text-zinc-100">
          About
        </Link>
        <Link href="/editorial-policy" className="hover:text-zinc-900 dark:hover:text-zinc-100">
          Editorial Policy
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
