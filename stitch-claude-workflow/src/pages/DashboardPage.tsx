import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { motion } from "framer-motion";
import { LogOut, LayoutDashboard, Settings, CreditCard } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { getUser, signOut } from "@/lib/supabase";
import { fadeUp, staggerContainer } from "@/lib/animations";
import type { User } from "@supabase/supabase-js";

export function DashboardPage() {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    getUser().then((u) => {
      if (!u) {
        navigate("/login");
        return;
      }
      setUser(u);
      setLoading(false);
    });
  }, [navigate]);

  const handleSignOut = async () => {
    await signOut();
    navigate("/");
  };

  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <p className="text-muted-foreground">Loading...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen">
      {/* Top bar */}
      <header className="border-b border-border bg-background/80 backdrop-blur-xl">
        <div className="container-narrow flex h-16 items-center justify-between px-4 sm:px-6 lg:px-8">
          <div className="flex items-center gap-2">
            <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-primary font-display text-sm font-bold text-primary-foreground">
              S
            </div>
            <span className="font-display text-lg font-semibold">
              Dashboard
            </span>
          </div>
          <Button variant="ghost" size="sm" onClick={handleSignOut}>
            <LogOut size={16} />
            Sign out
          </Button>
        </div>
      </header>

      {/* Content */}
      <motion.main
        variants={staggerContainer}
        initial="hidden"
        animate="visible"
        className="container-narrow px-4 py-10 sm:px-6 lg:px-8"
      >
        <motion.div variants={fadeUp}>
          <h1 className="font-display text-2xl font-bold">
            Welcome back{user?.email ? `, ${user.email.split("@")[0]}` : ""}
          </h1>
          <p className="mt-1 text-muted-foreground">
            Here is an overview of your account.
          </p>
        </motion.div>

        <motion.div
          variants={staggerContainer}
          className="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-3"
        >
          <motion.div variants={fadeUp}>
            <Card className="card-hover border-border/50">
              <CardHeader className="flex flex-row items-center gap-3 pb-2">
                <LayoutDashboard size={20} className="text-primary" />
                <CardTitle className="text-base">Projects</CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-3xl font-bold">0</p>
                <p className="mt-1 text-sm text-muted-foreground">
                  Create your first project to get started.
                </p>
              </CardContent>
            </Card>
          </motion.div>

          <motion.div variants={fadeUp}>
            <Card className="card-hover border-border/50">
              <CardHeader className="flex flex-row items-center gap-3 pb-2">
                <CreditCard size={20} className="text-primary" />
                <CardTitle className="text-base">Plan</CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-3xl font-bold">Free</p>
                <p className="mt-1 text-sm text-muted-foreground">
                  Upgrade for unlimited projects.
                </p>
              </CardContent>
            </Card>
          </motion.div>

          <motion.div variants={fadeUp}>
            <Card className="card-hover border-border/50">
              <CardHeader className="flex flex-row items-center gap-3 pb-2">
                <Settings size={20} className="text-primary" />
                <CardTitle className="text-base">Settings</CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground">
                  Manage your profile, billing, and integrations.
                </p>
                <Button variant="outline" size="sm" className="mt-3">
                  Open Settings
                </Button>
              </CardContent>
            </Card>
          </motion.div>
        </motion.div>
      </motion.main>
    </div>
  );
}
