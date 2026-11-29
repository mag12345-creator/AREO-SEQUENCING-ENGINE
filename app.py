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
spacing=st.text_input("Spacing Needed (NM)")

arcrft_a_sl_dista=(aircraft_a_dist ** 2) + ((aircraft_a_alt-targ_alt)/6076.1155 ** 2)
arcrft_a_sl_dist=math.sqrt(arcrft_a_sl_dista)
arcrft_b_sl_dista=(aircraft_b_dist ** 2) + ((aircraft_b_alt-targ_alt)/6076.1155 ** 2)
arcrft_b_sl_dist=math.sqrt(arcrft_b_sl_dista)
arcrft_c_sl_dista=(aircraft_c_dist ** 2) + ((aircraft_c_alt-targ_alt)/6076.1155 ** 2)
arcrft_c_sl_dist=math.sqrt(arcrft_c_sl_dista)

if arcrft_a_sl_dist > arcrft_b_sl_dist > arcrft_c_sl_dist:

targ_dist_a=spacing*3
targ_dist_b=spacing*2
targ_dist_c=spacing
arcrft_c_spd=targ_spd

if arcrft_c_sl_dist > arcrft_b_sl_dist > arcrft_a_sl_dist:

  targ_dist_c=spacing*3
  targ_dist_b=spacing*2
  targ_dist_a=spacing
  arcrft_a_spd=targ_spd

if arcrft_b_sl_dist > arcrft_a_sl_dist > arcrft_c_sl_dist:

  targ_dist_b=spacing*3
  targ_dist_a=spacing*2
  targ_dist_c=spacing
  arcrft_c_spd=targ_spd

if arcrft_c_sl_dist > arcrft_a_sl_dist > arcrft_b_sl_dist:

  targ_dist_c=spacing*3
  targ_dist_a=spacing*2
  targ_dist_b=spacing
  arcrft_b_spd=targ_spd

if arcrft_a_sl_dist > arcrft_c_sl_dist > arcrft_b_sl_dist:

  targ_dist_a=spacing*3
  targ_dist_c=spacing*2
  targ_dist_b=spacing
  arcrft_b_spd=targ_spd

if arcrft_b_sl_dist > arcrft_c_sl_dist > arcrft_a_sl_dist:

  targ_dist_b=spacing*3
  targ_dist_c=spacing*2
  targ_dist_a=spacing
  arcrft_a_spd=targ_spd
