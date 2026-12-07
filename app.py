
import pandas as pd
import streamlit as st
import plotly.express as px

################################
# CARGA DE LOS DATOS

ruta = 'Estado_de_Vías_20261207.csv'
df = pd.read_csv(ruta)

################################
##### CALCULOS

num_reportes = len(df)
num_departamentos = df['DEPARTAMENTO'].nunique()

# CALCULO DE REPORTES POR DEPARTAMENTO
reportes_departamento = df.groupby('DEPARTAMENTO').size().reset_index(name='Cantidad')
reportes_departamento = reportes_departamento.sort_values('Cantidad', ascending=True)

# CALCULO DE LOS 5 MUNICIPIOS CON MAS REPORTES
top5_municipios = df.groupby(['DEPARTAMENTO', 'MUNICIPIO']).size().reset_index(name='Cantidad')
top5_municipios = top5_municipios.sort_values('Cantidad', ascending=False).head(5)
top5_municipios = top5_municipios.sort_values('Cantidad', ascending=True)

################################
# VISUALIZACION

st.set_page_config(page_title='Estado de vías', layout='wide')

st.title('Estado de las vías en Colombia')
st.caption('Fuente: Datos Abiertos Colombia.')

st.subheader('¿En qué lugares de Colombia se reportan más problemas en las vías y cuáles son los más frecuentes?')

col1, col2 = st.columns(2)

with col1:
    st.metric('Reportes registrados', f'{num_reportes} Reportes')

with col2:
    st.metric('Departamentos registrados', f'{num_departamentos} Departamentos')


col3, col4 = st.columns(2)

with col3:
    fig_departamentos = px.bar(
        reportes_departamento,
        x='Cantidad',
        y='DEPARTAMENTO',
        title='Reportes por departamento',
        labels={'Cantidad': 'Cantidad de reportes', 'DEPARTAMENTO': 'Departamento'}
    )
    st.plotly_chart(fig_departamentos, width='stretch')

with col4:
    fig_municipios = px.bar(
        top5_municipios,
        x='Cantidad',
        y='MUNICIPIO',
        title='Los 5 municipios con más reportes',
        labels={'Cantidad': 'Cantidad de reportes', 'MUNICIPIO': 'Municipio'},
        hover_data=['DEPARTAMENTO']
    )
    st.plotly_chart(fig_municipios, width='stretch')


# EXPLORACION DE LOS REPORTES

st.subheader('Explorar los reportes')

tab1, tab2 = st.tabs(['Consultar reportes', 'Problemas más frecuentes'])

with tab1:
    departamentos = df['DEPARTAMENTO'].sort_values().unique().tolist()
    departamento = st.selectbox('Departamento', ['Todos'] + departamentos)

    reportes = df

    if departamento != 'Todos':
        reportes = reportes[reportes['DEPARTAMENTO'] == departamento]

    tabla_reportes = reportes[[
        'DEPARTAMENTO',
        'MUNICIPIO',
        'CORREDOR VIAL - VIA QUE CONDUCE  Y KM',
        'TIPO DE LA AFECTACIÓN VIAL',
        'EVENTO PRESENTADO'
    ]]

    tabla_reportes = tabla_reportes.sort_values('MUNICIPIO', ascending=True)

    tabla_reportes.columns = [
        'Departamento',
        'Municipio',
        'Corredor vial',
        'Tipo de afectación',
        'Evento presentado'
    ]

    st.dataframe(tabla_reportes, hide_index=True)


with tab2:
    tema = st.selectbox('Comparar por', ['Tipo de afectación', 'Evento presentado'])

    if tema == 'Tipo de afectación':
        columna = 'TIPO DE LA AFECTACIÓN VIAL'

    else:
        columna = 'EVENTO PRESENTADO'

    resumen = df.groupby(columna).size().reset_index(name='Cantidad')
    resumen = resumen.sort_values('Cantidad', ascending=True)
    resumen.columns = [tema, 'Cantidad de reportes']

    fig_problemas = px.bar(
        resumen,
        x='Cantidad de reportes',
        y=tema,
        title=f'Reportes por {tema.lower()}'
    )

    st.plotly_chart(fig_problemas, width='stretch')