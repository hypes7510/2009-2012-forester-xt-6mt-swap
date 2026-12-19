# Car laptop: one-button Linux install (RETIRED 2026-12-12)

> **RETIRED: don't use `usb\autoinstall.yaml`.** The owner cancelled erasing E:. The SanDisk keeps the original car Windows, which must stay bootable. The autoinstall wipes the whole SanDisk.
> - On 2026-12-12 at 03:46 the CARBOX guard stopped it, and nothing was written. It stopped only because the size check was 2,612,736 bytes off: the real size is 480,103,981,056 bytes.
> - **Never fix the size and retry.** The local copy now always stops at its first early-command. The copy on the laptop's U: is unchanged: renaming it to `.DISABLED` is the owner's call.
> - New plan: keep both Windows and add Ubuntu in space shrunk from the SanDisk. Option A: image, mbr2gpt, shrink, then a manual install with its own ESP. Option B: legacy/CSM. **The owner chose Option A** (desktop main's notes, 2026-12-12) and OK'd renaming U:\autoinstall.yaml to .DISABLED. The laptop chats carry it out.
> - Don't reuse `carbox-firstboot.sh` as it is: it formats partition 3 as NTFS, and on a shrunk SanDisk partition 3 is WinRE. `talk-to-claude.sh`/`.desktop` can be reused.
> - Current state for all car chats: Drive "SHARED-STATUS (all car chats read + update this).md".

## What you get
- The laptop starts with a menu: **Ubuntu** or **Windows**. It remembers the last one you picked.
- Ubuntu goes on the **SanDisk SSD** (the second drive, the old "<user2>" Windows). **Your main Windows on the Intel drive is never touched.**
- A **SHARED** drive that both Ubuntu and Windows can see. The car files live there.
- On every login, a **"Talk to Claude"** window opens. Claude starts with Remote Control on, so you can also talk to it from your phone. From there we set everything else up together: CAN, RomRaider, TunerStudio, MegaLogViewer, Steam.

## Before (done once, with Claude's help)
1. Copy anything you want to keep off the SanDisk (E:, "<user2>"). **The install erases that drive.**
2. A backup image of the laptop.
3. In Windows: turn **Fast Startup OFF**. Otherwise the shared drive can get damaged.
4. A USB stick, 16 GB or bigger. It gets erased too.

## Your steps
1. Plug the USB stick into the laptop. Restart, and keep tapping **Esc** (or F8) until the boot menu shows. Pick the **USB stick**.
2. The installer asks once whether to continue with the automatic install. Press **Yes**.
3. Type your name and a password: the only typing.
4. Wait. When it says done, pull out the USB stick and restart.
5. Pick **Ubuntu** in the menu and log in.
6. Click the **top-right corner** → Wi-Fi → your network.
7. The "Talk to Claude" window does the rest: 5–20 min of setup the first time. Then **sign in** to your Claude account with the link it shows, and you're talking to me.

## What's in this folder
| File | What it does |
|---|---|
| `usb\autoinstall.yaml` | The answers to the installer: which drive, the layout, the boot menu |
| `usb\carbox\carbox-firstboot.sh` | Runs once after install: updates, CAN tools, Java, the SHARED drive |
| `usb\carbox\talk-to-claude.sh` / `.desktop` | The "Talk to Claude" window and desktop icon |

## Layout of the SanDisk (480 GB)
| Part | Size | For |
|---|---|---|
| 1 | 1 GB | Ubuntu's boot files |
| 2 | 150 GB | Ubuntu and its programs |
| 3 | ~295 GB | SHARED (NTFS): Windows sees it as a normal drive |

## Owner's decision (2026-12-12)
- **No USB stick:** the installer goes on an 8 GB section shrunk from C: on the NVMe, and is removed afterwards.
- **No VM test:** "we just try it. If there's an issue, we can retry". The SanDisk is wiped anyway.
- The laptop chat starts now. The owner confirms each step with it.
- This replaces "USB stick only" and "after the bench" below.

## Rules from the laptop fork's review (2026-12-12)
- **Order:** do the Windows gateway bench test (~Dec 14) and finish the Windows tuning FIRST. Install Linux after that, so the two changes don't mix.
- **USB stick only.** The no-stick idea (an installer partition on the SanDisk) is dropped: the install wipes that drive.
- **Before the wipe:** compare file counts, total bytes and a sample of hashes between E: and its copies on the NVMe. Then the owner says yes.
- **The backup image goes to an EXTERNAL disk**, never the SanDisk.
- **BitLocker / Device Encryption:** check the real status (admin). If it's on, save the recovery key OFF the laptop before changing the boot order.
- **The NVMe's boot partition must not change:** take a read-only file listing of the NVMe EFI partition before and after the install, and compare.
- **Keep the "Continue with autoinstall?" question** (no `autoinstall` boot option), so a stick left plugged in can't wipe anything by itself.
- **Clock:** Linux is set to local-time RTC like Windows, so log times don't jump between the two.
- **SHARED is for transfer only.** Master copies of logs stay on Linux's own drive (`~/car`) or the Windows NVMe. Check Fast Startup is still off after big Windows updates.
- **Stays on Windows until proven on Linux:** EcuFlash (always), and RomRaider K-line logging with the Tactrix (Linux drivers are community-made; bench-test them first).
- **Gateway on Linux** (SocketCAN, can-gw) is a rewrite of gateway.py, not a port. It needs its own review and its own 10-min bench before the car. The Windows version is used meanwhile.
- **Downloads** (Ubuntu ISO, Claude Code, Java, Steam, tools): the owner OKs each one at the time.

## Still to do before it's used
- [x] Locked to the SanDisk: serial [disk serial removed], exactly 480,101,368,320 bytes, never NVMe. Otherwise it stops before writing anything.
- [ ] Test the whole USB in a virtual machine first, with a test copy that targets the virtual disk.
- [ ] Erase the "<user2>" Windows on the SanDisk. Owner (2026-12-12): a chat on the laptop already copied what it could to the NVMe, and the owner will wipe it at the laptop with Claude connected. First, a read-only check that the copies are really on the NVMe.
- [ ] Owner OK: download the Ubuntu 26.04.1 Desktop ISO (~6 GB, from ubuntu.com) and the USB-writing tool.
- [ ] Build the USB stick.

Flashing the ECU stays in Windows with EcuFlash.
