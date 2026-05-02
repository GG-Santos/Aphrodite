import type { Metadata } from "next";
import Image from "next/image";
import { CTABanner } from "@/components/sections/CTABanner";

export const metadata: Metadata = {
  title: "About | Aphrodite Beauty Lounge",
  description:
    "Discover the story behind Aphrodite Beauty Lounge — a sanctuary where luxury, self-care, and transformation come together.",
};

const values = [
  {
    id: "excellence",
    title: "Excellence",
    description:
      "We hold ourselves to the highest standards. Every technique, every product, every interaction is guided by a relentless commitment to quality.",
    icon: (
      <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M11.48 3.499a.562.562 0 0 1 1.04 0l2.125 5.111a.563.563 0 0 0 .475.345l5.518.442c.499.04.701.663.321.988l-4.204 3.602a.563.563 0 0 0-.182.557l1.285 5.385a.562.562 0 0 1-.84.61l-4.725-2.885a.562.562 0 0 0-.586 0L6.982 20.54a.562.562 0 0 1-.84-.61l1.285-5.386a.562.562 0 0 0-.182-.557l-4.204-3.602a.562.562 0 0 1 .321-.988l5.518-.442a.563.563 0 0 0 .475-.345L11.48 3.5Z" />
      </svg>
    ),
  },
  {
    id: "warmth",
    title: "Warmth",
    description:
      "Walk in as a client, leave as family. Our lounge is a space free of judgment — a place where you can exhale, be pampered, and simply be yourself.",
    icon: (
      <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M21 8.25c0-2.485-2.099-4.5-4.688-4.5-1.935 0-3.597 1.126-4.312 2.733-.715-1.607-2.377-2.733-4.313-2.733C5.1 3.75 3 5.765 3 8.25c0 7.22 9 12 9 12s9-4.78 9-12Z" />
      </svg>
    ),
  },
  {
    id: "transformation",
    title: "Transformation",
    description:
      "We believe beauty is a journey of self-discovery. We're here to guide you, celebrate you, and help you shine in your most authentic form.",
    icon: (
      <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M9.813 15.904 9 18.75l-.813-2.846a4.5 4.5 0 0 0-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 0 0 3.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 0 0 3.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 0 0-3.09 3.09ZM18.259 8.715 18 9.75l-.259-1.035a3.375 3.375 0 0 0-2.455-2.456L14.25 6l1.036-.259a3.375 3.375 0 0 0 2.455-2.456L18 2.25l.259 1.035a3.375 3.375 0 0 0 2.456 2.456L21.75 6l-1.035.259a3.375 3.375 0 0 0-2.456 2.456ZM16.894 20.567 16.5 21.75l-.394-1.183a2.25 2.25 0 0 0-1.423-1.423L13.5 18.75l1.183-.394a2.25 2.25 0 0 0 1.423-1.423l.394-1.183.394 1.183a2.25 2.25 0 0 0 1.423 1.423l1.183.394-1.183.394a2.25 2.25 0 0 0-1.423 1.423Z" />
      </svg>
    ),
  },
];

