"use client";

import { useGSAP } from "@gsap/react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Image from "next/image";
import { useRef } from "react";

gsap.registerPlugin(ScrollTrigger);

const testimonials = [
  {
    id: 1,
    name: "Samantha R.",
    service: "Lash Extensions",
    quote:
      "I walked in feeling ordinary and left feeling absolutely stunning. The attention to detail is unmatched — my lashes have never looked better!",
    avatar: "/images/avatar-samantha.jpg",
  },
  {
    id: 2,
    name: "Bianca M.",
    service: "Nail Artistry",
    quote:
      "The vibe, the decor, the staff — everything is *chef's kiss*. My nails are always a work of art when I leave. This is my happy place.",
    avatar: "/images/avatar-bianca.jpg",
  },
  {
    id: 3,
    name: "Clarisse T.",
    service: "Facial Treatment",
    quote:
      "My skin is glowing and I feel so refreshed. They really take the time to understand your skin. Worth every peso and every minute.",
    avatar: "/images/avatar-clarisse.jpg",
  },
];

function StarRating() {
  return (
    <div className="flex gap-1" role="img" aria-label="5 out of 5 stars">
      {[...Array(5)].map((_, i) => (
        <svg
          key={`star-${
            // biome-ignore lint/suspicious/noArrayIndexKey: static decorative list
            i
          }`}
          className="w-4 h-4 text-[#c9a96e]"
          fill="currentColor"
          viewBox="0 0 20 20"
          aria-hidden="true"
        >
          <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
        </svg>
      ))}
    </div>
  );
}

export function Testimonials() {
  const sectionRef = useRef<HTMLElement>(null);
  const headingRef = useRef<HTMLDivElement>(null);
  const cardsRef = useRef<HTMLDivElement>(null);

  useGSAP(
    () => {
      gsap.from(headingRef.current, {
        y: 40,
        opacity: 0,
        duration: 0.9,
        ease: "power3.out",
        scrollTrigger: {
          trigger: headingRef.current,
          start: "top 80%",
        },
      });

      const cards = cardsRef.current?.querySelectorAll("[data-testimonial]");
      if (cards) {
        gsap.from(cards, {
          y: 40,
          opacity: 0,
          duration: 0.8,
          stagger: 0.2,
          ease: "power3.out",
          scrollTrigger: {
            trigger: cardsRef.current,
            start: "top 75%",
          },
        });
      }
    },
    { scope: sectionRef },
  );

  return (
    <section
      ref={sectionRef}
      className="section-padding marble-bg"
      aria-labelledby="testimonials-heading"
    >
      <div className="max-w-7xl mx-auto px-6 lg:px-10">
        <div ref={headingRef} className="text-center mb-16">
          <p className="font-[family-name:var(--font-great-vibes)] text-2xl text-[#c9a96e] mb-2">
            Client Love
          </p>
          <h2
            id="testimonials-heading"
            className="font-[family-name:var(--font-playfair)] text-4xl md:text-5xl text-[#3d1520] mb-5"
          >
            What Our Clients Say
          </h2>
          <div className="flex items-center justify-center gap-3">
            <div className="h-px w-16 bg-[#c9a96e]/40" />
            <div className="w-1.5 h-1.5 rounded-full bg-[#c9a96e]" />
            <div className="h-px w-16 bg-[#c9a96e]/40" />
          </div>
        </div>

        <div ref={cardsRef} className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {testimonials.map((t) => (
            <blockquote
              key={t.id}
              data-testimonial
              className="bg-white rounded-2xl p-8 shadow-sm border border-[#f9c4d2]/20 flex flex-col gap-5 relative overflow-hidden"
            >
              {/* Decorative quote mark */}
              <div
                className="absolute top-4 right-6 font-[family-name:var(--font-playfair)] text-[80px] leading-none text-[#f9c4d2]/60 select-none pointer-events-none"
                aria-hidden="true"
              >
                &rdquo;
              </div>

              <StarRating />

              <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/70 leading-[1.85] italic flex-1 relative z-10">
                &ldquo;{t.quote}&rdquo;
              </p>

              <footer className="flex items-center gap-3 border-t border-[#f9c4d2]/30 pt-5">
                <div
                  className="relative w-12 h-12 rounded-full bg-[#fde8ef] overflow-hidden flex items-center justify-center shrink-0 ring-2 ring-[#f9c4d2]/40"
                  aria-hidden="true"
                >
                  <Image
                    src={t.avatar}
                    alt={`${t.name} avatar`}
                    fill
                    className="object-cover"
                    sizes="48px"
                  />
                </div>
                <div>
                  <cite className="font-[family-name:var(--font-playfair)] text-base text-[#3d1520] not-italic block">
                    {t.name}
                  </cite>
                  <p className="font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.15em] uppercase text-[#9b3a5c] mt-0.5">
                    {t.service}
                  </p>
                </div>
              </footer>
            </blockquote>
          ))}
        </div>
      </div>
    </section>
  );
}
