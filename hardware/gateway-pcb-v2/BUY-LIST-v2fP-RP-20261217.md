# Buy list and cost: gateway carrier v2f-P+RP, FULL ASSEMBLY (2026-12-17)

Board SHA-256 B17D4CB2643C1B6583E1D67B8CAD1929508B021B9FEB6B31470E21FC18DEE388.

Claude and Codex each priced this independently.
- LCSC prices and stock are live (Claude, pulled today).
- DigiKey and other-shop prices are Codex's; some are marked ESTIMATE.
- Everything marked ESTIMATE gets replaced by the real JLC cart total once the cart is built.

**Nothing is bought.**

## 1. JLCPCB: 5 bare PCBs, 2 FULLY assembled (Standard PCBA: surface-mount + through-hole)

Files:
- `out/jlc/gateway_carrier_BOM_JLC_FULL.csv` + `gateway_carrier_CPL_JLC_FULL.csv`: 193 placements, every line has an LCSC number.
- Gerbers: `out/gateway_carrier_v2fP_gerbers_DRAFT.zip`.

| What JLC solders | LCSC | Stock today | Need (2 boards) | Unit | Total |
|---|---|---:|---:|---:|---:|
| All 173 surface-mount parts (see the SMD BOM) | various | all in stock | | | **$85.67** |
| J1 header, Phoenix 1776508 | C480526 | 1,619 | 2 | $1.16 | $2.32 |
| J2 header, Phoenix 1776537 | C480558 | 248 | 2 | $1.39 | $2.77 |
| J4/J7 headers, Phoenix 1776511 | C480529 | 1,889 | 4 | $1.32 | $5.29 |
| K1 relay, TE IM03TS 1-1462037-8 | C5366572 | 310 | 2 | $2.04 | $4.08 |
| SW1–SW5 DIP, CTS 206-2ST | C3313585 | 53 | 10 | $1.89 | $18.87 |
| J3/J6 1x4 headers, Samtec TSW-104-07-G-S (gold) | C3335156 | 785 | 4 | $0.74 | $2.95 |
| Pico sockets, Samtec SSW-120-01-G-S 1x20 (gold, −55..125 °C) | C5930900 | 32 | 8 | $7.43 | $59.43 |
| Pololu sockets, HCTL PM254-1-05-Z-8.5 1x5 | C2897368 | 3,575 | 4 | $0.13 | $0.53 |
| F1/F2 holders, Keystone 3568 | C5249699 | **0** | 4 | $1.00 | $3.98 |
| **Parts subtotal** | | | | | **$185.90** |

| JLC charges | ESTIMATE |
|---|---:|
| 5 PCBs, 180 x 104 mm, 2 layers | $15 |
| Standard PCBA setup + stencil | ~$33 |
| SMT + through-hole soldering (~150 joints/board) | ~$10 |
| Extended-part fees: about 26 unique non-basic parts x $3 | ~$78 |
| Parts (above) | $186 |
| Shipping (UPS DDP) | ~$40 |
| US import duty + fee (your last JLC checkout charged about 35% of goods) | ~$110 |
| **JLC delivered, ESTIMATE** | **~$470** |

**Risks:**
- **Keystone 3568 has 0 stock at LCSC.** JLC must global-source it (DigiKey 36-3568-ND has stock), or you hand-solder the 2 holders (8 joints).
- **MCP2518FD has only 95 in stock**; 10 are needed.
- **CTS DIP has 53 in stock**; 10 are needed.
- **Samtec Pico socket has 32 in stock**; 8 are needed.

## 2. Loose parts JLC can't fit (you plug these in)

| Item | Part | Where | Qty | Unit | Total |
|---|---|---|---:|---:|---:|
| Pico 2 **H** (male headers already soldered) | Raspberry Pi SC1632 | DigiKey 2648-SC1632-ND | 2 | $6.00 | $12.00 |
| 5 V regulator module | Pololu D36V28F5 #3782 (**rationed at Pololu**; solder its 5-pin header yourself, 10 joints) | Pololu / DigiKey | 2 | $31.95 | $63.90 |
| J1 plug | Phoenix 1777989 | LCSC C480522 / DigiKey 277-5710-ND | 1 | $2.36 | $2.36 |
| J2 plug | Phoenix 1778014 | DigiKey 277-5731-ND | 1 | $5.64 | $5.64 |
| J4/J7 plugs | Phoenix 1777992 | DigiKey 277-5712-ND | 2 | $3.43 | $6.86 |
| J3 jumpers | Sullins SPC02SYAN | LCSC C6297395 / DigiKey S9001-ND | 2 | $0.10 | $0.20 |
| 1 A mini-blade fuses (5-pack) | Eaton ATM-1 | Crimp Supply (DigiKey non-stocked) | 1 | $10.20 | $10.20 |
| Pico hold-down standoffs, M2 x 11 mm F/F (measure the stack first) | XHHD 303HZ20011 | LCSC C52976359 | 8 | $0.50 | $4.00 |
| M2 x 4 screws | Essentra 50M020040N004 | DigiKey | 16 | $0.11 | $1.70 |
| **Subtotal** | | | | | **$106.86** |

## 3. Car installation (Codex, from INSTALL-WIRING.md)

| Item | Part | Qty | Total |
|---|---|---:|---:|
| Deutsch DT04-4P + W4P, DT06-4S x2 + W4S x2, size-16 pins x4 and sockets x8 | TE | set | $12.58 |
| Add-a-fuse + 2 A branch fuse | Littelfuse FHM200BP, 0297002.WXNV | 1 | $10.39 |
| Ground ring, TXL wire, heat-shrink, ties | assorted | lot | $16.00 ESTIMATE |
| Enclosure, about 200 x 125 x 50 mm inside, + M3 hardware for H1–H4 | to choose | 1 | $30.00 ESTIMATE |
| **Subtotal** | | | **$68.97** |

**Deutsch crimper:** use one you can borrow if possible. The genuine TE HDT-48-00 is $384 on its own.

## 4. Grand total

| | Full assembly (this plan) | Hand-solder plan (Codex) |
|---|---:|---:|
| JLC delivered | ~$470 | ~$199 + duty |
| Loose / hand-solder parts | $106.86 | $135.84 |
| Installation | $68.97 | $68.97 |
| Other shipping | ~$30 | ~$40 |
| **Total, ESTIMATE** | **~$675** | **~$445 + duty** |

**Where the full-assembly extra comes from:**
- Import duty on the bigger JLC order.
- About 9 more extended-part fees.
- The gold Samtec Pico sockets ($59; generic tin ones would be $3).

**To trim about $80:** use the generic HCTL PM254-1-20-Z-8.5 Pico sockets (C2897383, 680 in stock, $0.36) instead of the Samtec ones.
