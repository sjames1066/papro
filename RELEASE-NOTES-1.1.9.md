# PAPro 1.1.9

## New
- **Drag to pan the IFE map.** Left-click and drag (or swipe) now pans the map: drag up and the map moves down, drag left and it moves right. Right-click and drag turns and tilts the view.
- **Overview fits the route.** The Overview button zooms in as far as it can while keeping the whole route in view, clear of the info card, and turns the map so the route runs along the screen when that lets it get closer.
- **IFE map heading fixed.** The plane and the map turn to the aircraft's real heading. The sim reports it in radians and PAPro was reading it as degrees (a westbound flight showed 5 degrees). The runway-exit check for the After Landing PA uses the corrected heading too.
- **IFEPro loading screen.** While the IFE screen loads it shows an IFEPro "Loading..." screen over a slowly zooming view of the Earth, then fades into the map.
- **Safety briefing on engine start.** The safety briefing also starts when the first engine is started, if the aircraft has not moved yet (engines started on the stand, no pushback).
- **One build at startup.** With MSFS running, PAPro waits until it knows the aircraft before building the announcements, instead of building them twice.
- **No pop-up when announcements are applied.** The Windows notification "your announcements are in place" is gone; the Dashboard still shows the green flight card.
- **No seatbelts-off PA on the way down.** A seatbelt sign switched off during the descent no longer plays the seatbelts-off announcement.
- **Landing calls in order.** The descent PA plays when the seatbelt sign comes on. "Take your seats" follows five minutes later, "cabin secure" ten seconds after that, then the lights dim ten seconds later (only at night and twilight (sun at or below the horizon)). Applies where PAPro plays the announcements itself.
- **Aircraft chip colours.** The Dashboard aircraft chip is green for aircraft PAPro is programmed for (Fenix A320, FSLabs A32X, PMDG 737, iFly 737 MAX, FlyByWire A32NX, FSS E-Jets, iniBuilds A350/A380) and yellow, marked untested, for any other.
- **Log tab.** The log has its own tab and updates live inside PAPro (no Notepad). **Send diagnostics** uploads a report (version, settings with secrets hidden, what the sim reports, the end of the log) to the community service and copies its private link; the report is kept for 7 days. If the upload fails, the report itself is copied. It is also saved as diagnostics.txt.
- **FSS E-Jets notice.** When an FSS E-Jet loads, PAPro recommends setting the aircraft's Passenger Announcements and Cabin Music to OFF so you don't hear them twice.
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

## Fixes
- PAPro no longer starts a PA while MSFS is still on the flight planner, world map or hangar screens: it waits until a flight is actually loaded.
- PAs from a previously used airline (boarding music, the safety demo, any announcement the new pack doesn't have) no longer play with the current airline's pack: PAPro starts from a clean playback folder for every flight.
- **Doors to automatic (arm doors) timing.** It now plays 8 seconds after Boarding complete once every door is shut and the beacon is on (or the parking brake is released, when the aircraft has no beacon reading).
- **Cruise phase** is no longer triggered by levelling off at a low altitude (for example 6,000 ft): when the SimBrief plan has a cruise altitude, "level for 5 minutes" only counts within 4,000 ft of it.
