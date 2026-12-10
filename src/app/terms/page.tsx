import { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Terms of Service | K-Trend Archive',
  description: 'Terms and Conditions for using K-Trend Archive.',
};

export default function TermsPage() {
  return (
    <main className="max-w-3xl mx-auto px-4 sm:px-6 py-12">
      <h1 className="text-3xl font-bold tracking-tight text-zinc-900 dark:text-zinc-100">
        Terms of Service
      </h1>
      <p className="mt-2 text-sm text-zinc-500 font-mono">
        Effective date: November 11, 2026 · Last updated: December 10, 2026
      </p>

      <div className="mt-8 space-y-6 text-sm leading-relaxed text-zinc-700 dark:text-zinc-300">
        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            1. Terms
          </h2>
          <p>
            By accessing the website at https://www.k-trand.store, you agree to be bound by these terms of service, all applicable laws and regulations, and agree that you are responsible for compliance with any applicable local laws.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            2. Content & Disclaimer
          </h2>
          <p>
            The materials on K-Trend Archive are provided on an 'as is' basis for informational and editorial purposes. Product prices, availability, and retail specifications are subject to change without notice by respective retailers and brands.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            3. Intellectual Property
          </h2>
          <p>
            All original editorial content, curation analysis, and site layout are the property of K-Trend Archive. Brand names, logos, and product photographs belong to their respective trademark and copyright holders and are cited under fair use for commentary and identification.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            4. Third-Party Links and Affiliate Links
          </h2>
          <p>
            Articles link to Korean retailers and brand stores, some of them through affiliate
            programmes that pay the site a commission on a purchase. Those links are labelled, and
            the retailer&apos;s own terms, price and return policy apply to anything you buy there.
            We are not the seller and cannot process an order, a refund or a warranty claim.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            5. Limitation of Liability
          </h2>
          <p>
            The site is provided without warranties of any kind. To the extent permitted by law,
            K-Trend Archive is not liable for any loss arising from use of the site or reliance on
            an article, including a decision made on the basis of a price, a specification or an
            availability note that has since changed.
          </p>
        </section>

        <section>
          <h2 className="text-lg font-semibold text-zinc-900 dark:text-zinc-100 mb-2">
            6. Changes and Governing Law
          </h2>
          <p>
            These terms may be updated as the site changes; the effective date above is revised
            when they are. Continued use after a change means you accept the updated terms. These
            terms are governed by the laws of the Republic of Korea, and questions can be sent to{' '}
            <a
              href="mailto:contact@k-trand.store"
              className="font-mono text-zinc-900 dark:text-zinc-100 underline hover:no-underline"
            >
              contact@k-trand.store
            </a>
            .
          </p>
        </section>
      </div>
    </main>
  );
}
