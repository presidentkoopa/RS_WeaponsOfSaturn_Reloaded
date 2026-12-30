// WHAT IS LEFT, SHOWN BY PARTS OF THE GUN ITSELF: lamps that go out, coins that go, figures that change, a hand that turns. Gun(shows=[Show(...)]) (forge2/gun.py).
// Each Show is one model with a frame for each of its states (forge2/gun.py lays the parts that are not there in a point), on a layer of its own that goes where the gun goes, or its slide or
// its magazine. This only picks the frame. Nothing here is a number in the air: those are gun.zs, Signs.
extend class WOSF_Gun
{
	const L_SHOW = 2515; const MOSTSHOWS = 9;                    // behind the sways' 21 (sways.zs), and the other hand's 30 on
	enum EShow { SHOW_SHARE, SHOW_TENS, SHOW_ONES, SHOW_SHOTS }
	int shows, shOf[MOSTSHOWS], shFull[MOSTSHOWS], shFirst[MOSTSHOWS], shStates[MOSTSHOWS], shHost[MOSTSHOWS], shLow[MOSTSHOWS];
	void Showing(int i, int of, int whole, int first, int many, int host, int low)
	{
		if (i >= MOSTSHOWS) return;
		shOf[i] = of; shFull[i] = whole; shFirst[i] = first; shStates[i] = max(1, many); shHost[i] = host; shLow[i] = low;
		shows = max(shows, i + 1);
	}
	// shots it can still make without being loaded, and how many that is at the most (the same count as Signs')
	int, int ShotsLeft(PlayerPawn p)
	{
		int cost = Unit() > 1 ? 1 : max(1, perShot), n, top;
		if (Direct()) { let a = feed ? Ammo(p.FindInventory(feed)) : null; n = feed ? Spare() / (cost > 2 ? cost : 1) : 0; top = max(1, (a ? a.MaxAmount / Unit() : 1) / (cost > 2 ? cost : 1)); }
		else { n = rounds + (works != BREAKS && chamber ? 1 : 0); top = max(1, clipSize); }
		if (Endless()) n = Direct() ? top : max(n, 1);
		return n, top;
	}
	int StateOf(int i, int n, int top)
	{
		int last = shStates[i] - 1, s;
		if (shFull[i] > 0) top = shFull[i];
		if (shOf[i] == SHOW_TENS) s = (max(0, n) / 10) % 10;
		else if (shOf[i] == SHOW_ONES) s = max(0, n) % 10;
		else if (shOf[i] == SHOW_SHOTS) s = n;
		else s = n <= 0 ? 0 : (n * last + top - 1) / max(1, top);        // a share: any shot left keeps the last one there
		// low: what goes next flutters, twice and a rest
		if (n > 0 && n <= shLow[i] && (shOf[i] == SHOW_SHARE || shOf[i] == SHOW_SHOTS)) { int b = level.maptime % 24; if (b < 3 || (b >= 6 && b < 9)) s--; }
		return clamp(s, 0, last);
	}
	virtual clearscope bool PinGone() { return false; }          // its pin is out (others.zs): the next picture, without it
	void ShowLayers(PlayerPawn p, bool on)
	{
		if (shows == 0) return;
		int n, top; [n, top] = ShotsLeft(p);
		for (int i = 0; i < shows; i++)
		{
			Layer(p, L_SHOW + i, "PartSign", on && (shHost[i] != L_MAG || magIn));
			let ps = p.player.FindPSprite(L_SHOW + i + side * 30);
			if (ps && ps.Caller == self) { Name k = code .. "9"; ps.Sprite = GetSpriteIndex(k); ps.Frame = shFirst[i] + StateOf(i, n, top) + (PinGone() ? 1 : 0); }
		}
	}
}
