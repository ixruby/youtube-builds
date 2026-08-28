"""
Portfolio Monitor
==================
Checks all positions, calculates P&L, and generates a daily summary.
Run manually or schedule it to run at market close.

Uses Alpaca API for paper or live trading.
"""

import os
import sys
import logging
from datetime import datetime, timedelta
from dotenv import load_dotenv
import alpaca_trade_api as tradeapi

load_dotenv()

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("portfolio-monitor.log"),
    ],
)
logger = logging.getLogger(__name__)

api = tradeapi.REST(
    key_id=os.getenv("ALPACA_API_KEY"),
    secret_key=os.getenv("ALPACA_SECRET_KEY"),
    base_url=os.getenv("ALPACA_BASE_URL", "https://paper-api.alpaca.markets"),
    api_version="v2",
)


def get_account_summary() -> dict:
    """Get full account summary."""
    account = api.get_account()
    return {
        "status": account.status,
        "equity": float(account.equity),
        "cash": float(account.cash),
        "buying_power": float(account.buying_power),
        "portfolio_value": float(account.portfolio_value),
        "last_equity": float(account.last_equity),
        "long_market_value": float(account.long_market_value),
        "short_market_value": float(account.short_market_value),
        "initial_margin": float(account.initial_margin),
        "maintenance_margin": float(account.maintenance_margin),
        "daytrade_count": int(account.daytrade_count),
        "pattern_day_trader": account.pattern_day_trader,
    }


def get_all_positions() -> list[dict]:
    """Get all open positions with details."""
    positions = []
    for pos in api.list_positions():
        positions.append({
            "symbol": pos.symbol,
            "qty": int(pos.qty),
            "side": pos.side,
            "avg_entry_price": float(pos.avg_entry_price),
            "current_price": float(pos.current_price),
            "market_value": float(pos.market_value),
            "cost_basis": float(pos.cost_basis),
            "unrealized_pl": float(pos.unrealized_pl),
            "unrealized_plpc": float(pos.unrealized_plpc),
            "change_today": float(pos.change_today),
        })
    return positions


def get_recent_orders(days: int = 7) -> list[dict]:
    """Get recent orders from the last N days."""
    after = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%dT00:00:00Z")
    orders = []

    for order in api.list_orders(status="all", after=after, limit=50):
        orders.append({
            "symbol": order.symbol,
            "side": order.side,
            "qty": order.qty,
            "type": order.type,
            "status": order.status,
            "filled_avg_price": order.filled_avg_price,
            "created_at": str(order.created_at),
            "filled_at": str(order.filled_at) if order.filled_at else None,
        })
    return orders


def get_market_status() -> dict:
    """Get current market clock status."""
    clock = api.get_clock()
    return {
        "is_open": clock.is_open,
        "next_open": str(clock.next_open),
        "next_close": str(clock.next_close),
    }


def print_divider(char: str = "=", width: int = 70):
    logger.info(char * width)


