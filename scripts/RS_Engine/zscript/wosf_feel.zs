// THE WEIGHT OF WHAT HIS HAND PULLS, and what the controller says of it. His words, 2026-12-28, of "a slide with some weight to it, good sounds and buzzes": "this, i hadn't considered this"; "build the slide feel trial on the beretta and
// riot shotgun". No new step for him: the same pull, and it feels like the gun it is. A slide went with the hand as if it weighed nothing, and every gun of every set buzzed the same.
// pullHeft: 0 as it was (every gun that does not ask for it), 0.15 a pistol, 0.3 a rifle's handle, 0.45 barrels that break open, 0.55 a pump gun: Gun(pull=) in the set. Settings: Slide Weight (feel): 0 off, 1, 2 strong
// WHAT IT MUST NOT DO is lose him a quick pull. So the pull is his HAND's: once that has gone far enough the slide owes the rest, and goes back as far as the hand has been though that is on its way home or has let go
// (As far as the hand, and no further: sent to the end at once it leapt ahead of a slow hand for a tic, 1.6 cm on a pistol, 6 on a saw's cord. The trial's two guns did, 2.15 trial)
// The same for a pump's way home (pushOwed): a hand that was forward for one tic has shut it. All of it reckoned without a game: tests/slide_sums.py
extend class WOSF_Gun
{
	double pullHeft; bool pullOwed, pushOwed; double pullFar, behindMost;                 // behindMost: how far it has been behind the hand in this pull, cm (for the test)
	double Felt()
	{
		if (pullHeft <= 0 || !owner) return 0;
		int o = WOSF_At.Opt(PlayerPawn(owner), "feel", 1); return o <= 0 ? 0 : o > 1 ? min(0.85, pullHeft * 1.6) : pullHeft;
	}
	// where the slide or pump is this tic, from where the hand would have it. enough: how far is a pull
	double Heavy(PlayerPawn p, double want, double enough)
	{
		double h = Felt(); if (h <= 0) { pullOwed = false; pushOwed = false; return want; }
		if (rack == 0 && !pulled) behindMost = 0;
		if (pulled) pullOwed = false; else if (want > enough) { pullFar = pullOwed ? max(pullFar, want) : want; pullOwed = true; }
		if (!pulled && !pullOwed) pushOwed = false; else if (works == PUMP && want < rackCm * 0.25) pushOwed = true;      // (also while the way back is still owed: a hand that was home for one tic)
		double to = pullOwed ? pullFar : pushOwed ? 0 : want;
		if (rack == 0 && to < 0.2 + 0.9 * h) return 0;           // it breaks loose
		double far = 0.4 + 3.0 * h, r = to + (rack - to) * min(0.6, h * 0.85);
		r = clamp(abs(r - to) < 0.15 ? to : r, max(0, to - far), min(rackCm, to + far));
		if (!pullOwed && !pushOwed) behindMost = max(behindMost, abs(r - want));
		double step = 1.0 + 1.3 * h; int side1 = 1 - side;
		if (int(r / step) != int(rack / step)) WOSF_At.Buzz(p, side1, 0.10 + 0.25 * h, 1);                     // it runs over its rails
		if (r >= rackCm - 0.05 && rack < rackCm - 0.05) { WOSF_At.Buzz(p, side1, 0.30 + 0.95 * h, 2 + int(h * 5)); WOSF_At.Buzz(p, side, 0.10 + 0.55 * h, 2); }      // and against its stop: both hands know
		return r;
	}
	// the hand let go, or slid off, when the pull was already done and the slide not yet back
	void LetFinish(PlayerPawn p)
	{
		if (!pullOwed) return;
		pullOwed = false; if (pulled || racking) return;
		rack = max(rack, rackCm * 0.6); pulled = true; Say(p, "rack"); Thump(p, side, 0.6, 3); Eject(p);
	}
	// RIDDEN HOME: a hand that stays on a slide or a handle all the way back has shut it. The kit fed the round only as the hand let go of it on the way, and a slide led home by the hand stayed empty (read, 2026-12-28).
	// Only on a gun with weight, whatever the setting says: every other gun is as it was
	void Ridden(PlayerPawn p)
	{
		if (pullHeft <= 0 || !racking || !pulled || works == PUMP || works == BREAKS || acts != ACT_PUMP || rack > 0.05) return;
		rack = 0; pulled = false; locked = false; Feed1(); Say(p, "close", 0.9); Thump(p, side, 0.5, 2); Thump(p, 1 - side, 0.5, 2);
	}
	// taken again while it is still on its way home from a pull: that pull counts, and is not to be done over (with weight it is on its way a tic longer)
	bool Goes() { return pullHeft > 0 && rack > 0; }
	// how far back the hand on the part is drawn. A pistol's slide that stands open is back already, and the hand lay on the air in front of it until it had pulled as far
	clearscope double HandAlong(double ra, double bo) { return pullHeft > 0 && works == SLIDE && boltCm > 0 ? max(ra, bo / boltCm * rackCm) : ra; }
	// BARRELS THAT DROP OPEN: every tic as far as the last (a quarter), or slowly at first and then with all their weight. Opened by a pull they are a third of the way already, and take no longer than they did
	double Falls() { double h = Felt(); return h <= 0 ? rackCm / 4 : rackCm * max(0.06, 0.25 - 0.33 * h) + rack * 0.78 * h; }
	double Springs() { double h = Felt(); return h <= 0 ? SPRING : SPRING * clamp(1.25 - 1.2 * h, 0.5, 1.3); }      // a pistol's snaps home, a heavy one takes its time
	// a knock of the works, as hard as the gun is heavy
	void Thump(PlayerPawn p, int hand, double amp, int tics)
	{
		double h = Felt(); if (h <= 0) { WOSF_At.Buzz(p, hand, amp, tics); return; }
		WOSF_At.Buzz(p, hand, min(1.3, amp * (0.55 + 1.1 * h)), max(1, tics - 1 + int(h * 4)));
	}
}
