"use client";

import { useGSAP } from "@gsap/react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useRef } from "react";

gsap.registerPlugin(ScrollTrigger);

export function CTABanner() {
  const sectionRef = useRef<HTMLElement>(null);
  const contentRef = useRef<HTMLDivElement>(null);

  useGSAP(
    () => {
      gsap.from(contentRef.current, {
        y: 40,
        opacity: 0,
        duration: 0.9,
        ease: "power3.out",
        scrollTrigger: {
          trigger: contentRef.current,
          start: "top 80%",
        },
      });
    },
    { scope: sectionRef },
  );

  return (
    <section
      ref={sectionRef}
      className="relative overflow-hidden py-20 md:py-28"
      style={{
        background:
          "linear-gradient(135deg, #9b3a5c 0%, #c8748a 40%, #9b3a5c 100%)",
      }}
      aria-label="Book appointment call to action"
    >
      {/* Subtle pattern overlay */}
      <div
        className="absolute inset-0 pointer-events-none opacity-10"
        aria-hidden="true"
        style={{
          backgroundImage:
            "radial-gradient(circle at 20% 50%, rgba(201,169,110,0.5) 0%, transparent 50%), radial-gradient(circle at 80% 50%, rgba(249,196,210,0.5) 0%, transparent 50%)",
        }}
      />

      {/* Floating gold dots */}
      <div
        className="absolute top-8 left-[15%] w-2 h-2 rounded-full bg-[#e8d5a3]/40"
        aria-hidden="true"
      />
      <div
        className="absolute bottom-10 right-[20%] w-3 h-3 rounded-full bg-[#e8d5a3]/30"
        aria-hidden="true"
      />
      <div
        className="absolute top-1/2 left-[5%] w-1.5 h-1.5 rounded-full bg-white/20"
        aria-hidden="true"
      />

      <div
        ref={contentRef}
        className="relative z-10 max-w-3xl mx-auto px-6 text-center"
      >
        {/* Decorative gold divider */}
        <div className="flex items-center justify-center gap-3 mb-5" aria-hidden="true">
          <div className="h-px w-10 bg-[#e8d5a3]/40" />
          <div className="w-1 h-1 rounded-full bg-[#e8d5a3]/60" />
          <div className="h-px w-10 bg-[#e8d5a3]/40" />
        </div>

        <p className="font-[family-name:var(--font-great-vibes)] text-3xl text-[#e8d5a3] mb-3 leading-none">
          Ready to Glow?
        </p>
        <h2 className="font-[family-name:var(--font-playfair)] text-4xl md:text-5xl text-white mb-5 leading-tight">
          Book Your Experience
          <span className="block italic font-normal text-[#f9c4d2] mt-1">Today</span>
        </h2>
        <p className="font-[family-name:var(--font-montserrat)] text-sm text-white/75 leading-[1.9] tracking-wide mb-10 max-w-md mx-auto">
          Your transformation awaits. Reach out via Messenger or give us a call
          — we&apos;d love to have you in our lounge.
        </p>

        <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
          <a
            href="https://www.facebook.com/aphroditebeautylounge23/"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-2.5 px-10 py-4 bg-white text-[#9b3a5c] font-[family-name:var(--font-montserrat)] text-xs tracking-[0.2em] uppercase rounded-full hover:bg-[#fde8ef] transition-colors duration-200 cursor-pointer shadow-md"
          >
            <svg
              className="w-4 h-4 shrink-0"
              fill="currentColor"
              viewBox="0 0 24 24"
              aria-hidden="true"
            >
              <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
            </svg>
            Message on Facebook
          </a>
          <a
            href="/contact"
            className="inline-flex items-center gap-2 px-10 py-4 bg-white/10 border border-white/50 text-white font-[family-name:var(--font-montserrat)] text-xs tracking-[0.2em] uppercase rounded-full hover:bg-white hover:text-[#9b3a5c] hover:border-white transition-all duration-200 cursor-pointer backdrop-blur-sm"
          >
            View Location & Hours
          </a>
        </div>

        {/* Social proof micro-copy */}
        <p className="font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-white/40 mt-8">
          Open Mon – Sat · 10 AM – 7 PM · Alaminos City, Pangasinan
        </p>
      </div>
    </section>
  );
}
