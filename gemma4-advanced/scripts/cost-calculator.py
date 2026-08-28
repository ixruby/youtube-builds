#!/usr/bin/env python3
"""
Local AI vs Cloud AI Cost Calculator
Calculates break-even point and long-term savings of running
Gemma 4 locally vs paying for cloud AI subscriptions.
"""

BOLD = "\033[1m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RED = "\033[31m"
DIM = "\033[2m"
RESET = "\033[0m"


def calculate():
    print(f"{BOLD}{CYAN}")
    print("=============================================")
    print("  Local AI vs Cloud AI Cost Calculator")
    print("=============================================")
    print(f"{RESET}")

    # Cloud costs
    print(f"{BOLD}Current Cloud AI Subscriptions:{RESET}")
    print(f"  Enter monthly costs (0 if you don't use it):\n")

    subs = {
        "ChatGPT Plus": 20,
        "Claude Pro": 20,
        "Gemini Advanced": 20,
        "Copilot Pro": 10,
        "API usage (avg/month)": 0,
        "Other AI tools": 0,
    }

    total_monthly = 0
    for name, default in subs.items():
        try:
            val = input(f"  {name} [${default}/mo]: ").strip()
            cost = float(val) if val else default
        except (ValueError, EOFError):
            cost = default
        subs[name] = cost
        total_monthly += cost

    print(f"\n  {BOLD}Total monthly cloud cost: ${total_monthly:.0f}/mo (${total_monthly * 12:.0f}/yr){RESET}")

    # Hardware costs
    print(f"\n{BOLD}Local Hardware Investment:{RESET}")
    print(f"  Common options:")
    print(f"    1) Mac Mini M4 (16GB) - $599")
    print(f"    2) Mac Mini M4 Pro (24GB) - $1,399")
    print(f"    3) MacBook Air M4 (16GB) - $1,099")
    print(f"    4) MacBook Pro M4 Pro (24GB) - $1,999")
    print(f"    5) Custom PC with RTX 4090 (24GB VRAM) - $2,500")
    print(f"    6) Custom amount")
    print()

    try:
        choice = input("  Select [1-6] or press Enter for option 2: ").strip()
    except EOFError:
        choice = ""

    hardware_costs = {
        "1": ("Mac Mini M4 (16GB)", 599),
        "2": ("Mac Mini M4 Pro (24GB)", 1399),
        "3": ("MacBook Air M4 (16GB)", 1099),
        "4": ("MacBook Pro M4 Pro (24GB)", 1999),
        "5": ("Custom PC + RTX 4090", 2500),
    }

    if choice in hardware_costs:
        hw_name, hw_cost = hardware_costs[choice]
    elif choice == "6":
        try:
            hw_cost = float(input("  Enter hardware cost: $").strip())
            hw_name = "Custom hardware"
        except (ValueError, EOFError):
            hw_cost = 1399
            hw_name = "Mac Mini M4 Pro (default)"
    else:
        hw_name = "Mac Mini M4 Pro (24GB)"
        hw_cost = 1399

    # Electricity cost (minimal for laptops/minis)
    electricity_monthly = 5  # Rough estimate for running local AI
    print(f"\n  Hardware: {CYAN}{hw_name} - ${hw_cost:.0f}{RESET}")
    print(f"  Estimated electricity: {CYAN}~${electricity_monthly}/mo{RESET}")

    # Calculations
    print(f"\n{BOLD}{CYAN}=============================================")
    print(f"  Cost Analysis")
    print(f"============================================={RESET}\n")

    net_monthly_savings = total_monthly - electricity_monthly

    if net_monthly_savings <= 0:
        print(f"  {YELLOW}Your cloud costs are very low (${total_monthly:.0f}/mo).{RESET}")
        print(f"  Local AI is still worth it for privacy and offline access,")
        print(f"  but the financial savings are minimal.")
        breakeven_months = float('inf')
    else:
        breakeven_months = hw_cost / net_monthly_savings
        breakeven_years = breakeven_months / 12

        print(f"  Monthly cloud cost:     {RED}${total_monthly:.0f}/mo{RESET}")
        print(f"  Monthly local cost:     {GREEN}${electricity_monthly}/mo{RESET}")
        print(f"  Monthly savings:        {GREEN}${net_monthly_savings:.0f}/mo{RESET}")
        print(f"  Hardware investment:     ${hw_cost:.0f}")
        print(f"  Break-even point:       {CYAN}{breakeven_months:.1f} months ({breakeven_years:.1f} years){RESET}")

    # Multi-year projection
    print(f"\n{BOLD}Projection over time:{RESET}\n")
    print(f"  {'Year':<8} {'Cloud Cost':<14} {'Local Cost':<14} {'Savings':<14} {'Cumulative':<12}")
    print(f"  {'-'*60}")

    cumulative_savings = -hw_cost  # Start negative (hardware investment)
    for year in range(1, 6):
        cloud_total = total_monthly * 12 * year
        local_total = hw_cost + (electricity_monthly * 12 * year)
        savings = cloud_total - local_total
        cumulative_savings = savings

        savings_color = GREEN if savings > 0 else RED
        print(f"  {year:<8} ${cloud_total:<13,.0f} ${local_total:<13,.0f} {savings_color}${savings:<13,.0f}{RESET} {savings_color}${cumulative_savings:,.0f}{RESET}")

    # Additional benefits
    print(f"\n{BOLD}Non-financial benefits of local AI:{RESET}")
    print(f"  {GREEN}+{RESET} 100% data privacy -- nothing leaves your device")
    print(f"  {GREEN}+{RESET} No rate limits -- unlimited usage")
    print(f"  {GREEN}+{RESET} Works offline -- planes, remote areas, outages")
    print(f"  {GREEN}+{RESET} No vendor lock-in -- switch models freely")
    print(f"  {GREEN}+{RESET} Hardware has resale value")
    print(f"  {GREEN}+{RESET} Hardware is useful beyond AI (dev, content creation)")
    print()

    print(f"{BOLD}When cloud AI is still better:{RESET}")
    print(f"  {YELLOW}!{RESET} Frontier-level coding (Opus 4.6, GPT 5.4)")
    print(f"  {YELLOW}!{RESET} Advanced multi-trillion parameter reasoning")
    print(f"  {YELLOW}!{RESET} Tasks requiring latest training data")
    print(f"  {YELLOW}!{RESET} Very long context beyond 260K tokens")
    print()


if __name__ == "__main__":
    calculate()
