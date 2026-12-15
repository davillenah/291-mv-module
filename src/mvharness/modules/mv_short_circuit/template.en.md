# Introduction

This document works out, at each bus of the radial medium-voltage network, the largest and least short-circuit currents, the peak current and the least line-to-line current, with the method of the equivalent voltage source at the fault.

# Design data

The network, of nominal voltage @@VOLTAGE@@ kV, is fed from bus @@SUPPLY@@. There the utility delivers an initial short-circuit current of @@IKQ_MAX@@ kA at most and @@IKQ_MIN@@ kA at least, with an R/X ratio of @@R_X_Q@@. The voltage factors are $c_{max}$ = @@C_MAX@@ and $c_{min}$ = @@C_MIN@@ (@@C_SOURCE@@). The branches, in feeding order, are:

@@TABLE_BRANCHES@@

# General calculation methodology

The impedance of the supply is:

$$Z_Q = \frac{c \, U_n}{\sqrt{3} \, I''_{kQ}}$$

and it is split into $R_Q$ and $X_Q$ by its R/X ratio. Each branch adds its impedance in series, $R = r \, L / n$ and $X = x \, L / n$, with $r$ and $x$ per kilometre, $L$ the length and $n$ the circuits in parallel. At each bus:

$$I''_k = \frac{c \, U_n}{\sqrt{3} \, |Z_k|} \qquad i_p = \kappa \sqrt{2} \, I''_k \qquad \kappa = 1.02 + 0.98 \, e^{-3 R/X}$$

Where:

- $U_n$: nominal voltage of the network, in kV.
- $Z_k = R + jX$: short-circuit impedance seen from the bus, in Ω.
- $c$: voltage factor, $c_{max}$ for the largest current and $c_{min}$ for the least.
- $\kappa$: factor of the peak current, equations [67] and [68] of AEA 90909-1 (PDF pages @@PAGES@@).

The least current is worked out with $c_{min}$ and the least current of the supply. The line-to-line current is $\sqrt{3}/2$ of the three-phase one, because the positive and negative sequence impedances are equal far from generators.

# Calculation

@@TABLE_LEVELS@@

# Results

The largest short-circuit current is at bus @@TOP_BUS@@: @@TOP_IK@@ kA, with a peak current of @@TOP_IP@@ kA. The levels of each bus are published to size the cables, their screens and the switchgear.

# Conclusions

@@OPEN_MATTERS@@

# References

- AEA 90909-1 (2005), Short-circuit currents in three-phase a.c. systems, part 1: factors for the calculation.
- AEA 90909-0, method of the equivalent voltage source at the fault.

# Annexes

## Annex A - Input data

The input data are the nominal voltage, the voltage factors, the short-circuit current of the supply with its R/X ratio and, for each branch, its ends, its kind, its length, its circuits and its resistance and reactance per kilometre.
