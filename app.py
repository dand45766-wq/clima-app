import streamlit as stl
import requests
from datetime import datetime

stl.set_page_config(
    page_title="Clima El Salvador",
    page_icon="🌤️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

API_KEY = "c2d0737294b4857c5107aad9813c865c"

stl.markdown(
    """
    <h1 style='text-align: center; color: #0077B6;'>🌦️ Situación Climática de El Salvador</h1>
    <p style='text-align: center; color: gray;'>Consulta el clima actual en cualquier departamento del país</p>
    <hr style='border: 1px solid #ccc;'>
    """,
    unsafe_allow_html=True
)

departamentos = [
    "Ahuachapán", "Santa Ana", "Sonsonate", "Chalatenango", "La Libertad",
    "San Salvador", "Cuscatlán", "La Paz", "Cabañas", "San Vicente",
    "Usulután", "San Miguel", "Morazán", "La Unión"
]

departamento = stl.selectbox("🌍 Seleccione el departamento:", departamentos)
consultar = stl.button("🔍 Consultar clima")

def obtener_clima(ciudad):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad},SV&appid={API_KEY}&units=metric&lang=es"
    return requests.get(url)

if consultar:
    with stl.spinner("Obteniendo información del clima..."):
        response = obtener_clima(departamento)
        if response.status_code == 200:
            data = response.json()
            viento_kmh = round(data["wind"]["speed"] * 3.6, 1)
            clima = {
                "Ciudad": data["name"],
                "País": data["sys"]["country"],
                "Temperatura": data["main"]["temp"],
                "Sensación térmica": data["main"]["feels_like"],
                "Humedad": data["main"]["humidity"],
                "Descripción": data["weather"][0]["description"].capitalize(),
                "Viento": viento_kmh,
                "Icono": data["weather"][0]["icon"]
            }

            stl.markdown(f"<h2 style='text-align:center; color:#023E8A;'>🌤️ Clima actual en {clima['Ciudad']}</h2>", unsafe_allow_html=True)
            stl.image(f"http://openweathermap.org/img/wn/{clima['Icono']}@2x.png", width=120)

            col1, col2 = stl.columns(2)
            with col1:
                stl.metric("🌡️ Temperatura", f"{clima['Temperatura']} °C")
                stl.metric("💧 Humedad", f"{clima['Humedad']}%")
            with col2:
                stl.metric("🌬️ Viento", f"{clima['Viento']} km/h")
                stl.metric("🌡️ Sensación", f"{clima['Sensación térmica']} °C")

            stl.markdown(
                f"""
                <div style='text-align:center; color:#555;'>
                    <p><b>Condición:</b> {clima['Descripción']}</p>
                    <p>📅 {datetime.now().strftime('%d/%m/%Y %I:%M %p')}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            stl.success("✅ Datos obtenidos correctamente")
        else:
            stl.error("❌ No se encontró información climática para ese departamento. Verifique su selección.")
