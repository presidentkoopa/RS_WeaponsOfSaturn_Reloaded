// WRITTEN by avatar/off_wrists.py out of the pack's own models: the wrist of the other hand where the set has it on the gun.
// cm in the gun's frame, x along the aim, y left, z up, as for a right-handed player. look: the gun's offLook (3 the magazine, 4 the pump or the fore end, 5 the slide)
class WOSF_AvatarWrists
{
	static bool, Vector3 Of(Actor g, int look)
	{
		if (look == 3 && g is "WOSF_Beretta") return true, (-10.17, 1.00, -2.55);
		if (look == 5 && g is "WOSF_Beretta") return true, (-8.85, 6.45, 4.64);
		if (look == 4 && g is "WOSF_Beretta") return true, (0.02, 6.38, -6.65);
		if (look == 4 && g is "WOSF_Coach") return true, (27.30, -3.29, -7.12);
		if (look == 3 && g is "WOSF_Colt") return true, (-5.79, 7.29, -6.55);
		if (look == 5 && g is "WOSF_Colt") return true, (-7.91, 6.08, 5.46);
		if (look == 4 && g is "WOSF_Colt") return true, (-0.25, 6.68, -6.47);
		if (look == 3 && g is "WOSF_Maschine") return true, (21.66, 3.07, -13.30);
		if (look == 4 && g is "WOSF_Maschine") return true, (38.26, -2.74, -6.83);
		if (look == 42 && g is "WOSF_Maschine") return true, (39.34, 7.89, -2.63);
		if (look == 43 && g is "WOSF_Maschine") return true, (37.28, -0.99, -1.98);
		if (look == 3 && g is "WOSF_Nova") return true, (9.43, 6.09, -5.67);
		if (look == 4 && g is "WOSF_Nova") return true, (38.35, -4.24, -4.35);
		if (look == 48 && g is "WOSF_Nova") return true, (32.65, 7.02, -6.68);
		if (look == 4 && g is "WOSF_Riot") return true, (34.12, -2.32, -7.13);
		if (look == 3 && g is "WOSF_Rotary") return true, (16.11, 0.91, -16.06);
		if (look == 4 && g is "WOSF_Rotary") return true, (17.75, 15.16, 13.55);
		if (look == 44 && g is "WOSF_Rotary") return true, (19.20, 16.60, 11.15);
		if (look == 45 && g is "WOSF_Rotary") return true, (20.42, 18.25, 7.67);
		if (look == 4 && g is "WOSF_SaturnV") return true, (17.56, 14.79, 9.96);
		if (look == 46 && g is "WOSF_SaturnV") return true, (18.57, 15.36, 1.79);
		if (look == 47 && g is "WOSF_SaturnV") return true, (20.23, 7.07, -10.47);
		if (look == 4 && g is "WOSF_Saw") return true, (8.58, 6.61, 11.38);
		if (look == 41 && g is "WOSF_Saw") return true, (7.78, 12.66, 12.55);
		if (look == 3 && g is "WOSF_Schmeisser") return true, (20.23, 5.10, -11.15);
		if (look == 4 && g is "WOSF_Schmeisser") return true, (34.72, -1.36, -4.17);
		if (look == 3 && g is "WOSF_Titan") return true, (11.30, 14.62, 0.55);
		if (look == 4 && g is "WOSF_Titan") return true, (24.26, -1.92, -12.06);
		if (look == 49 && g is "WOSF_Titan") return true, (36.45, 17.69, -0.90);
		return false, (0, 0, 0);
	}
}
