// WHAT HANGS ON A GUN RIDES ITS MOMENTUM (the owner, 2026-12-24 19:06: "if there is a part like a strap it should ride momentum, like a cord from a flamethrower"). Gun(sways=[Sway(...)]).
// Each such part is a layer of its own with a weight at its middle. Each tic the weight goes on as it was going, falls, and is pulled back to its length from where it is fastened, on the
// map: so it lags when the hand jerks, swings on when the hand stops, trails when he runs, and hangs down whichever way the gun is held.
//   fastened at one end    it turns any way about that place
//   fastened at both       it turns about the line between them: the ends stay, the belly swings
// Only looked at: nothing here touches the aim or a hand.
extend class WOSF_Gun
{
	const L_SWAY = 2494; const MOSTSWAYS = 21;                   // layers, twelve of them, and the other hand's 30 on. After the gun's own come those of the things on it (a charm), which are drawn as they always are
	int sways, ownSways, partSway[PLACES];
	int swPiece[MOSTSWAYS], swFrame[MOSTSWAYS];                  // a swinging bit of a thing that is on the gun: which place that is on (-1: the gun's own, or all of the thing), and its frame
	Vector3 swAt[MOSTSWAYS], swLine[MOSTSWAYS], swRest[MOSTSWAYS];      // cm, the controller's frame: where it is fastened, the way to its other end ((0,0,0): it has none), and where its weight is, from there, as it was made
	double swStiff[MOSTSWAYS], swMost[MOSTSWAYS]; int swOn[MOSTSWAYS], swHost[MOSTSWAYS];      // how much it springs back, how many degrees it may go, which one it is fastened to (-1 the gun), and what of the gun carries it
	Vector3 swMap[MOSTSWAYS], swWas[MOSTSWAYS];                  // the weight, on the map now and a tic ago
	Vector3 swU[MOSTSWAYS], swUWas[MOSTSWAYS]; double swA[MOSTSWAYS], swAWas[MOSTSWAYS];      // the turn: about what, how far
	int swGoes[MOSTSWAYS]; bool laps;                            // A LIQUID (forge2/slosh.py): which step of the magazine's emptying it goes with, 0 none. It lies level, or tries to, and laps when the hand jerks
	void Sloshes(int i, int goes) { if (i < MOSTSWAYS) { swGoes[i] = goes; laps = true; } }
	int swSeen; bool swNeed[MOSTSWAYS];                          // needed: the gun is not whole without it, so the player's switch leaves it (Hanging Accents)

	void Hangs(int i, Vector3 at, Vector3 line, Vector3 rest, double stiff, double most, int on, int host, bool needed = false)
	{
		if (i >= MOSTSWAYS) return;
		if (line.Length() > 0) line = line.Unit();
		swAt[i] = at; swLine[i] = line; swRest[i] = rest; swStiff[i] = stiff; swMost[i] = most; swOn[i] = on; swHost[i] = host; swNeed[i] = needed;
		swU[i] = (1, 0, 0); swUWas[i] = (1, 0, 0); swA[i] = 0; swAWas[i] = 0; swSeen = -1; swPiece[i] = -1;
		sways = max(sways, i + 1);
	}
	// what is on the gun and hangs from it: Attachment(hangs=) (parts.zs, Refit)
	void HangParts()
	{
		if (ownSways == 0) ownSways = max(1, sways + 1);           // (one more than there are, so that none is told from not yet asked)
		sways = ownSways - 1;
		for (int i = 0; i < PLACES; i++)
		{
			partSway[i] = -1;
			if (fitted[i] == 'None') continue;
			String a = WOSF_Parts.About(fitted[i]), s = WOSF_Parts.Get(a, "hangs"), r = WOSF_Parts.Get(a, "rest");
			for (int k = 0, first = sways; k < 4 && sways < MOSTSWAYS; k++)      // Attachment(sways=)
			{
				Array<String> w; String q = WOSF_Parts.Get(a, "sw" .. k); if (q == "") break;
				q.Split(w, "|"); if (w.Size() < 6) break;
				int on = w[5].ToInt();
				int me = sways;
				Hangs(me, Place(i) + WOSF_Parts.Vec(w[0]), WOSF_Parts.Vec(w[1]), WOSF_Parts.Vec(w[2]), w[3].ToDouble(), w[4].ToDouble(), on < 0 ? -1 : first + on, Host(i), w.Size() > 6 && w[6].ToInt() != 0);
				swPiece[me] = i; swFrame[me] = 11 + k;                    // (after: Hangs says it is the gun's own)
			}
			if (s == "" || r == "" || sways >= MOSTSWAYS) continue;
			partSway[i] = sways;
			Hangs(sways, Place(i) + WOSF_Parts.Vec(s), (0, 0, 0), WOSF_Parts.Vec(r), WOSF_Parts.Num(a, "stiff", 0), WOSF_Parts.Num(a, "swing", 75), -1, Host(i));
		}
	}
	static clearscope Vector3 Spun(Vector3 v, Vector3 u, double a) { double c = cos(a); return v * c + (u cross v) * sin(a) + u * ((u dot v) * (1 - c)); }
	// where a place on a swaying part is, in the gun's frame, with all it hangs on
	clearscope Vector3 Hung(int i, Vector3 v, double f)
	{
		for (int n = 0; i >= 0 && n < MOSTSWAYS; n++)
		{
			Vector3 u = swUWas[i] + (swU[i] - swUWas[i]) * f;
			if (u.Length() > 0.01) v = swAt[i] + Spun(v - swAt[i], u.Unit(), swAWas[i] + (swA[i] - swAWas[i]) * f);
			i = swOn[i];
		}
		return v;
	}
	void SwayTick(PlayerPawn p)
	{
		if (sways == 0) return;
		bool fresh = swSeen != level.maptime - 1;                 // just taken out, or a new map: it hangs as it was made
		swSeen = level.maptime;
		double cm = WOSF_At.CmToMap(p), ps = WOSF_At.PS();
		Vector3 where, fw, lf, up;
		[where, fw, lf, up] = WOSF_At.Axes(p, side);
		// the gun's three ways and its middle in room space: true lengths, height not squashed. A sword in both hands is turned about the fist (gun.zs, BothHold)
		Vector3 gx = TurnedWay((1, 0, 0)), gy = TurnedWay((0, 1, 0)), gz = TurnedWay((0, 0, 1)), mid = TurnedAt((0, 0, 0));
		gx = fw * gx.x + lf * gx.y + up * gx.z; gy = fw * gy.x + lf * gy.y + up * gy.z; gz = fw * gz.x + lf * gz.y + up * gz.z; mid = fw * mid.x + lf * mid.y + up * mid.z;
		Vector3 jolt = -fw * (max(0, kick - kickWas) * kickCm * 0.5 * cm);      // a shot throws the gun back under it
		for (int i = 0; i < sways; i++)
		{
			swUWas[i] = swU[i]; swAWas[i] = swA[i];
			Vector3 tie = Hung(swOn[i], swAt[i], 1), rest = swRest[i];
			double reach = rest.Length();
			if (reach < 0.05) continue;
			tie = mid + gx * tie.x + gy * tie.y + gz * tie.z;
			Vector3 o = where + (tie.x, tie.y, tie.z / ps) * cm, made = gx * rest.x + gy * rest.y + gz * rest.z;
			if (fresh || (swMap[i] - o).Length() > 64 + reach * cm * 3) { swMap[i] = o + (made.x, made.y, made.z / ps) * cm; swWas[i] = swMap[i]; swA[i] = 0; swAWas[i] = 0; continue; }
			Vector3 go = swMap[i] - swWas[i] - jolt;
			if (go.Length() > 24) go = go.Unit() * 24;
			swWas[i] = swMap[i];
			swMap[i] += go * (0.955 - 0.13 * swStiff[i]) - (0, 0, 0.27 / ps);      // it falls 9.8 metres a second, a second, at 35 tics and 34 units a metre
			Vector3 d = swMap[i] - o; d.z *= ps; d /= cm;              // from where it is fastened to its weight, cm, room space
			d += made * (0.30 * swStiff[i]);
			Vector3 g = (d dot gx, d dot gy, d dot gz), u; double a;
			if (swLine[i].Length() > 0)
			{
				Vector3 l = swLine[i], x = rest - l * (rest dot l), y = l cross x;
				if (x.Length() < 0.05) continue;
				a = clamp(atan2(g dot y, g dot x), -swMost[i], swMost[i]); u = l;
			}
			else
			{
				if (g.Length() < 0.01) g = rest;
				Vector3 q = rest.Unit(), w = g.Unit();
				u = q cross w; double s = u.Length();
				a = min(atan2(s, q dot w), swMost[i]);
				if (s < 0.0001) u = swU[i]; else u /= s;
			}
			swU[i] = u; swA[i] = a;
			if (swLine[i].Length() == 0 && (u dot swUWas[i]) < 0) { swUWas[i] = -swUWas[i]; swAWas[i] = -swAWas[i]; }      // (through the middle, not round it)
			// it is where the turn put it: a weight that ran past what holds it stops there and loses what it had
			g = Spun(rest, u, a);
			g = gx * g.x + gy * g.y + gz * g.z;
			swMap[i] = o + (g.x, g.y, g.z / ps) * cm;
		}
	}
	void SwayLayers(PlayerPawn p, bool on)
	{
		int n = ownSways ? ownSways - 1 : sways;
		bool all = WOSF_At.Opt(p, "accents", 1) != 0;                // (2026-12-25 05:22: "a toggle on or off option for people who do not care for our accents")
		for (int i = 0; i < n; i++)
		{
			Layer(p, L_SWAY + i, "PartSign", on && (all || swNeed[i]) && (swHost[i] != L_MAG || magIn) && (swGoes[i] == 0 || InStack() < swGoes[i]) && !(PinGone() && i == 0));
			let ps = p.player.FindPSprite(L_SWAY + i + side * 30);
			if (ps && ps.Caller == self) { Name k = code .. "8"; ps.Sprite = GetSpriteIndex(k); ps.Frame = i; }
		}
		for (int i = n; i < MOSTSWAYS; i++)                       // and the swinging bits of what is on it, in that thing's own picture
		{
			int m = i < sways ? swPiece[i] : -1;
			if (m >= 0 && fitted[m] != 'None') Part(p, L_SWAY + i, fitted[m], fitLook[m], on && (all || swNeed[i]) && (swHost[i] != L_MAG || magIn), swFrame[i]);
			else if (p.player.FindPSprite(L_SWAY + i + side * 30)) p.player.SetPsprite(L_SWAY + i + side * 30, null);
		}
	}
	// the engine's question for such a layer: the gun's own place and turn (t, r, about pv), and the sway inside it. from: where the model's middle goes on the gun. Its space: x left, y up, z back
	ui Vector3, Vector3 Swayed(Vector3 t, Vector3 r, int i, double f, Vector3 pv, Vector3 from)
	{
		double w = WOSF_At.HisOwn(PlayerPawn(owner), 'vr_weaponScale', 1);
		// the sway as a turn S and a place b, v -> S v + b, in the gun's frame, and then in the engine's
		Vector3 b = Hung(i, from, f), sx = Hung(i, from + (1, 0, 0), f) - b, sy = Hung(i, from + (0, 1, 0), f) - b, sz = Hung(i, from + (0, 0, 1), f) - b;
		Vector3 cx = (sy.y, sy.z, -sy.x), cy = (sz.y, sz.z, -sz.x), cz = -(sx.y, sx.z, -sx.x);
		// all of it about the engine's pivot: t' = pv + S^T (b - pv + t)
		Vector3 d = (b.y, b.z, -b.x) * w - pv + t, go = pv + (cx dot d, cy dot d, cz dot d);
		Vector3 e = Angles(Whirl(cx, r), Whirl(cy, r), Whirl(cz, r));
		return go, e;
	}
	// a way turned as the engine turns a layer: about z, about x, about y. And the three angles that make three given ways
	static ui Vector3 Whirl(Vector3 v, Vector3 r)
	{
		double s = sin(r.z), c = cos(r.z); v = (v.x * c - v.y * s, v.x * s + v.y * c, v.z);
		s = sin(r.y); c = cos(r.y); v = (v.x, v.y * c - v.z * s, v.y * s + v.z * c);
		s = sin(r.x); c = cos(r.x); return (v.x * c + v.z * s, v.y, v.z * c - v.x * s);
	}
	static ui Vector3 Angles(Vector3 cx, Vector3 cy, Vector3 cz)
	{
		double a, b = -asin(clamp(cz.y, -1, 1)), k = 0;
		if (abs(cz.y) < 0.9999) { a = atan2(cz.x, cz.z); k = atan2(cx.y, cy.y); } else a = atan2(-cx.z, cx.x);
		return (a, b, k);
	}
}
