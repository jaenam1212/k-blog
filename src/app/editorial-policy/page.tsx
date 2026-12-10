import { Metadata } from 'next';
import Link from 'next/link';

export const metadata: Metadata = {
  title: 'Editorial Policy | K-Trend Archive',
  description:
    'How K-Trend Archive researches, verifies, writes and corrects its Korean trend coverage, and how advertising and affiliate links are kept separate from editorial judgement.',
};

export default function EditorialPolicyPage() {
  return (
    <main className="max-w-3xl mx-auto px-4 sm:px-6 py-12">
      <h1 className="text-3xl font-bold tracking-tight text-zinc-900 dark:text-zinc-100">
        Editorial Policy
      </h1>
      <p className="mt-2 text-sm text-zinc-500 font-mono">
        편집 원칙 · Effective date: December 10, 2026
      </p>

      <div className="mt-8 space-y-6 text-sm leading-relaxed text-zinc-700 dark:text-zinc-300">
        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            What this site is
          </h2>
          <p>
            K-Trend Archive is an independent editorial site about what is actually being sold,
            discounted and restocked in Korea: convenience-store food, beauty, fashion and consumer
            tech. It is published from Seoul in Korean, English, Japanese and Simplified Chinese.
            The aim of every article is narrow and practical — tell a reader, on a specific day,
            what something costs, where it is sold, and what to check before buying it.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            How prices and specifications are checked
          </h2>
          <p>
            Prices are read from the retailer or brand page on the day the article is written, and
            the date is printed in the article itself (“prices checked”). Where an article compares
            two or more products, each figure is taken from the same kind of source — the brand’s
            own store, the platform listing, or the manufacturer’s specification sheet — so a
            comparison is not mixing a sale price with a list price. When a figure is an estimate,
            a currency conversion or a reader-reported value, the article says so in the sentence
            that carries it.
          </p>
          <p className="mt-2">
            Ingredients, fabric composition and technical specifications come from the
            manufacturer’s own label, press release or product page. We do not copy a specification
            from another blog, and we do not add a health or performance claim that the
            manufacturer has not made.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Editorial judgement and advertising are separate
          </h2>
          <p>
            Some articles contain affiliate links, and the site is supported by advertising. Neither
            buys a verdict: brands cannot pay for a ranking, a “best” label, a review score, an
            article, or the removal of a criticism. Affiliate links are marked as such next to the
            button, and the commission rate has no effect on which products an article compares or
            what it says about them.
          </p>
          <p className="mt-2">
            Advertising is served by Google AdSense and is labelled “Advertisement”. Advertisers do
            not see articles before publication and cannot ask for a change to one.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            How articles are produced (including AI)
          </h2>
          <p>
            The archive is produced by a small editorial desk that uses software, including AI
            language models, to collect retail listings, draft translations and check figures
            against their source. Every published article is reviewed and edited by a person before
            it goes live, and the facts it states — price, date, retailer, composition — are the
            part we check by hand. Where an article is a first-hand taste test, the tasting notes
            are the editor’s own; where it is a specification comparison, the article presents
            numbers rather than borrowed impressions.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Translations
          </h2>
          <p>
            Japanese, Chinese and English editions are translations of the Korean original, not
            separately commissioned articles. Prices stay in Korean won because that is the price a
            reader will actually be charged at a Korean retailer; conversions, when shown, are
            marked as approximate and dated.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Corrections and updates
          </h2>
          <p>
            When a price changes, a product sells out, or a launch is postponed, the article is
            updated rather than left as it was, and a material change is noted in the article. If
            you find an error, write to{' '}
            <a
              href="mailto:contact@k-trand.store"
              className="font-mono text-zinc-900 dark:text-zinc-100 underline hover:no-underline"
            >
              contact@k-trand.store
            </a>{' '}
            with the link and the source you are checking against; verified corrections are applied
            to the article and the “prices checked” date is renewed.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Images
          </h2>
          <p>
            Product photography is used from official brand stores, manufacturer press assets and
            retail listings under fair use for identification and commentary, and the brand is
            named in the article. Data cards and charts are produced by us. We do not publish
            AI-generated images of products we are describing, because a generated picture is not
            evidence of what a product looks like.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            Reader data
          </h2>
          <p>
            The site uses privacy-focused analytics and Google advertising cookies; the{' '}
            <Link href="/privacy" className="underline hover:no-underline">
              Privacy Policy
            </Link>{' '}
            lists what is collected, how long it is kept, and how to opt out of personalised
            advertising. We do not sell reader data.
          </p>
        </section>
      </div>

      <nav className="mt-12 pt-6 border-t border-zinc-200/80 dark:border-zinc-800/80 flex flex-wrap gap-4 text-xs font-mono text-zinc-500 dark:text-zinc-400">
        <Link href="/about" className="hover:text-zinc-900 dark:hover:text-zinc-100">
          About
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
