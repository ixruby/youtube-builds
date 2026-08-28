# Trading Concepts Reference

Key concepts used across the trading bot strategies.

---

## Trailing Stop Loss

A trailing stop is a dynamic stop-loss order that moves with the price.

- **How it works**: You set a percentage (e.g., 5%). If a stock is at $100 and rises to $120, your stop trails up to $114 (5% below $120). If the price then drops to $114, it triggers a sell.
- **Why it matters**: It locks in profits as a stock rises while giving it room to fluctuate. You never manually adjust it -- it follows the highest price automatically.
- **Risk**: In a flash crash or gap down, the actual fill price may be lower than the stop price (slippage).

```
Price:  $100 -> $110 -> $120 -> $115 -> $114 (SELL triggered)
Stop:    $95 -> $104.50 -> $114 (never moves down)
```

---

## Options Basics

Options are contracts that give you the right (but not obligation) to buy or sell a stock at a specific price by a specific date.

### Calls
- **Buying a call**: You pay a premium for the RIGHT to BUY 100 shares at the strike price before expiration.
- **Selling a call (covered call)**: You own 100 shares and sell someone else the right to buy them from you. You collect the premium upfront. If the stock stays below the strike, you keep the shares + premium.

### Puts
- **Buying a put**: You pay a premium for the RIGHT to SELL 100 shares at the strike price before expiration.
- **Selling a put (cash-secured put)**: You collect premium and agree to BUY 100 shares at the strike price if the buyer exercises. You must have enough cash to cover the purchase.

### Key Terms
- **Strike price**: The agreed-upon buy/sell price in the contract
- **Premium**: The price paid for the option contract
- **Expiration**: The date the option contract expires
- **Assignment**: When the option is exercised and you must fulfill the contract
- **ITM (In The Money)**: Call strike below market price, or put strike above market price
- **OTM (Out of The Money)**: Call strike above market price, or put strike below market price
- **Delta**: Probability the option expires ITM (0.30 delta = ~30% chance)

---

## The Wheel Strategy

A repeating income strategy that collects option premiums.

### The Cycle

```
Step 1: SELL CASH-SECURED PUT
    |
    v
  Expired worthless? -----> Keep premium, repeat Step 1
    |
  Assigned? (you bought 100 shares)
    |
    v
Step 2: SELL COVERED CALL
    |
    v
  Expired worthless? -----> Keep premium, repeat Step 2
    |
  Called away? (you sold 100 shares at profit)
    |
    v
  Back to Step 1 with your cash + all collected premiums
```

### Why It Works
- You only sell puts on stocks you WANT to own at the strike price
- The strike price is below current market price, so you buy at a discount
- You collect premium at every step (selling puts AND selling calls)
- Even if the stock drops, you wanted to own it anyway
- Close positions at 50% profit to reduce time exposure and risk

### Ideal Stocks for the Wheel
- High-quality companies you would hold long-term
- Stocks with decent option liquidity (tight bid-ask spreads)
- Moderate implied volatility (higher premium but not insanely risky)
- Price range you can afford (100 shares at strike price)

---

## Capitol Trades & Politician Trading

The STOCK Act (2012) requires US members of Congress to disclose stock trades within 45 days. Capitol Trades aggregates these disclosures.

### Why Copy Politicians
- They have access to non-public legislative information
- They know about upcoming regulations, contracts, and policy changes before the public
- Historical data shows politicians outperform the market significantly (~34.8% vs S&P ~15%)
- Some individual politicians have even higher returns

### Caveats
- 45-day disclosure delay means you are always behind
- Not all politician trades are based on insider knowledge
- Political risk: investigations, forced sales, public scrutiny
- Past outperformance does not guarantee future results

---

## Paper Trading

Paper trading uses fake money to simulate real trading. Alpaca provides a full paper trading environment.

- **Same API**: The code is identical; only the base URL changes
- **No risk**: Test strategies without losing real money
- **Realistic fills**: Simulates market conditions (mostly)
- **Always start here**: Never go live until a strategy is thoroughly tested over weeks/months

```
Paper: https://paper-api.alpaca.markets
Live:  https://api.alpaca.markets
```

---

## Market Hours

US stock market hours (Eastern Time):
- **Pre-market**: 4:00 AM - 9:30 AM ET
- **Regular**: 9:30 AM - 4:00 PM ET
- **After-hours**: 4:00 PM - 8:00 PM ET

The bots check positions every 5-15 minutes during regular market hours only.
