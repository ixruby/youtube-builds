"""
Copy Trading Bot - Follow Politician Trades
=============================================
Scrapes Capitol Trades (capitoltrades.com) for recent US politician
stock trades and copies them into your Alpaca brokerage account.

US politicians are required by law (STOCK Act) to disclose trades.
Historically they outperform the S&P 500 significantly (~34.8% vs ~15%).

Uses Alpaca API for paper or live trading.
"""

import os
import time
import logging
from datetime import datetime, timedelta
from dotenv import load_dotenv
import requests
from bs4 import BeautifulSoup
import alpaca_trade_api as tradeapi

load_dotenv()

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Capitol Trades URL for recent trades
CAPITOL_TRADES_URL = "https://www.capitoltrades.com/trades"

# How much to allocate per copied trade (dollars)
POSITION_SIZE = 1000

# Only copy trades from politicians with good track records
# Leave empty to copy all politicians
FOLLOW_POLITICIANS: list[str] = []  # e.g., ["Nancy Pelosi", "Dan Crenshaw"]

# Minimum trade size to copy (filters out tiny trades)
MIN_TRADE_VALUE = 1000

# Check interval in seconds (900 = 15 minutes)
CHECK_INTERVAL = 900

# How many days back to look for trades
LOOKBACK_DAYS = 7

# Max trades to copy per check cycle
MAX_TRADES_PER_CYCLE = 5

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("copy-trading.log"),
    ],
)
logger = logging.getLogger(__name__)

api = tradeapi.REST(
    key_id=os.getenv("ALPACA_API_KEY"),
    secret_key=os.getenv("ALPACA_SECRET_KEY"),
    base_url=os.getenv("ALPACA_BASE_URL", "https://paper-api.alpaca.markets"),
    api_version="v2",
)

# Track trades we have already copied to avoid duplicates
copied_trades: set[str] = set()


def is_market_open() -> bool:
    """Check if the US stock market is currently open."""
    try:
        clock = api.get_clock()
        return clock.is_open
    except Exception as e:
        logger.error(f"Error checking market status: {e}")
        return False


def get_account_info() -> dict:
    """Get account balance and buying power."""
    account = api.get_account()
    return {
        "equity": float(account.equity),
        "cash": float(account.cash),
        "buying_power": float(account.buying_power),
    }


def get_current_positions() -> dict[str, dict]:
    """Get all current stock positions."""
    positions = {}
    for pos in api.list_positions():
        positions[pos.symbol] = {
            "qty": int(pos.qty),
            "avg_entry": float(pos.avg_entry_price),
            "current_price": float(pos.current_price),
            "market_value": float(pos.market_value),
            "unrealized_pl": float(pos.unrealized_pl),
        }
    return positions


def scrape_capitol_trades() -> list[dict]:
    """
    Scrape Capitol Trades for recent politician stock trades.

    Returns a list of trade dicts with keys:
        politician, symbol, trade_type (buy/sell), date, amount
    """
    trades = []

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(CAPITOL_TRADES_URL, headers=headers, timeout=30)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Capitol Trades displays trades in a table
        # The site structure may change; this targets the main trades table
        trade_rows = soup.select("table tbody tr")

        if not trade_rows:
            # Fallback: try alternative selectors
            trade_rows = soup.select(".trade-row, .q-tr, [data-testid='trade-row']")

        for row in trade_rows:
            try:
                cells = row.find_all("td")
                if len(cells) < 5:
                    continue

                # Extract trade details from table cells
                politician = cells[0].get_text(strip=True)
                symbol_raw = cells[1].get_text(strip=True)
                trade_type_raw = cells[2].get_text(strip=True).lower()
                date_raw = cells[3].get_text(strip=True)
                amount_raw = cells[4].get_text(strip=True)

                # Clean up symbol (remove company name, keep ticker)
                symbol = symbol_raw.split()[0].upper().replace("$", "")

                # Determine buy or sell
                if "buy" in trade_type_raw or "purchase" in trade_type_raw:
                    trade_type = "buy"
                elif "sell" in trade_type_raw or "sale" in trade_type_raw:
                    trade_type = "sell"
                else:
                    continue  # Skip unknown trade types

                # Parse amount (ranges like "$1,001 - $15,000")
                amount_text = amount_raw.replace("$", "").replace(",", "")
                # Take the lower bound of the range
                amount_parts = amount_text.split("-")
                try:
                    amount = float(amount_parts[0].strip())
                except ValueError:
                    amount = 0

                # Create unique trade ID
                trade_id = f"{politician}_{symbol}_{trade_type}_{date_raw}"

                trade = {
                    "id": trade_id,
                    "politician": politician,
                    "symbol": symbol,
                    "trade_type": trade_type,
                    "date": date_raw,
                    "amount": amount,
                }

                trades.append(trade)

            except (IndexError, AttributeError) as e:
                logger.debug(f"Error parsing trade row: {e}")
                continue

        logger.info(f"Scraped {len(trades)} trades from Capitol Trades")

    except requests.RequestException as e:
        logger.error(f"Error scraping Capitol Trades: {e}")
    except Exception as e:
        logger.error(f"Unexpected error scraping: {e}")

    return trades


