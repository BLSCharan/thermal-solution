import math

# -------------------------------------------------
# STEP 1: GIVEN DATA
# -------------------------------------------------

Q = 150                     # Heat load (W)
T_ambient = 25              # Ambient temperature (°C)

# Processor Die
die_length = 0.0525
die_width = 0.045
A_die = die_length * die_width

# TIM properties
k_TIM = 4                   # W/mK
t_TIM = 0.0001              # m

# Aluminum heat sink
k_Al = 167                  # W/mK
t_base = 0.0025             # base thickness

# Heat sink geometry
sink_length = 0.09
sink_width = 0.116
fin_height = 0.0245
fin_thickness = 0.0008
N_fins = 60

# Air properties
k_air = 0.0262
nu = 1.57e-5
Pr = 0.71
velocity = 1

# -------------------------------------------------
# STEP 2: Junction-to-Case Resistance
# -------------------------------------------------

R_jc = 0.1

# -------------------------------------------------
# STEP 3: TIM Resistance
# -------------------------------------------------

R_TIM = t_TIM / (k_TIM * A_die)

# -------------------------------------------------
# STEP 4: Conduction through Heat Sink Base
# -------------------------------------------------

R_cond = t_base / (k_Al * A_die)

# -------------------------------------------------
# STEP 5: Fin Spacing
# -------------------------------------------------

S_f = (sink_width - (N_fins * fin_thickness)) / (N_fins - 1)

# -------------------------------------------------
# STEP 6: Reynolds Number
# -------------------------------------------------

Re = (velocity * S_f) / nu

# -------------------------------------------------
# STEP 7: Nusselt Number
# -------------------------------------------------

if Re < 2300:
    Nu = 1.86 * ((Re * Pr * (2 * S_f / fin_height)) ** (1/3))
else:
    Nu = 0.023 * (Re ** 0.8) * (Pr ** 0.3)

# -------------------------------------------------
# STEP 8: Convective Heat Transfer Coefficient
# -------------------------------------------------

h = (Nu * k_air) / (2 * S_f)

# -------------------------------------------------
# STEP 9: Total Convection Area
# -------------------------------------------------

# Fin surface area (both sides)
A_fin = 2 * fin_height * sink_length

# Total fin area
A_fins_total = N_fins * A_fin

# Base area
A_base = sink_length * sink_width

# Total convection area
A_total = A_fins_total + A_base

# -------------------------------------------------
# STEP 10: Convection Resistance
# -------------------------------------------------

R_conv = 1 / (h * A_total)

# -------------------------------------------------
# STEP 11: Heat Sink Resistance
# -------------------------------------------------

R_hs = R_cond + R_conv

# -------------------------------------------------
# STEP 12: Total Thermal Resistance
# -------------------------------------------------

R_total = R_jc + R_TIM + R_hs

# -------------------------------------------------
# STEP 13: Junction Temperature
# -------------------------------------------------

T_junction = T_ambient + (Q * R_total)

# -------------------------------------------------
# RESULTS
# -------------------------------------------------

print("Fin Spacing:", S_f)
print("Reynolds Number:", Re)
print("Heat Transfer Coefficient:", h)

print("\nHeat Sink Resistance:", R_hs)
print("Total Thermal Resistance:", R_total)
print("Junction Temperature:", T_junction)