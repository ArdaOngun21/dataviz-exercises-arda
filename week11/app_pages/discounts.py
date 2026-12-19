import streamlit as st
from utils import load_data, kpis

df = load_data()
discounted = df['discount'] > 0
sale = kpis(df[discounted])
regular = kpis(df[~discounted])
share = sale['sales'] / df['sales'].sum()
gap = 100 * (sale['margin'] - regular['margin'])
losses = (df['profit'] < 0).sum()

st.title('How do discounts affect profit?')
st.caption(f"All Superstore order lines, {df.order_year.min()}–{df.order_year.max()}. "
           "Sales share is measured in dollars. The margin gap is in percentage points.")
a, b, c = st.columns(3)
a.metric('Sales sold at a discount', f'{share:.1%}', border=True, height='stretch')
b.metric('Discounted margin', f"{sale['margin']:.1%}", f'{gap:+.1f} pp vs full price',
         delta_color='orange' if gap < 0 else 'blue', border=True, height='stretch')
c.metric('Loss-making order lines', f'{losses:,}', border=True, height='stretch')
