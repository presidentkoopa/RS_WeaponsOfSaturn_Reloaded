// What shows on the gun when a hand is near: written by forge2/partsmenu.py, do not edit. Where the screen stands from the ring of a place, a gun at a time (parts.zs, Hint).
class WOSF_TipSpots : Service
{
	override String GetString(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		if (objectArg is "WOSF_Beretta") switch (intArg) { case 1: return "13.152 14.800 15.503"; case 4: return "15.677 14.800 28.235"; case 5: return "13.646 14.800 32.123"; case 7: return "0.000 14.800 16.982"; case 8: return "0.000 14.800 19.646"; }
		if (objectArg is "WOSF_Coach") switch (intArg) { case 8: return "-0.758 14.800 20.680"; case 4: return "22.695 14.800 31.544"; case 7: return "-13.118 14.800 16.881"; }
		if (objectArg is "WOSF_Colt") switch (intArg) { case 1: return "12.967 14.800 15.457"; case 4: return "16.730 14.800 28.378"; case 5: return "14.642 14.800 31.972"; case 7: return "0.000 14.800 16.890"; case 8: return "0.231 14.800 19.354"; }
		if (objectArg is "WOSF_Knuckles") switch (intArg) { case 8: return "10.383 12.937 25.198"; }
		if (objectArg is "WOSF_Maschine") switch (intArg) { case 8: return "-20.868 14.800 16.985"; case 1: return "2.040 14.800 13.000"; case 4: return "31.813 14.801 16.649"; case 7: return "-39.268 14.800 13.000"; }
		if (objectArg is "WOSF_Nova") switch (intArg) { case 8: return "-13.922 15.670 13.787"; case 1: return "10.083 14.800 13.000"; case 4: return "17.083 14.800 15.267"; case 7: return "-33.316 14.800 15.267"; }
		if (objectArg is "WOSF_Riot") switch (intArg) { case 8: return "-13.440 14.800 19.161"; case 1: return "4.377 14.800 13.000"; case 4: return "29.623 14.800 23.980"; case 7: return "-29.428 14.800 16.663"; }
		if (objectArg is "WOSF_Rotary") switch (intArg) { case 8: return "0.000 11.324 13.000"; case 1: return "2.994 14.800 12.966"; case 4: return "22.276 14.800 13.000"; case 7: return "-42.207 14.801 13.000"; }
		if (objectArg is "WOSF_SaturnV") switch (intArg) { case 8: return "0.000 10.013 14.499"; case 1: return "9.846 17.169 13.000"; case 4: return "32.477 14.800 13.000"; case 7: return "-32.404 14.800 14.299"; }
		if (objectArg is "WOSF_Saw") switch (intArg) { case 8: return "0.000 15.065 23.478"; case 4: return "0.000 21.145 23.969"; case 7: return "-33.217 14.800 28.519"; }
		if (objectArg is "WOSF_Schmeisser") switch (intArg) { case 8: return "-12.037 14.800 15.221"; case 1: return "0.000 14.800 13.000"; case 4: return "6.978 14.800 17.054"; case 7: return "-28.276 14.800 13.000"; }
		if (objectArg is "WOSF_Titan") switch (intArg) { case 8: return "-28.194 14.800 16.393"; case 1: return "0.000 14.800 13.000"; case 4: return "15.539 14.800 22.966"; case 7: return "-38.359 14.800 16.651"; }
		return "";
	}
}
class WOSF_TipNames : Actor { States { Names: WFZZ ABCDEF 0; WFZY ABCDEFGHIJKLMNOPQR 0; WFZX ABCDEFGHIJK 0; Stop; } }
