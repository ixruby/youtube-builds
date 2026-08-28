import { motion } from "framer-motion";
import { ArrowRight, Sparkles } from "lucide-react";
import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { fadeUp, staggerContainer } from "@/lib/animations";

export function Hero() {
  return (
    <section className="relative overflow-hidden pt-32 pb-20 md:pt-40 md:pb-28">
      {/* Background glow */}
      <div className="pointer-events-none absolute inset-0">
        <div className="absolute left-1/2 top-0 h-[600px] w-[800px] -translate-x-1/2 rounded-full bg-primary/8 blur-[100px]" />
      </div>

      <motion.div
        variants={staggerContainer}
        initial="hidden"
        animate="visible"
        className="container-narrow relative px-4 text-center sm:px-6 lg:px-8"
      >
        {/* Badge */}
        <motion.div variants={fadeUp}>
          <Badge
            variant="secondary"
            className="mb-6 gap-1.5 px-4 py-1.5 text-xs"
          >
            <Sparkles size={12} />
            Now in public beta
          </Badge>
        </motion.div>

        {/* Headline */}
        <motion.h1
          variants={fadeUp}
          className="mx-auto max-w-4xl font-display text-4xl font-bold tracking-tight sm:text-5xl md:text-6xl lg:text-7xl"
        >
          Build websites that{" "}
          <span className="text-gradient">actually look premium</span>
        </motion.h1>

        {/* Subheadline */}
        <motion.p
          variants={fadeUp}
          className="mx-auto mt-6 max-w-2xl text-lg text-muted-foreground sm:text-xl"
        >
          Stop getting generic AI websites. Design in Stitch, build with Claude
          Code, and ship something that feels intentional.
        </motion.p>

        {/* CTAs */}
        <motion.div
          variants={fadeUp}
          className="mt-10 flex flex-col items-center justify-center gap-4 sm:flex-row"
        >
          <Button size="xl" asChild>
            <Link to="/login">
              Get Started Free
              <ArrowRight size={18} />
            </Link>
          </Button>
          <Button variant="outline" size="xl" asChild>
            <a href="#features">See How It Works</a>
          </Button>
        </motion.div>

        {/* Social proof teaser */}
        <motion.div
          variants={fadeUp}
          className="mt-12 flex items-center justify-center gap-3"
        >
          <div className="flex -space-x-2">
            {[1, 2, 3, 4, 5].map((i) => (
              <div
                key={i}
                className="h-8 w-8 rounded-full border-2 border-background bg-muted"
              />
            ))}
          </div>
          <p className="text-sm text-muted-foreground">
            <span className="font-semibold text-foreground">2,400+</span>{" "}
            builders already using this workflow
          </p>
        </motion.div>
      </motion.div>
    </section>
  );
}
