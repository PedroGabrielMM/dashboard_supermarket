import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide", page_title="Dashboard Supermarket", page_icon=":bar_chart:")
# Substitua a linha st.title por:
st.markdown("<h1 style='font-size: 24px;'>Dashboard Supermarket</h1>", unsafe_allow_html=True)
# CSS personalizado para os containers dos gráficos
st.markdown('''
<style>
    .stPlotlyChart {
        background-color: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);    
    }
</style>
''', unsafe_allow_html=True)

df = pd.read_csv('supermarket_sales.csv', sep=';', decimal=',')
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values(['Date'])

df['Month'] = df['Date'].apply(lambda x: str(x.year) + '-' + str(x.month))
month = st.sidebar.selectbox('Mês', df['Month'].unique())

df_filtered = df[df['Month'] == month]

col1, col2 = st.columns(2)
col3, col4, col5 = st.columns(3)

# Faturamento por dia
fig_date = px.bar(df_filtered, x='Date', y='Total', color='City', title='Faturamento por dia')
fig_date.update_layout(
    xaxis_title=None, 
    yaxis_title=None,
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    height=300,
    width=300,
)
fig_date.update_traces(opacity=1.0)  # Adiciona opacidade total
col1.plotly_chart(fig_date, use_container_width=True)

# Faturamento por tipo de produto
fig_prod = px.bar(df_filtered, x='Date', y='Product line', color='City', title='Faturamento por tipo de produto', orientation='h')
fig_prod.update_layout(
    xaxis_title=None, 
    yaxis_title=None,
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    height=300,
    width=300,
)
fig_prod.update_traces(opacity=1.0)  # Adiciona opacidade total
col2.plotly_chart(fig_prod, use_container_width=True)

# Contribuição por filial
city_total = df_filtered.groupby('City')['Total'].sum().reset_index()
fig_city = px.bar(city_total, x='City', y='Total', title='Faturamento por filial')
fig_city.update_layout(
    xaxis_title=None, 
    yaxis_title=None,
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    height=300,
    width=300,
)
fig_city.update_traces(opacity=1.0)  # Adiciona opacidade total
col3.plotly_chart(fig_city, use_container_width=True)

# Faturamento por tipo de pagamento
fig_kind = px.pie(df_filtered, values='Total', names='Payment', title='Faturamento por tipo de pagamento')
fig_kind.update_layout(
    paper_bgcolor='rgba(0,0,0,0)',
    height=300,
    width=300,
)
fig_kind.update_traces(opacity=1.0)  # Adiciona opacidade total
col4.plotly_chart(fig_kind, use_container_width=True)

# Avaliação por filial
city_total = df_filtered.groupby('City')['Rating'].mean().reset_index()
fig_rating = px.bar(df_filtered, y='Rating', x='City', title='Avaliação por filial')
fig_rating.update_layout(
    xaxis_title=None, 
    yaxis_title=None,
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    height=300,
    width=300,
)
fig_rating.update_traces(opacity=1.0)  # Adiciona opacidade total
col5.plotly_chart(fig_rating, use_container_width=True)
