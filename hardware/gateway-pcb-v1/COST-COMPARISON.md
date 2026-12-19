# Getting the carrier board made: cost comparison (2026-12-12)

Prices were read from live quote pages, plus two research passes. No accounts, carts or orders. "Parts" means the parts the maker solders on.

You buy these yourself either way (about $75–90): 2 Pololu regulators ($64; the backup one can wait), 2 Pico 2 ($10), screw-terminal plugs, fuses.

## CUSTOM PCB: parts you fit yourself, in carts (2026-12-12, NOT paid)

**DigiKey** board-parts cart (Web ID [removed], saved link https://[cart link removed]). Part numbers are matched to the board footprints.

| Qty | Part | For |
|---|---|---|
| 2 | Pololu 3782 D36V28F5 (marketplace, shipped by Pololu) | U1, U2 |
| 1 | Raspberry Pi Pico 2 H SC1632 | backup Pico |
| 4 | Sullins PPTC201LFBN-RC (1×20 female) | Pico sockets U3, U4 |
| 2 | Sullins PPTC051LFBN-RC (1×5 female) | Pololu sockets |
| 1 | Panasonic TQ2-4.5V | K1 |
| 2 | Keystone 3568 mini blade holder | F1, F2 |
| 1 + 1 | Phoenix 1757242 header + 1757019 plug (2-pin) | J1 |
| 2 + 2 | Phoenix 1757255 + 1757022 (3-pin) | J4, J7 |
| 1 + 1 | Phoenix 1757271 + 1757048 (5-pin) | J2 |
| 5 | CTS 206-2 DIP | SW1–SW4 termination, SW5 6MT |

Cost: $109.44 + tariff $4.21 + USPS $4.99 (FedEx $8.49) = **$118.64–122.14**, plus CA tax and Pololu's small shipping fee.

**Mouser** cart: 3 × Bussmann ATM-1 1 A mini blade fuses (no 1 A mini blade at DigiKey). $15.93 + UPS Ground $8.49 = **$24.42**.

**Custom-PCB total:** JLC $152.41 + DigiKey ≈ $135 with tax and the Pololu fee + Mouser ≈ $26 ≈ **$313**. A box (about 190 × 110 × 60 mm) isn't in a cart yet.

## NO CUSTOM PCB, BEST PARTS: two carts (2026-12-12, NOT paid) — CURRENT

The owner asked for the best part selection every time.

| Cart | What | Price |
|---|---|---|
| **CopperHill** (copperhilltech.com, guest cart) | Waveshare 2-CH **isolated** CAN FD HAT, WS-17075. Two MCP25xxFD channels with MCP2562FD transceivers, 5 kV isolation, SM24CANB TVS, a 2 A fuse, 120 Ω jumpers and a 3.3 V logic jumper; 65 × 56.5 mm. Better and cheaper than 2 × MikroE MCP2518FD Click ($108). | $79.95, **free US shipping** |
| **DigiKey** (Web ID [removed], saved copy: https://[cart link removed]) | Same small parts as below, plus: **Pololu D36V28F5** ($36.21, built-in reverse protection, 3.2 A; marketplace item shipped by Pololu) in place of the D36V6F5, and the bigger **Hammond 1591DSBK** box (150 × 80 × 50) so the CAN board fits | $66.80 + $4.66 tariff + $4.99 USPS or $8.49 FedEx = **$76.45–79.95** |
| **Total** | | **≈ $160–170** with CA sales tax and Pololu's small shipping fee |

- Power the CAN board from the Pololu 5 V through its header pins. Don't use its own 8–26 V terminal: that MP1584 input is not rated for car spikes.
- CopperHill lists the controller as the MCP2517FD (newer Waveshare batches use the MCP2518FD); both use the same driver.
- You'll also need M2.5 standoffs for mounting (not in either cart).

## NO CUSTOM PCB, BARE MINIMUM: DigiKey cart (2026-12-12, guest cart, NOT paid) — superseded by the best-parts carts above

DigiKey cart (Web ID [removed], in Chrome) holds everything except the 2 CAN boards:
- Pololu D36V6F5 $6.95 (DigiKey marketplace, shipped by Pololu, separate small fee)
- TQ2-4.5V relay; 2N3904 ×2; 1N4148 ×5
- 1N5819 ×4: the 1N5817 is discontinued; the 40 V 1N5819 also does the reverse-polarity job in front of the regulator
- SMCJ24A; 680 Ω, 2.2k and 1k resistors ×10 each; green LED ×2
- 40-pin header + 2 jumpers (FORCE BYPASS)
- DigiKey solderable breadboard (the Adafruit 1609 was out of stock)
- Hammond 1591CSBK box; ATO inline fuse holder + 2 × 1 A fuses

| | |
|---|---|
| Subtotal | $35.03 |
| Tariff estimate | $4.66 |
| FedEx/UPS Ground | $8.49 (USPS Ground Advantage $4.99) |
| **DigiKey total** | **$44.68–48.18** + CA sales tax + Pololu's small shipping fee |
| + 2 CAN boards | Adafruit PiCowbell (MCP2515) $12.50 each in the same cart, or AliExpress MCP2518FD modules ~$13 each with free shipping (needs an AliExpress account; 2–3 weeks) |
| **Whole box** | **≈ $80–85 delivered** |

Possible cut: the fuse holder line is $10 with tariff; an auto-parts store sells one for about $4–5.

## NO CUSTOM PCB: ready-made modules on perfboard (2026-12-12 estimate)

One Pico (the one you already have), no backup. Uses the GATEWAY-PLAN / PARTS-LIST-one-Pico wiring.

| Same on every route | About |
|---|---|
| Pololu D36V28F5 5 V regulator | $32 |
| TQ2-4.5V relay, 2N3904, 1N4148, 1N5817, SMCJ24A, resistors, LED, switch | $10–12 |
| Inline fuse holder + fuses, perfboard, ABS box with gland | $20 |
| Wire, splices, heat-shrink, ring terminal, headers | $15–20 |
| Distributor shipping | $7–10 |
| **Subtotal** | **≈ $85–95** |

| CAN boards (2 needed) | Each | **Total for the box** | Notes |
|---|---|---|---|
| Adafruit PiCowbell CAN (MCP2515) | $12.50 | **≈ $110–120** | Cheapest, but the review flagged the MCP2515 as maybe too slow for two-way forwarding |
| Generic AliExpress MCP2518FD modules | $2–10 | ≈ $95–110 | Unknown quality, 2–4 weeks shipping |
| Soldered MCP2518FD breakout | €18 (~$20) | **≈ $130–145** | Same chip as the carrier board, so firmware carries over |
| Waveshare 2-CH isolated CAN FD HAT (one board, both channels) | $55–80 | ≈ $145–175 | Isolated and protected; made for a Pi header, so jumper-wired to the Pico |

Adding the backup Pico later costs about $45–60 more (Pico, a third CAN board, a regulator, fuse, TVS).

Against the custom board: JLC $152 + parts you'd buy anyway (2 Pololus, 2 Picos, terminals, fuses ≈ $75–90) + wiring ≈ **$250–270**, with backup and 4 CAN channels built in.

## REAL DELIVERED PRICES, new board (2026-12-12, live pages, nothing paid)

| Maker | Boards assembled | Price shown | Also add | Real delivered |
|---|---|---|---|---|
| **JLCPCB** (in cart, at checkout) | 2, every SMD part incl. CAN chips | **$152.41 at checkout**: $80.14 order + $39.78 UPS Express Saver DDP + $28.05 US duty + $4.44 disbursement fee | nothing; coupons go on in the payment step | **$152.41** or less |
| PCBWay (quote page, not carted) | 1 or 2 | $135.55: boards $47.55 + assembly $88 + DHL $28.95, minus the $28.95 shipping discount. The $29 promo no longer appeared. | parts after their review (about $25–35 a board) + US duty, not included | about $190–260 |
| NextPCB (quote page, not carted) | 2 | $208.19: boards $19.99 + parts $73.96 + SMT $114.24 (after a $200 promo) | shipping + US duty | about $250+ |

JLC's Global Standard Direct Line (8–10 days) was greyed out for this order, so UPS DDP is the shipping. **JLC is the cheapest real price and includes duty.**

## JLCPCB RE-QUOTE with the MCP2518FD + TJA1051T/3 board (2026-12-12, signed in, NOT carted)
All 28 BOM lines were matched and confirmed: **no stock shortage, every SMD part placed on both boards, CAN chips included**. The placement preview showed every part on its footprint.

| Item | Price |
|---|---|
| Boards (5, LeadFree HASL, 24 h) | $14.60 |
| Economic assembly of **2 boards**, **complete** | $65.54 |
| — setup | $8.24 |
| — stencil | $1.55 |
| — parts (28 lines) | $25.83 |
| — extended-part fees | $27.81 |
| — SMT | $1.25 |
| — nitrogen reflow | $0.86 |
| **Total before shipping** | **$80.14** |
| Weight | 1.14 kg |
| Shipping (UPS DDP, duty included) | about $30–36 (estimate) |
| New-user coupons, about $20 (not confirmed) | **≈ $90–96 delivered** |

You still solder the through-hole parts (sockets, terminals, relay, DIP switches, fuse holders) and plug in the Picos and Pololus.

**Possible saving:** the extended-part fees ($27.81, about $3.09 per part type) are the biggest line. Swapping some parts for JLC "basic" equivalents would cut that, at the cost of small value or package changes.

> **NOTE (later 2026-12-12):** the board changed to MCP2518FD + TJA1051T/3, which have plenty of stock. The quotes below used the old MCP251863 files and need redoing.
> - The parts cost should drop a little: about $1.94 per channel instead of $3.13.
> - JLCPCB can now place every CAN part on both boards, so it no longer leaves the CAN chips off.
> - The PCBWay cart item with the **old** files was **removed** on 2026-12-12 (owner OK). The PCBWay cart is empty.

## LIVE QUOTES WITH FILES (2026-12-12, signed in, nothing in a cart)

**NextPCB**, 1 assembled board, surface-mount only (117 parts; all 27 BOM lines matched):

| Item | Price |
|---|---|
| Boards (5) | $37.26 |
| Parts | $34.95 (MCP251863T-E/SSVAO $3.42 each, 4–7 day lead; everything else in stock) |
| Assembly | $50.00 after promo (list $211.03: setup $50, material $20, assembly $97.26, operation fee $43.77) |
| **Total before shipping and duty** | **$122.21** |
| Production time | 14–27 working days |

**JLCPCB, signed in, exact quote with files (2026-12-12; NOT saved to cart):**

| Item | Price |
|---|---|
| Boards (5, LeadFree HASL, 24 h) | $14.60 |
| Economic assembly of **2 boards** (their minimum) | $43.56 |
| — setup | $8.24 |
| — stencil | $1.55 |
| — parts (26 lines) | $10.33 |
| — extended-part fees | $21.63 |
| — SMT | $0.95 |
| — nitrogen reflow | $0.86 |
| **Total before shipping** | **$58.16** |
| Weight | 1.14 kg |
| Shipping (UPS DDP, duty included) | about $30–36 (estimate from earlier weight-based quotes) |

- **CAN chips NOT included:** JLC has 4 MCP251863T-E/SSVAO, and 2 boards need 8. They were set to "do not place".
  - You solder U10–U13 yourself, buying 4 per board.
  - Or pre-order more at JLC first and re-quote.
- **BOM fix found on the way:** JLC flags duplicate lines that point to the same part. The 10 µF lines and the LED lines are now merged in `out/jlc/gateway_carrier_BOM_JLC_SMD.csv`.
- **New-user coupons** (about $10 SMT and $10 shipping) should apply at checkout. Not checked.

**PCBWay, signed in, in the cart and NOT paid (2026-12-12):**

| Item | Price |
|---|---|
| Boards (5, 24 h build, lead-free HASL) | $47.55 |
| Assembly of 1 board | $29 (list $283.24) |
| DHL | $28.95, discounted to $0 |
| **Cart total before parts and duty** | **$76.55** |

Files uploaded to the cart item: Gerbers, MPN BOM, SMD centroid, and an assembly-notes txt (SMD only, no substitutes for MCP251863T-E/SSVAO or the ABM8G crystal, DNP list). Status: "Subject to audit". PCBWay adds the parts price after its review (usually 1–2 days). Account: [email removed].

Earlier quote without an account (form figures: 33 unique parts, 117 SMD parts, no through-hole):

| Item | Price |
|---|---|
| Assembly | **$29** (list $303.02) |
| DHL to the US | $28.95, discounted to **$0** |
| Boards (5) | ~$47.55 (earlier live quote) |
| Parts | not priced until files are reviewed (estimate ~$30–35, like NextPCB's $34.95) |
| **Estimated total before duty** | **~$105–115** |
| Production time | 24 h board + 3–5 days assembly |

Both quotes leave out the through-hole parts (hand-solder them) and the parts you buy yourself (Picos, Pololus).

## The options, cheapest first (earlier research)

| Route | Boards assembled | Boards + assembly + shipping + duty | Maker's parts | Speed | Confidence |
|---|---|---|---|---|---|
| **DIY**: JLCPCB bare boards, you solder | 0 (you build 1) | $14.60 + $14.18 Direct Line shipping (orders ≤ $59; duty status unclear) ≈ **$29**. Add the $7 stencil for ≈ $40–50 | you buy all ~$130–145 from DigiKey/Mouser | ~2 weeks Direct Line; ~1 week UPS ($25) | High (live quote) |
| **NextPCB**, $200 assembly credit | 1 | ≈ **$40–65**: board $17–37, assembly $0 if the credit covers it, shipping ~$9, plus duty | they source them; ~$25 SMD | ~7 business days if parts are stocked, ~20 if not | **Low**: needs file upload and a project review |
| **PCBWay**, $29 assembly promo | **1** | $47.55 board + $29 assembly + $0 shipping (assembly freight discount) + ~$27 duty ≈ **$103** ($98 with the $5 coupon) | they must supply all parts; ~$25 SMD incl. CAN chips | 24 h board + 3–5 days assembly + DHL | Medium-high (live quote page; promo rules from their Oct 2026 blog) |
| **JLCPCB** Economic assembly | **2** (their minimum) | $54.53 + $19.09 tariff + $25.08 UPS DDP ≈ **$99**; ≈ $69–89 with coupons and the JLCONE app | ~$20 per board; CAN chips pre-ordered ($9.62 for 3) or use the 4 VAO in stock | 2 days board + 1–3 days assembly + UPS 2–4 days | Medium (published fees; live assembly quote needs an account) |
| Elecrow | 1 | ≈ $210 | they source them | ~3 weeks | High (live quote), but expensive |
| US makers (MacroFab, AdvancedPCB, Sierra) | 1 | several hundred dollars (estimate) | | fast, no China tariff | Low (quote only) |

**Through-hole parts** (sockets, terminals, relay, DIP switches, fuse holders): about 150 joints per board.
- That is over PCBWay's 100-joint promo limit, and JLCPCB charges extra for it. Hand-solder these yourself on every route; they're easy.

## Pick
- **Cheapest overall:** DIY with JLCPCB bare boards, about $29–50 in boards and shipping plus parts.
- **Cheapest with the hard soldering done for you (verified):** **PCBWay's $29 assembly promo**, about **$100 for one board** with every surface-mount part on it, including the four CAN chips. Then $25-ish for their parts, and you add the through-hole parts.
- **Worth a try first:** NextPCB's assembly credit could make it about $40–65. Only an upload quote and their review will tell.

## Ways to cut the price (all routes)
1. **Hand-solder the through-hole parts.** That keeps PCBWay inside the $29 promo (otherwise about $346) and saves $25–34 at JLCPCB.
2. **Use the JLCONE desktop app** for JLCPCB: boards from $11.10–12.60 instead of $13.10–14.60, a random $1–20 off each order, and a coupon pack.
3. **New-user coupons:**
   - JLCPCB: $123 pack, including $10 SMT and $10 shipping coupons.
   - PCBWay: $5.
   - NextPCB: $20 off the board, $10 off shipping, up to $200 off assembly.
4. **Shipping:**
   - JLCPCB Direct Line costs $14.18 instead of UPS $25.08 on orders of $59 or less.
   - PCBWay assembly orders get up to $30 off freight.
5. **Leave the backup side for later:** F2, the second Pololu and the backup Pico. That saves about $37 now, and the plan keeps the backup out until it's proven anyway.
6. **Prefer JLCPCB Basic parts** at JLCPCB; each "extended" part costs about $3–4 after tariff. Swapping 10µF X7R for X5R and similar saves up to about $40.

## Supply warnings
- **DECIDED 2026-12-12:** the board now uses **MCP251863T-E/SSVAO** (automotive grade, same chip and pins). JLC/LCSC had 4 in stock (C5226886, about $3.13), which is enough for **one** board.
  - With JLCPCB's 2-board assembly minimum, the second board would need 4 more: pre-order, or fit them yourself.
  - At PCBWay or NextPCB, assembling 1 board avoids the problem.
- **CAN chip, plain MCP251863T-E/SS (no longer used):**
  - 0 stock at JLC/LCSC; about 4–6 weeks at DigiKey/Mouser (unconfirmed).
  - JLC sells it on pre-order (minimum 3, $9.62). JLC has 4 of the automotive version (MCP251863T-E/SSVAO, same chip and package).
  - **Order early.**
- **Relay TQ2-4.5V:** JLC has only 2 (minimum buy 3). The TQ2-**5V** has plenty, but its coil would sit at about 96 % of rated voltage on our 5 V drive. Keep the 4.5 V part from Newark; a 5 V-coil substitute needs checking.
- **Keystone 3568 fuse holder:** not stocked at JLC. Buy it from DigiKey/Mouser, or check a substitute's footprint before using it.
- **Phoenix 2-pin and 5-pin terminals:** not at JLC. Buy them from DigiKey/Mouser (generic 5.08 mm parts need a footprint check).

## Tariffs
- JLCPCB collects US duty up front when you ship DDP: 35 % for boards and assembly, 90 % for stencils. Rates changed several times in 2026.
- PCBWay's calculator says duties are not included.
