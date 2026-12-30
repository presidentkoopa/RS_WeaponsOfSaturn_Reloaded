// WEIGHT. A gun is behind the hand that swings it, runs on past it when the hand stops, and settles; a second hand on it, or a shoulder, tames it. His word, 2026-12-25 14:19: "weight to our guns, walking dead
// saint's sinners style in vr, these are feather weight and my hands are flailing".
//   How that game does it (Skydance's own page on it, unrealengine.com, 2020-04-24): the gun is drawn after the hand by a spring, the spring is as strong as the thing is long and heavy, two hands far apart
//   hold it better, and guns are let off some of their weight. Here the same: one spring for where it points and one for where it is.
//   A HAND THAT IS STILL HAS NO WEIGHT ON IT: the gun is then exactly where it always was, so aiming is as it was.
//   All of it is where WOSF_At.Axes says a gun is, so the shot, the sights, the scope, the laser, the lamp and the free hand on the magazine go by the gun that is seen; and ModifyBobLayer3D (gun.zs) draws it there.
//   Turning is not swinging: of what the hand turned on the map and what it turned from the body, the smaller is the arm's own (the stick turns both hands with the body, the head turns the body alone).
//   Swords, fists, shields and what is thrown or laid have none yet: their blows are read from the hand.
extend class WOSF_Gun
{
	double heft;                                                // 0.05 to 1; 0: by what it is (Hefty)
	bool behind; double wYaw, wPitch, wYawWas, wPitchWas; Vector3 wOff, wOffWas;        // now and a tic ago: degrees to its left and up, and cm, in the hand's frame
	private Vector3 wWay, wGo, wHand, wLag, wLagGo, wFrom; private double wBody, wHold; private int wTic, wGlue;
	const WSTEPS = 4;

	double Hefty()
	{
		if (bareFist || self is "WOSF_FistKind" || self is "WOSF_BladeKind" || self is "WOSF_PlaceKind" || self is "WOSF_ShieldKind") return 0;
		if (heft > 0) return heft;
		static const double BIG[] = { 0.15, 0.5, 0.55, 0.9, 0.85, 0.65, 1.0 };      // as `boom` has them: pistol, shotgun, super, chaingun, rocket, plasma, bfg
		return clamp(BIG[clamp(boom, 0, 6)] * 0.6 + clamp((muzzleAt.x + fLong - 12) / 60, 0, 1) * 0.45, 0.1, 1);
	}
	void NoWeight() { behind = false; wTic = 0; wYaw = 0; wPitch = 0; wYawWas = 0; wPitchWas = 0; wOff = (0, 0, 0); wOffWas = (0, 0, 0); }
	// each tic, before anything asks where the gun is
	void Hefts(PlayerPawn p)
	{
		double much = clamp(WOSF_At.OptF(p, "weight", 1), 0, 2), h = much > 0 ? Hefty() : 0;
		if (h <= 0 || !WOSF_At.Good(p, side)) { NoWeight(); return; }
		if (wTic == level.maptime) return;
		Vector3 at, fw, lf, up;
		[at, fw, lf, up] = WOSF_At.Bare(p, side);
		Vector3 from = Rel(p, side);                              // cm from the body, in the map's directions
		if (wTic == 0 || level.maptime != wTic + 1) { NoWeight(); wWay = fw; wHand = fw; wFrom = from; wBody = p.angle; wGo = (0, 0, 0); wLag = (0, 0, 0); wLagGo = (0, 0, 0); wHold = 0; wGlue = 0; }
		wTic = level.maptime; behind = true;
		wYawWas = wYaw; wPitchWas = wPitch; wOffWas = wOff;
		// what of it is turning round, and no swing
		double body = Actor.deltaangle(wBody, p.angle), turn = body;
		if (fw.xy.Length() > 0.2 && wHand.xy.Length() > 0.2)
		{
			double seen = Actor.deltaangle(atan2(wHand.y, wHand.x), atan2(fw.y, fw.x)), own = Actor.deltaangle(body, seen);
			turn = abs(own) < abs(seen) ? body : 0;
		}
		wBody = p.angle;
		if (abs(body) >= 10) wGlue = 6;                          // a snap turn: the hands come round a tic or two later, and that is no swing
		wHand = WOSF_At.Round(wHand, turn); wWay = WOSF_At.Round(wWay, turn); wGo = WOSF_At.Round(wGo, turn);
		wLag = WOSF_At.Round(wLag, turn); wLagGo = WOSF_At.Round(wLagGo, turn); wFrom = WOSF_At.Round(wFrom, turn);
		Vector3 dw = fw - wHand, dh = from - wFrom;
		if (dw.Length() > 0.9 || dh.Length() > 60) wGlue = 3;     // a hand that was lost and found again
		if (wGlue > 0)
		{
			wGlue--; wWay = fw; wGo = (0, 0, 0); wLag = (0, 0, 0); wLagGo = (0, 0, 0);
		}
		else
		{
			// the spring: how fast it comes after the hand (a second's radians), and how much it runs on
			wHold += ((braced ? 1.0 : cupped ? 0.7 : 0.0) + (shouldered ? 0.3 : 0.0) - wHold) * 0.25;
			double pull = (32 - 22 * h) * (1 + 0.75 * wHold) / max(0.3, much), damp = 0.62 + 0.25 * min(1, wHold), dt = 1.0 / (TICRATE * WSTEPS);
			Vector3 goes = dw * TICRATE, runs = dh * TICRATE;
			for (int i = 1; i <= WSTEPS; i++)
			{
				Vector3 aim = wHand + dw * (double(i) / WSTEPS);
				wGo += ((aim - wWay) * (pull * pull) - (wGo - goes * 0.5) * (2 * damp * pull)) * dt;
				wWay += wGo * dt;
				double q = pull * 1.6;
				wLagGo += (-wLag * (q * q) - (wLagGo - runs * 0.5) * (2 * damp * q)) * dt;
				wLag += (wLagGo - runs) * dt;
			}
			if (wWay.Length() > 0.01) wWay = wWay.Unit(); else wWay = fw;
			wGo -= wWay * (wWay dot wGo);
			// never further off than this
			double most = (9 + 17 * h) * (1 - 0.45 * min(1, wHold)) * min(1.4, much), far = acos(clamp(wWay dot fw, -1, 1));
			if (far > most)
			{
				Vector3 aside = wWay - fw * (wWay dot fw);
				wWay = aside.Length() > 0.001 ? fw * cos(most) + aside.Unit() * sin(most) : fw;
				wGo = goes;
			}
			double reach = (0.6 + 2.4 * h) * min(1.4, much), l = wLag.Length();
			if (l > reach) { wLag *= reach / l; wLagGo = runs; }
		}
		wHand = fw; wFrom = from;
		double x = wWay dot fw, y = wWay dot lf, z = wWay dot up;
		wYaw = atan2(y, x); wPitch = atan2(z, sqrt(x * x + y * y));
		wOff = (wLag dot fw, wLag dot lf, wLag dot up);
	}
	// where the hand has its x, y and z, the gun has these
	clearscope static Vector3, Vector3, Vector3 Leans(double yaw, double pit)
	{
		double a = cos(yaw), b = sin(yaw), c = cos(pit), d = sin(pit);
		return (c * a, c * b, d), (-b, a, 0), (-d * a, -d * b, c);
	}
	// the hand's place and axes (WOSF_At.Bare), and the gun's
	Vector3, Vector3, Vector3, Vector3 Trails(Vector3 at, Vector3 fw, Vector3 lf, Vector3 up)
	{
		Vector3 x, y, z, c = (FIST_X, 0, FIST_Z);
		[x, y, z] = Leans(wYaw, wPitch);
		Vector3 o = c - (x * c.x + y * c.y + z * c.z) + wOff, r = (fw * o.x + lf * o.y + up * o.z) * WOSF_At.CmToMap(PlayerPawn(owner));      // about the fist, not about the controller
		return at + (r.x, r.y, r.z / WOSF_At.PS()), fw * x.x + lf * x.y + up * x.z, fw * y.x + lf * y.y + up * y.z, fw * z.x + lf * z.y + up * z.z;
	}
	// a shot's own two angles off the hand: the engine sends it by the hand, and it has to go where the gun points. up: how far up it is sent for the sights
	double, double ShotOff(double up)
	{
		if (!behind) return 0, up;
		Vector3 x, y, z;
		[x, y, z] = Leans(wYaw, wPitch);
		Vector3 v = x * cos(up) + z * sin(up);
		double a = atan2(v.y, v.x);
		return WOSF_At.LeftHanded(PlayerPawn(owner)) ? -a : a, atan2(v.z, sqrt(v.x * v.x + v.y * v.y));
	}
	// what the engine is told of any layer of it (gun.zs, ModifyBobLayer3D): all that it was, and then this about the fist
	ui Vector3, Vector3 Lags(Vector3 t, Vector3 r, int layer, double f)
	{
		Vector3 sx, sy, sz, o = wOffWas + (wOff - wOffWas) * f;
		[sx, sy, sz] = Leans(wYawWas + (wYaw - wYawWas) * f, wPitchWas + (wPitch - wPitchWas) * f);
		Vector3 cx = (sy.y, sy.z, -sy.x), cy = (sz.y, sz.z, -sz.x), cz = -(sx.y, sx.z, -sx.x);
		Vector3 d = ModifyBobPivotLayer3D(layer, f) - Seen((FIST_X, 0, FIST_Z)), go = cx * d.x + cy * d.y + cz * d.z - d + Off(o);
		Vector3 x = Whirl((1, 0, 0), r), y = Whirl((0, 1, 0), r), z = Whirl((0, 0, 1), r);
		x = cx * x.x + cy * x.y + cz * x.z; y = cx * y.x + cy * y.y + cz * y.z; z = cx * z.x + cy * z.y + cz * z.z;
		return t + (go dot x, go dot y, go dot z), Angles(x, y, z);
	}
}
