// FORGE 2'S GUN KIT (forge2/kit), stamped with a set's own prefix by forge2/gun.py. Stock QuestZDoom 17.3; changes nothing else.
// Where the hands are on the map, and a gun's own frame: cm from the controller, x along the aim, y left, z up.
class WOSF_At
{
	static clearscope double F(String n, double d) { let c = CVar.FindCVar(n); return c ? c.GetFloat() : d; }
	// one player's own setting (a user cvar, so every machine in a netgame agrees on it)
	static clearscope int Opt(PlayerPawn p, String n, int d) { let c = p && p.player ? CVar.GetCVar("wosf_" .. n, p.player) : null; return c ? c.GetInt() : d; }
	static clearscope double OptF(PlayerPawn p, String n, double d) { let c = p && p.player ? CVar.GetCVar("wosf_" .. n, p.player) : null; return c ? c.GetFloat() : d; }
	// whose hands: the avatar's, ALWAYS, with his body on or off and whatever was once saved ("No more small gloved habd anywhere. Always our avatar hands", 2026-12-26; forge2/gloveless.py). 1 the first body's, and
	// 2 those in its blue armour; its second body's own (Doomguy: the same gauntlets in his colours, avatar/dg_hands.py) 3 and 4. A body the set has no hands for has the first one's. 0: a set that has other hands of its own
	static clearscope int Suit(PlayerPawn p)
	{
		if (!true) return 0;
		if (Own()) return 1;
		if (!p || !p.player) return 1;
		let bc = CVar.GetCVar("rsqav_body", p.player);
		int body = bc ? bc.GetInt() : 0;
		if (body < 0 || body > 1) body = 0;
		let a = BasicArmor(p.FindInventory("BasicArmor"));
		if (!On(p, "rsqav_armor") || !a || a.Amount <= 0) return 1 + body * 2;
		String t = a.ArmorType; t = t.MakeLower();
		return (a.Amount >= 150 || t.IndexOf("blue") >= 0 || a.SavePercent >= 0.5 ? 2 : 1) + body * 2;      // the avatar's own rule
	}
	// THE SET HAS A HERO OF ITS OWN (Set(own_hand=); B.J.): one hand, on every body and in every armour. Its picture is models/rsqav/wosf_skin.png, and by that name every later step knows it (forge2/patch.py)
	static clearscope bool Own() { return false; }
	// which of a pose's pictures that is: two for the trigger, then blue (+2), a left-handed player's (+4), the second body's (+8)
	static clearscope int SuitFrame(PlayerPawn p, int suit) { return !suit ? 0 : ((suit & 1) ? 0 : 2) + (suit >= 3 ? 8 : 0) + (LeftHanded(p) ? 4 : 0); }
	static clearscope bool On(PlayerPawn p, String n) { let c = CVar.GetCVar(n, p.player); return c && c.GetBool(); }
	static clearscope double PS() { return level.pixelstretch > 0 ? level.pixelstretch : 1.2; }
	// (whose: every machine works out every player's hands, and in a game of two each has settings of his own; until 2026-12-28 this machine's were taken for all)
	static clearscope double HisOwn(PlayerPawn p, String n, double d) { return RS_Local.Of(p, n, d); }
	static clearscope bool LeftHanded(PlayerPawn p) { return HisOwn(p, 'vr_control_scheme', 0) >= 10; }

