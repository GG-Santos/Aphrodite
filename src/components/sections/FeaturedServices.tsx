"use client";

import { useGSAP } from "@gsap/react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Image from "next/image";
import Link from "next/link";
import { useRef } from "react";

gsap.registerPlugin(ScrollTrigger);

const services = [
  {
    id: "lashes",
    icon: (
      <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
      </svg>
    ),
    title: "Lash Extensions",
    description: "Classic, hybrid, and volume sets applied with precision. Wake up gorgeous every single day.",
    detail: "Classic · Hybrid · Volume · Mega Volume",
    image: "/images/home-gallery-lash-classic.jpg",
    href: "/services#lashes",
  },
  {
    id: "nails",
    icon: (
      <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M7 21a4 4 0 01-4-4V5a2 2 0 012-2h4a2 2 0 012 2v12a4 4 0 01-4 4zm0 0h12a2 2 0 002-2v-4a2 2 0 00-2-2h-2.343M11 7.343l1.657-1.657a2 2 0 012.828 0l2.829 2.829a2 2 0 010 2.828l-8.486 8.485M7 17h.01" />
      </svg>
    ),
    title: "Nail Artistry",
    description: "Gel, acrylic, and nail art crafted with an artist's eye. Your hands are your canvas.",
    detail: "Gel · Acrylic · Nail Art · Manicure",
    image: "/images/home-gallery-nude-nails.jpg",
    href: "/services#nails",
  },
  {
    id: "waxing",
    icon: (
      <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M5 3v4M3 5h4M6 17v4m-2-2h4m5-16l2.286 6.857L21 12l-5.714 2.143L13 21l-2.286-6.857L5 12l5.714-2.143L13 3z" />
      </svg>
    ),
    title: "Waxing",
    description: "Smooth, silky skin achieved with care and comfort. Fast, effective, and gentle.",
    detail: "Brow · Lip · Full Body · Brazilian",
    image: "/images/home-gallery-brow.jpg",
    href: "/services#waxing",
  },
  {
    id: "facials",
    icon: (
      <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
      </svg>
    ),
    title: "Facial Treatments",
    description: "Restore your glow with customized facials tailored to your skin's needs and mood.",
    detail: "Hydration · Anti-aging · Brightening · Deep Cleanse",
    image: "/images/home-gallery-facial.jpg",
    href: "/services#facials",
  },
];

