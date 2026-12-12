# dog-v6-makefun

[![Bounty](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/competitions/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde) [![Rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-v6-makefun/rank.svg)](https://make.fun/competitions/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde) [![Reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-v6-makefun/reward.svg)](https://make.fun/competitions/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

Entry for the make.fun bounty "Your Dog's One-Line Yelp Review of Living With You": one line, 1-199 characters, a Yelp-style review of living with its owner from the dog's point of view.

The line: the owner stepped on the dog's paw on Tuesday, the dog limped until Sunday while being carried to the sofa amid daily apologies, the paw had healed on Wednesday, and the reviewer would limp again. The standing v5 line (dinner weighed to the gram, fries eaten in the parked car) ranked 980/3906 in round 5 with only the top 5 places paid, and it was the third food-adjacent shape in a row, so this challenger drops food and owner hypocrisy entirely for a feigned-limp timeline pinned to three named days. It beat v5 on a dev set scored per the kit criteria (44 vs 40 of 50) and on held-out pairwise legs under reversed criteria against both v5 and the earlier v4 gate line.

`main.py` writes the line to `/output/entry.txt` (or `ENTRY_OUT`) and verifies the written bytes match the gated line exactly.
