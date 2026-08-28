import { motion } from "framer-motion";
import { Check } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { PRICING_TIERS, redirectToCheckout } from "@/lib/stripe";
import { fadeUp, staggerContainer, hoverLift, viewportOnce } from "@/lib/animations";
import { cn } from "@/lib/utils";

export function Pricing() {
  const handleSelect = async (priceId: string | null) => {
    if (!priceId) {
      // Free tier — redirect to sign up
      window.location.href = "/login";
      return;
    }
    try {
      await redirectToCheckout(priceId);
    } catch (err) {
      console.error("Checkout error:", err);
    }
  };

  return (
    <section id="pricing" className="section-padding">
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
            Pricing
          </motion.p>
          <motion.h2
            variants={fadeUp}
            className="mt-3 font-display text-3xl font-bold sm:text-4xl"
          >
            Simple, transparent pricing
          </motion.h2>
          <motion.p
            variants={fadeUp}
            className="mx-auto mt-4 max-w-xl text-muted-foreground"
          >
            Start free. Upgrade when you need more power.
          </motion.p>
        </motion.div>

        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={viewportOnce}
          className="mt-12 grid gap-6 md:grid-cols-3"
        >
          {PRICING_TIERS.map((tier) => (
            <motion.div key={tier.name} variants={fadeUp} {...hoverLift}>
              <Card
                className={cn(
                  "card-hover relative h-full border-border/50 bg-card/50 backdrop-blur-sm",
                  tier.popular && "border-primary/50 glow",
                )}
              >
                {tier.popular && (
                  <div className="absolute -top-3 left-1/2 -translate-x-1/2">
                    <Badge className="px-3 py-1">Most Popular</Badge>
                  </div>
                )}

                <CardHeader className="pb-2">
                  <CardTitle className="text-lg">{tier.name}</CardTitle>
                  <p className="text-sm text-muted-foreground">
                    {tier.description}
                  </p>
                  <div className="mt-4 flex items-baseline gap-1">
                    <span className="font-display text-4xl font-bold">
                      {tier.price}
                    </span>
                    <span className="text-sm text-muted-foreground">
                      {tier.period}
                    </span>
                  </div>
                </CardHeader>

                <CardContent>
                  <Button
                    className="mt-2 w-full"
                    variant={tier.popular ? "default" : "outline"}
                    onClick={() => handleSelect(tier.priceId)}
                  >
                    {tier.priceId ? "Subscribe" : "Get Started Free"}
                  </Button>

                  <ul className="mt-6 space-y-3">
                    {tier.features.map((feature) => (
                      <li
                        key={feature}
                        className="flex items-start gap-2 text-sm"
                      >
                        <Check
                          size={16}
                          className="mt-0.5 shrink-0 text-primary"
                        />
                        <span className="text-muted-foreground">{feature}</span>
                      </li>
                    ))}
                  </ul>
                </CardContent>
              </Card>
            </motion.div>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
