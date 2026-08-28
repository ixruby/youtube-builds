# Setup Checklist

Step-by-step guide to get the trading bots running.

---

## Phase 1: Accounts & API Keys

- [ ] Create an Alpaca account at https://alpaca.markets
- [ ] Enable paper trading in your Alpaca dashboard
- [ ] Generate API keys (see `config/alpaca-setup.md` for detailed steps)
- [ ] Note your API Key and Secret Key

## Phase 2: Local Environment

- [ ] Install Python 3.10+ (check with `python --version`)
- [ ] Clone or download this project
- [ ] Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```
- [ ] Copy `.env.example` to `.env`:
  ```bash
  cp .env.example .env
  ```
- [ ] Fill in your Alpaca API credentials in `.env`
- [ ] Verify the base URL is set to paper trading:
  ```
  ALPACA_BASE_URL=https://paper-api.alpaca.markets
  ```

## Phase 3: Verify Connection

- [ ] Run the portfolio monitor to confirm API connection:
  ```bash
  python monitor/portfolio-monitor.py
  ```
- [ ] Confirm you see your account balance and status
- [ ] Check that no errors appear in the output

## Phase 4: Choose a Strategy

### Option A: Trailing Stop
- [ ] Edit `strategies/trailing-stop.py` to set your stock symbols and trail percentage
- [ ] Run: `python strategies/trailing-stop.py`
- [ ] Watch it buy and set trailing stops
- [ ] Let it run during market hours (checks every 5 minutes)

### Option B: Copy Trading
- [ ] Run: `python strategies/copy-trading.py`
- [ ] Review the politician trades it finds
- [ ] Watch it place matching orders in your paper account
- [ ] Runs on a 15-minute check cycle during market hours

### Option C: Wheel Strategy
- [ ] Ensure your paper account has at least $5,000-$10,000
- [ ] Edit `strategies/wheel-strategy.py` to set your target stocks
- [ ] Run: `python strategies/wheel-strategy.py`
- [ ] Watch it sell puts, manage assignments, and sell calls
- [ ] Checks every 10 minutes during market hours

## Phase 5: Monitor & Iterate

- [ ] Run `python monitor/portfolio-monitor.py` daily to check positions
- [ ] Review P&L and adjust strategy parameters
- [ ] Paper trade for at least 2-4 weeks before considering live trading
- [ ] Keep a trading journal of what works and what does not

## Phase 6: Going Live (ONLY after extensive paper testing)

- [ ] Change `ALPACA_BASE_URL` in `.env` to `https://api.alpaca.markets`
- [ ] Generate LIVE API keys from Alpaca (different from paper keys)
- [ ] Update `.env` with live credentials
- [ ] Start with very small position sizes
- [ ] Monitor closely for the first few days

---

**WARNING**: Do not skip paper trading. Test every strategy thoroughly with fake money first. Automated trading can lose money very quickly if something goes wrong.
