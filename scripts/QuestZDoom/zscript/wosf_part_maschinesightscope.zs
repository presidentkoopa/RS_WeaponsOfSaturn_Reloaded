class WOSF_MaschineSightScope : WOSF_Part
{
	Default { Tag "Maschine Rifle Fat Scope"; Inventory.PickupMessage "You got the Maschine Rifle Fat Scope!"; }
	States { Spawn: WFIA C -1; Stop; Show: WFIA A -1; Stop; Lens: WFIA B -1; Stop; }
}