export function FeaturedServices() {
  const sectionRef = useRef<HTMLElement>(null);
  const headingRef = useRef<HTMLDivElement>(null);
  const cardsRef = useRef<HTMLDivElement>(null);
  const ctaRef = useRef<HTMLDivElement>(null);

  useGSAP(
    () => {
      gsap.from(headingRef.current, {
        y: 40,
        opacity: 0,
        duration: 0.9,
        ease: "power3.out",
        scrollTrigger: { trigger: headingRef.current, start: "top 80%" },
      });

      const cards = cardsRef.current?.querySelectorAll("[data-card]");
      if (cards && cards.length > 0) {
        gsap.from(cards, {
          y: 50,
          opacity: 0,
          duration: 0.8,
          stagger: 0.15,
          ease: "power3.out",
          immediateRender: false,
          scrollTrigger: { trigger: cardsRef.current, start: "top 90%", once: true },
        });
      }

      gsap.from(ctaRef.current, {
        y: 30,
        opacity: 0,
        duration: 0.7,
        ease: "power3.out",
        scrollTrigger: { trigger: ctaRef.current, start: "top 85%" },
      });
    },
    { scope: sectionRef },
  );

  return (
    <section
      ref={sectionRef}
      className="section-padding bg-[#fbf3ee]"
      aria-labelledby="services-heading"
    >
      <div className="max-w-7xl mx-auto px-6 lg:px-10">

        {/* Heading */}
        <div ref={headingRef} className="text-center mb-16">
          <p className="font-[family-name:var(--font-great-vibes)] text-2xl text-[#c9a96e] mb-2">
            Our Specialties
          </p>
          <h2
            id="services-heading"
            className="font-[family-name:var(--font-playfair)] text-4xl md:text-5xl text-[#3d1520] mb-5"
          >
            Crafted for You
          </h2>
          <div className="flex items-center justify-center gap-3 mb-5">
            <div className="h-px w-16 bg-[#c9a96e]/40" />
            <div className="w-1.5 h-1.5 rounded-full bg-[#c9a96e]" />
            <div className="h-px w-16 bg-[#c9a96e]/40" />
          </div>
          <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/60 max-w-md mx-auto leading-relaxed tracking-wide">
            Every service is a ritual. Every visit, a transformation.
          </p>
        </div>

        {/* Cards */}
        <div
          ref={cardsRef}
          className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6"
        >
          {services.map((svc) => (
            <Link
              key={svc.id}
              href={svc.href}
              data-card
              className="group bg-white rounded-2xl overflow-hidden flex flex-col shadow-sm hover:shadow-xl transition-all duration-300 cursor-pointer border border-[#f9c4d2]/20 hover:border-[#c9a96e]/40 hover:-translate-y-1"
            >
              {/* Image */}
              <div className="relative aspect-[4/3] overflow-hidden">
                <Image
                  src={svc.image}
                  alt={svc.title}
                  fill
                  className="object-cover transition-transform duration-500 group-hover:scale-105"
                  sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 25vw"
                />
                {/* Gradient overlay */}
                <div className="absolute inset-0 bg-gradient-to-t from-[#3d1520]/40 via-transparent to-transparent" />
                {/* Icon badge */}
                <div className="absolute bottom-3 left-3 w-9 h-9 rounded-full bg-white/90 backdrop-blur-sm flex items-center justify-center text-[#9b3a5c] shadow-sm">
                  {svc.icon}
                </div>
              </div>

              {/* Content */}
              <div className="flex flex-col gap-3 p-6 flex-1">
                <h3 className="font-[family-name:var(--font-playfair)] text-xl text-[#3d1520] group-hover:text-[#9b3a5c] transition-colors duration-200">
                  {svc.title}
                </h3>
                <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/60 leading-relaxed flex-1">
                  {svc.description}
                </p>
                <p className="font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#9b3a5c]">
                  {svc.detail}
                </p>
              </div>

              {/* Footer */}
              <div className="px-6 pb-5">
                <div className="flex items-center gap-1.5 text-[#9b3a5c] font-[family-name:var(--font-montserrat)] text-xs tracking-widest uppercase group-hover:gap-2.5 transition-all duration-200">
                  <span>Explore</span>
                  <svg className="w-3 h-3 shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                  </svg>
                </div>
              </div>
            </Link>
          ))}
        </div>

        {/* Bottom CTA */}
        <div ref={ctaRef} className="mt-14">
          <div className="relative rounded-3xl overflow-hidden">
            {/* Background */}
            <div
              className="absolute inset-0"
              style={{
                background: "linear-gradient(135deg, #fde8ef 0%, #fbf3ee 50%, #fde8ef 100%)",
              }}
            />
            <div
              className="absolute inset-0 pointer-events-none"
              aria-hidden="true"
              style={{
                backgroundImage:
                  "radial-gradient(circle at 80% 50%, rgba(201,169,110,0.12) 0%, transparent 60%)",
              }}
            />
            <div className="relative flex flex-col sm:flex-row items-center justify-between gap-6 px-8 py-7">
              <div>
                <p className="font-[family-name:var(--font-great-vibes)] text-2xl text-[#c9a96e] leading-none mb-1">
                  Not sure where to start?
                </p>
                <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/60 tracking-wide">
                  Browse our full menu with pricing and details.
                </p>
              </div>
              <Link
                href="/services"
                className="shrink-0 inline-flex items-center gap-2 px-8 py-3.5 bg-[#9b3a5c] text-white font-[family-name:var(--font-montserrat)] text-xs tracking-[0.2em] uppercase rounded-full hover:bg-[#7a2d49] transition-colors duration-200 cursor-pointer shadow-sm"
              >
                View All Services
                <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
              </Link>
            </div>
          </div>
        </div>

      </div>
    </section>
  );
}