def print_header(title: str):
    print_divider()
    logger.info(f"  {title}")
    logger.info(f"  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print_divider()


def display_account_summary(account: dict):
    """Display formatted account summary."""
    logger.info("\nACCOUNT OVERVIEW")
    print_divider("-", 40)

    day_change = account["equity"] - account["last_equity"]
    day_pct = (day_change / account["last_equity"] * 100) if account["last_equity"] > 0 else 0
    day_str = f"+${day_change:,.2f}" if day_change >= 0 else f"-${abs(day_change):,.2f}"

    logger.info(f"  Status:          {account['status']}")
    logger.info(f"  Portfolio Value:  ${account['portfolio_value']:,.2f}")
    logger.info(f"  Equity:          ${account['equity']:,.2f}")
    logger.info(f"  Cash:            ${account['cash']:,.2f}")
    logger.info(f"  Buying Power:    ${account['buying_power']:,.2f}")
    logger.info(f"  Day Change:      {day_str} ({day_pct:+.2f}%)")
    logger.info(f"  Long Value:      ${account['long_market_value']:,.2f}")

    if account["daytrade_count"] > 0:
        logger.info(f"  Day Trades:      {account['daytrade_count']}/3")
        if account["pattern_day_trader"]:
            logger.info(f"  PDT STATUS:      YES (flagged)")


def display_positions(positions: list[dict]):
    """Display all open positions."""
    logger.info("\nOPEN POSITIONS")
    print_divider("-", 40)

    if not positions:
        logger.info("  No open positions")
        return

    # Sort by unrealized P&L (best to worst)
    positions.sort(key=lambda p: p["unrealized_pl"], reverse=True)

    total_market_value = 0
    total_cost = 0
    total_pl = 0

    for pos in positions:
        pl = pos["unrealized_pl"]
        plpc = pos["unrealized_plpc"] * 100
        change = pos["change_today"] * 100
        total_market_value += pos["market_value"]
        total_cost += pos["cost_basis"]
        total_pl += pl

        pl_str = f"+${pl:,.2f}" if pl >= 0 else f"-${abs(pl):,.2f}"
        pl_icon = "+" if pl >= 0 else "-"

        logger.info(
            f"  {pos['symbol']:6s} | "
            f"{pos['qty']:4d} shares | "
            f"Entry: ${pos['avg_entry_price']:8.2f} | "
            f"Now: ${pos['current_price']:8.2f} | "
            f"P&L: {pl_str:>12s} ({plpc:+.1f}%) | "
            f"Today: {change:+.1f}%"
        )

    print_divider("-", 40)

    total_pl_str = f"+${total_pl:,.2f}" if total_pl >= 0 else f"-${abs(total_pl):,.2f}"
    total_pct = (total_pl / total_cost * 100) if total_cost > 0 else 0

    logger.info(f"  Total Market Value:  ${total_market_value:,.2f}")
    logger.info(f"  Total Cost Basis:    ${total_cost:,.2f}")
    logger.info(f"  Total Unrealized:    {total_pl_str} ({total_pct:+.1f}%)")


def display_top_movers(positions: list[dict]):
    """Show best and worst performers."""
    if not positions or len(positions) < 2:
        return

    logger.info("\nTOP MOVERS")
    print_divider("-", 40)

    by_pct = sorted(positions, key=lambda p: p["unrealized_plpc"], reverse=True)

    best = by_pct[0]
    worst = by_pct[-1]

    best_pct = best["unrealized_plpc"] * 100
    worst_pct = worst["unrealized_plpc"] * 100

    logger.info(f"  Best:   {best['symbol']:6s}  {best_pct:+.1f}%  (${best['unrealized_pl']:+,.2f})")
    logger.info(f"  Worst:  {worst['symbol']:6s}  {worst_pct:+.1f}%  (${worst['unrealized_pl']:+,.2f})")


def display_recent_orders(orders: list[dict]):
    """Display recent order history."""
    logger.info("\nRECENT ORDERS (last 7 days)")
    print_divider("-", 40)

    if not orders:
        logger.info("  No recent orders")
        return

    for order in orders[:20]:  # Show last 20
        filled_price = f"@ ${float(order['filled_avg_price']):,.2f}" if order["filled_avg_price"] else ""
        date_str = order["created_at"][:10] if order["created_at"] else ""

        logger.info(
            f"  {date_str} | "
            f"{order['side'].upper():4s} | "
            f"{order['symbol']:6s} | "
            f"Qty: {order['qty']:>4s} | "
            f"{order['status']:10s} {filled_price}"
        )


def display_market_status(market: dict):
    """Display market clock information."""
    logger.info("\nMARKET STATUS")
    print_divider("-", 40)

    status = "OPEN" if market["is_open"] else "CLOSED"
    logger.info(f"  Market: {status}")

    if market["is_open"]:
        logger.info(f"  Closes at: {market['next_close']}")
    else:
        logger.info(f"  Opens at:  {market['next_open']}")


def display_risk_alerts(account: dict, positions: list[dict]):
    """Display any risk warnings."""
    alerts = []

    # Low cash warning
    cash_pct = (account["cash"] / account["equity"] * 100) if account["equity"] > 0 else 0
    if cash_pct < 10:
        alerts.append(f"LOW CASH: Only {cash_pct:.1f}% of portfolio in cash")

    # Large single-position concentration
    for pos in positions:
        pos_pct = (pos["market_value"] / account["equity"] * 100) if account["equity"] > 0 else 0
        if pos_pct > 25:
            alerts.append(f"CONCENTRATION: {pos['symbol']} is {pos_pct:.1f}% of portfolio")

    # Large unrealized losses
    for pos in positions:
        if pos["unrealized_plpc"] < -0.10:  # More than 10% loss
            loss_pct = pos["unrealized_plpc"] * 100
            alerts.append(f"LOSS ALERT: {pos['symbol']} down {loss_pct:.1f}%")

    # Day trade count
    if account["daytrade_count"] >= 3:
        alerts.append(f"PDT WARNING: {account['daytrade_count']} day trades used (limit: 3)")

    if alerts:
        logger.info("\nRISK ALERTS")
        print_divider("-", 40)
        for alert in alerts:
            logger.info(f"  [!] {alert}")
    else:
        logger.info("\n  No risk alerts")


def run_report():
    """Generate and display the full portfolio report."""
    print_header("PORTFOLIO MONITOR - Daily Summary")

    try:
        # Gather all data
        account = get_account_summary()
        positions = get_all_positions()
        orders = get_recent_orders()
        market = get_market_status()

        # Display everything
        display_account_summary(account)
        display_positions(positions)
        display_top_movers(positions)
        display_recent_orders(orders)
        display_market_status(market)
        display_risk_alerts(account, positions)

        print_divider()
        logger.info("Report complete.")

    except Exception as e:
        logger.error(f"Error generating report: {e}")
        logger.error("Check your API keys and network connection.")
        sys.exit(1)


if __name__ == "__main__":
    run_report()
