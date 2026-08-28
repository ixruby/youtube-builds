import { Hero } from "@/components/landing/Hero";
import { SocialProof } from "@/components/landing/SocialProof";
import { Features } from "@/components/landing/Features";
import { Testimonials } from "@/components/landing/Testimonials";
import { Pricing } from "@/components/landing/Pricing";
import { CTA } from "@/components/landing/CTA";

export function LandingPage() {
  return (
    <main>
      <Hero />
      <SocialProof />
      <Features />
      <Testimonials />
      <Pricing />
      <CTA />
    </main>
  );
}
