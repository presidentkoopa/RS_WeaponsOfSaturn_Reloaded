"""Where a gun of this set comes apart, and how big each joint is: decided before the first shape (his rule, 2026-12-24 11:45: "Keep joints the same size within a class").
All the long guns with a trigger group and a barrel of their own are one class, RIFLE. cm; x ahead from the joint, the bore at y = z = 0.

  barrel  a plug (PLUG across, PLUG_L long) goes into a finished socket in the body's face; ahead of the face the first SHANK cm are SHANK_R thick: every front end goes over that
  front   a ring stands against the body's face: OUT outside, IN inside (it clears the shank)
  stock   a flat plate stands against the body's back, CAP across round the bore's line
  top     a flat foot, FOOT_W either way and FOOT_L long, middle on the joint, on a flat land of the body as big"""
RIFLE = dict(PLUG=1.00, PLUG_L=.85, SHANK_R=1.22, SHANK=5.0, OUT=2.45, IN=1.50, CAP=2.62, FOOT_W=1.15, FOOT_L=4.6)

# The two pistols. The barrel ends in a thread a little way inside the slide's nose, and what screws on to it takes that end into itself: the same thread on both, NOSE from it to the slide's face.
# The back sight sits in a slot across the slide, SLOT either way and DEEP. What goes round the foot of the magazine is made to each gun's own magazine.
PISTOL = dict(THREAD=.70, THREAD_L=.80, OD=.79, NOSE=.62, SLOT=.46, DEEP=.19)

# The Rotary Cannon, a class of its own. The barrels stand on a plate that turns: a hub PLUG across goes into it, three dowels round that at DOWEL. The front end is a band clamped round the housing's nose (IN across, BAND wide);
# what stands behind it covers a flat face CAP across.
ROTARY = dict(PLUG=1.55, PLUG_L=1.3, DOWEL=2.45, HUB=5.75, IN=6.05, BAND=5.6, CAP=5.0, FOOT_W=1.15, FOOT_L=4.6)

# The Saturn V, a class of its own. The barrel's plug goes into the nose; the front end is a band round the nose (IN across, BAND wide); behind, a flat face CAP across; the sights stand on the same foot as everyone's.
LAUNCHER = dict(PLUG=2.40, PLUG_L=1.7, OUT=4.15, IN=4.20, BAND=4.6, CAP=3.45, FOOT_W=1.15, FOOT_L=4.6)

# The Titan, a class of its own: the emitter's plug goes into the middle of its face, what stands round it is bolted to a ring on that face, the handle's loop hangs on a flat end CAP across; the sights stand on everyone's foot.
TITAN = dict(PLUG=2.60, PLUG_L=2.0, SHANK_R=2.70, OUT=5.60, IN=4.30, CAP=2.62, FOOT_W=1.15, FOOT_L=4.6)
