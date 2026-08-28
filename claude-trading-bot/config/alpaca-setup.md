# Alpaca Account & API Setup

## Step 1: Create an Account

1. Go to https://alpaca.markets
2. Click "Sign Up" and create a free account
3. Verify your email address
4. Complete the application (basic identity info)
5. Wait for approval (usually instant for paper trading)

## Step 2: Access Paper Trading

1. Log in to your Alpaca dashboard
2. In the left sidebar, ensure you are in **Paper Trading** mode
3. Paper trading gives you $100,000 in fake money to test with
4. The paper trading environment mirrors real market data

## Step 3: Generate API Keys

1. In the Alpaca dashboard, go to the **API Keys** section (left sidebar or top menu)
2. Click **"Generate New Key"** (or "Regenerate" if you already have one)
3. You will see:
   - **API Key ID**: A public identifier (e.g., `PKABCD1234EFGH5678`)
   - **Secret Key**: A private key shown ONLY ONCE (e.g., `aBcDeFgHiJkLmNoPqRsTuVwXyZ123456`)
4. **COPY THE SECRET KEY IMMEDIATELY** -- you cannot view it again
5. If you lose the secret key, you must regenerate a new key pair

## Step 4: Configure Your .env File

```bash
cp .env.example .env
```

Edit `.env` with your keys:

```env
ALPACA_API_KEY=PKABCD1234EFGH5678
ALPACA_SECRET_KEY=aBcDeFgHiJkLmNoPqRsTuVwXyZ123456
ALPACA_BASE_URL=https://paper-api.alpaca.markets
```

## Important Notes

### Paper vs Live URLs
| Environment  | Base URL                              |
|-------------|---------------------------------------|
| Paper       | `https://paper-api.alpaca.markets`    |
| Live        | `https://api.alpaca.markets`          |

**Always start with paper trading.** The code is identical -- only the URL changes.

### API Rate Limits
- Alpaca allows 200 requests per minute for free accounts
- The bots are designed to stay well within this limit
- If you get 429 errors, reduce the check frequency

### Security
- Never commit your `.env` file to git
- Never share your secret key with anyone
- Regenerate keys if you suspect they have been compromised
- The `.env.example` file contains only placeholder values

### Free Tier
- Alpaca's free tier includes:
  - Unlimited paper trading
  - Real-time market data (IEX)
  - Commission-free stock trading
  - Options trading (may require separate approval)
- Paid plans available for SIP (consolidated) market data
