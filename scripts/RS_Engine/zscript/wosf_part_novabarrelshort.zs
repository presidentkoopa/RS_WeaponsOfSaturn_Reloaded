class WOSF_NovaBarrelShort : WOSF_Part
{
	Default { Tag "Nova Rifle Dish"; Inventory.PickupMessage "You got the Nova Rifle Dish!"; }
	States { Spawn: WFH1 C -1; Stop; Show: WFH1 A -1; Stop; Lens: WFH1 B -1; Stop; }
}
