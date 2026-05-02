import type { Metadata } from "next";
import { CTABanner } from "@/components/sections/CTABanner";
import { Button } from "@/components/ui/Button";

export const metadata: Metadata = {
  title: "Services | Aphrodite Beauty Lounge",
  description:
    "Explore our full menu of premium beauty services — lash extensions, nail artistry, waxing, and facial treatments.",
};

const serviceGroups = [
  {
    id: "facials",
    category: "Facial Treatments",
    tagline: "Reveal your most radiant skin.",
    description:
      "Our core facials go beyond the surface. Each treatment addresses specific concerns with professional-grade products and techniques.",
    items: [
      {
        name: "Hollywood Blackdoll Facial",
        desc: "Featured service! Pore minimizing, collagen stimulation, oil control, and brightening.",
        price: "₱999",
      },
      {
        name: "Luxury Diamond Peel",
        desc: "Exfoliates dead skin cells, brightens skin tone, unclogs pores, and improves texture.",
        price: "₱1,199",
      },
      {
        name: "Brightening & Whitening",
        desc: "Reduces dark spots and dullness. Includes a facial mask and PDT light therapy.",
        price: "₱799",
      },
      {
        name: "Anti-Aging Facial",
        desc: "Promotes collagen production for a youthful appearance. Includes mask and PDT light therapy.",
        price: "₱799",
      },
      {
        name: "Diamond Peel Promo",
        desc: "Includes Mask & PDT Light. Valid for 'Fresh Face Friday' & 'Smooth Skin Saturday'.",
        price: "₱799",
      },
    ],
    accentColor: "#c8748a",
    bgColor: "#fbf3ee",
  },
  {
    id: "bundles",
    category: "Bundles & Add-Ons",
    tagline: "The ultimate beauty combinations.",
    description:
      "Elevate your experience with our specialized bundles and vitamin push add-ons for maximum results.",
    items: [
      {
        name: "Korean Glass Skin",
        desc: "Diamond Peel, RF, Lipo Cavitation + Free PDT Light & Mask. Face slimming & hydration.",
        price: "₱1,599",
      },
      {
        name: "Luxury Facial + Contour",
        desc: "Diamond Peel, RF, Lipo Cavitation + Free PDT Light & Mask. Anti-aging & brightening.",
        price: "₱1,499",
      },
      {
        name: "Diamond Peel + Glow",
        desc: "Includes Diamond Peel Facial and an AphroGlow Glow Drip for ultimate radiance.",
        price: "₱1,799",
      },
      {
        name: "Vitamin C Push",
        desc: "Specialized add-on to boost immunity and skin radiance.",
        price: "₱199",
      },
      {
        name: "Japan Collagen Push",
        desc: "Specialized add-on for skin elasticity and youthfulness.",
        price: "₱399",
      },
      {
        name: "L-Carnitine Slim Push",
        desc: "Specialized add-on to support metabolism and slimming.",
        price: "₱499",
      },
    ],
    accentColor: "#c9a96e",
    bgColor: "#fde8ef",
  },
  {
    id: "body-contouring",
    category: "Body Contouring & Slimming",
    tagline: "Sculpt and tone your body.",
    description:
      "Advanced non-invasive treatments using RF, Cavitation, and Microcurrents to reduce fat and tighten skin.",
    items: [
      {
        name: "RF + Lipo Cavitation",
        desc: "5 Procedures in 1 Session. Break down fat and stimulate collagen.",
        price: "from ₱399",
      },
      {
        name: "RF (Radio Frequency)",
        desc: "Tightens skin, stimulates collagen, and reduces cellulite.",
        price: "Inquire",
      },
      {
        name: "RF Vacuum Therapy",
        desc: "Enhances lymphatic drainage, dissolves fat, and tightens muscles.",
        price: "Inquire",
      },
      {
        name: "Bio Heat & Microcurrents",
        desc: "Improves circulation, detoxifies, tones muscles, and reduces wrinkles.",
        price: "Inquire",
      },
    ],
    accentColor: "#9b3a5c",
    bgColor: "#fdf6ee",
  },
  {
    id: "whitening",
    category: "Ultimate Body Whitening",
    tagline: "Flawless, even-toned skin.",
    description:
      "Advanced treatments including Diamond Peel, Pico Laser, Rejuvenating Laser, Whitening Mask, and aftercare.",
    items: [
      {
        name: "Underarm Whitening",
        desc: "Advanced laser whitening for underarms. (Add Diode Laser for ₱600).",
        price: "₱1,899",
      },
      {
        name: "Inner Thigh Whitening",
        desc: "Targeted laser whitening for inner thighs.",
        price: "₱1,699",
      },
      {
        name: "Booty Whitening",
        desc: "Targeted laser whitening and rejuvenation.",
        price: "₱1,999",
      },
      {
        name: "Knee / Nape / Elbow",
        desc: "Targeted areas. Knee: ₱1,499. Nape/Neck/Elbow: ₱999 each.",
        price: "from ₱999",
      },
    ],
    accentColor: "#c8748a",
    bgColor: "#fde8ef",
  },
  {
    id: "lashes",
    category: "Lash Extensions",
    tagline: "Eyes that speak before you do.",
    description:
      "Our certified lash artists craft stunning sets tailored to your eye shape, lifestyle, and desired look.",
    items: [
      {
        name: "Classic Set",
        desc: "One extension per natural lash. Natural, polished, effortless.",
        price: "Inquire",
      },
      {
        name: "Hybrid Set",
        desc: "A blend of classic and volume fans for textured, dimensional lashes.",
        price: "Inquire",
      },
      {
        name: "Volume Set",
        desc: "Handcrafted fans of 2–6 extensions per lash for dramatic fullness.",
        price: "Inquire",
      },
    ],
    accentColor: "#c8748a",
    bgColor: "#fbf3ee",
  },
  {
    id: "nails",
    category: "Nail Artistry",
    tagline: "Your hands, your canvas.",
    description:
      "From classic manicures to intricate nail art, our nail technicians bring creativity and precision.",
    items: [
      {
        name: "Gel Manicure",
        desc: "Long-lasting gel color cured for a chip-free, glossy finish.",
        price: "Inquire",
      },
      {
        name: "Acrylic Full Set",
        desc: "Sculpted acrylic nails in any length or shape you desire.",
        price: "Inquire",
      },
      {
        name: "Nail Art",
        desc: "Custom designs — florals, gems, gradients, and more.",
        price: "Inquire",
      },
    ],
    accentColor: "#c9a96e",
    bgColor: "#fde8ef",
  },
  {
    id: "waxing",
    category: "Waxing",
    tagline: "Smooth confidence, redefined.",
    description:
      "We use premium soft and hard wax formulated for comfort and effectiveness.",
    items: [
      {
        name: "Brow Wax & Shape",
        desc: "Perfectly arched brows that frame your face beautifully.",
        price: "Inquire",
      },
      {
        name: "Underarm",
        desc: "Fast, comfortable underarm wax for lasting smoothness.",
        price: "Inquire",
      },
      {
        name: "Brazilian / Bikini",
        desc: "Professional intimate waxing in a safe, discreet environment.",
        price: "Inquire",
      },
    ],
    accentColor: "#9b3a5c",
    bgColor: "#fdf6ee",
  },
];

