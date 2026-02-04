# app.py
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import utils 
import pandas as pd

# --- Page Configuration ---
st.set_page_config(
    page_title="FinSearch Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS ---
st.markdown("""
<style>
    .metric-card { background-color: #1e1e1e; padding: 15px; border-radius: 10px; border: 1px solid #333; }
    .verdict-box { text-align: center; padding: 10px; border-radius: 5px; font-weight: bold; font-size: 1.2rem; margin-bottom: 20px; }
    /* Adjust sidebar spacing */
    .css-1d391kg { padding-top: 1rem; }
</style>
""", unsafe_allow_html=True)

# --- Session State Management ---
if 'manual_search' not in st.session_state:
    st.session_state.manual_search = ""

def update_manual_search(ticker):
    """Callback to update the manual text input from buttons"""
    st.session_state.manual_search = ticker

# --- Load S&P 500 Data for Autocomplete ---
sp500_df = utils.get_sp500_components()
stock_options = sp500_df['Label'].tolist() if not sp500_df.empty else []

# --- Sidebar: Navigation & Search ---
with st.sidebar:
    st.title("💰 FinSearch")
    
    st.markdown("### 1. Find a Stock")
    
    # Task 1: Smart Search Dropdown
    # index=None makes the box empty by default (Streamlit 1.29+)
    selected_option = st.selectbox(
        "Search S&P 500", 
        options=stock_options, 
        index=None, 
        placeholder="Type to search company name..."
    )

    # Task 3: Fallback Manual Input
    st.markdown("### Or")
    manual_input = st.text_input(
        "Enter Custom Ticker", 
        key="manual_search", 
        placeholder="e.g. GME, BTC-USD"
    )

    # Search Logic: Dropdown takes priority over manual input
    ticker_input = ""
    if selected_option:
        # Extract "AAPL" from "AAPL - Apple Inc."
        ticker_input = selected_option.split(" - ")[0].strip().upper()
    elif manual_input:
        ticker_input = manual_input.strip().upper()

    # Quick Select Buttons (Updates the Manual Input)
    st.markdown("### Quick Select")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.button("AAPL", on_click=update_manual_search, args=("AAPL",))
    with c2:
        st.button("TSLA", on_click=update_manual_search, args=("TSLA",))
    with c3:
        st.button("GOOGL", on_click=update_manual_search, args=("GOOGL",))
        
    st.markdown("---")
    st.info("Select from the dropdown for official S&P stocks, or type manually for others.")

# --- Main Logic Router ---
if ticker_input:
    # ==========================================
    # MODE 1: SEARCH RESULTS (DEEP DIVE)
    # ==========================================
    ticker_symbol = ticker_input.upper()
    
    with st.spinner(f"Analyzing {ticker_symbol}..."):
        data = utils.get_stock_data(ticker_symbol)

    if not data:
        st.error(f"❌ Stock '{ticker_symbol}' not found.")
        st.info("💡 Try these tips:")
        st.markdown("""
        - Make sure the ticker is correct (e.g., TSLA, AAPL)
        - Some stocks may have limited data
        - Try using the S&P 500 dropdown for verified tickers
        - Check if the market is open (data may be delayed)
        """)
    else:
        # Title Row
        st.title(f"{data['long_name']} ({data['symbol']})")
        st.caption(f"Sector: {data['sector']}")
        
        # Panel 1: Metrics
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric("Current Price", f"${data['current_price']:.2f}", f"{data['change_val']:.2f} ({data['change_pct']:.2f}%)")
        with m2:
            st.metric("Market Cap", utils.format_number(data['market_cap']))
        with m3:
            pe_display = f"{data['pe_ratio']:.2f}" if data['pe_ratio'] else "N/A"
            st.metric("Trailing P/E", pe_display)
        with m4:
            st.metric("Profit Margin", f"{data['profit_margins']:.2f}%")
        
        # Info about data caching
        st.caption("💡 Data is cached for up to 1 hour to avoid rate limits. Refresh page for latest updates.")

        # Panel 2: Verdict
        st.markdown("---")
        verdict_text, verdict_color = utils.get_verdict(data['forward_pe'], data['profit_margins'])
        bg_color = {"green": "#d4edda", "red": "#f8d7da", "orange": "#fff3cd", "gray": "#e2e3e5"}.get(verdict_color, "#e2e3e5")
        text_color = {"green": "#155724", "red": "#721c24", "orange": "#856404", "gray": "#383d41"}.get(verdict_color, "#383d41")

        st.markdown(
            f"""<div style="background-color: {bg_color}; color: {text_color};" class="verdict-box">AI Verdict: {verdict_text}</div>""", 
            unsafe_allow_html=True
        )

        # Tabs: Charts & Peers
        tab_chart, tab_peers = st.tabs(["📈 Technical Trends", "📊 Peer Comparison"])

        with tab_chart:
            hist = data['history']
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=hist.index, y=hist['Close'], mode='lines', name='Price', line=dict(color='#00F0FF', width=2)))
            fig.add_trace(go.Scatter(x=hist.index, y=hist['SMA_50'], mode='lines', name='50-Day SMA', line=dict(color='#FFA500', width=2, dash='dash')))
            fig.update_layout(title="1 Year Price History", xaxis_title="Date", yaxis_title="Price", template="plotly_dark", height=500)
            st.plotly_chart(fig, width="stretch")

        with tab_peers:
            with st.spinner("Fetching peer data..."):
                peer_df = utils.get_peers_data(data['sector'], data['symbol'])
            if not peer_df.empty:
                full_comparison = pd.concat([
                    pd.DataFrame([{"Ticker": data['symbol'], "Profit Margin (%)": data['profit_margins'], "P/E Ratio": data['pe_ratio'] or 0}]), 
                    peer_df
                ], ignore_index=True)
                fig_peers = px.bar(full_comparison, x="Ticker", y="Profit Margin (%)", color="Ticker", title="Profit Margin Comparison", template="plotly_dark", text_auto='.1f')
                st.plotly_chart(fig_peers, width="stretch")

