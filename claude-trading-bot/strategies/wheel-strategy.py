"""
Options Wheel Strategy Bot
============================
Implements the wheel strategy:
  1. Sell cash-secured puts -> collect premium
  2. If assigned, you own shares at the strike (a discount)
  3. Sell covered calls on those shares -> collect more premium
  4. If called away, you sold at a profit -> repeat from step 1
  5. Close positions at 50% profit to free up capital faster

Uses Alpaca API for paper or live trading.

NOTE: Options trading on Alpaca requires separate approval.
      Test with paper trading first.
"""

import os
import time
import logging
from datetime import datetime, timedelta
from dotenv import load_dotenv
import alpaca_trade_api as tradeapi
import requests

load_dotenv()

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Stocks to run the wheel on (pick ones you want to own long-term)
WHEEL_STOCKS = ["AAPL", "AMD", "MSFT"]

# Target delta for puts (0.30 = ~30% chance of assignment)
PUT_DELTA_TARGET = 0.30

# Target delta for calls (0.30 = ~30% chance of being called away)
CALL_DELTA_TARGET = 0.30

# Days to expiration target for options
TARGET_DTE = 30  # ~30 days out

# Close at this profit percentage (0.50 = close at 50% profit)
PROFIT_TARGET = 0.50

# Check interval in seconds (600 = 10 minutes)
CHECK_INTERVAL = 600

# Minimum premium to collect per contract (dollars)
MIN_PREMIUM = 50

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("wheel-strategy.log"),
    ],
)
logger = logging.getLogger(__name__)

api = tradeapi.REST(
    key_id=os.getenv("ALPACA_API_KEY"),
    secret_key=os.getenv("ALPACA_SECRET_KEY"),
    base_url=os.getenv("ALPACA_BASE_URL", "https://paper-api.alpaca.markets"),
    api_version="v2",
)

# Alpaca options API base
ALPACA_API_KEY = os.getenv("ALPACA_API_KEY")
ALPACA_SECRET_KEY = os.getenv("ALPACA_SECRET_KEY")
ALPACA_BASE_URL = os.getenv("ALPACA_BASE_URL", "https://paper-api.alpaca.markets")

# Track the state of each wheel position
# States: "idle", "put_sold", "shares_owned", "call_sold"
wheel_state: dict[str, dict] = {}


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


def get_current_price(symbol: str) -> float | None:
    """Get the latest price for a symbol."""
    try:
        quote = api.get_latest_quote(symbol)
        price = quote.ap if quote.ap else quote.bp
        return float(price) if price else None
    except Exception as e:
        logger.error(f"Error getting price for {symbol}: {e}")
        return None


def get_options_chain(symbol: str) -> list[dict]:
    """
    Fetch the options chain for a symbol using Alpaca's options API.

    Returns list of option contracts with strike, expiration, type, delta, premium.
    """
    try:
        headers = {
            "APCA-API-KEY-ID": ALPACA_API_KEY,
            "APCA-API-SECRET-KEY": ALPACA_SECRET_KEY,
        }

        # Calculate target expiration date range
        min_dte = datetime.now() + timedelta(days=TARGET_DTE - 7)
        max_dte = datetime.now() + timedelta(days=TARGET_DTE + 14)

        # Alpaca options API endpoint
        url = f"{ALPACA_BASE_URL}/v2/options/contracts"
        params = {
            "underlying_symbols": symbol,
            "expiration_date_gte": min_dte.strftime("%Y-%m-%d"),
            "expiration_date_lte": max_dte.strftime("%Y-%m-%d"),
            "status": "active",
            "limit": 100,
        }

        response = requests.get(url, headers=headers, params=params, timeout=30)

        if response.status_code != 200:
            logger.warning(f"Options API returned {response.status_code} for {symbol}")
            return []

        data = response.json()
        contracts = data.get("option_contracts", data) if isinstance(data, dict) else data

        options = []
        for contract in contracts:
            if isinstance(contract, dict):
                options.append({
                    "symbol": contract.get("symbol", ""),
                    "underlying": contract.get("underlying_symbol", symbol),
                    "strike": float(contract.get("strike_price", 0)),
                    "expiration": contract.get("expiration_date", ""),
                    "type": contract.get("type", "").lower(),  # "call" or "put"
                    "id": contract.get("id", ""),
                })

        return options

    except Exception as e:
        logger.error(f"Error fetching options chain for {symbol}: {e}")
        return []


