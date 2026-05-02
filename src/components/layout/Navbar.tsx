"use client";

import Image from "next/image";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";

const navLinks = [
  { href: "/", label: "Home" },
  { href: "/about", label: "About" },
  { href: "/services", label: "Services" },
  { href: "/gallery", label: "Gallery" },
  { href: "/contact", label: "Contact" },
];

export function Navbar() {
  const [scrolled, setScrolled] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const pathname = usePathname();
  const menuRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 40);
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  // biome-ignore lint/correctness/useExhaustiveDependencies: close menu on route change
  useEffect(() => {
    setMenuOpen(false);
  }, [pathname]);

  return (
    <header
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
        scrolled
          ? "bg-[#fdfaf8]/95 backdrop-blur-md shadow-sm"
          : "bg-transparent"
      }`}
    >
      <nav className="max-w-7xl mx-auto px-6 lg:px-10 flex items-center justify-between h-20">
        {/* Logo */}
        <Link
          href="/"
          className="flex items-center cursor-pointer"
          aria-label="Aphrodite Beauty Lounge home"
        >
          <Image
            src="/images/logo.png"
            alt="Aphrodite Beauty Lounge"
            width={72}
            height={72}
            className="object-contain drop-shadow-sm"
            priority
          />
        </Link>

        {/* Desktop Nav */}
        <ul className="hidden md:flex items-center gap-8">
          {navLinks.map(({ href, label }) => (
            <li key={href}>
              <Link
                href={href}
                className={`relative font-[family-name:var(--font-montserrat)] text-sm tracking-widest uppercase transition-colors duration-200 cursor-pointer pb-1 ${
                  pathname === href
                    ? "text-[#9b3a5c] after:absolute after:bottom-0 after:left-0 after:right-0 after:h-px after:bg-[#c9a96e]"
                    : "text-[#3d1520] hover:text-[#9b3a5c]"
                }`}
              >
                {label}
              </Link>
            </li>
          ))}
        </ul>

        {/* CTA */}
        <Link
          href="/contact"
          className="hidden md:inline-flex items-center gap-2 px-6 py-2.5 bg-[#9b3a5c] text-white font-[family-name:var(--font-montserrat)] text-xs tracking-[0.15em] uppercase rounded-full hover:bg-[#7a2d49] transition-colors duration-200 cursor-pointer shadow-sm"
        >
          Book Now
        </Link>

        {/* Mobile Menu Button */}
        <button
          type="button"
          className="md:hidden p-2.5 cursor-pointer"
          onClick={() => setMenuOpen(!menuOpen)}
          aria-label={menuOpen ? "Close menu" : "Open menu"}
          aria-expanded={menuOpen}
        >
          <span
            className={`block w-5 h-px bg-[#3d1520] mb-1.5 transition-all duration-300 origin-center ${menuOpen ? "translate-y-[7px] rotate-45" : ""}`}
          />
          <span
            className={`block w-5 h-px bg-[#3d1520] mb-1.5 transition-all duration-200 ${menuOpen ? "opacity-0 scale-x-0" : ""}`}
          />
          <span
            className={`block w-5 h-px bg-[#3d1520] transition-all duration-300 origin-center ${menuOpen ? "-translate-y-[7px] -rotate-45" : ""}`}
          />
        </button>
      </nav>

      {/* Mobile Menu */}
      <div
        ref={menuRef}
        className={`md:hidden bg-[#fdfaf8]/98 backdrop-blur-md border-t border-[#f9c4d2]/30 transition-all duration-300 overflow-hidden ${
          menuOpen ? "max-h-96 opacity-100" : "max-h-0 opacity-0"
        }`}
      >
        <ul className="flex flex-col px-6 py-6 gap-5">
          {navLinks.map(({ href, label }) => (
            <li key={href}>
              <Link
                href={href}
                className={`font-[family-name:var(--font-montserrat)] text-sm tracking-widest uppercase transition-colors duration-200 cursor-pointer ${
                  pathname === href ? "text-[#9b3a5c]" : "text-[#3d1520]"
                }`}
              >
                {label}
              </Link>
            </li>
          ))}
          <li>
            <Link
              href="/contact"
              className="inline-flex items-center px-6 py-2.5 bg-[#9b3a5c] text-white font-[family-name:var(--font-montserrat)] text-xs tracking-[0.15em] uppercase rounded-full cursor-pointer"
            >
              Book Now
            </Link>
          </li>
        </ul>
      </div>
    </header>
  );
}
