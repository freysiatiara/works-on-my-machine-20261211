# STATUS — works-on-my-machine-20261211

Bounty: u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016
Task: one line, at most 200 characters — the excuse after "it works on my machine".
Judge: pairwise, funnier / more specific / more relatable; specific confession
beats generic joke; name the exact thing that differed, the exact hour it
broke, the exact person watching.

## Winning mechanism (named before building)

Named person + one specific local-machine habit that secretly became a
dependency + two beats (confession setup -> kicker that flips it), punch
word last, 90-170 characters. Not a generic cache/timezone joke. Avoids the
mechanisms already on the board (env var / Stripe key / CFO watching /
SKIP_ flag).

## 15 candidates drafted in this session

1. — because my /etc/hosts has pointed prod at localhost since March; Dana found out at 9:04, mid-demo, when the CEO's test order charged my own card.
2. — my machine is the only one where the database password is still the one Priya rotated in prod at 2 a.m. while I was asleep.
3. — because I hardcoded my home IP in the allowlist in June, and it broke the second Marco ran it from the office VPN.
4. — the file only exists because I keep a folder called FINAL_final_v2 on my Desktop, and Jenkins, shockingly, does not.
5. — because my laptop clock is 11 minutes slow, so the token was never expired here; it expired at 9:04 in front of the whole sales team.
6. — I tested with the one user account that's an admin, a beta tester, and my own mom; everyone else got a 403.
7. — because the config on my machine still points at the database I seeded with fake customers, one of whom, Greg, just got the invoice.
8. — my machine has the font, the plugin, and the 47GB cache from 2022; the fresh VM had none of them and a deadline at noon.
9. — because I run it as root, with the firewall off, on a laptop named 'do-not-reboot', and IT just rebooted the server.
10. — the demo data was my own browser history: it worked until Lena shared her screen and searched for literally anything else.
11. — because localhost trusts me: no TLS, no auth, no rate limit; production met me at 3:12 a.m. and asked for ID.
12. — I never committed the migration or the apology; only the code that needed both, at 6 p.m. on a Friday.
13. — because my laptop still has the old API key saved from before Ravi revoked it during the all-hands.
14. — the button works if you click it once, slowly, like I do; our first real user double-clicked and bought the company twice.
15. — because my machine has 64GB of RAM and a fan that sounds like takeoff; the $5 server had 512MB and immediately filed for bankruptcy.

## Pairwise elimination (king-of-the-hill, no /50 panel scores)

- 1 vs 2: 1 wins — /etc/hosts is a more exact, more relatable local-only
  difference than a stale password, and the charged-card kicker lands harder.
- 1 vs 3: 1 wins — home-IP allowlist is specific but has no watcher/hour and
  the kicker is just "it broke".
- 1 vs 4: 1 wins — FINAL_final_v2 is funny but names no person/hour and the
  failure is a missing file, not a confession.
- 1 vs 5: 1 wins — slow-clock/token is closer to a generic timezone joke;
  1's confession is more damning and more specific.
- 1 vs 6: 6 is the funniest single beat (admin/beta/mom), but 1 wins on the
  judge's ordered criteria: exact thing that differed (/etc/hosts -> localhost)
  plus exact hour (9:04) plus exact watcher (Dana, the CEO), where 6 has no
  hour and a thinner mechanism.
- 1 vs 7: 1 wins — Greg-the-fake-customer is a strong kicker, but the seeded
  database mechanism is less universally lived than an /etc/hosts override.
- 1 vs 8: 1 wins — 8 is a list, not a confession; no person, no flip.
- 1 vs 9: 1 wins — root/firewall is relatable but diffuse (three causes);
  1 has one exact cause.
- 1 vs 10: 1 wins — browser-history demo is vivid but the failure mode is
  vague; 1's is mechanically exact.
- 1 vs 11: 1 wins — 11 is a neat aphorism, but aphorism is exactly the
  generic-joke failure mode the brief warns against; 1 confesses.
- 1 vs 12: 1 wins — 12 has hour and kicker but no exact differing thing.
- 1 vs 13: 1 wins — revoked-key is close to the env/key mechanisms already
  on the board; /etc/hosts is fresh.
- 1 vs 14: 1 wins — double-click is named in the brief itself as a stock
  example, so it reads generic next to 1.
- 1 vs 15: 1 wins — RAM contrast is relatable but has no watcher/hour and
  ends on a stock bankruptcy joke.

## Final line

— because my /etc/hosts has pointed prod at localhost since March; Dana found out at 9:04, mid-demo, when the CEO's test order charged my own card.

Local per-dimension note: mechanism = named watcher (Dana/CEO) + exact hour
(9:04) + one secret local dependency (/etc/hosts override since March) +
two-beat flip ending on the punch words "my own card".