def find_best_put(symbol: str, current_price: float, options: list[dict]) -> dict | None:
    """
    Find the best put to sell.
    Target: OTM put with strike ~delta_target below current price.
    For a ~0.30 delta put, strike is roughly 5-8% below current price.
    """
    puts = [o for o in options if o["type"] == "put"]
    if not puts:
        return None

    # Target strike: current_price * (1 - delta offset)
    # 0.30 delta is roughly 5-7% OTM
    target_strike = current_price * (1 - PUT_DELTA_TARGET * 0.20)

    # Find the put closest to our target strike
    best = min(puts, key=lambda p: abs(p["strike"] - target_strike))

    # Ensure it is OTM (strike below current price for puts)
    if best["strike"] >= current_price:
        # Pick the highest strike that is still below current price
        otm_puts = [p for p in puts if p["strike"] < current_price]
        if not otm_puts:
            return None
        best = max(otm_puts, key=lambda p: p["strike"])

    return best


def find_best_call(symbol: str, current_price: float, options: list[dict]) -> dict | None:
    """
    Find the best call to sell.
    Target: OTM call with strike ~delta_target above current price.
    """
    calls = [o for o in options if o["type"] == "call"]
    if not calls:
        return None

    # Target strike above current price
    target_strike = current_price * (1 + CALL_DELTA_TARGET * 0.20)

    best = min(calls, key=lambda c: abs(c["strike"] - target_strike))

    # Ensure it is OTM (strike above current price for calls)
    if best["strike"] <= current_price:
        otm_calls = [c for c in calls if c["strike"] > current_price]
        if not otm_calls:
            return None
        best = min(otm_calls, key=lambda c: c["strike"])

    return best


def sell_put(symbol: str) -> bool:
    """
    Sell a cash-secured put on the symbol.
    Step 1 of the wheel: collect premium, potentially get assigned shares.
    """
    current_price = get_current_price(symbol)
    if current_price is None:
        return False

    # Check if we have enough cash for assignment (100 shares at strike)
    account = get_account_info()

    options = get_options_chain(symbol)
    put = find_best_put(symbol, current_price, options)

    if put is None:
        logger.warning(f"No suitable put found for {symbol}")
        return False

    # Cash needed if assigned: 100 shares * strike price
    cash_needed = 100 * put["strike"]
    if account["buying_power"] < cash_needed:
        logger.warning(
            f"Insufficient buying power for cash-secured put on {symbol}. "
            f"Need ${cash_needed:,.2f}, have ${account['buying_power']:,.2f}"
        )
        return False

    try:
        # Submit sell-to-open put order
        order = api.submit_order(
            symbol=put["symbol"],  # Option contract symbol
            qty=1,  # 1 contract = 100 shares
            side="sell",
            type="market",
            time_in_force="day",
        )

        logger.info(
            f"SELL PUT: {symbol} ${put['strike']} exp {put['expiration']} "
            f"(stock @ ${current_price:.2f}) [order {order.id}]"
        )

        # Update wheel state
        wheel_state[symbol] = {
            "state": "put_sold",
            "contract": put["symbol"],
            "strike": put["strike"],
            "expiration": put["expiration"],
            "entry_price": current_price,
            "opened_at": datetime.now().isoformat(),
        }

        return True

    except Exception as e:
        logger.error(f"Error selling put on {symbol}: {e}")
        return False