	static clearscope bool Good(PlayerPawn p, int hand)
	{
		if (!p || !p.OverrideAttackPosDir || p.AttackPos == p.OffhandPos) return false;
		Vector3 d = (hand ? p.OffhandPos : p.AttackPos) - p.pos;
		return d.xy.Length() < 96 && d.z > -96 && d.z < p.height + 96;
	}
	// the controller's place on the map and its axes in room space (fw, left as the model has it, up)
	// Asked of AttackDir / OffhandDir, which go through the very matrix the gun is drawn with. Not AttackAngle and AttackPitch: on a PC
	// (gl_openvr.cpp 2531, 2536) those are the bare controller's, while a gun held in both hands is drawn along the line from hand to hand.
	static play Vector3 Dir(PlayerPawn p, int hand, double yaw, double pitch)
	{
		Vector3 a = hand ? p.OffhandDir(p, p.angle + yaw, p.pitch + pitch) : p.AttackDir(p, p.angle + yaw, p.pitch + pitch);
		double c = cos(a.y);
		Vector3 v = (c * cos(a.x), c * sin(a.x), -sin(a.y) * PS());
		double l = v.Length();
		return l > 0 ? v / l : (1, 0, 0);
	}
	// the gun in that hand, as it is drawn: a heavy one is behind the hand (weight.zs). With no gun there, the hand
	static play Vector3, Vector3, Vector3, Vector3 Axes(PlayerPawn p, int hand)
	{
		Vector3 at, fw, lf, up;
		[at, fw, lf, up] = Bare(p, hand);
		let g = p.player ? WOSF_Gun(hand ? p.player.OffhandWeapon : p.player.ReadyWeapon) : null;
		if (g && g.behind && Good(p, hand)) [at, fw, lf, up] = g.Trails(at, fw, lf, up);
		return at, fw, lf, up;
	}
	// the controller itself
	static play Vector3, Vector3, Vector3, Vector3 Bare(PlayerPawn p, int hand)
	{
		if (!Good(p, hand))
		{
			Vector3 f = (cos(p.pitch) * cos(p.angle), cos(p.pitch) * sin(p.angle), -sin(p.pitch)), l = (-sin(p.angle), cos(p.angle), 0);
			Vector3 u = f cross l;
			return p.pos + (0, 0, p.height * 0.7), f, LeftHanded(p) ? -l : l, u;
		}
		// (a left-handed player's guns and hands are drawn as mirror images, so what is on a gun's left is on its right: all that is measured on one goes through here)
		Vector3 lf = Dir(p, hand, 90, 0);
		return hand ? p.OffhandPos : p.AttackPos, Dir(p, hand, 0, 0), LeftHanded(p) ? -lf : lf, Dir(p, hand, 0, 90);
	}
	// how far the gun points up, in degrees, as it is drawn
	static play double Pitch(PlayerPawn p, int hand = 0) { if (!Good(p, hand)) return -p.pitch; Vector3 d = Dir(p, hand, 0, 0); return asin(clamp(d.z, -1, 1)); }
	static clearscope Vector3 Round(Vector3 v, double deg) { double c = cos(deg), n = sin(deg); return (v.x * c - v.y * n, v.x * n + v.y * c, v.z); }
	// HIS BELT hangs from his eyes (Brow, gun.zs), 57 cm under them: for a man with his eyes at 1.60 m that is where it always was, 0.52 of the pawn. One who sits, his at 1.28 m, had a lantern and a tracker at his chest (28 December 2026)
	static clearscope bool TrueEyes(PlayerPawn p) { return p.player && p.player.PlayInVR && p.HmdPosition.y > 0.3 && HisOwn(p, 'vr_crouch_use_button', 1) != 0; }
	static play double BeltZ(PlayerPawn p) { return TrueEyes(p) ? WOSF_Gun.Brow(p) - 0.57 * HisOwn(p, 'vr_vunits_per_meter', 34) / PS() : p.pos.z + p.height * 0.52; }
	static clearscope double CmToMap(PlayerPawn p) { return HisOwn(p, 'vr_vunits_per_meter', 34) * 0.01 * HisOwn(p, 'vr_weaponScale', 1); }
	// a model point (cm, controller frame) on the map
	static play Vector3 At(PlayerPawn p, int hand, Vector3 cm)
	{
		Vector3 at, fw, lf, up;
		[at, fw, lf, up] = Axes(p, hand);
		Vector3 r = (fw * cm.x + lf * cm.y + up * cm.z) * CmToMap(p);
		return at + (r.x, r.y, r.z / PS());
	}
	static play Vector3 Way(PlayerPawn p, int hand, Vector3 d)
	{
		Vector3 at, fw, lf, up;
		[at, fw, lf, up] = Axes(p, hand);
		return fw * d.x + lf * d.y + up * d.z;
	}
	// a place on the map, in the gun's own frame (cm)
	static play Vector3 InGun(PlayerPawn p, Vector3 m, int hand = 0)
	{
		Vector3 at, fw, lf, up;
		[at, fw, lf, up] = Axes(p, hand);
		Vector3 d = m - at;
		d.z *= PS();
		d /= CmToMap(p);
		return (d dot fw, d dot lf, d dot up);
	}
	static play void Buzz(PlayerPawn p, int hand, double amp, int tics)
	{
		if (!p.player || p.player != players[consoleplayer]) return;
		RS_Local.Buzz(p, (hand == 0) == LeftHanded(p), amp, tics);      // (no actor: it stood on his machine only, and parted two players' games)
	}
}

// a pulse in one controller (the RSQ series' way: a QF_WAVE quake, felt with vr_quake_haptic_level over 0)
class WOSF_Buzz : Actor
{
	Actor feels; bool left; double amp; int total, tleft;
	Default { +NOINTERACTION +NOBLOCKMAP +DONTSPLASH +NOTIMEFREEZE }
	override void Tick()
	{
		Super.Tick();
		if (bDestroyed) return;
		if (!feels || tleft <= 0) { Destroy(); return; }
		SetOrigin(feels.pos, true);
		double a = amp * tleft / double(max(1, total)) / 3.2;
		tleft--;
		A_QuakeEx(left ? a : 0.0, left ? 0.0 : a, 0, 2, 0, 8, "", QF_WAVE, 17.5, 17.5, 1);
	}
	States { Spawn: TNT1 A 40; Stop; }
}
