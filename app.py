import streamlit as st
import time
import numpy as np
import pandas as pd
from plotly.subplots import make_subplots
import plotly.graph_objects as go
from data_processor import process_stock_data,get_metadata
from api_client import get_stock_data
from analysis import perform_financial_analysis,resample_stock_data

@st.cache_data(ttl=300)
def load_stock_data(symbol):
    data = get_stock_data(symbol)
    df = process_stock_data(data)
    df = perform_financial_analysis(df)
    metadata = get_metadata(data)
    return df,metadata

if "df" not in st.session_state:
    st.session_state["df"] = None

if "symbol" not in st.session_state:
    st.session_state["symbol"] = None

if "metadata" not in st.session_state:
    st.session_state["metadata"]=None

st.sidebar.title("Dashboard Controls")

with st.sidebar.form("Stock Search"):
    symbol = st.text_input("Enter the stock symbol",value="AAPL").strip().upper()

    submit = st.form_submit_button("Search Stock")

if submit:

    if not symbol.strip():
        st.warning("Please enter a stock symbol")
    else:
        try: 
            with st.sidebar.spinner(f"Fetching {symbol} data...."):
                df,metadata = load_stock_data(symbol)
            if df.empty:
                st.warning("No data available")
            else:
                st.session_state["df"] = df
                st.session_state["symbol"] = symbol
                st.session_state["metadata"] = metadata

                st.sidebar.success(f"{symbol} data loaded sucessfully")

        except ValueError as e:
            st.error(f"Invalid stock data: {e}")
        except RuntimeError as e:
            st.error(f"Unable to load stock data: {e}")

st.title("Financial Analysis Dashboard")
st.write("Welcome to my financial analysis dashboard.")
tab1,tab2,tab3,tab4 = st.tabs(["Stock Overview","Historical Data","Stock Comparison","About"])

with tab1:
    if st.session_state["df"] is not None:
        df = st.session_state["df"]
        symbol = st.session_state["symbol"]

        freq =st.radio("Select Frequency",["Daily","Weekly","Monthly"],horizontal=True)
        chart_type =  st.selectbox("Select Chart Type",["Candlestick","Line"])

        if freq == "Daily":
            charted_df = df.copy()
        elif freq == "Weekly":
            charted_df=resample_stock_data(df,"W")
        else:
            charted_df=resample_stock_data(df,"ME")

        charted_df=perform_financial_analysis(charted_df)

        fig = make_subplots(
            rows=2,
            cols=1,
            shared_xaxes=True,
            vertical_spacing=0.08,
            row_heights=[0.7,0.3],
            subplot_titles = ("Price Movement","Traded volume")
        )
        if chart_type=="Candlestick":

            fig.add_trace(go.Candlestick(
                x=charted_df.index,
                open = charted_df["open"],
                close = charted_df["close"],
                high = charted_df["high"],
                low = charted_df["low"],
                name="Stock Prices"
            ),row=1,col=1)

        else:
            fig.add_trace(
                go.Scatter(
                    x=charted_df.index,
                    y=charted_df["close"],
                    mode="lines",
                    name="Closing price"
                ),
                row=1,
                col=1
            )

        fig.add_trace(go.Bar(
                    x=charted_df.index,
                    y=charted_df["volume"]/1000000,
                    name = "Trading Volume",
                    hovertemplate= "Date: %{x}<br>"+ "Volume: %{y:.2f} million shared"+"<extra></extra>"
                ),row=2,col=1)

        fig.update_layout(
            title = f"{symbol} Price Movement and Trading Volume",
            height = 700,
            hovermode="x unified",
            showlegend=True,
            template="plotly_white"
        )

        fig.update_yaxes(title_text="Price",row=1,col=1)
        fig.update_yaxes(title_text="Volume (Millions)",row=2,col=1)
        fig.update_xaxes(title_text="Date",row=2,col=1)
        fig.update_xaxes(
            rangeselector=dict(
                buttons=[
                    dict(count=1,label='1M',step='month',stepmode="backward"),
                    dict(count=3,label='3M',step='month',stepmode="backward"),
                    dict(count=6,label='6M',step='month',stepmode="backward"),
                    dict(step="all",label="ALL")
                ]
            )
        )
        fig.update_yaxes(showgrid=True,gridcolor="lightgrey",zeroline=False)
        fig.update_layout(
            xaxis_rangeslider_visible=False,
            xaxis2_rangeslider_visible=False
        )
        with st.container(border=True):
            st.header(f"{symbol} Stock overview")
            col1,col2=st.columns(2)
            col1.metric("Latest closing price:",f"{charted_df["close"].iloc[-1]}")
            col2.metric("Latest volume traded:",f"{charted_df["volume"].iloc[-1]/1000000} M")
            col3,col4=st.columns(2)
            col3.metric("Cumulative return:",f"{charted_df["cumulative_return"].iloc[-1]:.3f} %")
            col4.metric("SMA_5:",f"{charted_df["SMA_5"].iloc[-1]:.2f}")
        if chart_type=="Candlestick":
            st.subheader("Candlestick Chart")
        else:
            st.subheader("Line Chart")
        st.plotly_chart(fig,use_container_width=True,config={"scrollZoom":True,"displayModeBar":True,"displaylogo":False})
        
    else:
        st.info("Search for a stock symbol")
        
