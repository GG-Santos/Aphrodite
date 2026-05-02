import { CTABanner } from "@/components/sections/CTABanner";
import { FeaturedServices } from "@/components/sections/FeaturedServices";
import { GalleryGrid } from "@/components/sections/GalleryGrid";
import { Hero } from "@/components/sections/Hero";
import { Testimonials } from "@/components/sections/Testimonials";

export default function HomePage() {
  return (
    <>
      <Hero />
      <FeaturedServices />
      <Testimonials />
      <GalleryGrid />
      <CTABanner />
    </>
  );
}
