class WOSF_SawBarrel : WOSF_Part
{
	Default { Tag "Saw Bar"; Inventory.PickupMessage "You got the Saw Bar!"; }
	States { Spawn: WFY4 C -1; Stop; Show: WFY4 A -1; Stop; Lens: WFY4 B -1; Stop; }
}