export default function ServicesPage() {
  return (
    <>
      {/* Page Hero */}
      <section
        className="relative pt-40 pb-20 marble-bg overflow-hidden"
        aria-label="Services hero"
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
            What We Offer
          </p>
          <h1 className="font-[family-name:var(--font-playfair)] text-5xl md:text-6xl text-[#3d1520] leading-tight mb-6">
            Our Services
          </h1>
          <div className="flex items-center justify-center gap-3">
            <div className="h-px w-16 bg-[#c9a96e]/40" />
            <div className="w-1.5 h-1.5 rounded-full bg-[#c9a96e]" />
            <div className="h-px w-16 bg-[#c9a96e]/40" />
          </div>
        </div>
      </section>

      {/* Service Groups */}
      {serviceGroups.map((group, idx) => (
        <section
          key={group.id}
          id={group.id}
          className="section-padding"
          style={{
            backgroundColor: idx % 2 === 0 ? "#fbf3ee" : "#fdfaf8",
          }}
          aria-labelledby={`${group.id}-heading`}
        >
          <div className="max-w-6xl mx-auto px-6 lg:px-10">
            {/* Category header */}
            <div className="flex flex-col md:flex-row md:items-end md:justify-between gap-6 mb-12">
              <div>
                <p
                  className="font-[family-name:var(--font-great-vibes)] text-2xl mb-1 text-[#9b3a5c]"
                >
                  {group.tagline}
                </p>
                <h2
                  id={`${group.id}-heading`}
                  className="font-[family-name:var(--font-playfair)] text-4xl text-[#3d1520]"
                >
                  {group.category}
                </h2>
              </div>
              <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/60 leading-relaxed max-w-md">
                {group.description}
              </p>
            </div>

            {/* Service list */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {group.items.map((item) => {
                const isFeatured = item.desc.toLowerCase().startsWith("featured");
                return (
                  <div
                    key={item.name}
                    className={`rounded-2xl p-6 border transition-all duration-200 group cursor-default hover:-translate-y-0.5 ${
                      isFeatured
                        ? "bg-[#9b3a5c] border-[#9b3a5c] shadow-md"
                        : "bg-white border-[#f9c4d2]/20 shadow-sm hover:shadow-md hover:border-[#c9a96e]/30"
                    }`}
                  >
                    {isFeatured && (
                      <p className="font-[family-name:var(--font-montserrat)] text-[9px] tracking-[0.25em] uppercase text-[#e8d5a3] mb-3 flex items-center gap-1.5">
                        <span className="inline-block w-3 h-px bg-[#e8d5a3]" />
                        Featured
                      </p>
                    )}
                    <div className="flex items-start justify-between gap-4 mb-3">
                      <h3 className={`font-[family-name:var(--font-playfair)] text-lg transition-colors duration-200 ${
                        isFeatured ? "text-white" : "text-[#3d1520] group-hover:text-[#9b3a5c]"
                      }`}>
                        {item.name}
                      </h3>
                      <span
                        className={`font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.15em] uppercase px-3 py-1.5 rounded-full shrink-0 ${
                          isFeatured
                            ? "bg-white/15 text-white border border-white/20"
                            : "bg-[#fde8ef] text-[#9b3a5c]"
                        }`}
                      >
                        {item.price}
                      </span>
                    </div>
                    <p className={`font-[family-name:var(--font-montserrat)] text-sm leading-relaxed ${
                      isFeatured ? "text-white/80" : "text-[#3d1520]/60"
                    }`}>
                      {isFeatured ? item.desc.replace(/^Featured service!\s*/i, "") : item.desc}
                    </p>
                  </div>
                );
              })}
            </div>
          </div>
        </section>
      ))}

      {/* Pricing note */}
      <section className="py-14 bg-[#fbf3ee]" aria-label="Pricing note">
        <div className="max-w-2xl mx-auto px-6 text-center">
          <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/60 leading-relaxed mb-6">
            Pricing varies based on service complexity, length, and design.
            Contact us for a personalized quote — we&apos;re happy to discuss
            what works best for you.
          </p>
          <Button href="/contact" size="lg">
            Get in Touch for Pricing
          </Button>
        </div>
      </section>

      <CTABanner />
    </>
  );
}
