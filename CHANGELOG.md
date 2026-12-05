# Changelog: FCAC 1.0.7 → PAPro 1.1.9

FCAC is now **PAPro**. Fenix A320 still gets its PAs by file swap; other aircraft (PMDG and more) now get in-app playback.

## 1.1.9
### New
- **Drag to pan the IFE map.** Left-click and drag (or swipe) now pans the map: drag up and the map moves down, drag left and it moves right. Right-click and drag turns and tilts the view.
- **Overview fits the route.** The Overview button zooms in as far as it can while keeping the whole route in view, clear of the info card, and turns the map so the route runs along the screen when that lets it get closer.
- **IFE map heading fixed.** The plane and the map turn to the aircraft's real heading. The sim reports it in radians and PAPro was reading it as degrees (a westbound flight showed 5 degrees). The runway-exit check for the After Landing PA uses the corrected heading too.
- **IFEPro loading screen.** While the IFE screen loads it shows an IFEPro "Loading..." screen over a slowly zooming view of the Earth, then fades into the map.
- **Safety briefing on engine start.** The safety briefing also starts when the first engine is started, if the aircraft has not moved yet (engines started on the stand, no pushback).
- **One build at startup.** With MSFS running, PAPro waits until it knows the aircraft before building the announcements, instead of building them twice.
- **No pop-up when announcements are applied.** The Windows notification "your announcements are in place" is gone; the Dashboard still shows the green flight card.
- **No seatbelts-off PA on the way down.** A seatbelt sign switched off during the descent no longer plays the seatbelts-off announcement.
- **Landing calls in order.** The descent PA plays when the seatbelt sign comes on. "Take your seats" follows five minutes later, "cabin secure" ten seconds after that, then the lights dim ten seconds later (only at night and twilight (sun at or below the horizon)). Applies where PAPro plays the announcements itself.
- **FSS E-Jets notice.** When an FSS E-Jet loads, PAPro recommends setting the aircraft's Passenger Announcements and Cabin Music to OFF so you don't hear them twice.
- **Log tab.** The log has its own tab and updates live inside PAPro (no Notepad). **Send diagnostics** uploads a report (version, settings with secrets hidden, what the sim reports, the end of the log) to the community service and copies its private link; the report is kept for 7 days. If the upload fails, the report itself is copied. It is also saved as diagnostics.txt.
- **Aircraft chip colours.** The Dashboard aircraft chip is green for aircraft PAPro is programmed for (Fenix A320, FSLabs A32X, PMDG 737, iFly 737 MAX, FlyByWire A32NX, FSS E-Jets, iniBuilds A350/A380) and yellow, marked untested, for any other.
- **No cabin-lights-dim PA in daylight.** The dim lights announcements (before takeoff and before landing) now play only when it is properly dark (the sun more than 6 degrees below the horizon), judged by the sun's height at the aircraft's position and the sim's time.
- **Esc leaves the IFE.** Pressing Esc on the IFE tab, including while an announcement is playing, returns to the Dashboard.
- **IFE map polish.** New, smaller aircraft models with realistic proportions, land colours and texture by region, a day and night side with city lights, and airport names without ICAO codes.
- **IFE arrival screen.** Once you have landed and are parked, the IFE shows "Welcome to" the destination city over a photo of the city, with the local time and a Home button.
- **Silent cabin secure report per aircraft.** In Pack Studio, the two cabin secure reports have a Silent on… button: pick the aircraft types (for example ones that show it on the ECAM or with a slider) and nothing is announced on them.
- **Sharper IFE map.** Coastlines and country borders are drawn from much more detailed data, with extra fine detail redrawn wherever you zoom in. Place names now stay put while you pan and zoom, and they no longer vanish when zoomed right in.
- **Refresh gets the latest SimBrief plan.** The Dashboard's Refresh button now asks SimBrief again before it rebuilds the announcements.
- **IFE tab.** A full-window seatback-style 3D map shows your flight live: an aircraft model matching the one in the sim, your route, and nearby cities, airports and landmarks. Right-drag pans, left-drag turns and tilts, the wheel zooms, and double-click returns to the Map view; Overview shows the whole route. Two pages (flight times and distance; speed, altitude, outside temperature and heading) switch automatically, and an "Announcement in progress" screen covers the map while a PA plays. The Home button returns to the Dashboard. The screen sits in a seatback TV surround with brightness and power buttons, and shows a "Welcome on board" screen (flight number, route, estimated flight time) when MSFS is not connected. With no sim connection it shows a "Welcome on board" screen with the flight number, route and estimated flight time from your SimBrief plan.
- **What's new window.** The first time you open PAPro after an update, it shows what changed in that version.
- **Upload menu in Pack Studio.** Upload now has a drop-down: *Upload with SFX* (as before) or *Upload without SFX*, which keeps the cabin sound effect off a prerecorded announcement or safety video track. The choice is remembered for that clip.
- **iniBuilds A350 / A380:** the first time you load one, PAPro suggests muting the aircraft's own cabin announcements and letting PAPro play the PAs, to avoid double playback.
- The iniBuilds A350 and A380 seat belt switch is now read, so the Dashboard sign and the seat belt PAs follow it.

