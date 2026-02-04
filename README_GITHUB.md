# 💰 FinSearch Dashboard

A modern, interactive financial research dashboard built with Streamlit that provides real-time stock analysis, market insights, and S&P 500 company data.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.29+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🌟 Features

### 📊 Dual-Mode Interface
- **Market Pulse Mode** - Overview of major indices, trending stocks, and sector performance
- **Deep Dive Mode** - Detailed analysis of individual stocks with technical charts

### 🔍 Smart Search
- **S&P 500 Autocomplete** - Searchable dropdown with 500+ companies
- **Manual Input** - Support for any ticker (crypto, international, etc.)
- **Quick Select** - One-click access to popular stocks (AAPL, TSLA, GOOGL)

### 📈 Stock Analysis
- Real-time price data and daily changes
- 1-year price history with 50-day SMA
- Key metrics: Market Cap, P/E Ratio, Profit Margins
- AI-powered buy/sell/hold verdict
- Peer comparison within sectors

### 🌎 Market Overview
- Major indices (S&P 500, Nasdaq 100, Dow Jones)
- Trending stocks grid
- Sector performance visualization

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.8 or higher
pip (Python package manager)
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/finsearch-dashboard.git
cd finsearch-dashboard
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the app**
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📦 Dependencies

- **streamlit** - Web app framework
- **yfinance** - Yahoo Finance data fetcher
- **pandas** - Data manipulation
- **plotly** - Interactive charts
- **numpy** - Numerical operations

## 🎯 Usage

### Search for a Stock
1. Use the **S&P 500 dropdown** in the sidebar to search by company name
2. Or type any ticker in the **manual input** field (e.g., GME, BTC-USD)
3. Or click one of the **Quick Select** buttons

### View Market Overview
Simply load the app without searching - the Market Pulse homepage shows:
- Current indices performance
- Trending stocks (NVDA, TSLA, AAPL, AMD, MSFT, AMZN)
- Sector performance (Technology, Finance, Healthcare, Energy, Consumer Staples)

### Analyze a Stock
Once you search for a ticker, you'll see:
- **Metrics Panel**: Price, Market Cap, P/E Ratio, Profit Margin
- **AI Verdict**: Algorithmic buy/sell/hold recommendation
- **Technical Trends Tab**: 1-year price chart with moving averages
- **Peer Comparison Tab**: Compare with sector competitors

## 🏗️ Project Structure

```
finsearch-dashboard/
│
├── app.py                 # Main Streamlit application
├── utils.py              # Helper functions and data loaders
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore rules
├── README.md            # This file
│
├── .streamlit/          # Streamlit configuration (optional)
│   └── config.toml
│
└── assets/              # Screenshots and media (optional)
    └── demo.gif
```

## ⚙️ Configuration

### Customizing Quick Select Buttons
Edit the sidebar section in `app.py`:
```python
with c1:
    st.button("YOUR_TICKER", on_click=update_manual_search, args=("YOUR_TICKER",))
```

### Adding More Sectors
Update `get_sector_names()` in `utils.py`:
```python
def get_sector_names() -> Dict[str, str]:
    return {
        "XLK": "Technology",
        "XLF": "Finance",
        # Add more sector ETFs here
    }
```

### Changing Trending Stocks
Edit the `pop_stocks` list in `app.py`:
```python
pop_stocks = ['NVDA', 'TSLA', 'AAPL', 'AMD', 'MSFT', 'AMZN']
```

## 🔧 Troubleshooting

### S&P 500 Dropdown Shows "No results"
This happens if Wikipedia blocks the request. The app includes a fallback list of 100 top S&P 500 stocks. To fix:

1. Make sure you have the latest `utils.py` with User-Agent headers
2. Check your internet connection
3. Install required parsers: `pip install lxml html5lib`

### Slow Performance
- The S&P 500 list is cached after first load
- yfinance may be slow during market hours
- Consider reducing the number of trending stocks

### Data Not Loading
- Verify internet connection
- Check if Yahoo Finance is accessible
- Some tickers may have limited data (especially crypto)

## 📊 Data Sources

- **Stock Data**: [Yahoo Finance](https://finance.yahoo.com/) via yfinance
- **S&P 500 List**: [Wikipedia](https://en.wikipedia.org/wiki/List_of_S%26P_500_companies)
- **Market Indices**: Yahoo Finance tickers (^GSPC, ^NDX, ^DJI)

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contributions
- Add more technical indicators (RSI, MACD, Bollinger Bands)
- Implement news sentiment analysis
- Add portfolio tracking
- Create mobile-responsive layout
- Add export to PDF/Excel functionality
- Implement user authentication
- Add stock screener functionality

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) - Amazing framework for data apps
- [yfinance](https://github.com/ranaroussi/yfinance) - Yahoo Finance data
- [Plotly](https://plotly.com/) - Interactive charting library
- Wikipedia - S&P 500 company data

## 📧 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter) - your.email@example.com

Project Link: [https://github.com/yourusername/finsearch-dashboard](https://github.com/yourusername/finsearch-dashboard)

## ⭐ Show Your Support

Give a ⭐️ if this project helped you!

---

**Disclaimer**: This tool is for educational and informational purposes only. It is not financial advice. Always do your own research before making investment decisions.