with tab2:
    if st.session_state["df"] is not None:
        df = st.session_state["df"]
        symbol = st.session_state["symbol"]
        st.header(f"{symbol} Historical data")
        period = st.slider("Historical Records",min_value=5,max_value=30,value=10,step=5)
        freq = st.radio("Data Frequency",["Daily","Weekly","Monthly"],horizontal=True,index=0)
        if freq == "Weekly":
            displayed_df = resample_stock_data(df,"W")
        elif freq == "Monthly":
            displayed_df = resample_stock_data(df,"ME")
        else:
            displayed_df=df
        st.dataframe(displayed_df.tail(period))
    else:
        st.info("Search for a stock historical data")
with tab3:
    if st.session_state["df"] is not None:
        df = st.session_state["df"]
        symbol = st.session_state["symbol"]
        symbols = st.multiselect("Select stocks to compare",["AAPL","MSFT","IBM","AMZN","GOOGL",symbol],default=[symbol,"AAPL","MSFT"])
        comp=st.button("Compare")
        if comp:
            stock_df={}
            for s in symbols:
                try:
                    with st.spinner(f"Loading {s} data..."):
                        df,metadata=load_stock_data(s)
                    if df.empty:
                        st.warning(f"No data available for {s}")
                        continue
                    
                    stock_df[s]=df
                    time.sleep(1.2)
                except RuntimeError as e:
                    st.error(f"Could not load {s}: {e}")
                    continue
            if not symbols:
                st.warning("Please select stocks to compare")
            valid_symbols = list(stock_df.keys())
            common_dates=stock_df[valid_symbols[0]].index
            for s in valid_symbols[1:]:
                common_dates=common_dates.intersection(stock_df[s].index)
            common_dates=common_dates.sort_values()
            aligned_df = {}
            for s,df in stock_df.items():
                aligned_df[s]=(df.loc[common_dates].copy())
            if len(common_dates)<2:
                st.error("Not enough common dates")
            compare_df = {}
            for s,df in aligned_df.items():
                df=df.sort_index().copy()
                df["normalized_rtrn"]=((df["close"]/df["close"].iloc[0])-1)*100
                compare_df[s]=df
            risk={}

            risk_free_rate=0.04
            trading_days=252
            for s,df in compare_df.items():
                daily_rtrn = df["close"].pct_change().dropna()
                annual_rtrn= ((1+daily_rtrn).prod()**(trading_days/len(daily_rtrn)))-1
                annual_vol= (daily_rtrn.std()*np.sqrt(trading_days))
                running_peak=df["close"].cummax()
                drawdown=((df["close"]-running_peak)/running_peak)
                max_drawdown = drawdown.min()
                if annual_vol !=0:
                    sharpe=(annual_rtrn-risk_free_rate)/annual_vol
                else:
                    sharpe=np.nan
                risk[s]={
                    "Annualized Return(%)" : annual_rtrn*100,
                    "Annualized Volatility(%)" : annual_vol*100,
                    "Maximum Drawdown(%)" : max_drawdown*100,
                    "Sharpe Ratio" : sharpe
                }    
            risk_df = pd.DataFrame(risk).T
            st.subheader("Risk and performance comparision")
            st.dataframe(risk_df.round(2))

            fig = go.Figure()
            for s,df in compare_df.items():
                fig.add_trace(go.Scatter(
                    x=df.index,
                    y=df["normalized_rtrn"],
                    mode="lines",
                    name=s
                )
            )
            fig.update_layout(
                title="Stock Performance Comparision",
                xaxis_title="Date",
                yaxis_title="Normalized Return %",
                hovermode="x unified",
                height=500
            )
            st.plotly_chart(fig,use_container_width=True)


with tab4:
    if st.session_state["df"] is not None:
        df = st.session_state["df"]
        metadata = st.session_state["metadata"]
        symbol = st.session_state["symbol"]
        st.header(f"Additional Info")
        with st.expander(f"About {symbol}"):
            st.write("Symbol: ",metadata.get("symbol"))
            st.write("Last Refreshed: ",metadata.get("last_refreshed"))
            st.write("Time Zone: ",metadata.get("timezone"))
    else:
        st.info("Stock details")
