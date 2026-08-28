import { loadStripe } from "@stripe/stripe-js";

const stripePublishableKey = import.meta.env.VITE_STRIPE_PUBLISHABLE_KEY;

if (!stripePublishableKey) {
  console.warn(
    "Stripe publishable key not found. Copy .env.example to .env and fill in your keys.",
  );
}

// Lazy-load Stripe
let stripePromise: ReturnType<typeof loadStripe> | null = null;

export function getStripe() {
  if (!stripePromise && stripePublishableKey) {
    stripePromise = loadStripe(stripePublishableKey);
  }
  return stripePromise;
}

// Redirect to Stripe Checkout
// In production, create a checkout session on your server (API route or edge function)
// and pass the session ID here. This is the recommended Stripe v9+ approach.
export async function redirectToCheckout(priceId: string) {
  const stripe = await getStripe();
  if (!stripe) {
    throw new Error("Stripe not initialized. Check your publishable key.");
  }

  // TODO: Replace with your server endpoint that creates a Stripe Checkout Session.
  // Example server-side code (Node.js / Edge Function):
  //   const session = await stripe.checkout.sessions.create({
  //     line_items: [{ price: priceId, quantity: 1 }],
  //     mode: 'subscription',
  //     success_url: `${origin}/dashboard?success=true`,
  //     cancel_url: `${origin}/#pricing`,
  //   });
  //   return session.id;

  const response = await fetch("/api/create-checkout-session", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ priceId }),
  });

  if (!response.ok) {
    throw new Error("Failed to create checkout session");
  }

  const { url } = (await response.json()) as { url: string };

  // Stripe Checkout Sessions return a URL to redirect the customer to
  window.location.assign(url);
}

// Pricing tiers — customize with your actual Stripe price IDs
export const PRICING_TIERS = [
  {
    name: "Starter",
    price: "$0",
    period: "/month",
    description: "Perfect for side projects",
    features: [
      "Up to 3 projects",
      "Basic analytics",
      "Community support",
      "1GB storage",
    ],
    priceId: null, // Free tier, no Stripe price
    popular: false,
  },
  {
    name: "Pro",
    price: "$29",
    period: "/month",
    description: "For serious builders",
    features: [
      "Unlimited projects",
      "Advanced analytics",
      "Priority support",
      "50GB storage",
      "Custom domain",
      "API access",
    ],
    priceId: "price_pro_monthly", // Replace with actual Stripe price ID
    popular: true,
  },
  {
    name: "Enterprise",
    price: "$99",
    period: "/month",
    description: "For teams and agencies",
    features: [
      "Everything in Pro",
      "Team collaboration",
      "Dedicated support",
      "500GB storage",
      "SSO / SAML",
      "SLA guarantee",
      "Custom integrations",
    ],
    priceId: "price_enterprise_monthly", // Replace with actual Stripe price ID
    popular: false,
  },
] as const;