else:
    # ==========================================
    # MODE 2: MARKET PULSE (HOME PAGE)
    # ==========================================
    st.title("🌎 Market Pulse")
    st.markdown("Welcome to the Financial Research Dashboard. Here is the global market overview.")
    
    # 1. Major Indices
    st.subheader("Major Indices")
    indices_tickers = ['^GSPC', '^NDX', '^DJI']
    
    with st.spinner("Loading Market Data..."):
        idx_data = utils.get_batch_market_data(indices_tickers)
        
    if not idx_data.empty:
        c1, c2, c3 = st.columns(3)
        # Helper to find data safely
        def get_metric(ticker):
            row = idx_data[idx_data['Ticker'] == ticker]
            if not row.empty:
                return row.iloc[0]['Price'], row.iloc[0]['Change']
            return 0, 0

        sp_price, sp_chg = get_metric('^GSPC')
        ndx_price, ndx_chg = get_metric('^NDX')
        dji_price, dji_chg = get_metric('^DJI')

        c1.metric("S&P 500", f"{sp_price:.2f}", f"{sp_chg:.2f}%")
        c2.metric("Nasdaq 100", f"{ndx_price:.2f}", f"{ndx_chg:.2f}%")
        c3.metric("Dow Jones", f"{dji_price:.2f}", f"{dji_chg:.2f}%")
    
    st.markdown("---")

    # 2. Popular Stocks Grid & Sector Performance
    col_pop, col_sec = st.columns([1, 1])

    with col_pop:
        st.subheader("🔥 Trending Stocks")
        pop_stocks = ['NVDA', 'TSLA', 'AAPL', 'AMD', 'MSFT', 'AMZN']
        pop_data = utils.get_batch_market_data(pop_stocks)
        
        if not pop_data.empty:
            # Create a 3x2 grid
            for i in range(0, len(pop_stocks), 3):
                cols = st.columns(3)
                for j in range(3):
                    if i + j < len(pop_stocks):
                        stock = pop_stocks[i+j]
                        row = pop_data[pop_data['Ticker'] == stock]
                        if not row.empty:
                            with cols[j]:
                                val = row.iloc[0]['Change']
                                # Task 2: Format to 2 decimal places
                                st.metric(stock, f"{val:.2f}%", delta=f"{val:.2f}%")

    with col_sec:
        st.subheader("🏭 Sector Performance")
        sector_etfs = ['XLK', 'XLF', 'XLV', 'XLE', 'XLP']
        sector_map = utils.get_sector_names()
        
        sec_data = utils.get_batch_market_data(sector_etfs)
        
        if not sec_data.empty:
            # Map ETF ticker to Readable Name
            sec_data['Sector'] = sec_data['Ticker'].map(sector_map)
            sec_data = sec_data.sort_values(by="Change", ascending=False)
            
            # Color logic: Green for positive, Red for negative
            sec_data['Color'] = sec_data['Change'].apply(lambda x: '#00cc96' if x >= 0 else '#ef553b')

            fig = px.bar(
                sec_data, 
                x="Change", 
                y="Sector", 
                orientation='h',
                text_auto='.2f',
                title="Today's Performance (%)"
            )
            fig.update_layout(template="plotly_dark", xaxis_title="% Change", yaxis_title="")
            fig.update_traces(marker_color=sec_data['Color'], textposition='outside')
            
            st.plotly_chart(fig, width="stretch")