export default function AboutPage() {
  return (
    <>
      {/* Hero */}
      <section
        className="relative pt-40 pb-20 overflow-hidden marble-bg"
        aria-label="About hero"
      >
        <div
          className="absolute inset-0 pointer-events-none"
          aria-hidden="true"
          style={{
            background:
              "radial-gradient(ellipse 70% 50% at 50% 40%, rgba(249,196,210,0.22) 0%, transparent 70%)",
          }}
        />
        <div className="relative max-w-3xl mx-auto px-6 text-center">
          <p className="font-[family-name:var(--font-great-vibes)] text-3xl text-[#c9a96e] mb-3">
            Our Story
          </p>
          <h1 className="font-[family-name:var(--font-playfair)] text-5xl md:text-6xl text-[#3d1520] leading-tight mb-6">
            More Than Beauty
            <span className="block italic font-normal text-[#c8748a]">
              — A Sanctuary
            </span>
          </h1>
          <div className="flex items-center justify-center gap-3 mb-6">
            <div className="h-px w-16 bg-[#c9a96e]/40" />
            <div className="w-1.5 h-1.5 rounded-full bg-[#c9a96e]" />
            <div className="h-px w-16 bg-[#c9a96e]/40" />
          </div>
        </div>
      </section>

      {/* Story */}
      <section
        className="section-padding bg-[#fbf3ee]"
        aria-label="Brand story"
      >
        <div className="max-w-6xl mx-auto px-6 lg:px-10">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
            {/* Visual */}
            <div className="relative order-last lg:order-first">
              <div className="relative w-full aspect-[4/5] rounded-3xl overflow-hidden shadow-xl">
                <Image
                  src="/images/about-interior.jpg"
                  alt="Aphrodite Beauty Lounge interior — blush pink seating and warm ambient lighting"
                  fill
                  className="object-cover"
                  sizes="(max-width: 1024px) 100vw, 50vw"
                  priority
                />
                {/* Subtle gradient overlay at bottom */}
                <div className="absolute inset-0 bg-gradient-to-t from-[#3d1520]/20 via-transparent to-transparent" />
              </div>
              {/* Gold accent frame */}
              <div className="absolute -bottom-4 -right-4 w-2/3 h-2/3 rounded-3xl border border-[#c9a96e]/25 pointer-events-none" />
              {/* Floating "Hello Gorgeous" card */}
              <div className="absolute -top-5 -left-4 bg-white rounded-2xl px-5 py-3.5 shadow-md border border-[#f9c4d2]/30">
                <p className="font-[family-name:var(--font-great-vibes)] text-2xl text-[#c9a96e] leading-none">
                  Hello Gorgeous
                </p>
              </div>
              {/* Floating stat card */}
              <div className="absolute -bottom-5 -left-4 bg-[#9b3a5c] rounded-2xl px-5 py-4 shadow-md">
                <p className="font-[family-name:var(--font-montserrat)] text-[9px] tracking-[0.2em] uppercase text-white/60 mb-0.5">
                  Est.
                </p>
                <p className="font-[family-name:var(--font-playfair)] text-2xl text-white leading-none">
                  2023
                </p>
                <p className="font-[family-name:var(--font-montserrat)] text-[9px] tracking-[0.15em] uppercase text-[#f9c4d2] mt-1">
                  Alaminos City
                </p>
              </div>
            </div>

            {/* Text */}
            <div>
              <p className="font-[family-name:var(--font-montserrat)] text-sm leading-[2] text-[#3d1520]/70 mb-6">
                Aphrodite Beauty Lounge was born from a simple but powerful
                belief: every woman deserves to feel seen, celebrated, and
                beautiful — not just on special occasions, but every single day.
              </p>
              <p className="font-[family-name:var(--font-montserrat)] text-sm leading-[2] text-[#3d1520]/70 mb-6">
                Named after the goddess of love and beauty, our lounge is a
                tribute to the feminine spirit — resilient, radiant, and
                endlessly worthy of care. From the plush blush seating to the
                warm ambient glow, every detail of our space was designed to
                make you feel like royalty the moment you step inside.
              </p>
              <p className="font-[family-name:var(--font-montserrat)] text-sm leading-[2] text-[#3d1520]/70">
                Our team of skilled artists are passionate about their craft and
                committed to staying at the forefront of beauty trends and
                techniques. Whether you&apos;re here for a quick brow wax or a
                full lash transformation, you&apos;ll leave feeling refreshed,
                confident, and utterly beautiful.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Values */}
      <section
        className="section-padding marble-bg"
        aria-labelledby="values-heading"
      >
        <div className="max-w-6xl mx-auto px-6 lg:px-10">
          <div className="text-center mb-16">
            <p className="font-[family-name:var(--font-great-vibes)] text-2xl text-[#c9a96e] mb-2">
              What We Stand For
            </p>
            <h2
              id="values-heading"
              className="font-[family-name:var(--font-playfair)] text-4xl text-[#3d1520] mb-5"
            >
              Our Values
            </h2>
            <div className="flex items-center justify-center gap-3">
              <div className="h-px w-16 bg-[#c9a96e]/40" />
              <div className="w-1.5 h-1.5 rounded-full bg-[#c9a96e]" />
              <div className="h-px w-16 bg-[#c9a96e]/40" />
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {values.map((v) => (
              <div
                key={v.id}
                className="bg-white rounded-2xl p-8 border border-[#f9c4d2]/20 shadow-sm text-center group hover:shadow-lg hover:-translate-y-1 transition-all duration-300"
              >
                <div className="w-14 h-14 rounded-2xl bg-[#fde8ef] mx-auto mb-6 flex items-center justify-center group-hover:bg-[#9b3a5c] transition-colors duration-300">
                  <div className="text-[#9b3a5c] group-hover:text-white transition-colors duration-300">
                    {v.icon}
                  </div>
                </div>
                <div className="h-px w-8 bg-[#c9a96e]/40 mx-auto mb-5" />
                <h3 className="font-[family-name:var(--font-playfair)] text-xl text-[#3d1520] mb-3">
                  {v.title}
                </h3>
                <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/60 leading-relaxed">
                  {v.description}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <CTABanner />
    </>
  );
}
