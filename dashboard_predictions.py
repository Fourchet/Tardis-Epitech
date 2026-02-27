import streamlit as st
import pickle
import pandas as pd
import numpy as np
import sklearn.preprocessing
import sklearn.linear_model

#labelencoder
DF = pd.read_csv("cleaned_dataset.csv")
df_copy = pd.read_csv("cleaned_dataset.csv")
# Strings cannot be used to train our model, so we convert each unique string to a number (which is compatible with sklearn) using LabelEncoder
LE = {}
LE["Service"] = sklearn.preprocessing.LabelEncoder().fit(DF.Service)
LE["Gare"] = sklearn.preprocessing.LabelEncoder().fit([*DF["Gare de départ"], *DF["Gare d'arrivée"]])
LE["Date"] = sklearn.preprocessing.LabelEncoder().fit(DF.Date)
DF["Service"] = LE["Service"].transform(DF.Service) # type: ignore
DF["Gare de départ"] = LE["Gare"].transform(DF["Gare de départ"]) # type: ignore
DF["Gare d'arrivée"] = LE["Gare"].transform(DF["Gare d'arrivée"]) # type: ignore
DF["Date"] = pd.to_datetime(DF["Date"]).astype(int) / 10**9

clf: sklearn.linear_model.LinearRegression = pickle.load(open("model.pkl", "rb"))
#DASHBOARD

st.title("Trains delays predictions")
st.header("Machine learning predictions model")
state = False
with st.sidebar: 
    st.header("Predictions inputs", divider=True)

    Depart_station = st.selectbox("Select a departure station: ", df_copy['Gare de départ'].unique())

    Arrival_station = st.selectbox("Select an arrival station:", df_copy["Gare d'arrivée"].unique())

    Date = st.date_input("Select a date:")
    Service = st.selectbox("Select a service:", ("National", "International"))

    if st.button("Predict"):

        state = True
        service_encoded = LE["Service"].transform([Service])[0]
        departure_gare_encoded = LE["Gare"].transform([Depart_station])[0]
        arrival_gare_encoded = LE["Gare"].transform([Arrival_station])[0]
        date_ts = pd.to_datetime(Date).timestamp()

        # write for debug : 
        # st.write(service_encoded, departure_gare_encoded, arrival_gare_encoded, date_ts)

        row = DF[
            (DF["Service"] == service_encoded) &
            (DF["Gare de départ"] == departure_gare_encoded) &
            (DF["Gare d'arrivée"] == arrival_gare_encoded)
            ]
        if row.empty:
            row = DF[
            (DF["Service"] == service_encoded) &
            (DF["Gare d'arrivée"] == arrival_gare_encoded)
            ]
        elif row.empty:
            st.stop()

        # calcultes a average for every features we need for the model of each rows
        avg_value = row.mean(numeric_only=True)

        features = {
            "Date": date_ts,
            "Service": service_encoded,
            "Gare de départ": departure_gare_encoded,
            "Gare d'arrivée": arrival_gare_encoded,
            "Durée moyenne du trajet": avg_value["Durée moyenne du trajet"],
            "Nombre de circulations prévues": avg_value["Nombre de circulations prévues"],
            "Nombre de trains en retard au départ": avg_value["Nombre de trains en retard au départ"],
            "Retard moyen des trains en retard au départ": avg_value["Retard moyen des trains en retard au départ"],
            "Retard moyen de tous les trains au départ": avg_value["Retard moyen de tous les trains au départ"],
            "Nombre de trains en retard à l'arrivée": avg_value["Nombre de trains en retard à l'arrivée"],
            "Retard moyen des trains en retard à l'arrivée": avg_value["Retard moyen des trains en retard à l'arrivée"],
            "Nombre trains en retard > 15min": avg_value["Nombre trains en retard > 15min"],
            "Retard moyen trains en retard > 15 (si liaison concurrencée par vol)": avg_value["Retard moyen trains en retard > 15 (si liaison concurrencée par vol)"],
            "Nombre trains en retard > 30min": avg_value["Nombre trains en retard > 30min"],
            "Nombre trains en retard > 60min": avg_value["Nombre trains en retard > 60min"],
            "Prct retard pour causes externes": avg_value["Prct retard pour causes externes"],
            "Prct retard pour cause infrastructure": avg_value["Prct retard pour cause infrastructure"],
            "Prct retard pour cause gestion trafic": avg_value["Prct retard pour cause gestion trafic"],
            "Prct retard pour cause matériel roulant": avg_value["Prct retard pour cause matériel roulant"],
            "Prct retard pour cause gestion en gare et réutilisation de matériel": avg_value["Prct retard pour cause gestion en gare et réutilisation de matériel"],
            "Prct retard pour cause prise en compte voyageurs (affluence, gestions PSH, correspondances)": avg_value["Prct retard pour cause prise en compte voyageurs (affluence, gestions PSH, correspondances)"]
        }

        data = pd.DataFrame([features])

 
#Prediction with all features
if state :
    prediction = clf.predict(data)
    second_time = 60 // int(str(round(prediction[0], 2))[2:])
    st.write()
    st.success(f"For the travel {Depart_station} -> {Arrival_station}, the {str(Date)}, the predicted time delay is {round(prediction[0])} minutes and {second_time} secondes")
