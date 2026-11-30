import streamlit as st
import math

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

arcrft_a_sl_dista=(aircraft_a_dist ** 2) + (((aircraft_a_alt-targ_alt)/6076.1155) ** 2)
arcrft_a_sl_dist=math.sqrt(arcrft_a_sl_dista)
arcrft_b_sl_dista=(aircraft_b_dist ** 2) + (((aircraft_b_alt-targ_alt)/6076.1155) ** 2)
arcrft_b_sl_dist=math.sqrt(arcrft_b_sl_dista)
arcrft_c_sl_dista=(aircraft_c_dist ** 2) + (((aircraft_c_alt-targ_alt)/6076.1155) ** 2)
arcrft_c_sl_dist=math.sqrt(arcrft_c_sl_dista)
sl_dist= [arcrft_a_sl_dist, arcrft_b_sl_dist, arcrft_c_sl_dist]
sorted_dist = sorted(sl_dist)
first = sorted_dist[0]
second = sorted_dist[1]
third = sorted_dist[2]

first_index = sl_dist.index(first)
second_index = sl_dist.index(second)
third_index = sl_dist.index(third)

targ_dist = [0, 0, 0]
first_index = sl_dist.index(first)
if first_index==arcrft_a_sl_dist:
arcrft_a_distc=arcrft_a_sl_dist-spacing*2
targ_dist[first_index] = first + spacing * 0
targ_dist[second_index] = first + spacing * 1
targ_dist[third_index] = first + spacing * 2
targ_spd[first_index]=targ_speed
targ_speed[second_index]=targ_dist[second_index]
