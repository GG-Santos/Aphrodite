"use client";

import { useGSAP } from "@gsap/react";
import gsap from "gsap";
import Image from "next/image";
import { useRef } from "react";
import { Button } from "@/components/ui/Button";

gsap.registerPlugin();

export function Hero() {
  const containerRef = useRef<HTMLElement>(null);
  const headlineRef = useRef<HTMLHeadingElement>(null);
  const subRef = useRef<HTMLParagraphElement>(null);
  const ctaRef = useRef<HTMLDivElement>(null);
  const archRef = useRef<HTMLDivElement>(null);

  useGSAP(
    () => {
      const tl = gsap.timeline({ defaults: { ease: "power3.out" } });

      tl.from(archRef.current, { scale: 0.92, opacity: 0, duration: 1.4 })
        .from(
          headlineRef.current,
          { y: 40, opacity: 0, duration: 0.9 },
          "-=0.8",
        )
        .from(subRef.current, { y: 24, opacity: 0, duration: 0.8 }, "-=0.5")
        .from(ctaRef.current, { y: 20, opacity: 0, duration: 0.7 }, "-=0.4");
    },
    { scope: containerRef },
  );

  return (
    <section
      ref={containerRef}
      className="relative min-h-screen flex items-center justify-center overflow-hidden marble-bg"
      aria-label="Hero"
    >
      <div className="absolute inset-0 pointer-events-none z-0">
        <Image
          src="/images/marble-texture.jpg"
          alt="Luxury white Carrara marble texture"
          fill
          className="object-cover opacity-20"
          sizes="100vw"
          priority
        />
      </div>
      {/* Animated rose gold flow */}
      <div
        className="absolute inset-0 pointer-events-none hero-flow"
        aria-hidden="true"
      />
      {/* Static radial vignette on top to keep centre soft */}
      <div
        className="absolute inset-0 pointer-events-none"
        aria-hidden="true"
        style={{
          background:
            "radial-gradient(ellipse 70% 60% at 50% 40%, rgba(253,250,248,0.55) 0%, transparent 75%)",
        }}
      />

      {/* Arch shape — inspired by interior arch wall */}
      <div
        ref={archRef}
        className="absolute inset-0 flex items-center justify-center pointer-events-none"
        aria-hidden="true"
      >
        <div
          className="w-[420px] h-[520px] md:w-[580px] md:h-[680px] rounded-[50%_50%_0_0] border border-[#c9a96e]/20"
          style={{
            background:
              "radial-gradient(ellipse at 50% 30%, rgba(201,169,110,0.08) 0%, transparent 70%)",
            boxShadow:
              "inset 0 0 80px rgba(249,196,210,0.12), 0 0 120px rgba(201,169,110,0.06)",
          }}
        />
      </div>

      {/* Floating petal accents */}
      <div
        className="absolute top-24 left-12 w-2 h-2 rounded-full bg-[#c9a96e]/30"
        aria-hidden="true"
      />
      <div
        className="absolute top-40 right-16 w-3 h-3 rounded-full bg-[#f9c4d2]/50"
        aria-hidden="true"
      />
      <div
        className="absolute bottom-32 left-20 w-2 h-2 rounded-full bg-[#c8748a]/20"
        aria-hidden="true"
      />
      <div
        className="absolute bottom-48 right-24 w-1.5 h-1.5 rounded-full bg-[#c9a96e]/40"
        aria-hidden="true"
      />

      {/* Content */}
      <div className="relative z-10 text-center px-6 max-w-3xl mx-auto">
        {/* Script accent */}
        <p className="font-[family-name:var(--font-great-vibes)] text-3xl md:text-4xl text-[#c9a96e] mb-4 leading-none">
          Hello Gorgeous
        </p>

        <h1
          ref={headlineRef}
          className="font-[family-name:var(--font-playfair)] text-5xl md:text-7xl lg:text-8xl text-[#3d1520] leading-tight mb-6"
        >
          Where Beauty
          <span className="block italic font-normal text-[#c8748a]">
            Meets Elegance
          </span>
        </h1>

        <p
          ref={subRef}
          className="font-[family-name:var(--font-montserrat)] text-sm md:text-base text-[#3d1520]/75 tracking-wider leading-[1.9] max-w-lg mx-auto mb-10"
        >
          Indulge in expert lash extensions, nail artistry, waxing, and facials
          — all within our blush-toned sanctuary designed to make you feel like
          royalty.
        </p>

        <div
          ref={ctaRef}
          className="flex flex-col sm:flex-row items-center justify-center gap-4"
        >
          <Button href="/contact" size="lg">
            Book Appointment
          </Button>
          <Button href="/services" variant="outline" size="lg">
            Explore Services
          </Button>
        </div>
      </div>

      {/* Scroll hint */}
      <div
        className="absolute bottom-10 left-1/2 -translate-x-1/2 flex flex-col items-center gap-2 opacity-50"
        aria-hidden="true"
      >
        <span className="font-[family-name:var(--font-montserrat)] text-[9px] tracking-[0.3em] uppercase text-[#3d1520]">
          Scroll
        </span>
        <div className="w-px h-8 bg-gradient-to-b from-[#c9a96e] to-transparent" />
      </div>
    </section>
  );
}
