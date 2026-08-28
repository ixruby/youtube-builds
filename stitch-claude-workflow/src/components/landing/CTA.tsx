import { motion } from "framer-motion";
import { ArrowRight } from "lucide-react";
import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { fadeUp, staggerContainer, viewportOnce } from "@/lib/animations";

export function CTA() {
  return (
    <section className="section-padding">
      <div className="container-narrow">
        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={viewportOnce}
          className="relative overflow-hidden rounded-2xl border border-border/50 bg-card/50 px-6 py-16 text-center backdrop-blur-sm sm:px-12 sm:py-20"
        >
          {/* Background glow */}
          <div className="pointer-events-none absolute inset-0">
            <div className="absolute left-1/2 top-1/2 h-[300px] w-[500px] -translate-x-1/2 -translate-y-1/2 rounded-full bg-primary/10 blur-[80px]" />
          </div>

          <div className="relative">
            <motion.h2
              variants={fadeUp}
              className="font-display text-3xl font-bold sm:text-4xl md:text-5xl"
            >
              Ready to stop building
              <br />
              <span className="text-gradient">generic AI websites?</span>
            </motion.h2>

            <motion.p
              variants={fadeUp}
              className="mx-auto mt-4 max-w-xl text-muted-foreground"
            >
              Design in Stitch. Build with Claude. Ship something that actually
              feels custom. Try it once and you will see why it matters.
            </motion.p>

            <motion.div
              variants={fadeUp}
              className="mt-8 flex flex-col items-center justify-center gap-4 sm:flex-row"
            >
              <Button size="xl" asChild>
                <Link to="/login">
                  Start Building Now
                  <ArrowRight size={18} />
                </Link>
              </Button>
            </motion.div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
