class WOSF_RotaryBarrelLong : WOSF_Part
{
	Default { Tag "Rotary Door Gunner's Six"; Inventory.PickupMessage "You got the Rotary Door Gunner's Six!"; }
	States { Spawn: WFIC C -1; Stop; Show: WFIC A -1; Stop; Lens: WFIC B -1; Stop; }
}