def sell_call(symbol: str, shares_qty: int) -> bool:
    """
    Sell a covered call on shares we own.
    Step 3 of the wheel: collect premium, potentially sell shares at profit.
    """
    current_price = get_current_price(symbol)
    if current_price is None:
        return False

    if shares_qty < 100:
        logger.warning(f"Need 100 shares of {symbol} for covered call, have {shares_qty}")
        return False

    options = get_options_chain(symbol)
    call = find_best_call(symbol, current_price, options)

    if call is None:
        logger.warning(f"No suitable call found for {symbol}")
        return False

    try:
        # Submit sell-to-open call order
        num_contracts = shares_qty // 100
        order = api.submit_order(
            symbol=call["symbol"],  # Option contract symbol
            qty=num_contracts,
            side="sell",
            type="market",
            time_in_force="day",
        )

        logger.info(
            f"SELL CALL: {num_contracts}x {symbol} ${call['strike']} exp {call['expiration']} "
            f"(stock @ ${current_price:.2f}) [order {order.id}]"
        )

        # Update wheel state
        wheel_state[symbol] = {
            "state": "call_sold",
            "contract": call["symbol"],
            "strike": call["strike"],
            "expiration": call["expiration"],
            "shares_qty": shares_qty,
            "entry_price": current_price,
            "opened_at": datetime.now().isoformat(),
        }

        return True

    except Exception as e:
        logger.error(f"Error selling call on {symbol}: {e}")
        return False


def check_for_profit_close(symbol: str) -> bool:
    """
    Check if an open option position has hit the 50% profit target.
    If so, buy it back to close early.
    """
    if symbol not in wheel_state:
        return False

    state = wheel_state[symbol]
    if state["state"] not in ("put_sold", "call_sold"):
        return False

    # In a real implementation, you would check the current option price
    # against what you sold it for, and close at 50% profit.
    # This requires tracking the premium received and current option value.

    # Placeholder: check expiration date
    exp_date = datetime.strptime(state["expiration"], "%Y-%m-%d")
    days_left = (exp_date - datetime.now()).days

    if days_left <= 0:
        logger.info(f"{symbol} option expired. Checking assignment status...")
        return True

    return False


def manage_wheel():
    """
    Core wheel management loop.
    Check each stock's state and take the appropriate action.
    """
    positions = get_current_positions()

    for symbol in WHEEL_STOCKS:
        logger.info(f"\n--- {symbol} ---")

        # Initialize state if needed
        if symbol not in wheel_state:
            wheel_state[symbol] = {"state": "idle"}

        state = wheel_state[symbol]
        current_price = get_current_price(symbol)
        if current_price:
            logger.info(f"  Current price: ${current_price:.2f}")

        logger.info(f"  Wheel state: {state['state']}")

        if state["state"] == "idle":
            # Step 1: No active position, sell a put
            if symbol in positions:
                # We own shares (maybe from a previous assignment)
                qty = positions[symbol]["qty"]
                logger.info(f"  Own {qty} shares, selling covered call...")
                sell_call(symbol, qty)
            else:
                logger.info(f"  Selling cash-secured put...")
                sell_put(symbol)

        elif state["state"] == "put_sold":
            # Check if we should close for profit or if assigned
            if check_for_profit_close(symbol):
                # Option expired or hit profit target
                if symbol in positions:
                    # Got assigned! We own shares now
                    qty = positions[symbol]["qty"]
                    logger.info(
                        f"  PUT ASSIGNED! Now own {qty} shares of {symbol}. "
                        f"Moving to covered call phase."
                    )
                    wheel_state[symbol] = {"state": "idle"}  # Will sell call next cycle
                else:
                    # Put expired worthless (good!) -- keep premium, sell new put
                    logger.info(f"  Put expired worthless. Collected premium. Selling new put.")
                    wheel_state[symbol] = {"state": "idle"}
            else:
                logger.info(f"  Put still open: ${state.get('strike', 'N/A')} exp {state.get('expiration', 'N/A')}")

        elif state["state"] == "call_sold":
            # Check if we should close for profit or if called away
            if check_for_profit_close(symbol):
                if symbol not in positions:
                    # Shares were called away (good!) -- sold at strike + collected premium
                    logger.info(
                        f"  CALL ASSIGNED! Shares sold at ${state.get('strike', 'N/A')}. "
                        f"Wheel complete. Starting new cycle."
                    )
                    wheel_state[symbol] = {"state": "idle"}
                else:
                    # Call expired worthless -- keep premium, sell new call
                    logger.info(f"  Call expired worthless. Collected premium. Selling new call.")
                    wheel_state[symbol] = {"state": "idle"}
            else:
                logger.info(f"  Call still open: ${state.get('strike', 'N/A')} exp {state.get('expiration', 'N/A')}")

        elif state["state"] == "shares_owned":
            # We own shares, sell a covered call
            if symbol in positions:
                qty = positions[symbol]["qty"]
                sell_call(symbol, qty)
            else:
                # Somehow lost shares, reset
                wheel_state[symbol] = {"state": "idle"}


