import streamlit as st
import pandas as pd
from datetime import date

from database import *
from ml_model import predict_health

create_table()

st.title("Health Prediction Application")

menu = [
    "Create",
    "Read",
    "Update",
    "Delete"
]

choice = st.sidebar.selectbox(
    "Menu",
    menu
)

# CREATE
if choice == "Create":

    st.subheader("Add Patient")

    name = st.text_input("Full Name")

    dob = st.date_input(
        "Date of Birth",
        min_value=date(1900,1,1),
        max_value=date.today()
    )

    email = st.text_input("Email")

    glucose = st.number_input(
        "Glucose",
        min_value=0.0
    )

    haemoglobin = st.number_input(
        "Haemoglobin",
        min_value=0.0
    )

    cholesterol = st.number_input(
        "Cholesterol",
        min_value=0.0
    )

    if st.button("Predict & Save"):

        if "@" not in email:
            st.error("Invalid Email")

        else:

            remarks = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )

            add_patient((
                name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            ))

            st.success("Patient Added")

            st.write(
                f"Prediction: {remarks}"
            )

# READ
elif choice == "Read":

    st.subheader("Patient Records")

    data = get_patients()

    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Name",
            "DOB",
            "Email",
            "Glucose",
            "Haemoglobin",
            "Cholesterol",
            "Remarks"
        ]
    )

    st.dataframe(df)

# UPDATE
elif choice == "Update":

    st.subheader("Update Patient")

    patients = get_patients()

    ids = [row[0] for row in patients]

    if ids:

        selected_id = st.selectbox(
            "Select Patient ID",
            ids
        )

        patient = next(
            p for p in patients
            if p[0] == selected_id
        )

        name = st.text_input(
            "Name",
            patient[1]
        )

        dob = st.text_input(
            "DOB",
            patient[2]
        )

        email = st.text_input(
            "Email",
            patient[3]
        )

        glucose = st.number_input(
            "Glucose",
            value=float(patient[4])
        )

        haemoglobin = st.number_input(
            "Haemoglobin",
            value=float(patient[5])
        )

        cholesterol = st.number_input(
            "Cholesterol",
            value=float(patient[6])
        )

        if st.button("Update"):

            remarks = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )

            update_patient((
                name,
                dob,
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks,
                selected_id
            ))

            st.success("Updated Successfully")

# DELETE
elif choice == "Delete":

    st.subheader("Delete Patient")

    patients = get_patients()

    ids = [row[0] for row in patients]

    selected_id = st.selectbox(
        "Select ID",
        ids
    )

    if st.button("Delete"):
        delete_patient(selected_id)
        st.success("Deleted Successfully")