import type { Metadata } from "next";
import { CTABanner } from "@/components/sections/CTABanner";
import { GalleryFilter } from "@/components/sections/GalleryFilter";

export const metadata: Metadata = {
  title: "Gallery | Aphrodite Beauty Lounge",
  description:
    "Browse our portfolio of lash extensions, nail art, waxing, and facial treatments — beauty crafted with love.",
};

export default function GalleryPage() {
  return (
    <>
      {/* Hero */}
      <section
        className="relative pt-40 pb-20 marble-bg overflow-hidden"
        aria-label="Gallery hero"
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
            Our Portfolio
          </p>
          <h1 className="font-[family-name:var(--font-playfair)] text-5xl md:text-6xl text-[#3d1520] leading-tight mb-4">
            Beauty in Every Detail
          </h1>
          <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/60 leading-relaxed tracking-wide mb-6">
            Each image is a story of care, artistry, and transformation.
          </p>
          <div className="flex items-center justify-center gap-3">
            <div className="h-px w-16 bg-[#c9a96e]/40" />
            <div className="w-1.5 h-1.5 rounded-full bg-[#c9a96e]" />
            <div className="h-px w-16 bg-[#c9a96e]/40" />
          </div>
        </div>
      </section>

      <GalleryFilter />

      {/* Follow CTA */}
      <section
        className="py-14 marble-bg text-center"
        aria-label="Social follow"
      >
        <div className="max-w-xl mx-auto px-6">
          <p className="font-[family-name:var(--font-great-vibes)] text-3xl text-[#c9a96e] mb-3">
            Stay Connected
          </p>
          <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/60 mb-6 leading-relaxed">
            Follow us on Facebook for the latest looks, promos, and
            behind-the-scenes from our lounge.
          </p>
          <a
            href="https://www.facebook.com/aphroditebeautylounge23/"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-3 px-8 py-3 bg-[#9b3a5c] text-white rounded-full font-[family-name:var(--font-montserrat)] text-xs tracking-[0.2em] uppercase hover:bg-[#7a2d49] transition-colors duration-200 cursor-pointer shadow-sm"
            aria-label="Follow Aphrodite Beauty Lounge on Facebook"
          >
            <svg
              className="w-4 h-4"
              fill="currentColor"
              viewBox="0 0 24 24"
              aria-hidden="true"
            >
              <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
            </svg>
            Follow on Facebook
          </a>
        </div>
      </section>

      <CTABanner />
    </>
  );
}
