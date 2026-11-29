import streamlit as st

st.title("AREO MULTI-AIRCRAFT SEQUENCING ENGINE")
aircraft_a_dist=st.text_input("Aircraft A Distance From Waypoint")
aircraft_a_alt=st.text_input("Aircraft A Altitude")
aircraft_b_dist=st.text_input("Aircraft B Distance From Waypoint")
aircraft_b_alt=st.text_input("Aircraft B Altitude")
aircraft_c_dist=st.text_input("Aircraft B Distance From Waypoint")
aircraft_c_alt=st.text_input("Aircraft C Altitude")
targ_spd=st.text_input("Target Crossing Speed")
targ_alt=st.text_input("Crossing Altitude")

arcrft_a_sl_dista=aircraft_a_dist ** 2 + aircraft_a_alt ** 2
arcrft_a_sl_dist=math.sqrt(arcrft_a_sl_dista)
arcrft_b_sl_dista=aircraft_b_dist ** 2 + aircraft_b_alt ** 2
arcrft_b_sl_dist=math.sqrt(arcrft_b_sl_dista)