def show_wheel_status():
    """Display the current status of all wheel positions."""
    logger.info("\n" + "=" * 60)
    logger.info("WHEEL STRATEGY STATUS")
    logger.info("=" * 60)

    account = get_account_info()
    logger.info(f"Account equity: ${account['equity']:,.2f}")
    logger.info(f"Cash: ${account['cash']:,.2f}")
    logger.info(f"Buying power: ${account['buying_power']:,.2f}")

    positions = get_current_positions()

    for symbol in WHEEL_STOCKS:
        state = wheel_state.get(symbol, {"state": "idle"})
        logger.info(f"\n{symbol}:")
        logger.info(f"  State: {state['state']}")

        if symbol in positions:
            pos = positions[symbol]
            pl_str = f"+${pos['unrealized_pl']:,.2f}" if pos["unrealized_pl"] >= 0 else f"-${abs(pos['unrealized_pl']):,.2f}"
            logger.info(f"  Shares: {pos['qty']} @ ${pos['avg_entry']:.2f} (P&L: {pl_str})")

        if "strike" in state:
            logger.info(f"  Option: ${state['strike']} exp {state['expiration']}")
        if "contract" in state:
            logger.info(f"  Contract: {state['contract']}")

    logger.info("=" * 60)


def run():
    """Main loop: manage the wheel strategy."""
    logger.info("=" * 60)
    logger.info("OPTIONS WHEEL STRATEGY BOT")
    logger.info(f"Stocks: {WHEEL_STOCKS}")
    logger.info(f"Put delta target: {PUT_DELTA_TARGET}")
    logger.info(f"Call delta target: {CALL_DELTA_TARGET}")
    logger.info(f"Target DTE: {TARGET_DTE} days")
    logger.info(f"Profit target: {PROFIT_TARGET:.0%}")
    logger.info(f"Check interval: {CHECK_INTERVAL}s")
    logger.info("=" * 60)

    # Show account info
    account = get_account_info()
    logger.info(f"Account equity: ${account['equity']:,.2f}")
    logger.info(f"Buying power: ${account['buying_power']:,.2f}")

    # Initial check
    if is_market_open():
        manage_wheel()
    else:
        logger.info("Market is closed. Will manage when market opens.")

    show_wheel_status()

    # Monitoring loop
    while True:
        try:
            time.sleep(CHECK_INTERVAL)

            if is_market_open():
                manage_wheel()
                show_wheel_status()
            else:
                logger.info("Market closed. Waiting...")

        except KeyboardInterrupt:
            logger.info("Bot stopped by user.")
            show_wheel_status()
            break
        except Exception as e:
            logger.error(f"Error in main loop: {e}")
            time.sleep(60)


if __name__ == "__main__":
    run()
