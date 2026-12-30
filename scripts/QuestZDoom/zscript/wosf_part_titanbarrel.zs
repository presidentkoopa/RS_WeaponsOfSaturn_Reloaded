class WOSF_TitanBarrel : WOSF_Part
{
	Default { Tag "Titan Barrel"; Inventory.PickupMessage "You got the Titan Barrel!"; }
	States { Spawn: WFHB C -1; Stop; Show: WFHB A -1; Stop; Lens: WFHB B -1; Stop; }
}
