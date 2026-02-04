# utils.py - FIXED VERSION
import yfinance as yf
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional, Tuple, List
import streamlit as st

# --- S&P 500 Components Loader ---

@st.cache_data
def get_sp500_components():
    """
    Scrapes Wikipedia for the S&P 500 list to power the autocomplete dropdown.
    Returns a DataFrame with 'Symbol' and 'Label' columns.
    """
    try:
        url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
        
        # FIX: Add User-Agent header to avoid 403 Forbidden error
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # Read HTML with custom headers
        df = pd.read_html(url, storage_options=headers)[0]
        
        # Yahoo Finance uses hyphens for share classes (e.g., BRK-B), Wikipedia uses dots (BRK.B)
        df['Symbol'] = df['Symbol'].str.replace('.', '-', regex=False)
        
        # Create the combined label for the dropdown
        df['Label'] = df['Symbol'] + " - " + df['Security']
        
        print(f"✅ Successfully loaded {len(df)} S&P 500 companies from Wikipedia")
        return df[['Symbol', 'Label']]
        
    except Exception as e:
        print(f"⚠️ Wikipedia fetch failed: {e}")
        print("📋 Using fallback list of top 50 S&P 500 stocks")
        
        # Fallback: Top 50 S&P 500 stocks by market cap
        fallback_stocks = {
            "AAPL": "Apple Inc.",
            "MSFT": "Microsoft Corporation",
            "GOOGL": "Alphabet Inc. Class A",
            "GOOG": "Alphabet Inc. Class C",
            "AMZN": "Amazon.com Inc.",
            "NVDA": "NVIDIA Corporation",
            "META": "Meta Platforms Inc.",
            "TSLA": "Tesla Inc.",
            "BRK-B": "Berkshire Hathaway Inc. Class B",
            "LLY": "Eli Lilly and Company",
            "V": "Visa Inc.",
            "UNH": "UnitedHealth Group Incorporated",
            "XOM": "Exxon Mobil Corporation",
            "JPM": "JPMorgan Chase & Co.",
            "MA": "Mastercard Incorporated",
            "JNJ": "Johnson & Johnson",
            "PG": "Procter & Gamble Company",
            "AVGO": "Broadcom Inc.",
            "HD": "Home Depot Inc.",
            "COST": "Costco Wholesale Corporation",
            "ABBV": "AbbVie Inc.",
            "MRK": "Merck & Co. Inc.",
            "CVX": "Chevron Corporation",
            "KO": "Coca-Cola Company",
            "PEP": "PepsiCo Inc.",
            "ADBE": "Adobe Inc.",
            "WMT": "Walmart Inc.",
            "BAC": "Bank of America Corporation",
            "CRM": "Salesforce Inc.",
            "CSCO": "Cisco Systems Inc.",
            "AMD": "Advanced Micro Devices Inc.",
            "NFLX": "Netflix Inc.",
            "DIS": "Walt Disney Company",
            "TMO": "Thermo Fisher Scientific Inc.",
            "ABT": "Abbott Laboratories",
            "NKE": "Nike Inc.",
            "ORCL": "Oracle Corporation",
            "VZ": "Verizon Communications Inc.",
            "INTC": "Intel Corporation",
            "QCOM": "QUALCOMM Incorporated",
            "TXN": "Texas Instruments Incorporated",
            "PM": "Philip Morris International Inc.",
            "UNP": "Union Pacific Corporation",
            "IBM": "International Business Machines Corporation",
            "HON": "Honeywell International Inc.",
            "BA": "Boeing Company",
            "GE": "General Electric Company",
            "SPGI": "S&P Global Inc.",
            "CAT": "Caterpillar Inc.",
            "GS": "Goldman Sachs Group Inc.",
            "LOW": "Lowe's Companies Inc.",
            "INTU": "Intuit Inc.",
            "BKNG": "Booking Holdings Inc.",
            "AXP": "American Express Company",
            "T": "AT&T Inc.",
            "DE": "Deere & Company",
            "MDT": "Medtronic plc",
            "ISRG": "Intuitive Surgical Inc.",
            "PFE": "Pfizer Inc.",
            "RTX": "RTX Corporation",
            "C": "Citigroup Inc.",
            "MCD": "McDonald's Corporation",
            "MS": "Morgan Stanley",
            "NEE": "NextEra Energy Inc.",
            "BMY": "Bristol-Myers Squibb Company",
            "UPS": "United Parcel Service Inc.",
            "LMT": "Lockheed Martin Corporation",
            "AMGN": "Amgen Inc.",
            "SCHW": "Charles Schwab Corporation",
            "PLD": "Prologis Inc.",
            "TJX": "TJX Companies Inc.",
            "BLK": "BlackRock Inc.",
            "ETN": "Eaton Corporation plc",
            "SYK": "Stryker Corporation",
            "CB": "Chubb Limited",
            "DHR": "Danaher Corporation",
            "BSX": "Boston Scientific Corporation",
            "REGN": "Regeneron Pharmaceuticals Inc.",
            "VRTX": "Vertex Pharmaceuticals Incorporated",
            "GILD": "Gilead Sciences Inc.",
            "AMAT": "Applied Materials Inc.",
            "SBUX": "Starbucks Corporation",
            "AMT": "American Tower Corporation",
            "LRCX": "Lam Research Corporation",
            "TMUS": "T-Mobile US Inc.",
            "PANW": "Palo Alto Networks Inc.",
            "CI": "Cigna Corporation",
            "ADP": "Automatic Data Processing Inc.",
            "MMC": "Marsh & McLennan Companies Inc.",
            "ADI": "Analog Devices Inc.",
            "SLB": "Schlumberger Limited",
            "CVS": "CVS Health Corporation",
            "ZTS": "Zoetis Inc.",
            "SO": "Southern Company",
            "MO": "Altria Group Inc.",
            "DUK": "Duke Energy Corporation",
            "PYPL": "PayPal Holdings Inc.",
            "NOC": "Northrop Grumman Corporation",
            "BDX": "Becton Dickinson and Company",
            "CL": "Colgate-Palmolive Company"
        }
        
        labels = [f"{symbol} - {name}" for symbol, name in sorted(fallback_stocks.items())]
        symbols = [symbol for symbol in sorted(fallback_stocks.keys())]
        
        return pd.DataFrame({
            'Symbol': symbols,
            'Label': labels
        })

