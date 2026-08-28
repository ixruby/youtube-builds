import { motion } from "framer-motion";
import {
  Paintbrush,
  Code2,
  Layers,
  Zap,
  Shield,
  Rocket,
} from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { fadeUp, staggerContainer, hoverLift, viewportOnce } from "@/lib/animations";

const features = [
  {
    icon: Paintbrush,
    title: "Design-First Workflow",
    description:
      "Start with Stitch 2.0 for visual direction. Upload references, generate variations, remix the best parts.",
  },
  {
    icon: Code2,
    title: "Claude Code Execution",
    description:
      "Export your Stitch design and let Claude build it into a polished, production-ready codebase.",
  },
  {
    icon: Layers,
    title: "Design System Built-In",
    description:
      "Colors, typography, spacing, radius — all defined as tokens. Change once, update everywhere.",
  },
  {
    icon: Zap,
    title: "Subtle Animations",
    description:
      "Framer Motion presets for hover lifts, scroll reveals, and responsive button presses. Premium feel, zero effort.",
  },
  {
    icon: Shield,
    title: "Auth & Payments Ready",
    description:
      "Supabase auth and Stripe payments are pre-wired. Users can sign up, log in, and pay on day one.",
  },
  {
    icon: Rocket,
    title: "One-Click Deploy",
    description:
      "Push to GitHub, connect Vercel, and your premium site is live. CI/CD included.",
  },
];

export function Features() {
  return (
    <section id="features" className="section-padding">
      <div className="container-narrow">
        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={viewportOnce}
          className="text-center"
        >
          <motion.p
            variants={fadeUp}
            className="text-sm font-semibold uppercase tracking-wider text-primary"
          >
            How it works
          </motion.p>
          <motion.h2
            variants={fadeUp}
            className="mt-3 font-display text-3xl font-bold sm:text-4xl"
          >
            Design. Build. Ship.
          </motion.h2>
          <motion.p
            variants={fadeUp}
            className="mx-auto mt-4 max-w-2xl text-muted-foreground"
          >
            The workflow that separates design from code, so both get the
            attention they deserve.
          </motion.p>
        </motion.div>

        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={viewportOnce}
          className="mt-16 grid gap-6 sm:grid-cols-2 lg:grid-cols-3"
        >
          {features.map((feature) => (
            <motion.div key={feature.title} variants={fadeUp} {...hoverLift}>
              <Card className="card-hover h-full border-border/50 bg-card/50 backdrop-blur-sm">
                <CardContent className="p-6">
                  <div className="mb-4 flex h-10 w-10 items-center justify-center rounded-lg bg-primary/10">
                    <feature.icon size={20} className="text-primary" />
                  </div>
                  <h3 className="font-display text-lg font-semibold">
                    {feature.title}
                  </h3>
                  <p className="mt-2 text-sm leading-relaxed text-muted-foreground">
                    {feature.description}
                  </p>
                </CardContent>
              </Card>
            </motion.div>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
