# beamcalc

> Euler-Bernoulli beam analysis with load superposition (Beam class).

**Field:** structural engineering &nbsp; **License:** ISC

```py
import beamcalc
b=beamcalc.Beam(4.0,2e11,8e-6); b.add_point_load(5000,2.0); print(round(b.max_deflection()*1000,4),'mm')
```