# --- Existing Single Stock Functions (Preserved) ---

def format_number(num: float) -> str:
    if num is None: return "N/A"
    if num >= 1_000_000_000_000: return f"{num / 1_000_000_000_000:.2f}T"
    elif num >= 1_000_000_000: return f"{num / 1_000_000_000:.2f}B"
    elif num >= 1_000_000: return f"{num / 1_000_000:.2f}M"
    return f"{num:.2f}"

def get_stock_data(ticker_symbol: str) -> Optional[Dict[str, Any]]:
    """Fetches deep-dive data for a single ticker (Search Mode)."""
    try:
        ticker = yf.Ticker(ticker_symbol)
        hist = ticker.history(period="1y")
        
        if hist.empty: return None
        
        hist['SMA_50'] = hist['Close'].rolling(window=50).mean()
        info = ticker.info
        
        current_price = info.get('currentPrice', hist['Close'].iloc[-1])
        previous_close = info.get('previousClose', hist['Close'].iloc[-2])
        
        # Calculate daily change
        change_val = current_price - previous_close
        change_pct = (change_val / previous_close) * 100

        return {
            "symbol": ticker_symbol,
            "history": hist,
            "current_price": current_price,
            "change_val": change_val,
            "change_pct": change_pct,
            "market_cap": info.get('marketCap', 0),
            "pe_ratio": info.get('trailingPE', None),
            "forward_pe": info.get('forwardPE', None),
            "profit_margins": info.get('profitMargins', 0) * 100,
            "sector": info.get('sector', 'Unknown'),
            "long_name": info.get('longName', ticker_symbol)
        }
    except Exception as e:
        print(f"Error fetching data for {ticker_symbol}: {e}")
        return None

def get_verdict(forward_pe: float, profit_margins: float) -> Tuple[str, str]:
    if forward_pe is None: return "⚪ Insufficient Data", "gray"
    if forward_pe < 20 and profit_margins > 10: return "🟢 Undervalued / Healthy", "green"
    elif forward_pe > 30 or profit_margins < 0: return "🔴 Overvalued / Risky", "red"
    else: return "🟡 Neutral / Hold", "orange"

def get_peers_data(sector: str, main_ticker: str) -> pd.DataFrame:
    sector_peers = {
        "Technology": ["MSFT", "GOOGL", "NVDA"],
        "Financial Services": ["JPM", "BAC", "V"],
        "Healthcare": ["JNJ", "PFE", "UNH"],
        "Energy": ["XOM", "CVX", "SHEL"],
        "Consumer Cyclical": ["AMZN", "TSLA", "HD"],
        "Consumer Defensive": ["PG", "KO", "WMT"],
        "Industrials": ["BA", "GE", "CAT"],
        "Unknown": ["SPY", "QQQ", "DIA"]
    }
    peers = sector_peers.get(sector, sector_peers["Unknown"])
    comparison_data = []
    for peer in peers:
        if peer == main_ticker: continue
        try:
            p_ticker = yf.Ticker(peer)
            info = p_ticker.info
            comparison_data.append({
                "Ticker": peer,
                "Profit Margin (%)": (info.get('profitMargins', 0) or 0) * 100,
                "P/E Ratio": info.get('trailingPE', 0)
            })
        except Exception: continue
    return pd.DataFrame(comparison_data)

# --- New Batch Functions (For Home Page) ---

def get_batch_market_data(tickers: List[str]) -> pd.DataFrame:
    """
    Fetches Price and % Change for a list of tickers efficiently.
    Used for the Home Page Grid.
    """
    try:
        # Download last 5 days to ensure we get a valid previous close even over weekends
        data = yf.download(tickers, period="5d", progress=False)
        
        # yfinance returns a MultiIndex if multiple tickers. 
        # Structure: data['Close']['AAPL']
        
        results = []
        for t in tickers:
            try:
                # Handle cases where data might be missing for one specific ticker
                # We need the 'Close' column. 
                # If only one ticker was requested, yf doesn't use MultiIndex for columns usually, 
                # but with a list > 1 it does.
                if len(tickers) > 1:
                    closes = data['Close'][t].dropna()
                else:
                    closes = data['Close'].dropna()

                if len(closes) < 2:
                    continue

                current = closes.iloc[-1]
                prev = closes.iloc[-2]
                pct_change = ((current - prev) / prev) * 100
                
                results.append({
                    "Ticker": t,
                    "Price": current,
                    "Change": pct_change
                })
            except KeyError:
                continue
                
        return pd.DataFrame(results)
    except Exception as e:
        print(f"Batch fetch error: {e}")
        return pd.DataFrame()

def get_sector_names() -> Dict[str, str]:
    return {
        "XLK": "Technology",
        "XLF": "Finance",
        "XLV": "Healthcare",
        "XLE": "Energy",
        "XLP": "Consumer Staples"
    }