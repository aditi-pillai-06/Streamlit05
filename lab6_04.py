import streamlit as st
import pandas as pd

st.title(" Movie Ticket Booking Application")

name = st.text_input("Enter Customer Name")
movie = st.selectbox("Select Movie", ["Balan", "Lucifer", "Athiradi","Drishyam"])
time = st.radio("Select Time", ["09:00 Am", "12:30 Pm","06:30 Pm"])
num = st.number_input("Number Of Tickets")
seat_type = st.select_slider( "Select Seat Type", options=["Silver", "Gold", "Recliner"])
snacks = st.multiselect("Select Snacks",["Coffee", "Tea", "Burger", "Popcorn", "Samosa","Juice","Chicken Roll","Pasta","Pizza"])
agree = st.checkbox("Agree to the Terms and Conditions") 

if st.button("Book Ticket"):
    if name == "":
        st.error("Please enter your name.")
    elif not agree:
        st.warning("Please accept the Terms and Conditions")
    else:
        st.balloons()
        st.success("Ticket Booked")
        st.markdown("Booking Confirmation")
        st.markdown(f"Customer Name: {name}")
        st.markdown(f"Movie: {movie}")
        st.markdown(f"Show Time: {time}")
        st.markdown(f"Number of Tickets: {num}")
        st.markdown(f"Seat Type: {seat_type}")
        if snacks:
            st.markdown(f"Snacks: {', '.join(snacks)}")
        else:
            st.markdown("Snacks: No")