def filter_trades(trades: list[dict]) -> list[dict]:
    """Filter trades based on our criteria."""
    filtered = []

    for trade in trades:
        # Skip already-copied trades
        if trade["id"] in copied_trades:
            continue

        # Filter by politician if whitelist is set
        if FOLLOW_POLITICIANS:
            if not any(p.lower() in trade["politician"].lower() for p in FOLLOW_POLITICIANS):
                continue

        # Filter by minimum trade value
        if trade["amount"] < MIN_TRADE_VALUE:
            continue

        # Only copy buy trades (selling is handled separately)
        # You can change this to also copy sells
        if trade["trade_type"] not in ("buy", "sell"):
            continue

        filtered.append(trade)

    return filtered[:MAX_TRADES_PER_CYCLE]


def execute_trade(trade: dict) -> bool:
    """Execute a trade in our Alpaca account to copy the politician's trade."""
    symbol = trade["symbol"]
    side = trade["trade_type"]

    try:
        # Validate the symbol exists on Alpaca
        try:
            asset = api.get_asset(symbol)
            if not asset.tradable:
                logger.warning(f"{symbol} is not tradable on Alpaca, skipping")
                return False
        except Exception:
            logger.warning(f"{symbol} not found on Alpaca, skipping")
            return False

        if side == "buy":
            # Calculate quantity based on our position size
            quote = api.get_latest_quote(symbol)
            price = float(quote.ap) if quote.ap else float(quote.bp)
            if price <= 0:
                logger.warning(f"Invalid price for {symbol}")
                return False

            qty = int(POSITION_SIZE // price)
            if qty < 1:
                logger.warning(f"{symbol} at ${price:.2f} exceeds position size ${POSITION_SIZE}")
                return False

            account = get_account_info()
            if account["buying_power"] < qty * price:
                logger.warning(f"Insufficient buying power to copy {trade['politician']}'s {symbol} trade")
                return False

            order = api.submit_order(
                symbol=symbol,
                qty=qty,
                side="buy",
                type="market",
                time_in_force="day",
            )
            logger.info(
                f"COPY BUY: {qty} shares of {symbol} @ ~${price:.2f} "
                f"(copying {trade['politician']}) [order {order.id}]"
            )

        elif side == "sell":
            # Only sell if we hold the position
            positions = get_current_positions()
            if symbol not in positions:
                logger.info(f"No position in {symbol} to sell, skipping")
                return False

            qty = positions[symbol]["qty"]
            order = api.submit_order(
                symbol=symbol,
                qty=qty,
                side="sell",
                type="market",
                time_in_force="day",
            )
            logger.info(
                f"COPY SELL: {qty} shares of {symbol} "
                f"(copying {trade['politician']}) [order {order.id}]"
            )

        # Mark as copied
        copied_trades.add(trade["id"])
        return True

    except Exception as e:
        logger.error(f"Error executing copy trade for {symbol}: {e}")
        return False


def check_and_copy():
    """Main cycle: scrape trades, filter, and copy."""
    logger.info("-" * 40)
    logger.info("Checking Capitol Trades for new politician trades...")

    # Scrape latest trades
    trades = scrape_capitol_trades()
    if not trades:
        logger.info("No trades found this cycle")
        return

    # Filter trades
    actionable = filter_trades(trades)
    if not actionable:
        logger.info("No new actionable trades after filtering")
        return

    logger.info(f"Found {len(actionable)} trades to copy:")
    for t in actionable:
        logger.info(f"  {t['politician']} -> {t['trade_type'].upper()} {t['symbol']} (~${t['amount']:,.0f})")

    # Execute trades
    if not is_market_open():
        logger.info("Market is closed. Saving trades for next open session.")
        return

    for trade in actionable:
        execute_trade(trade)
        time.sleep(2)  # Brief pause between orders


def show_portfolio_summary():
    """Show current positions and P&L."""
    positions = get_current_positions()
    if not positions:
        logger.info("No open positions")
        return

    logger.info("\nCurrent Portfolio:")
    logger.info("-" * 60)
    total_pl = 0
    for symbol, pos in sorted(positions.items()):
        pl = pos["unrealized_pl"]
        total_pl += pl
        pl_str = f"+${pl:,.2f}" if pl >= 0 else f"-${abs(pl):,.2f}"
        logger.info(f"  {symbol}: {pos['qty']} shares @ ${pos['avg_entry']:.2f} | P&L: {pl_str}")

    logger.info("-" * 60)
    total_str = f"+${total_pl:,.2f}" if total_pl >= 0 else f"-${abs(total_pl):,.2f}"
    logger.info(f"  Total unrealized P&L: {total_str}")


def run():
    """Main loop: scrape politician trades and copy them."""
    logger.info("=" * 60)
    logger.info("COPY TRADING BOT - Politician Trade Copier")
    logger.info(f"Position size: ${POSITION_SIZE}")
    logger.info(f"Check interval: {CHECK_INTERVAL}s")
    if FOLLOW_POLITICIANS:
        logger.info(f"Following: {', '.join(FOLLOW_POLITICIANS)}")
    else:
        logger.info("Following: ALL politicians")
    logger.info("=" * 60)

    # Show account info
    account = get_account_info()
    logger.info(f"Account equity: ${account['equity']:,.2f}")
    logger.info(f"Buying power: ${account['buying_power']:,.2f}")

    # Initial check
    check_and_copy()
    show_portfolio_summary()

    # Monitoring loop
    while True:
        try:
            time.sleep(CHECK_INTERVAL)
            check_and_copy()
            show_portfolio_summary()

        except KeyboardInterrupt:
            logger.info("Bot stopped by user.")
            break
        except Exception as e:
            logger.error(f"Error in main loop: {e}")
            time.sleep(60)


if __name__ == "__main__":
    run()
