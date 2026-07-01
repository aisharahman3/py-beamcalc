from beamcalc import Beam
b=Beam(4.0,2e11,8e-6)
b.add_point_load(5000,2.0)
assert b.max_deflection()>0
ra,rb=b.reactions()
assert abs(ra+rb-5000)<1e-6
