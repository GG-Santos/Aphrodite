"use client";

import { useGSAP } from "@gsap/react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Image from "next/image";
import { useRef } from "react";

gsap.registerPlugin(ScrollTrigger);

/* Placeholder gradient tiles simulating an Instagram-style grid.
   Replace background strings with actual next/image components once
   real photography assets are available. */
const tiles = [
  {
    id: 1,
    label: "Lash set — classic",
    src: "/images/home-gallery-lash-classic.jpg",
    span: "col-span-1 row-span-2",
  },
  {
    id: 2,
    label: "Nude nail art",
    src: "/images/home-gallery-nude-nails.jpg",
    span: "col-span-1 row-span-1",
  },
  {
    id: 3,
    label: "Facial treatment",
    src: "/images/home-gallery-facial.jpg",
    span: "col-span-1 row-span-1",
  },
  {
    id: 4,
    label: "Volume lash extensions",
    src: "/images/home-gallery-volume-lash.jpg",
    span: "col-span-1 row-span-1",
  },
  {
    id: 5,
    label: "Gold gel nails",
    src: "/images/home-gallery-gold-nails.jpg",
    span: "col-span-1 row-span-2",
  },
  {
    id: 6,
    label: "Brow waxing",
    src: "/images/home-gallery-brow.jpg",
    span: "col-span-1 row-span-1",
  },
];

export function GalleryGrid() {
  const sectionRef = useRef<HTMLElement>(null);
  const headingRef = useRef<HTMLDivElement>(null);
  const gridRef = useRef<HTMLDivElement>(null);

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

      const items = gridRef.current?.querySelectorAll("[data-tile]");
      if (items) {
        gsap.from(items, {
          scale: 0.94,
          opacity: 0,
          duration: 0.7,
          stagger: 0.1,
          ease: "power2.out",
          scrollTrigger: {
            trigger: gridRef.current,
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
      className="section-padding bg-[#fbf3ee]"
      aria-labelledby="gallery-heading"
    >
      <div className="max-w-7xl mx-auto px-6 lg:px-10">
        <div ref={headingRef} className="text-center mb-14">
          <p className="font-[family-name:var(--font-great-vibes)] text-2xl text-[#c9a96e] mb-2">
            Our Work
          </p>
          <h2
            id="gallery-heading"
            className="font-[family-name:var(--font-playfair)] text-4xl md:text-5xl text-[#3d1520] mb-5"
          >
            Beauty in Every Detail
          </h2>
          <div className="flex items-center justify-center gap-3">
            <div className="h-px w-16 bg-[#c9a96e]/40" />
            <div className="w-1.5 h-1.5 rounded-full bg-[#c9a96e]" />
            <div className="h-px w-16 bg-[#c9a96e]/40" />
          </div>
        </div>

        {/* Masonry-style grid */}
        <div
          ref={gridRef}
          className="grid grid-cols-3 grid-rows-3 gap-3 md:gap-4 h-[480px] md:h-[600px]"
        >
          {tiles.map((tile) => (
            <div
              key={tile.id}
              data-tile
              className={`${tile.span} rounded-2xl overflow-hidden group cursor-pointer relative`}
            >
              <Image
                src={tile.src}
                alt={tile.label}
                fill
                className="object-cover transition-transform duration-500 group-hover:scale-105"
                sizes="(max-width: 768px) 33vw, 25vw"
                priority={tile.id <= 4}
              />
              {/* Hover overlay */}
              <div className="absolute inset-0 bg-[#3d1520]/0 group-hover:bg-[#3d1520]/20 transition-colors duration-300 flex items-center justify-center">
                <p className="font-[family-name:var(--font-montserrat)] text-white text-xs tracking-[0.15em] uppercase opacity-0 group-hover:opacity-100 transition-opacity duration-300 text-center px-4">
                  {tile.label}
                </p>
              </div>
              {/* Gold corner accent */}
              <div className="absolute top-3 right-3 w-5 h-px bg-[#c9a96e]/60 opacity-0 group-hover:opacity-100 transition-opacity duration-200" />
              <div className="absolute top-3 right-3 h-5 w-px bg-[#c9a96e]/60 opacity-0 group-hover:opacity-100 transition-opacity duration-200" />
            </div>
          ))}
        </div>

        <div className="text-center mt-10">
          <a
            href="https://www.facebook.com/aphroditebeautylounge23/"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-2 font-[family-name:var(--font-montserrat)] text-xs tracking-[0.2em] uppercase text-[#9b3a5c] hover:text-[#7a2d49] transition-colors duration-200 cursor-pointer"
            aria-label="View more on Facebook"
          >
            View More on Facebook
            <svg
              className="w-3.5 h-3.5"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
              aria-hidden="true"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"
              />
            </svg>
          </a>
        </div>
      </div>
    </section>
  );
}
