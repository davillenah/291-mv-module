# Introducción

Este documento determina, en cada barra de la red radial de media tensión, las corrientes de cortocircuito máxima y mínima, la corriente pico y la corriente bifásica mínima, con el método de la fuente de tensión equivalente en el punto de falla.

# Datos de diseño

La red, de tensión nominal @@VOLTAGE@@ kV, se alimenta desde la barra @@SUPPLY@@. Allí la distribuidora entrega una corriente inicial de cortocircuito de @@IKQ_MAX@@ kA como máximo y de @@IKQ_MIN@@ kA como mínimo, con una relación R/X de @@R_X_Q@@. Los factores de tensión son $c_{máx}$ = @@C_MAX@@ y $c_{mín}$ = @@C_MIN@@ (@@C_SOURCE@@). Los tramos, en el orden en que se alimentan, son:

@@TABLE_BRANCHES@@

# Metodología general de cálculo

La impedancia de la alimentación es:

$$Z_Q = \frac{c \, U_n}{\sqrt{3} \, I''_{kQ}}$$

y se separa en $R_Q$ y $X_Q$ por su relación R/X. Cada tramo suma en serie su impedancia, $R = r \, L / n$ y $X = x \, L / n$, con $r$ y $x$ por kilómetro, $L$ la longitud y $n$ las ternas en paralelo. En cada barra:

$$I''_k = \frac{c \, U_n}{\sqrt{3} \, |Z_k|} \qquad i_p = \kappa \sqrt{2} \, I''_k \qquad \kappa = 1{,}02 + 0{,}98 \, e^{-3 R/X}$$

Donde:

- $U_n$: tensión nominal de la red, en kV.
- $Z_k = R + jX$: impedancia de cortocircuito vista desde la barra, en Ω.
- $c$: factor de tensión, $c_{máx}$ para la corriente máxima y $c_{mín}$ para la mínima.
- $\kappa$: factor de la corriente pico, ecuaciones [67] y [68] de la AEA 90909-1 (páginas del PDF @@PAGES@@).

La corriente mínima se calcula con $c_{mín}$ y la corriente mínima de la alimentación. La corriente bifásica es $\sqrt{3}/2$ de la trifásica, porque las impedancias de secuencia directa e inversa son iguales lejos de los generadores.

# Desarrollo del cálculo

@@TABLE_LEVELS@@

# Resultados

La mayor corriente de cortocircuito se da en la barra @@TOP_BUS@@: @@TOP_IK@@ kA, con una corriente pico de @@TOP_IP@@ kA. Los niveles de cada barra se publican para dimensionar los cables, las pantallas y la aparamenta.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- AEA 90909-1 (2005), Corrientes de cortocircuito en sistemas trifásicos de corriente alterna, parte 1: factores para el cálculo.
- AEA 90909-0, método de la fuente de tensión equivalente en el punto de falla.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son la tensión nominal, los factores de tensión, la corriente de cortocircuito de la alimentación con su relación R/X y, por cada tramo, sus extremos, su tipo, su longitud, sus ternas y su resistencia y reactancia por kilómetro.
