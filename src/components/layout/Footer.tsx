import Image from "next/image";
import Link from "next/link";

const services = [
  { label: "Lash Extensions", href: "/services#lashes" },
  { label: "Nail Artistry", href: "/services#nails" },
  { label: "Waxing", href: "/services#waxing" },
  { label: "Facial Treatments", href: "/services#facials" },
  { label: "Body Contouring", href: "/services#body-contouring" },
];

const links = [
  { href: "/", label: "Home" },
  { href: "/about", label: "About" },
  { href: "/services", label: "Services" },
  { href: "/gallery", label: "Gallery" },
  { href: "/contact", label: "Contact" },
];

export function Footer() {
  return (
    <footer className="bg-[#3d1520] text-[#f5e6e0]">
      <div className="max-w-7xl mx-auto px-6 lg:px-10 py-16">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-12 mb-12">
          {/* Brand */}
          <div>
            <Image
              src="/images/logo.png"
              alt="Aphrodite Beauty Lounge"
              width={72}
              height={72}
              className="object-contain mb-3"
            />
            <p className="font-[family-name:var(--font-montserrat)] text-sm leading-relaxed text-[#f5e6e0]/70 max-w-xs">
              A sanctuary of beauty and self-care where every visit is a
              luxurious experience crafted just for you.
            </p>
          </div>

          {/* Navigation */}
          <div>
            <h3 className="font-[family-name:var(--font-playfair)] text-sm tracking-[0.2em] uppercase text-[#e8d5a3] mb-5">
              Navigation
            </h3>
            <ul className="space-y-3">
              {links.map(({ href, label }) => (
                <li key={href}>
                  <Link
                    href={href}
                    className="font-[family-name:var(--font-montserrat)] text-sm text-[#f5e6e0]/70 hover:text-[#e8d5a3] transition-colors duration-200 cursor-pointer"
                  >
                    {label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Services + Contact */}
          <div>
            <h3 className="font-[family-name:var(--font-playfair)] text-sm tracking-[0.2em] uppercase text-[#e8d5a3] mb-5">
              Our Services
            </h3>
            <ul className="space-y-3 mb-8">
              {services.map((s) => (
                <li key={s.label}>
                  <Link
                    href={s.href}
                    className="font-[family-name:var(--font-montserrat)] text-sm text-[#f5e6e0]/70 hover:text-[#e8d5a3] transition-colors duration-200 cursor-pointer"
                  >
                    {s.label}
                  </Link>
                </li>
              ))}
            </ul>
            <div className="space-y-2">
              <a
                href="https://www.facebook.com/aphroditebeautylounge23/"
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center gap-2 font-[family-name:var(--font-montserrat)] text-sm text-[#f5e6e0]/70 hover:text-[#e8d5a3] transition-colors duration-200 cursor-pointer"
                aria-label="Aphrodite Beauty Lounge on Facebook"
              >
                <svg
                  className="w-4 h-4 shrink-0"
                  fill="currentColor"
                  viewBox="0 0 24 24"
                  aria-hidden="true"
                >
                  <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
                </svg>
                Facebook
              </a>
              <Link
                href="/contact"
                className="flex items-center gap-2 font-[family-name:var(--font-montserrat)] text-sm text-[#f5e6e0]/70 hover:text-[#e8d5a3] transition-colors duration-200 cursor-pointer"
              >
                <svg
                  className="w-4 h-4 shrink-0"
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                  aria-hidden="true"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={1.5}
                    d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z"
                  />
                </svg>
                Send a Message
              </Link>
            </div>
          </div>
        </div>

        {/* Bottom */}
        <div className="border-t border-[#f5e6e0]/10 pt-8 flex flex-col md:flex-row items-center justify-between gap-4">
          <p className="font-[family-name:var(--font-montserrat)] text-xs text-[#f5e6e0]/40 tracking-wider">
            © {new Date().getFullYear()} Aphrodite Beauty Lounge. All rights
            reserved.
          </p>
          <p className="font-[family-name:var(--font-great-vibes)] text-xl text-[#c8748a]">
            Hello Gorgeous
          </p>
        </div>
      </div>
    </footer>
  );
}
