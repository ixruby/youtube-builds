import { motion } from "framer-motion";
import { fadeUp, staggerContainer, viewportOnce } from "@/lib/animations";

const logos = [
  "Vercel",
  "Supabase",
  "Stripe",
  "Resend",
  "Tailwind",
  "Framer",
];

const stats = [
  { value: "10x", label: "Faster than from scratch" },
  { value: "2,400+", label: "Active builders" },
  { value: "98%", label: "Ship rate" },
  { value: "$0", label: "To get started" },
];

export function SocialProof() {
  return (
    <section className="section-padding border-y border-border/50">
      <div className="container-narrow">
        {/* Logo bar */}
        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={viewportOnce}
        >
          <motion.p
            variants={fadeUp}
            className="text-center text-xs font-medium uppercase tracking-widest text-muted-foreground"
          >
            Powered by the best tools
          </motion.p>
          <motion.div
            variants={fadeUp}
            className="mt-8 flex flex-wrap items-center justify-center gap-x-12 gap-y-4"
          >
            {logos.map((logo) => (
              <span
                key={logo}
                className="font-display text-lg font-semibold text-muted-foreground/50 transition-colors hover:text-muted-foreground"
              >
                {logo}
              </span>
            ))}
          </motion.div>
        </motion.div>

        {/* Stats */}
        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={viewportOnce}
          className="mt-16 grid grid-cols-2 gap-8 lg:grid-cols-4"
        >
          {stats.map((stat) => (
            <motion.div key={stat.label} variants={fadeUp} className="text-center">
              <div className="font-display text-3xl font-bold text-foreground sm:text-4xl">
                {stat.value}
              </div>
              <p className="mt-1 text-sm text-muted-foreground">
                {stat.label}
              </p>
            </motion.div>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
