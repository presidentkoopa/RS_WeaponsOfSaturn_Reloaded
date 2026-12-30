class WOSF_TitanBarrelLong : WOSF_Part
{
	Default { Tag "Titan Long Barrel"; Inventory.PickupMessage "You got the Titan Long Barrel!"; }
	States { Spawn: WFHC C -1; Stop; Show: WFHC A -1; Stop; Lens: WFHC B -1; Stop; }
}
