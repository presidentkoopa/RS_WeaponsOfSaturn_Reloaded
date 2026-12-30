// THINGS TO DO WITH YOUR HANDS. One for every gun, all felt and none of them making it hit harder. "Tricks" in the options turns them off.
extend class WOSF_Gun
{
	Name trick; bool smokes; Vector3 trigAt;                    // from the design
	Vector3 mainWas, freeWas, mainGo, freeGo;                   // how each hand moved this tic: cm, level with the room, seen from the player
	double pitWas, nod, twirl, twirlWas, twirlBy, nearWas, shove, drives[4];    // shove: how far the free hand has driven into the gun in the last four tics (a hand's place can come late, and then all at once)
	double angWas; int turned;
	bool tracked, byPalm; int fumes, atLips, lamp, opens, tricks, justIn;
	Vector3 fling;
	const FLICK = 15.0; const THROW_CM = 4.5; const RAM_CM = 11.0; const THUMP_CM = 3.0;

	// THE GUN IS HELD AS A GUN, or it is rolled onto its side. Sideways belongs to RSQ Distance Grab: a palm turned out 60 to 120 degrees arms its reach, and the flick of the wrist after that is its pull
	// (its zscript/rsqdg/reach.zs PalmPose). So nothing here answers a hand that is rolled more than 30 degrees, or that was less than half a second ago (the owner, 2026-12-24 09:57).
	// The roll itself, however high or low the gun points: the left side's height alone goes small when a hand is tipped up, and a grab's own flick then passed for a twirl.
	const ROLLED = 30.0; const CANTTICS = 18;
	bool Canted(PlayerPawn p)
	{
		Vector3 at, fw, lf, up;
		[at, fw, lf, up] = WOSF_At.Axes(p, side);
		if (lf.z * lf.z + up.z * up.z < 0.02) return cantLeft > 0;          // straight up or down: there is no telling, so it is what it was
		if (abs(atan2(lf.z, up.z)) > (Other(p) ? 50 : ROLLED)) cantLeft = CANTTICS; else if (cantLeft > 0) cantLeft--;
		return cantLeft > 0;
	}
	int cantLeft;
	bool Fun(PlayerPawn p) { return WOSF_At.Opt(p, "tricks", 1) != 0; }
	Vector3 Rel(PlayerPawn p, int hand) { Vector3 d = WOSF_Game.HandFrom(p, hand); d.z *= WOSF_At.PS(); return d / max(0.01, WOSF_At.CmToMap(p)); }
	void Moves(PlayerPawn p)
	{
		bool ok = WOSF_At.Good(p, side), ok2 = WOSF_At.Good(p, 1 - side);
		Vector3 a = Rel(p, side), b = Rel(p, 1 - side);
		mainGo = (0, 0, 0); freeGo = (0, 0, 0); nod = 0;
		if (abs(Actor.deltaangle(angWas, p.angle)) > 8) turned = 3;       // a snap turn swings both hands round you: that is not a throw
		angWas = p.angle;
		if (turned > 0) { turned--; tracked = false; }
		if (tracked && ok) { mainGo = a - mainWas; nod = Actor.deltaangle(pitWas, WOSF_At.Pitch(p, side)); }
		if (tracked && ok2) freeGo = b - freeWas;
		if (mainGo.Length() > 60) mainGo = (0, 0, 0);            // a hand that lost its tracking has not moved
		if (freeGo.Length() > 60) freeGo = (0, 0, 0);
		if (abs(nod) > 110) nod = 0;
		mainWas = a; freeWas = b; pitWas = ok ? WOSF_At.Pitch(p, side) : 0; tracked = ok;
	}
	void Fool(PlayerPawn p, bool byHand, bool trig, Vector3 hand)
	{
		twirlWas = twirl;
		bool laid = Canted(p);                                  // (asked with the tricks off too: the reload's own move asks it as well)
		if (!Fun(p)) { twirl = 0; fumes = 0; lamp = 0; return; }
		bool shooting = p.player.cmd.buttons & Fires();
		Vector3 at, fw, lf, up;
		[at, fw, lf, up] = WOSF_At.Axes(p, side);
		double push = (freeGo - mainGo) dot WOSF_At.Way(p, side, -magWay);
		drives[level.maptime & 3] = max(0, push);
		shove = drives[0] + drives[1] + drives[2] + drives[3];

		// round the trigger finger: begun by Spin(), below
		if (trick == 'twirl')
		{
			if (twirl != 0)
			{
				twirl += twirlBy;
				if (shooting || opened || abs(twirl) > 360 || laid) { twirl = 0; twirlWas = 0; if (!shooting) { Say(p, "catch", 0.7); WOSF_At.Buzz(p, side, 0.5, 2); } }
			}
		}

		// an empty magazine is thrown out sideways
		if (loading == MAGAZINE && !Direct() && phase == IDLE && magIn && rounds == 0 && !chamber && abs(mainGo dot lf) > THROW_CM)
		{
			phase = DROP; clock = 0; tricks++;
			fling = mainGo * (WOSF_At.CmToMap(p) * 0.7);
			Say(p, "magout"); WOSF_At.Buzz(p, side, 0.7, 3);
		}

		// a palm across the barrels: they go round and tick. A revolver's cylinder does it broken open
		bool wheel = chambers > 0 && opened && rack >= rackCm && phase == IDLE;
		if (hasSpin && (spinRate > 0 || chambers > 0))
		{
			double a = wheel ? rack : 0, s = sin(a), c = cos(a);
			Vector3 h = hand - (wheel ? Swung(spinAt) : spinAt);
			h = (h.x * c - h.z * s, h.y, h.z * c + h.x * s);          // along the barrels, wherever they point
			double r = (h.y, h.z).Length(), most = wheel ? 40 : spinRate;
			if ((wheel || spinRate > 0) && byHand && !braced && !shooting && (wheel ? abs(h.x) < 9 : hand.x > (frontHand.x > 0 ? frontHand.x - 6 : spinAt.x + 8) && hand.x < muzzleAt.x + 5) && r < (wheel ? 12 : 20) && r > 2)      // (it was 28 cm each way from the axle's rear end: a hand behind the grip span them, one at their front did not. The owner, 2026-12-30)
			{
				Vector3 g = freeGo - mainGo;
				double w = abs(h.y * ((g dot up) * c + (g dot fw) * s) - h.z * (g dot lf)) / (r * r) * 57.3;
				if (w > 6)
				{
					if (!byPalm) tricks++;
					byPalm = true; turnBy = max(turnBy, min(most, w * 1.3));
				}
			}
			if (shooting || turnBy <= 0) byPalm = false;
			if (byPalm && int(turn / 60) != int((turn - turnBy) / 60)) { Say(p, "tick", 0.6); WOSF_At.Buzz(p, side, 0.2, 1); WOSF_At.Buzz(p, 1 - side, 0.3, 1); }
		}

		// a thump on the side, and the lamps think about it
		if (trick == 'thump')
		{
			double d = (hand.x - clamp(hand.x, -5, muzzleAt.x - 5), hand.y, hand.z - muzzleAt.z).Length();
			if (byHand && !braced && building == 0 && d < 20 && nearWas >= 20 && (freeGo - mainGo).Length() > THUMP_CM)
			{
				lamp = 48; tricks++;
				Say(p, "clang", 0.8); WOSF_At.Buzz(p, side, 0.6, 3); WOSF_At.Buzz(p, 1 - side, 1.0, 4);
				kick = max(kick, 0.12);
			}
			nearWas = d;
			if (lamp > 0)
			{
				lamp--;
				if (building == 0) heat = lamp > 40 ? 0 : lamp > 14 ? (((level.maptime * 7919) >> 3) % 5 < 2 ? 0.05 : 0.9) : lamp / 14.0 * 0.9;
			}
		}

		// smoke, and a breath to send it off
		if (smokes && fumes > 0)
		{
			fumes--;
			Vector3 m = WOSF_At.At(p, side, muzzleAt), d = m - p.pos;
			let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
			if (air && air.fx) air.Wisp(m, fumes);
			else if (fumes % 4 == 0) p.A_SpawnParticle(Color(120, 120, 118), 0, 30, 2.2, 0, d.x, d.y, d.z, frandom[Trick](-0.1, 0.1), frandom[Trick](-0.1, 0.1), 0.35, 0, 0, 0.01, 0.35 * min(1.0, fumes / 60.0), -1, 0.12);
			Vector3 lips = m - (p.pos.xy, Brow(p) - 4);
			lips.z *= WOSF_At.PS();
			atLips = !shooting && lips.Length() < 28 * WOSF_At.CmToMap(p) ? atLips + 1 : 0;
			if (atLips > 5)
			{
				fumes = 0; atLips = 0; tricks++;
				Say(p, "blow");
				for (int i = 0; i < 16; i++)
				{
					double a = p.angle + frandom[Trick](-14, 14), v = frandom[Trick](0.6, 2.4);
					p.A_SpawnParticle(Color(130, 130, 128), 0, 28, 2.5, 0, d.x, d.y, d.z, cos(a) * v, sin(a) * v, frandom[Trick](-0.1, 0.5), 0, 0, 0.01, 0.4, -1, 0.2);
				}
			}
		}
	}
	// THE SPIN BELONGS TO THE RELOAD: flicked down to be loaded, and it goes round once and then lets its magazine go. No other flick does it (his word, 2026-12-25: "the spin for the pistol is cool
	// but it should be when we flick to reload only"). Quick, because a reload waits for it (AskedFor)
	void Spin(PlayerPawn p)
	{
		if (trick != 'twirl' || !Fun(p) || twirl != 0 || (p.player.cmd.buttons & Fires()) || braced || opened || rack > 0 || (phase != IDLE && phase != EMPTY) || !Any()) return;
		twirlBy = -36; twirl = twirlBy; twirlWas = 0; tricks++; Say(p, "twirl", 0.6);
		WOSF_At.Buzz(p, side, 0.3, 8);
	}
	void Sparks(PlayerPawn p, Vector3 at, int n)
	{
		Vector3 d = at - p.pos;
		for (int i = 0; i < n; i++)
			p.A_SpawnParticle(Color(255, 190, 80), SPF_FULLBRIGHT, 12, 1.2, 0, d.x, d.y, d.z, frandom[Trick](-1.6, 1.6), frandom[Trick](-1.6, 1.6), frandom[Trick](-0.4, 2.0), 0, 0, -0.18, 1, -1);
	}
}
