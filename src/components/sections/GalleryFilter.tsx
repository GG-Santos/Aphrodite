"use client";

import Image from "next/image";
import { useState } from "react";

const galleryItems = [
  { id: 1, label: "Classic lash set", category: "Lashes", src: "/images/gallery-01-classic-lash.jpg" },
  { id: 2, label: "Nude gel manicure", category: "Nails", src: "/images/gallery-02-nude-manicure.jpg" },
  { id: 3, label: "Volume lash extensions", category: "Lashes", src: "/images/gallery-03-volume-lash.jpg" },
  { id: 4, label: "Brightening facial", category: "Facials", src: "/images/gallery-04-brightening-facial.jpg" },
  { id: 5, label: "Gold chrome nails", category: "Nails", src: "/images/gallery-05-gold-chrome-nails.jpg" },
  { id: 6, label: "Hybrid lash set", category: "Lashes", src: "/images/gallery-06-hybrid-lash.jpg" },
  { id: 7, label: "Floral nail art", category: "Nails", src: "/images/gallery-07-floral-nail-art.jpg" },
  { id: 8, label: "Brow waxing & shape", category: "Waxing", src: "/images/gallery-08-brow-wax.jpg" },
  { id: 9, label: "Mega volume lashes", category: "Lashes", src: "/images/gallery-09-mega-volume-lash.jpg" },
  { id: 10, label: "Hydration facial", category: "Facials", src: "/images/gallery-10-hydration-facial.jpg" },
  { id: 11, label: "French tip set", category: "Nails", src: "/images/gallery-11-french-tips.jpg" },
  { id: 12, label: "Interior — lounge area", category: "Space", src: "/images/gallery-12-lounge-interior.jpg" },
];

const categories = ["All", "Lashes", "Nails", "Waxing", "Facials", "Space"];

export function GalleryFilter() {
  const [active, setActive] = useState("All");

  const filtered =
    active === "All" ? galleryItems : galleryItems.filter((i) => i.category === active);

  return (
    <>
      {/* Filter Pills */}
      <section className="py-8 bg-[#fbf3ee]" aria-label="Category filter">
        <div className="max-w-6xl mx-auto px-6 lg:px-10 flex flex-wrap gap-3 justify-center">
          {categories.map((cat) => {
            const count = cat === "All" ? galleryItems.length : galleryItems.filter((i) => i.category === cat).length;
            return (
              <button
                key={cat}
                type="button"
                onClick={() => setActive(cat)}
                className={`inline-flex items-center gap-2 font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase px-5 py-2.5 rounded-full border transition-all duration-200 cursor-pointer ${
                  active === cat
                    ? "bg-[#9b3a5c] text-white border-[#9b3a5c] shadow-sm"
                    : "bg-white text-[#9b3a5c] border-[#9b3a5c]/30 hover:border-[#9b3a5c] hover:bg-[#9b3a5c]/5"
                }`}
                aria-pressed={active === cat}
              >
                {cat}
                <span className={`text-[9px] rounded-full w-4 h-4 flex items-center justify-center font-medium ${
                  active === cat ? "bg-white/20 text-white" : "bg-[#fde8ef] text-[#9b3a5c]"
                }`}>
                  {count}
                </span>
              </button>
            );
          })}
        </div>
      </section>

      {/* Grid */}
      <section className="section-padding bg-[#fbf3ee]" aria-label="Gallery grid">
        <div className="max-w-7xl mx-auto px-6 lg:px-10">
          {filtered.length === 0 ? (
            <p className="text-center font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/50 py-20">
              No items in this category yet.
            </p>
          ) : (
            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
              {filtered.map((item) => (
                <div
                  key={item.id}
                  className="group relative aspect-square rounded-2xl overflow-hidden cursor-pointer"
                  role="img"
                  aria-label={item.label}
                >
                  <Image
                    src={item.src}
                    alt={item.label}
                    fill
                    className="object-cover transition-transform duration-500 group-hover:scale-105"
                    sizes="(max-width: 768px) 50vw, (max-width: 1024px) 33vw, 25vw"
                    priority={item.id <= 4}
                  />
                  <div className="absolute inset-0 bg-[#3d1520]/0 group-hover:bg-[#3d1520]/30 transition-colors duration-300 flex flex-col items-center justify-center gap-2 p-4">
                    <span className="font-[family-name:var(--font-montserrat)] text-[9px] tracking-[0.2em] uppercase text-[#e8d5a3] opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                      {item.category}
                    </span>
                    <p className="font-[family-name:var(--font-montserrat)] text-xs text-white text-center opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                      {item.label}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </section>
    </>
  );
}