### Fixes
- PAPro no longer starts a PA while MSFS is still on the flight planner, world map or hangar screens: it waits until a flight is actually loaded.
- PAs from a previously used airline (boarding music, the safety demo, any announcement the new pack doesn't have) no longer play with the current airline's pack: PAPro starts from a clean playback folder for every flight.
- **Doors to automatic (arm doors) timing.** It now plays 8 seconds after Boarding complete once every door is shut and the beacon is on (or the parking brake is released, when the aircraft has no beacon reading).
- **Cruise phase** is no longer triggered by levelling off at a low altitude (for example 6,000 ft): when the SimBrief plan has a cruise altitude, "level for 5 minutes" only counts within 4,000 ft of it.

## 1.1.8
### New
- **Aircraft versions (plane icon) on every announcement line** in Pack Studio, so any PA can have a take for particular aircraft types.
- **Unrecorded only** filter for Airports in Pack Studio.
- **Flight complete** phase when parked and shut down after the flight.
- **Descent started PA timing** for aircraft PAPro plays for: with a readable seat belt sign it plays when the sign goes ON (at 10,000 ft AGL at the latest); with no readable sign it plays through 18,000 ft AGL.
- Boarding welcome rows renamed "Welcome, morning / afternoon / evening".

### Fixes
- Reloading on the ground with both engines running at the departure airport now shows Taxi out (near the destination: Taxi in).
- The phase now works out correctly on FSLabs and Fenix when PAPro is opened part way through a flight (it stayed on Preflight).
- Taxi out is recognised after a pushback at 2 kt forward, not only 5 kt. Phase changes are now written to the log.
- Time of day for greetings now follows the sim's local time, not the PC clock.
- PAPro asks which airport recording to use once per flight, not on every apply.

## 1.1.7
### New
- **Pack Studio: Duplicate.** Makes a copy of a pack (recordings and details) with "Copy" added to the character name, and opens it.

### Fixes
- **FSS E-Jets (E170/E190):** the seat belt and beacon switches were read wrongly (they report 0 / 1), so the seat belt sign stayed dark and Boarding complete, Arm doors and the safety briefing never played.

## 1.1.6
### New
- **Pack updates on the Dashboard.** When an installed pack has an update (catalog or Community), a banner with an Update button appears at the top. Updating also applies your flight with the new pack.
- **Release.bat.** One click builds the installer, creates the GitHub release and publishes catalog.json.

### FSLabs
- **Early landing PA.** The After Landing PA is also built on short final (500 ft) with the sim's real local time, then again after landing.

### Aircraft
- **FSS E-Jets (E170/E190):** the beacon is read from the aircraft, so Boarding complete works.

### Dashboard
- The no smoking sign is removed. The seat belt sign stays.

### Fixes
- Pack Studio: exporting a single sound works in PAPro's own window (downloads were blocked).

## 1.1.5
### Fixes
- **Install / Update buttons greyed out.** A flight in progress could leave PAPro's update lock held, so pack Install and Update stayed greyed out until you restarted PAPro.
- **Pack Studio: airline name reverted to the code.** Reopening a pack from your library now keeps the airline name it was saved with.
- **Pack Studio: exporting a single sound did nothing** in PAPro's own window. File downloads are now allowed.

### Aircraft
- **FSS E-Jets (E170/E190):** the seat belt sign and the beacon are now read from the aircraft, so the turbulence PA and Boarding complete work.

### Dashboard
- The seat belt and no smoking signs are half the size and sit under the Active switch and Settings cog.

## 1.1.4
### FSLabs A32X
- **Works with FSLabs.** PAPro detects the FSLabs A319/A320/A321 and swaps its PAs into the aircraft's own airline pack (FSLabs decides when each one plays). The airline pack is chosen from the livery loaded in the sim.
- **Safety briefing intro** goes into the folder of the aircraft type you are flying (A319, A320, A321, and the neo variants).
- **Boarding music, descent, turbulence and deboarding PAs** are linked too.
- **Originals are backed up** (Fenix and FSLabs) the first time PAPro changes a pack. Settings, Restore original packs puts them back.
- Every file PAPro writes is listed in the log.

### Dashboard
- **Waiting for simulator** / aircraft detected indicator. Hover a supported aircraft for "Native in-sim playback supported".
- **Seat belt and no smoking signs** light up with the sim's switches (supported aircraft).
- **Reset** button (under Refresh) sends the phase back to Preflight, with a confirmation.
- **Log** button at the bottom.

### Flight phase and PAs
- Parked at the departure airport is always Preflight, never Taxi in / Deboarding.
- "Arm doors" waits until the doors are closed.
- Other aircraft: the turbulence PA plays when the seat belt sign is switched on in cruise (not while descending), including iFly, iniBuilds and others where the sign can be read.
- A new neo variant uses the matching A320/A321 files.

### Fixes
- Reconnects to MSFS when the sim was still loading at start-up.
- An aircraft with no name no longer leaves the dashboard stuck on "Waiting for simulator".

## 1.1.3
### New
- **Community packs.** Pack Manager has a Community list of packs made by other users. Share your own from Pack Studio (Share with the community): the airline, code, character name and voice artist come from Voice details, and you only fill in what is empty and agree that the files are your own work. New packs are reviewed before they appear. Updates to a pack you already had approved go live straight away.
- **Sample.** Community packs have a Sample button that plays 10 seconds of the pack's After Landing PA, built with its first airport and a local time of 3:45 PM.
- **Ratings.** Rate community packs out of 5 stars; the average shows beside the pack name.
- **After Landing parts.** New packs build After Landing from Part 1, Airport, Part 2, Time and Part 3, and more parts can be added.
- **Pack Studio buttons.** Delete (with a red confirm), Open project folder, Upload to Community, Save, Export.
- **Author key.** Settings, Advanced: copy your author key as a backup and restore it on a new PC, or use a transfer code from the reviewer to move a pack to a new PC.
- **Pack Manager.** Your installed packs and the Community list are on one tab, both collapsible, with a search box. The tab now comes before Pack Studio.
- **PAPro's own window.** No more Edge window: PAPro opens in its own window with its own taskbar icon and remembers where you left it. (Needs Microsoft WebView2, built into Windows 11; otherwise the browser window is used.)
- **Skip PA and Replay PA** under the volume knob. Opening PAPro part way through a flight no longer plays a PA: the one for your phase is ready on Replay.

### Aircraft other than the Fenix
- **Audio.** PAs play cleanly at your output device's own sample rate. One sound at a time: boarding music pauses during a PA and resumes where it left off. The boarding music track is random each time PAPro loads. PAPro shows as "PAPro" in the Windows volume mixer.
- **Flight phase.** On opening, PAPro looks at the sim for a few seconds, then shows the right phase (in the air, taxi in, deboarding).
  - Cabin service plays on reaching cruise altitude.
  - After Landing plays once you are off the runway (at most 90 s after touchdown).
  - Disarm doors plays 5 s after all engines are off.
  - The deboarding PA waits for GSX to start deboarding.
  - The phase stays on Deboarding until a different flight plan is loaded, and the welcome never plays after a flight.
- **GSX.** Boarding completed or aborted in GSX triggers Boarding Complete. Manual boarding has a Boarding Complete button. GSX is read automatically; the setting is gone.
- **PMDG 737.** The seat belt sign is read through the PMDG SDK. The seat belt off PA plays only when it can be read (not yet verified in the sim).

### Settings
- Removed: play through PAPro, how the pieces join (Natural flow is used) and the GSX switch (always on).
- Web address, Fenix packs folder and log are under Advanced.

## 1.1.2
- **Landing PA from the nearest airport.** When you touch down, PAPro finds the closest airport (within 30 km) and builds the landing PA for it. If you land at the planned airport, your terminal choice from setup is used.
- **Diversions.** If you divert to an airport with several recordings (e.g. EGLL T3/T5), the plain or `_GEN` recording is used. PAPro only asks if neither exists.
- **Terminal choice is always asked.** When an airport has more than one recording you are asked every time. "Remember my choice" and "Forget terminal choices" are removed.
- **Prefiling the next flight.** A SimBrief plan filed while you are airborne is ignored. PAPro fetches it once you are parked with the engines off.
- **Boarding music.** All tracks are merged into a single `BoardingMusic.ogg` (1.5 s crossfades). Non-Fenix aircraft loop it from the start of boarding until boarding is complete, and the boarding PA repeats every 3–7 minutes. Fenix gets the merged file; whether Fenix loops it is Fenix's own behaviour (unverified).
- Build EXE now bundles `airport_coords.json`.
- **Crew introduction (Pack Studio).** The pre-safety briefing can be built from pieces: intro parts, the number of flight attendants (set per aircraft type and said with the clock's hour clips), a base (the departure airport if recorded, else random) and random crew names, in an order you choose. Includes a Random name button (50/50 male/female) and a new *Crew introduction settings* card.

## 1.1.1
- **EFBx.** The flight plan is read from EFBx (`localhost:35810/efbx/simbrief`) first, falling back to SimBrief.
- **Web page works at startup.** The server starts as soon as Windows launches PAPro in the tray, so the page and EFBx address work without opening the app first.
- **Pack Studio**
  - Skip a PA as *Default sound* or *No sound* (a 1 s silent `.ogg` overrides the default pack's sound).
  - Skipped items are remembered, including airports, variations, bolt-ons and aircraft versions.
  - Airport search/filter.
  - Boarding music volume slider (default 50% of the announcements).
  - New intro text, *Start New Pack* on the left, and the new-pack form appears only after clicking it.
  - Saving no longer bumps the pack version: you set it yourself, and it is stored in `voice.json`.
- **Playback behaviour**
  - Nothing plays while the Pack Studio tab is open. Due PAs are held and play when you return to the Dashboard.
  - Joining a flight part way through no longer plays announcements already behind you.
  - With no pack for the flight's airline, leftover PAs from an earlier flight are cleared so nothing plays.
- **Dashboard.** Route line is `DEP | name → ARR | name` with a magenta arrow and muted departure code. Installed packs show their version.
- **Manage pack.** Removed the local-time checkbox (now in Pack Studio) and *Add a voice*. Removing the last voice uninstalls the pack.
- **Browser / other devices.** PC-only settings are hidden. Network access is always on (toggle removed). No right-click menu, long-press callout, text selection or dragging in the app.
- **Cleaner.** Windows notifications removed (PAPro stays in the background). Credit link removed (support link kept). Shorter tray text, e.g. "PAs loaded for BAW/SHT for EGCC".
- **New app icon**: cabin window with sunset wing, in the tray, header, title bar, EXE and installer.
- Fixes: "vimported" in the install message, duplicate remove buttons on aircraft-version rows, and the extra gap above the Pack Studio heading.

## 1.0.8 – 1.1.0 (changes between the releases)
- **In-app playback** for aircraft PAPro can't swap files for (PMDG and others): PAPro plays the PAs itself on a chosen output device, with the knob volume and mute applied.
- **Flight phases** (Preflight → Boarding → … → Deboarding) move forward only. GSX integration is its own setting, and the Dashboard has *Start boarding* and *Disarm Doors PA* buttons.
- **Languages.** Pack Studio has a required primary language and an optional secondary one, joined with a 2 s pause.
- **Pack Studio**
  - A "+ variation" on every PA and *Check clip volume / Match volume* for imported clips.
  - Variations on greetings, Generic Boarding and refuelling.
  - Section renames: Landing → After Landing, Descent Started, Seatbelt Sign On (Turbulence).
  - Sub-headings for Boarding and After Landing.
  - The Aircraft names section was removed.
- **Local time is a per-pack setting.** It is in Manage and Pack Studio, no longer in general Settings.
- **Test tab.** Green *Go* button (Enter works) and a playback volume slider.
