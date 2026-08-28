import { motion } from "framer-motion";
import { Star } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { fadeUp, staggerContainer, hoverLift, viewportOnce } from "@/lib/animations";

const testimonials = [
  {
    name: "Sarah Chen",
    role: "Founder, DesignLab",
    quote:
      "I was spending hours tweaking AI-generated designs. This workflow cut that to minutes. My landing pages finally look like I hired a designer.",
    stars: 5,
  },
  {
    name: "Marcus Johnson",
    role: "Full-stack Developer",
    quote:
      "The separation of design and code is everything. Stitch gives me the visual direction, Claude executes it perfectly. No more generic AI slop.",
    stars: 5,
  },
  {
    name: "Priya Patel",
    role: "SaaS Founder",
    quote:
      "Shipped my entire landing page + auth + payments in a single afternoon. The design system tokens from Stitch made everything consistent.",
    stars: 5,
  },
];

export function Testimonials() {
  return (
    <section id="testimonials" className="section-padding">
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
            Testimonials
          </motion.p>
          <motion.h2
            variants={fadeUp}
            className="mt-3 font-display text-3xl font-bold sm:text-4xl"
          >
            Loved by builders
          </motion.h2>
        </motion.div>

        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={viewportOnce}
          className="mt-12 grid gap-6 md:grid-cols-3"
        >
          {testimonials.map((t) => (
            <motion.div key={t.name} variants={fadeUp} {...hoverLift}>
              <Card className="card-hover h-full border-border/50 bg-card/50 backdrop-blur-sm">
                <CardContent className="p-6">
                  {/* Stars */}
                  <div className="mb-4 flex gap-1">
                    {Array.from({ length: t.stars }).map((_, i) => (
                      <Star
                        key={i}
                        size={14}
                        className="fill-yellow-500 text-yellow-500"
                      />
                    ))}
                  </div>

                  <p className="text-sm leading-relaxed text-muted-foreground">
                    &ldquo;{t.quote}&rdquo;
                  </p>

                  <div className="mt-6 flex items-center gap-3">
                    <div className="h-10 w-10 rounded-full bg-muted" />
                    <div>
                      <p className="text-sm font-semibold">{t.name}</p>
                      <p className="text-xs text-muted-foreground">{t.role}</p>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </motion.div>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
