import streamlit as st
import math

st.title("AREO MULTI-AIRCRAFT SEQUENCING ENGINE")
aircraft_a_dist = st.number_input("Aircraft A Distance From Waypoint (NM)")
aircraft_a_alt = st.number_input("Aircraft A Altitude")
aircraft_b_dist = st.number_input("Aircraft B Distance From Waypoint (NM)")
aircraft_b_alt = st.number_input("Aircraft B Altitude")
aircraft_c_dist = st.number_input("Aircraft C Distance From Waypoint (NM)")
aircraft_c_alt = st.number_input("Aircraft C Altitude")
targ_spd = st.number_input("Target Crossing Speed (knots)")
targ_alt = st.number_input("Crossing Altitude")
spacing = st.number_input("Spacing Needed (NM)")
if st.button("Calculate"):
      arcrft_a_sl_dist = math.sqrt((aircraft_a_dist ** 2) + (((aircraft_a_alt - targ_alt) / 6076.1155) ** 2))
      arcrft_b_sl_dist = math.sqrt((aircraft_b_dist ** 2) + (((aircraft_b_alt - targ_alt) / 6076.1155) ** 2))
      arcrft_c_sl_dist = math.sqrt((aircraft_c_dist ** 2) + (((aircraft_c_alt - targ_alt) / 6076.1155) ** 2))
      sl_dist = [arcrft_a_sl_dist, arcrft_b_sl_dist, arcrft_c_sl_dist]
      arcrft_a_sl_dist = math.sqrt((aircraft_a_dist ** 2) + (((aircraft_a_alt - targ_alt) / 6076.1155) ** 2))
      arcrft_b_sl_dista = (aircraft_b_dist ** 2) + (((aircraft_b_alt - targ_alt) / 6076.1155) ** 2)
      arcrft_b_sl_dist = math.sqrt(arcrft_b_sl_dista)
      arcrft_c_sl_dista = (aircraft_c_dist ** 2) + (((aircraft_c_alt - targ_alt) / 6076.1155) ** 2)
      arcrft_c_sl_dist = math.sqrt(arcrft_c_sl_dista)

sl_dist = [arcrft_a_sl_dist, arcrft_b_sl_dist, arcrft_c_sl_dist]
sorted_dist = sorted(sl_dist)
first = sorted_dist[0]
second = sorted_dist[1]
third = sorted_dist[2]
first_index = sl_dist.index(first)
second_index = sl_dist.index(second)
third_index = sl_dist.index(third)

targ_dist = [0, 0, 0]
targ_dist[first_index] = spacing * 0
targ_dist[second_index] = spacing * 1
targ_dist[third_index] = spacing * 2

# FIXED: make the lists first
targ_time = [0, 0, 0]
targ_spd_list = [0, 0, 0]

# first keeps target speed
targ_spd_list[first_index] = targ_spd
first_time = first / targ_spd * 60
targ_time[first_index] = first_time

time_apart = spacing / targ_spd * 60
targ_time[second_index] = first_time + time_apart
targ_time[third_index] = first_time + time_apart * 2

# each flies its OWN starting distance, in its target time
targ_spd_list[second_index] = second / (targ_time[second_index] / 60)
targ_spd_list[third_index] = third / (targ_time[third_index] / 60)

# FIXED: separate names list, don't overwrite sl_dist
names = ["Aircraft A", "Aircraft B", "Aircraft C"]
st.write(f"{names[first_index]} fly at {targ_spd_list[first_index]:.0f} knots, {names[second_index]} fly at {targ_spd_list[second_index]:.0f} knots, {names[third_index]} fly at {targ_spd_list[third_index]:.0f} knots")
