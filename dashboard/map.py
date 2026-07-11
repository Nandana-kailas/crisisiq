import streamlit as st
import folium
from streamlit_folium import st_folium

def show():

    st.title("🗺 Kerala Crisis Risk Map")

    m = folium.Map(
        location=[10.5,76.3],
        zoom_start=7
    )

    cities=[

        ("Kochi",9.9312,76.2673,"orange","Medium"),

        ("Kozhikode",11.2588,75.7804,"red","High"),

        ("Kannur",11.8745,75.3704,"green","Low"),

        ("Thrissur",10.5276,76.2144,"orange","Medium"),

        ("Trivandrum",8.5241,76.9366,"green","Low")

    ]

    for city,lat,lon,color,risk in cities:

        folium.Marker(

            [lat,lon],

            popup=f"{city}<br>Flood Risk : {risk}",

            tooltip=city,

            icon=folium.Icon(color=color)

        ).add_to(m)

    st_folium(m,width=1200,height=650)