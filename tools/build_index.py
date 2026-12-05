#!/usr/bin/env python3
"""Builds bilalsafdar4130.github.io/index.html (the Enigvra Studio portfolio)."""
import sys
from html import escape as e

OUT = sys.argv[1]
POL = "https://bilalsafdar4130.github.io/privacy-policies/"

# privacy profiles -----------------------------------------------------------
P = {
    "zero":   dict(pill="No ads, ever · No data", chips=["No ads, ever", "No data collected", "Works offline", "Optional tip"], cls="ok"),
    "iap":    dict(pill="No ads · No data", chips=["No ads", "No data collected", "Works offline", "Optional purchases"], cls="ok"),
    "plain":  dict(pill="No ads · No data", chips=["No ads", "No data collected", "Works offline"], cls="ok"),
    "online": dict(pill="Online · optional account", chips=["Online &amp; LAN matches", "Optional account (13+)", "No ads", "Optional purchases"], cls="net"),
    "racer":  dict(pill="Online · ads &amp; analytics", chips=["Online 1v1 races", "Optional account (13+)", "Banner ads on menus", "Analytics, with consent"], cls="warn"),
    "ads":    dict(pill="Ads &amp; analytics", chips=["Ads", "Analytics", "Consent form in EEA/UK/CH", "Optional purchases"], cls="warn"),
}

CLS = {'No ads, ever': 'ok', 'No data collected': 'ok', 'No ads': 'ok', 'Online &amp; LAN matches': 'net', 'Optional account (13+)': 'net', 'Online 1v1 races': 'net', 'Banner ads on menus': 'warn', 'Analytics, with consent': 'warn', 'Ads': 'warn', 'Analytics': 'warn'}

# genre filter keys: puzzle, action, sim, relax
GAMES = [
    # slug, icon, name, genre, filt, tagline, line, profile, policy slug (or None), online
    ("stickbot-brawl", "stickbot-brawl.webp", "Stickbot Brawl", "Fighting · Online", "action online",
     "Beat every robot, then beat your friends.",
     "Landscape 2.5D robot fights across two arenas. Play the robots offline, battle on the same Wi-Fi with LAN Battle, or go online: quick match, friends, invites, clubs and push-to-talk voice in the lobby and fight.",
     "online", "stickbot-brawl"),
    ("vertex-racer", "vertex-racer.webp", "B_RC: Vertex Racer", "Racing · Online", "action online",
     "Gas and brake. The road does the rest.",
     "A throttle-only racer down hand-painted 1930s coast roads over the sea, written in C++ on Godot. Ten cars, five routes, races against AI, and 1v1 online races with friends (Sign in with Google or a name and password).",
     "racer", "vertex-racer"),
    ("unjam-lot", "unjam-lot.webp", "Unjam Lot", "Puzzle", "puzzle",
     "Clear the jam, one car at a time.",
     "A flat, minimal parking-lot puzzle with light and dark looks, every level open from the start, unlimited undo and free hints.",
     "zero", "unjam-lot"),
    ("block-buster-match", "block-buster-match.webp", "Block Buster Match", "Puzzle", "puzzle",
     "Place, clear, burst.",
     "A block puzzle whose board grows from 8&times;8 to 12&times;12 over 100 levels, then turns into 60 hex levels and endless play. Every hand is proven to fit. The app does not even ask for internet access.",
     "zero", "block-buster-match"),
    ("flag-triple-match", "flag-triple-match.webp", "Flag Triple Match", "Puzzle", "puzzle",
     "Match three flags, fill your Flag Book.",
     "A calm 3D flag-matching puzzle in night and day themes. Shake, Undo and Magnet are free and unlimited, every level is open, and Endless starts when you clear them all.",
     "zero", "flag-triple-match"),
    ("cut-and-drop", "cut-and-drop.webp", "Cut &amp; Drop", "Puzzle", "puzzle",
     "Cut the rope, drop the ball.",
     "1,200 hard rope-cutting physics levels, each proven winnable with three stars by a solver. Instant restart, no timer.",
     "zero", "cut-and-drop"),
    ("gate-and-go", "gate-and-go.webp", "Gate &amp; Go", "Tycoon", "sim",
     "Build your airport. Guide every plane.",
     "An airport tycoon where you also run the apron: draw a taxi route for every plane, sign eight airlines, grow three airports, plus 30 Challenge shifts and Survival.",
     "iap", "gate-and-go"),
    ("studio-tycoon", "studio-tycoon.webp", "Studio Tycoon", "Tycoon", "sim",
     "From a 1984 bedroom to a city tower.",
     "Run a software company in a live low-poly 3D office: take client jobs, ship, maintain what you built for a monthly fee, and beat four rival studios.",
     "iap", "studio-tycoon"),
    ("cozy-rooms", "cozy-rooms.webp", "Cozy Rooms", "Design", "relax",
     "Design cozy homes for your clients.",
     "An isometric decorating game: declutter, unbox, place 84 original pieces and reveal the makeover. 18 Career clients, Endless and a daily brief. No timers, no judgement.",
     "iap", "cozy-rooms"),
    ("tiny-canvas", "tiny-canvas.webp", "Tiny Canvas", "Creative", "relax",
     "Colour by number, join the stars, free draw.",
     "1,044 pixel pictures in 33 packs, 1,153 Star Weave puzzles, a daily picture and a free-draw canvas.",
     "iap", "tiny-canvas"),
    ("last-outpost", "last-outpost.webp", "Last Outpost", "Action · Strategy", "action",
     "Hold the line.",
     "Soldier defence across 120 missions with turrets and traps, plus Conquest: a tower war on low-poly islands.",
     "iap", "last-outpost"),
    ("place-it-right", "place-it-right.webp", "Place It Right", "Puzzle", "puzzle",
     "Every piece has its place.",
     "Drag coloured pieces onto their outlines, earn mosaic tiles in daily quests and unlock new boards. Free, unlimited hints.",
     "iap", "place-it-right"),
    ("pitch-alchemy", "pitch-alchemy.webp", "Pitch Alchemy", "Sports", "action",
     "Your player. Your team. Every match.",
     "5-a-side cage football: create one player and grow them through an offline AI league under the floodlights.",
     "plain", "pitch-alchemy"),
    ("midnight-mile", "echo-rush.webp", "Midnight Mile: Lumen Bay", "Puzzle · Driving", "puzzle action",
     "Every drive you finish drives again.",
     "A time-based traffic puzzle in a coastal town at night: each finished drive comes back as a moving car while you drive the next one, all on one shared clock.",
     "plain", "echo-rush"),
    ("animal-chaos", "tempo-hare.webp", "Animal Chaos: The Great Escape", "Stealth · Action", "action",
     "Lead the zoo out.",
     "Lead a parade of zoo animals past the keepers' vision cones, free caged friends with their own powers, and cause as much chaos as you can.",
     "plain", "tempo-hare"),
    ("sniper-mission", "ricochet-sniper.webp", "Sniper Mission", "Action", "action",
     "Shoot. Survive. Win.",
     "Rooftop sniper missions in a golden-hour city: pick out the gangsters, protect the hostages, and earn gear and reticle colours.",
     "plain", "ricochet-sniper"),
    ("ink-line", "ink-line.webp", "Ink Line", "Puzzle · Physics", "puzzle",
     "Draw it. Drop it. Solve it.",
     "Draw a line and it becomes a real physics object: guide the ball to the cup past spikes and crates. Every level ships with a proven solution.",
     "plain", "ink-line"),
    ("rain-haven", "rain-haven.webp", "Rain Haven", "Relax · Sleep", "relax",
     "Sounds for relaxing and sleeping.",
     "Seven sections of mixable sounds (rain, nature and more), each with its own sliders and painted wallpapers, that keep playing with the screen off.",
     "plain", "rain-haven"),
    ("slice-empire", "slice-empire.webp", "Slice Empire", "Idle tycoon", "sim",
     "From one oven to a pizza empire.",
     "Carry pizzas from the oven to the counter, buy upgrades and cooks, and open branches for a permanent bonus.",
     "plain", "slice-empire"),
    ("blaze-assembly", "blaze-assembly.webp", "Blaze Assembly", "Idle · Arcade", "relax",
     "Idle sparkler art.",
     "The Glow Crew plants sparklers along a glowing outline; at sunset you light the fuse and the shape burns into a light-painting you keep.",
     "ads", "blaze-assembly"),
    ("netops-lab", "netops-lab.webp", "NetOps Lab", "Simulation · Learning", "sim",
     "Be the network engineer.",
     "Fix office network tickets on a live topology with real Cisco IOS and Linux commands. CCNA practice that is fun to play.",
     "ads", "pipeline-pioneers"),
    ("glow-huddle", "glow-huddle.webp", "Glow Huddle", "Action · Survival", "action",
     "Keep the lantern lit.",
     "Cute-horror 3D cave survival: tap the monsters creeping into the lantern light, buy guns and upgrades between nights. Story, Endless and Extreme.",
     "plain", None),
    ("handset-hustle", "handset-hustle.webp", "Handset Hustle", "Tycoon", "sim",
     "Run a phone company from the year 2000.",
     "Research six component lines, design phones, upgrade your factory and stores, and out-sell three AI rivals as the market's taste shifts.",
     "plain", None),
    ("borrowed-footstep", "borrowed-footstep.webp", "The Borrowed Footstep", "Puzzle-platformer", "puzzle",
     "Your echo knows the way.",
     "A time-loop platformer: every move is recorded and replayed by your echo. Use it to hold plates and open doors. 20 levels in two chapters.",
     "plain", None),
    ("dont-touch-my-shadow", "dont-touch-my-shadow.webp", "Don't Touch My Shadow", "Puzzle-platformer", "puzzle",
     "Your shadow has other plans.",
     "Your shadow always falls opposite the light. Walk, climb and swap lamps to park it in the glowing frame. 30 handcrafted levels in three places.",
     "plain", None),
    ("butter-side-up", "butter-side-up.webp", "Butter Side Up", "Physics arcade", "action",
     "Land it butter side up.",
     "A 3D kitchen physics game: launch toast from a giant toaster, spin it in flight and land it on the plate. 20 levels in four chapters.",
     "plain", None),
    ("cart-corral", "cart-corral.webp", "Cart Corral", "Puzzle · 3D", "puzzle",
     "Every cart in its bay.",
     "A precision-parking puzzle: push heavy, wayward shopping carts into the right bays of the shelter. 20 lots in four worlds.",
     "plain", None),
    ("duck-traffic-controller", "duck-traffic-controller.webp", "Duck Traffic Controller", "Puzzle · 3D", "puzzle",
     "Turn the taps, steer the ducks.",
     "Rubber ducks in a bathtub must reach their own coloured gates. You never touch them: you turn taps that make the currents.",
     "plain", None),
    ("one-trip-only", "one-trip-only.webp", "One Trip Only", "Puzzle · 3D", "puzzle",
     "Everything in the lift. One trip.",
     "A moving-day packing puzzle: fit absurd household objects into a small lift in a single trip. Planning, not reflexes.",
     "plain", None),
    ("dont-let-him-escape", "dont-let-him-escape.webp", "Please Don't Let Him Escape", "Planning puzzle", "puzzle",
     "Keep him in the jar.",
     "Place blocks, planks, springs and cheese inside a glass jar, press Start, and keep the little creature in until time runs out. 30 jars.",
     "plain", None),
    ("dont-wake-the-soup", "dont-wake-the-soup.webp", "Don't Wake the Soup", "Timing puzzle", "puzzle",
     "Shh. The soup is sleeping.",
     "Add the recipe to a sleeping soup without waking it: lower each ingredient gently and work with its sleep rhythm. 20 recipes.",
     "plain", None),
    ("last-ice-cube", "last-ice-cube.webp", "The Last Ice Cube", "Survival puzzle", "puzzle",
     "Reach the fridge before you melt.",
     "Every tile melts you a little. Plan your route across 20 miniature kitchens past stoves, puddles and fans.",
     "plain", None),
    ("one-room-one-lie", "one-room-one-lie.webp", "One Room, One Lie", "Observation mystery", "puzzle",
     "One thing here cannot be.",
     "Every room hides exactly one impossible detail: a shadow toward the light, a clock with 13 hours. Find it.",
     "plain", None),
    ("pigeon-knows", "pigeon-knows.webp", "The Pigeon Knows", "Observation mystery", "puzzle",
     "Watch the pigeon. Catch the thief.",
     "Memorise the room, watch the pigeon, then work out what it stole or hid. Every real thief has a tell.",
     "plain", None),
    ("return-my-face", "return-my-face.webp", "Return My Face", "Funny puzzle", "puzzle",
     "Put the right face on.",
     "Build the right expression for each little situation from eyes, brows, noses and mouths, and enjoy the reaction when you get it wrong.",
     "plain", None),
    ("tiny-ghost-job", "tiny-ghost-job.webp", "The Tiny Ghost Has a Job", "Stealth comedy", "puzzle",
     "Deliver the papers. Don't get noticed.",
     "A tiny office ghost carries documents to the gold desk and escapes by the vent, out of sight of the humans. 20 missions.",
     "plain", None),
    ("unpaid-ant", "unpaid-ant.webp", "The Unpaid Ant", "Physics puzzle", "puzzle",
     "Small ant. Big deliveries.",
     "Push, pull and carry crumbs, seeds and sugar cubes through a giant human world. Heavier loads slow you down. 10 missions.",
     "plain", None),
    ("wrong-vending-machine", "wrong-vending-machine.webp", "Wrong Vending Machine", "Combination puzzle", "puzzle",
     "Two things in. Something odd out.",
     "Combine two objects in a strange vending machine to make what the customer ordered. Twelve hand-drawn orders.",
     "plain", None),
]

# each game's own art direction (see docs/ART_STYLE.md in its repo): keyed by icon file name
LOOK = {
    "stickbot-brawl": ('Comic-book print', ['#E63946', '#1D3557', '#F1FAEE', '#FFD60A', '#111111']),
    "vertex-racer": ('Art Deco travel poster', ['#1F6F78', '#E9D8A6', '#CA6702', '#001219', '#AE2012']),
    "unjam-lot": ('Bauhaus geometry', ['#F2E8CF', '#D62828', '#003049', '#FCBF49', '#2B2D42']),
    "block-buster-match": ('1980s Memphis design', ['#FF6B9A', '#3EC1D3', '#FFE156', '#B8A9FA', '#222222']),
    "flag-triple-match": ('Vintage postage stamps', ['#EFE4CC', '#B23A48', '#2E4057', '#E0A458', '#5C5552']),
    "cut-and-drop": ('Layered paper-cut', ['#2D6A4F', '#D4A373', '#E63946', '#FAEDCD', '#95D5B2']),
    "gate-and-go": ('Jet-age airline poster', ['#2A9D8F', '#F4A261', '#FAF3DD', '#264653', '#E76F51']),
    "studio-tycoon": ('1990s desktop software', ['#008080', '#C0C0C0', '#000080', '#FFFFFF', '#D7263D']),
    "cozy-rooms": ('Warm gouache illustration', ['#A3B18A', '#E07A5F', '#F2CC8F', '#F4F1DE', '#3D405B']),
    "tiny-canvas": ('Cross-stitch embroidery', ['#EDE0D4', '#C9184A', '#3A86FF', '#FFBE0B', '#9C6644']),
    "last-outpost": ('Military stencil print', ['#606C38', '#DDA15E', '#BC6C25', '#283618', '#FEFAE0']),
    "place-it-right": ('Mosaic and terrazzo', ['#F5F0E6', '#C8553D', '#28666E', '#F2A541', '#3A3A3A']),
    "pitch-alchemy": ('Floodlight screen print', ['#C6FF00', '#0B1F14', '#F8F9FA', '#1B4332', '#FF5400']),
    "echo-rush": ('Night-photo vector', ['#0B132B', '#1C2541', '#FFB703', '#E63946', '#CDE7F0']),
    "tempo-hare": ('Crayon picture book', ['#8AB17D', '#F4A259', '#5B5F97', '#FFF8E7', '#2B59C3']),
    "ricochet-sniper": ('1960s spy-title cut paper', ['#F77F00', '#111111', '#FCEFD4', '#D62828', '#6C757D']),
    "ink-line": ('Sumi-e ink brush on rice paper', ['#F4EFE6', '#1A1A1A', '#C1121F', '#8D8D8D', '#6A994E']),
    "rain-haven": ('Wet-on-wet watercolour', ['#577590', '#4D908E', '#F9F7F3', '#F9C74F', '#6D597A']),
    "slice-empire": ('1950s pizzeria enamel sign', ['#C1121F', '#FDF0D5', '#386641', '#E09F3E', '#2B2118']),
    "blaze-assembly": ('Dusk light painting', ['#3C096C', '#FF9E00', '#FFD60A', '#FF5400', '#10002B']),
    "netops-lab": ('Cyanotype blueprint', ['#1B4F8A', '#2C6FB3', '#F1F5F9', '#FF7F11', '#7BD389']),
    "glow-huddle": ('Felt puppet diorama', ['#344E41', '#FFB703', '#3A0CA3', '#F1E3D3', '#F72585']),
    "handset-hustle": ('Y2K translucent plastic', ['#4CC9F0', '#B5E48C', '#D9D9D9', '#7209B7', '#101820']),
    "borrowed-footstep": ('Two-colour risograph', ['#FF48B0', '#00A6A6', '#F5F1E8', '#3D3D6B', '#1E1E2E']),
    "dont-touch-my-shadow": ('Shadow-puppet theatre', ['#F6BD60', '#F7EDE2', '#22223B', '#84A59D', '#F28482']),
    "butter-side-up": ('1950s kitchen advert', ['#A8DADC', '#FFE66D', '#EF476F', '#D4A373', '#457B9D']),
    "cart-corral": ('Claymation', ['#2A9D8F', '#F77F00', '#F1FAEE', '#3D405B', '#FFD166']),
    "duck-traffic-controller": ('Woodblock print', ['#1D3557', '#F1FAEE', '#FFC300', '#B5651D', '#A8DADC']),
    "one-trip-only": ('Instruction-manual line art', ['#FFFFFF', '#1B1B1B', '#FB8500', '#ADB5BD', '#E9D8A6']),
    "dont-let-him-escape": ('Die-cut vinyl sticker', ['#A9DEF9', '#80ED99', '#FFD166', '#6A4C93', '#FFFFFF']),
    "dont-wake-the-soup": ('Felt appliqué patch', ['#E76F51', '#FFF3E0', '#2A9D8F', '#264653', '#E9EDF0']),
    "last-ice-cube": ('Two-colour linocut', ['#48CAE4', '#D00000', '#FFF8E8', '#03045E', '#90E0EF']),
    "one-room-one-lie": ('Symmetrical pastel diorama', ['#E5989B', '#B5CDA3', '#E9C46A', '#FAF3EB', '#3D3D3D']),
    "pigeon-knows": ('Film-noir ink wash', ['#141414', '#9E9E9E', '#F2F2F2', '#D62828', '#E9C46A']),
    "return-my-face": ('Cut-paper collage', ['#EDEDE9', '#FF006E', '#00B4D8', '#F1DCA7', '#1D1D1D']),
    "tiny-ghost-job": ('Ballpoint office doodle', ['#FBFBF8', '#1D4ED8', '#FFE600', '#E5383B', '#6C757D']),
    "unpaid-ant": ('Field-guide engraving', ['#F4E9D8', '#704214', '#6B8E23', '#FFFFFF', '#9B2226']),
    "wrong-vending-machine": ('Vintage tin-toy lithograph', ['#9BE7C4', '#E63946', '#FFF1D6', '#A0522D', '#1D3557']),
    "spark-logic": ('Chalk on a blackboard', ['#111315', '#E8E8E8', '#FFE600', '#FF3B30', '#3A3F44']),
}

APPS = [
    ("BunyadIlm", "Education", "An offline-first Android guide to the education systems of 30 countries and the pathways for applying between them.", "bunyadilm"),
    ("ZB Chat", "Messaging", "A private, end-to-end encrypted messenger for exactly two people, working over the internet, local Wi-Fi, a hotspot or Bluetooth, with no central server on the message path.", "zb-chat"),
]

TECH = [
    ("Godot 4.7 + GDScript", "Every game is built on one studio-wide Godot version (4.7.2), with GL Compatibility rendering so it runs on low-end phones (Android 7.0 and up)."),
    ("C++ GDExtension", "B_RC: Vertex Racer is written in C++ on top of Godot, with unit-tested driving physics, AI rivals and a streamed coast road."),
    ("Mobile Services SDK", "Our own Godot add-on for Google Play Billing, AdMob, Firebase Analytics and Google's consent form, with the native code in our own repository and every feature off unless a game turns it on."),
    ("Arcade server", "One small server for all our online games: optional accounts, friends, invites, matchmaking and a relay for game data and voice. It never stores matches or voice."),
    ("Own look per game", "Every game has its own art direction: one medium (paper-cut, risograph, linocut, woodblock, watercolour and more), one five-colour palette and one shape language, shown on each card. No shared house style."),
    ("Proven levels", "Puzzle levels are checked by solvers and automated play-throughs before release, so every level can be won."),
]

def icon(src):
    return f'<img class="icon" src="assets/games/{src}" alt="" width="72" height="72" loading="lazy" decoding="async">'

def look(ic):
    lab, pal = LOOK[ic.rsplit(".", 1)[0]]
    sw = "".join(f'<i style="background:{h}"></i>' for h in pal)
    return f'<p class="look"><span class="sw" aria-hidden="true">{sw}</span>Look: {e(lab)}</p>'

def card(g):
    slug, ic, name, genre, filt, tag, line, prof, pol = g
    p = P[prof]
    ok = prof in ("zero", "iap", "plain")
    data = filt + (" nodata" if ok else "")
    chips = "".join(f'<li class="{CLS.get(c, "")}">{c}</li>' if CLS.get(c) else f"<li>{c}</li>" for c in p["chips"])
    pol_link = (f'<a href="#privacy-{pol}">Privacy summary</a> <a href="{POL}{pol}.html">Full policy</a>'
                if pol else '<span class="soon">Privacy policy published before release</span>')
    return f'''      <li class="game" id="{slug}" data-f="{data}">
        {icon(ic)}
        <div class="body">
          <p class="genre">{genre} <span class="status">In development</span></p>
          <h3>{name}</h3>
          <p class="tag">{tag}</p>
          {look(ic)}
          <p class="line">{line}</p>
          <ul class="chips">{chips}</ul>
          <p class="links">{pol_link}</p>
        </div>
      </li>'''

def row(name, pol, prof, ads, analytics, account, purchases):
    pid = f' id="privacy-{pol}"' if pol else ""
    link = f'<a href="{POL}{pol}.html">Read policy</a>' if pol else "Before release"
    return f"<tr{pid}><th scope=\"row\">{name}</th><td>{ads}</td><td>{analytics}</td><td>{account}</td><td>{purchases}</td><td>{link}</td></tr>"

n_dev = len(GAMES)
n_nodata = sum(1 for g in GAMES if g[7] in ("zero", "iap", "plain"))
n_online = sum(1 for g in GAMES if "online" in g[4])

NO, YES = "None", "Yes"
rows = [row("SparkLogic <span class=\"status live\">On Google Play</span>", "spark-logic", "ads", "AdMob, with consent in EEA/UK/CH", "Firebase (can be switched off)", NO, "Optional (incl. Ad-Free Forever)")]
for g in GAMES:
    slug, ic, name, genre, filt, tag, line, prof, pol = g
    if prof in ("zero",):
        r = (NO, NO, NO, "Optional tip only")
    elif prof == "iap":
        r = (NO, NO, NO, "Optional, one-time")
    elif prof == "plain":
        r = (NO, NO, NO, NO)
    elif prof == "online":
        r = (NO, NO, "Optional, online only (13+)", "Optional, one-time")
    elif prof == "racer":
        r = ("Banner on menus (AdMob), with consent in EEA/UK/CH", "Firebase, with consent in EEA/UK/CH", "Optional, online only (13+)", "Optional (incl. Remove ads)")
    else:
        r = ("AdMob, with consent in EEA/UK/CH", "Firebase, with consent in EEA/UK/CH", NO, "Optional (incl. Remove ads)")
    rows.append(row(name, pol, prof, *r))

html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Enigvra Studio</title>
  <meta name="description" content="Enigvra Studio is an independent Android game studio. SparkLogic is on Google Play; {n_dev} more games are in development, most with no ads and no data collection, plus online play in Stickbot Brawl and B_RC: Vertex Racer. Privacy policies written for GDPR, UK GDPR, CCPA/CPRA and COPPA.">
  <meta name="color-scheme" content="light dark">
  <meta property="og:title" content="Enigvra Studio">
  <meta property="og:description" content="Calm, fair games for Android. One game on Google Play, {n_dev} in development.">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://bilalsafdar4130.github.io/">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="assets/favicon-192.png" sizes="192x192">
  <style>
    :root {{
      --bg: #f7f7fa; --fg: #17171c; --dim: #55555f; --rule: #e1e1e8;
      --card: #ffffff; --accent: #0a6b78; --accent-ink: #ffffff;
      --chip: #eef3f4; --ok: #1d6b3a; --ok-bg: #e6f4ea; --net: #3b4fb8; --net-bg: #eceffd;
      --warn: #8a5200; --warn-bg: #fdf3e3;
      --shadow: 0 1px 2px rgba(20, 20, 40, .06), 0 8px 24px rgba(20, 20, 40, .06);
    }}
    @media (prefers-color-scheme: dark) {{
      :root:not([data-theme="light"]) {{
        --bg: #0a0a0d; --fg: #ececf1; --dim: #a0a0ac; --rule: #25252d;
        --card: #14141a; --accent: #40f2ff; --accent-ink: #001417;
        --chip: #1b2326; --ok: #7fe0a0; --ok-bg: #142a1c; --net: #a9b6ff; --net-bg: #1a1f3a;
        --warn: #ffc46b; --warn-bg: #2d2210; --shadow: none;
      }}
    }}
    :root[data-theme="dark"] {{
      --bg: #0a0a0d; --fg: #ececf1; --dim: #a0a0ac; --rule: #25252d;
      --card: #14141a; --accent: #40f2ff; --accent-ink: #001417;
      --chip: #1b2326; --ok: #7fe0a0; --ok-bg: #142a1c; --net: #a9b6ff; --net-bg: #1a1f3a;
      --warn: #ffc46b; --warn-bg: #2d2210; --shadow: none;
    }}
    * {{ box-sizing: border-box; }}
    html {{ -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }}
    @media (prefers-reduced-motion: reduce) {{ html {{ scroll-behavior: auto; }} }}
    body {{ margin: 0; background: var(--bg); color: var(--fg); overflow-x: hidden;
      font: 16px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
    a {{ color: var(--accent); }}
    a:focus-visible, button:focus-visible, summary:focus-visible {{ outline: 3px solid var(--accent); outline-offset: 2px; border-radius: 6px; }}
    .skip {{ position: absolute; left: -999px; }}
    .skip:focus {{ left: 16px; top: 8px; background: var(--card); padding: 8px 12px; z-index: 9; }}
    .wrap {{ max-width: 70rem; margin: 0 auto; padding: 0 16px; }}
    header.top {{ display: flex; align-items: center; justify-content: space-between; gap: 1rem; flex-wrap: wrap;
      padding: 18px 0; border-bottom: 1px solid var(--rule); }}
    header.top img {{ height: 44px; width: auto; display: block; }}
    nav {{ display: flex; flex-wrap: wrap; gap: .3rem 1.1rem; }}
    nav a {{ text-decoration: none; font-weight: 600; font-size: .95rem; }}
    header.top img.logo-dark {{ display: none; }}
    @media (prefers-color-scheme: dark) {{
      :root:not([data-theme="light"]) header.top img.logo-dark {{ display: block; }}
      :root:not([data-theme="light"]) header.top img.logo-light {{ display: none; }}
    }}
    :root[data-theme="dark"] header.top img.logo-dark {{ display: block; }}
    :root[data-theme="dark"] header.top img.logo-light {{ display: none; }}
    .hero {{ position: relative; padding: 72px 0 28px; isolation: isolate; }}
    #stage {{ position: absolute; left: 50%; top: 0; width: 100vw; height: 100%; transform: translateX(-50%); z-index: -1; display: block; opacity: 0; transition: opacity 1.2s; pointer-events: none; }}
    #stage.on {{ opacity: 1; }}
    .hero::before {{ content: ""; position: absolute; left: 50%; top: 0; width: 100vw; height: 100%; transform: translateX(-50%); z-index: -2;
      background: radial-gradient(60rem 28rem at 15% 0%, color-mix(in srgb, var(--accent) 22%, transparent), transparent 70%),
                  radial-gradient(50rem 26rem at 90% 10%, color-mix(in srgb, #8a5cff 18%, transparent), transparent 70%); }}
    .hero-in {{ max-width: 40rem; }}
    .eyebrow {{ font-size: .8rem !important; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: var(--accent) !important; margin: 0 0 14px !important; }}
    .hero h1 {{ font-size: clamp(2.2rem, 6vw, 3.9rem); line-height: 1.05; margin: 0 0 1rem; letter-spacing: -.025em; }}
    .grad {{ background: linear-gradient(90deg, var(--accent), #8a5cff 60%, #ff6b9d); -webkit-background-clip: text; background-clip: text; color: transparent; }}
    .hero p {{ color: var(--dim); font-size: 1.1rem; max-width: 44rem; margin: 0; }}
    .hero-cta {{ display: flex; flex-wrap: wrap; gap: 12px; margin: 26px 0 0 !important; }}
    .cta {{ transition: transform .2s, box-shadow .2s; }}
    .cta:hover {{ transform: translateY(-2px); box-shadow: 0 8px 22px color-mix(in srgb, var(--accent) 40%, transparent); }}
    .cta.ghost {{ background: transparent; color: var(--fg); border: 1px solid var(--rule); backdrop-filter: blur(6px); }}
    .cta.ghost:hover {{ border-color: var(--accent); box-shadow: none; }}
    .hero .stats {{ margin-top: 40px; }}
    .stats li, .panel, .game, .featured {{ transition: transform .25s, border-color .25s, box-shadow .25s; }}
    .stats li {{ backdrop-filter: blur(8px); background: color-mix(in srgb, var(--card) 80%, transparent); }}
    .game:hover, .panel:hover {{ transform: translateY(-4px); border-color: var(--accent); box-shadow: 0 14px 34px color-mix(in srgb, var(--accent) 22%, transparent); }}
    .game .icon {{ box-shadow: 0 6px 18px rgba(0,0,0,.25); transition: transform .3s; }}
    .game:hover .icon {{ transform: scale(1.06) rotate(-2deg); }}
    h2 {{ font-size: clamp(1.6rem, 3vw, 2rem); margin: 72px 0 6px; letter-spacing: -.015em; }}
    h2::after {{ content: ""; display: block; width: 44px; height: 4px; border-radius: 4px; margin-top: 10px; background: linear-gradient(90deg, var(--accent), #8a5cff); }}
    .featured {{ background: linear-gradient(135deg, var(--card), color-mix(in srgb, var(--accent) 10%, var(--card))); }}
    .featured .icon {{ box-shadow: 0 10px 30px color-mix(in srgb, var(--accent) 45%, transparent); }}
    @media (prefers-reduced-motion: reduce) {{ .game, .panel, .cta, .game .icon {{ transition: none; }} .game:hover, .panel:hover, .cta:hover {{ transform: none; }} }}
    .stats {{ list-style: none; padding: 0; margin: 28px 0 0; display: grid; gap: 12px;
      grid-template-columns: repeat(auto-fit, minmax(min(100%, 11rem), 1fr)); }}
    .stats li {{ background: var(--card); border: 1px solid var(--rule); border-radius: 14px; padding: 14px 16px; }}
    .stats b {{ display: block; font-size: 1.8rem; line-height: 1.1; color: var(--accent); }}
    .stats span {{ color: var(--dim); font-size: .9rem; }}
    h3 {{ line-height: 1.25; }}
    .sub {{ color: var(--dim); margin: 0 0 20px; max-width: 48rem; }}
    .featured {{ display: grid; grid-template-columns: auto 1fr auto; gap: 18px; align-items: center;
      background: var(--card); border: 1px solid var(--rule); border-radius: 18px; padding: 22px; box-shadow: var(--shadow); }}
    .featured .icon {{ width: 88px; height: 88px; border-radius: 20px; }}
    .featured h3 {{ margin: 0 0 4px; font-size: 1.35rem; letter-spacing: .06em; }}
    .featured p {{ margin: 0; color: var(--dim); }}
    .cta {{ display: inline-block; padding: 12px 20px; border-radius: 999px; background: var(--accent);
      color: var(--accent-ink); text-decoration: none; font-weight: 700; white-space: nowrap; }}
    .online {{ display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 22rem), 1fr)); }}
    .panel {{ background: var(--card); border: 1px solid var(--rule); border-radius: 18px; padding: 20px; box-shadow: var(--shadow); }}
    .panel h3 {{ margin: 0 0 6px; display: flex; align-items: center; gap: 12px; }}
    .panel h3 img {{ width: 48px; height: 48px; border-radius: 12px; }}
    .panel ul {{ margin: 8px 0 0; padding-left: 1.2rem; }}
    .panel li {{ margin: 4px 0; }}
    .filters {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 18px; }}
    .filters button {{ font: inherit; font-size: .9rem; font-weight: 600; border: 1px solid var(--rule); background: var(--card);
      color: var(--fg); border-radius: 999px; padding: 6px 14px; cursor: pointer; min-height: 40px; }}
    .filters button[aria-pressed="true"] {{ background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }}
    .look {{ display: flex; align-items: center; gap: 8px; margin: 2px 0 6px; font-size: .85rem; color: var(--dim); }}
    .look .sw {{ display: inline-flex; border-radius: 4px; overflow: hidden; border: 1px solid var(--rule); flex: none; }}
    .look .sw i {{ width: 12px; height: 12px; display: block; }}
    .count {{ color: var(--dim); font-size: .9rem; margin: -8px 0 16px; }}
    .games {{ list-style: none; padding: 0; margin: 0; display: grid; gap: 16px;
      grid-template-columns: repeat(auto-fill, minmax(min(100%, 20rem), 1fr)); }}
    .game {{ display: flex; gap: 16px; background: var(--card); border: 1px solid var(--rule);
      border-radius: 18px; padding: 18px; box-shadow: var(--shadow); }}
    .game[hidden] {{ display: none; }}
    .icon {{ width: 72px; height: 72px; border-radius: 18px; flex: none; }}
    .game h3 {{ margin: 0; font-size: 1.15rem; }}
    .game p {{ margin: 0; }}
    .genre {{ font-size: .75rem; text-transform: uppercase; letter-spacing: .08em; color: var(--dim);
      display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }}
    .status {{ text-transform: none; letter-spacing: 0; font-size: .72rem; font-weight: 700; border-radius: 999px;
      padding: 1px 8px; background: var(--chip); color: var(--dim); }}
    .status.live {{ background: var(--ok-bg); color: var(--ok); }}
    .tag {{ font-weight: 600; margin-top: 2px !important; }}
    .line {{ color: var(--dim); font-size: .93rem; margin-top: 6px !important; }}
    .chips {{ list-style: none; padding: 0; margin: 10px 0 0; display: flex; flex-wrap: wrap; gap: 6px; }}
    .chips li {{ background: var(--chip); border-radius: 999px; padding: 2px 10px; font-size: .78rem; }}
    .chips li.ok {{ background: var(--ok-bg); color: var(--ok); font-weight: 600; }}
    .chips li.net {{ background: var(--net-bg); color: var(--net); font-weight: 600; }}
    .chips li.warn {{ background: var(--warn-bg); color: var(--warn); font-weight: 600; }}
    .links {{ margin-top: 10px !important; font-size: .9rem; display: flex; gap: 12px; flex-wrap: wrap; align-items: center; }}
    .soon {{ color: var(--dim); }}
    .apps, .tech {{ display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 20rem), 1fr)); }}
    .apps .panel p, .tech .panel p {{ margin: 0; color: var(--dim); font-size: .95rem; }}
    .tech .panel h3, .apps .panel h3 {{ font-size: 1.05rem; }}
    .note {{ background: var(--card); border: 1px solid var(--rule); border-left: 4px solid var(--accent);
      border-radius: 12px; padding: 14px 18px; margin: 0 0 16px; font-size: .95rem; }}
    .tablewrap {{ overflow-x: auto; border: 1px solid var(--rule); border-radius: 14px; background: var(--card); }}
    table {{ border-collapse: collapse; width: 100%; font-size: .9rem; min-width: 44rem; }}
    caption {{ text-align: left; padding: 12px 14px 0; color: var(--dim); font-size: .85rem; }}
    th, td {{ text-align: left; vertical-align: top; padding: 10px 14px; border-bottom: 1px solid var(--rule); }}
    thead th {{ font-size: .78rem; text-transform: uppercase; letter-spacing: .06em; color: var(--dim); }}
    tbody th {{ font-weight: 600; white-space: nowrap; }}
    tbody tr:last-child > * {{ border-bottom: 0; }}
    tbody tr:target {{ background: var(--chip); }}
    .law {{ display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 22rem), 1fr)); margin-top: 16px; }}
    .law h3 {{ font-size: 1.1rem; }}
    .law p {{ margin: 8px 0 0; font-size: .95rem; }}
    footer {{ margin-top: 56px; padding: 22px 0 40px; border-top: 1px solid var(--rule); color: var(--dim); font-size: .88rem; }}
    footer p {{ margin: 6px 0; }}
    @media (max-width: 600px) {{
      header.top img {{ height: 36px; }}
      .featured {{ grid-template-columns: 1fr; }}
      .game {{ padding: 14px; gap: 12px; }}
      .icon {{ width: 60px; height: 60px; border-radius: 14px; }}
    }}
  </style>
</head>
<body>
  <a class="skip" href="#games">Skip to the games</a>
  <div class="wrap">
    <header class="top">
      <a href="/" aria-label="Enigvra Studio home">
        <img class="logo-light" src="assets/enigvra-logo-light.svg" alt="Enigvra Studio" width="144" height="44">
        <img class="logo-dark" src="assets/enigvra-logo-dark.svg" alt="Enigvra Studio" width="144" height="44">
      </a>
      <nav aria-label="Sections"><a href="#games">Games</a><a href="#online">Online</a><a href="#apps">Apps</a><a href="#studio">Studio</a><a href="#privacy">Privacy</a><a href="#contact">Contact</a></nav>
    </header>

    <main>
    <section class="hero" aria-labelledby="hero-h">
      <canvas id="stage" aria-hidden="true"></canvas>
      <div class="hero-in">
      <p class="eyebrow">Enigvra Studio &middot; Independent Android games</p>
      <h1 id="hero-h">Calm, fair games for <span class="grad">Android.</span></h1>
      <p>Enigvra Studio is an independent game studio. No energy bars, no wait timers, no loot boxes, and nothing you need to play locked behind a purchase. Most of our games show no ads and collect no data at all: your progress stays on your phone.</p>
      <p class="hero-cta"><a class="cta" href="https://play.google.com/store/apps/details?id=com.bilalsafdar.sparklogic">Play SparkLogic</a><a class="cta ghost" href="#games">Browse {n_dev} games</a><a class="cta ghost" href="#contact">Publishers: get in touch</a></p>
      </div>
      <ul class="stats">
        <li><b>1</b><span>game on Google Play</span></li>
        <li><b>{n_dev}</b><span>games in development</span></li>
        <li><b>{n_nodata}</b><span>with no ads and no data collected</span></li>
        <li><b>{n_online}</b><span>with online multiplayer</span></li>
      </ul>
    </section>

    <section aria-labelledby="featured-h">
      <h2 id="featured-h">On Google Play now</h2>
      <p class="sub">Our first released game, a neon circuit logic puzzle.</p>
      <div class="featured" id="sparklogic">
        <img class="icon" src="assets/games/spark-logic.webp" alt="" width="88" height="88">
        <div>
          <h3>SPARKLOGIC</h3>
          <p>Trace the circuit. Light every bulb. 1,000 campaign grids, five stages, the Daily Grid and Endless Surge. No account, no timers, no lives. Shows ads (with Google's consent form in the EEA, UK and Switzerland) and anonymous analytics you can switch off; <em>Ad-Free Forever</em> removes the ads. <a href="sparklogic/">More about SparkLogic</a> &middot; <a href="#privacy-spark-logic">Privacy</a></p>
        </div>
        <a class="cta" href="https://play.google.com/store/apps/details?id=com.bilalsafdar.sparklogic">Get it on Google Play</a>
      </div>
    </section>

    <section id="online" aria-labelledby="online-h">
      <h2 id="online-h">Play online with friends</h2>
      <p class="sub">Two of our games add online multiplayer through our own server. Online play is always optional: everything else works offline without an account.</p>
      <div class="online">
        <article class="panel">
          <h3><img src="assets/games/stickbot-brawl.webp" alt="" width="48" height="48">Stickbot Brawl</h3>
          <ul>
            <li><strong>Online matches:</strong> quick match against a random player, or add friends by name or player id and invite them.</li>
            <li><strong>Friends &amp; clubs:</strong> see when friends come online, meet in a lobby, fight in clubs.</li>
            <li><strong>Voice chat:</strong> push-to-talk in the lobby and the fight. The mic is off by default, Android asks first, and voice is relayed live, never recorded or stored.</li>
            <li><strong>LAN Battle:</strong> two phones on the same Wi-Fi or hotspot, no server and no account needed.</li>
            <li>No ads. Optional purchases through Google Play.</li>
          </ul>
        </article>
        <article class="panel">
          <h3><img src="assets/games/vertex-racer.webp" alt="" width="48" height="48">B_RC: Vertex Racer</h3>
          <ul>
            <li><strong>1v1 online races:</strong> race a friend or a quick-match opponent down the same coast road.</li>
            <li><strong>Sign in with Google</strong> or a unique name and password. Add friends by name, player id or Gmail address.</li>
            <li><strong>Voice chat</strong> in the lobby and the race, only while MIC is on.</li>
            <li>One banner ad on the menu screens, never while you drive, and anonymous analytics. Both ask for consent first in the EEA, UK and Switzerland. A one-time <em>Remove ads</em> purchase switches the banner off.</li>
          </ul>
        </article>
      </div>
      <p class="note" style="margin-top:16px">Online accounts are for players aged 13 and over. We store only what online play needs (player name, a salted and hashed password, player id, friends list, match count, last sign-in) and never ask for your real name or phone number. Your IP address is used only to limit connections and is not stored. <strong>Delete your account at any time</strong> in the game's online screen; it is erased from the server immediately and from backups within 30 days.</p>
    </section>

    <section id="games" aria-labelledby="games-h">
      <h2 id="games-h">Games in development</h2>
      <p class="sub">Everything below is being built now and is coming to Google Play. Each card says plainly what the game does with ads, data and purchases.</p>
      <div class="filters" role="group" aria-label="Filter games">
        <button type="button" data-filter="all" aria-pressed="true">All</button>
        <button type="button" data-filter="nodata" aria-pressed="false">No ads &amp; no data</button>
        <button type="button" data-filter="online" aria-pressed="false">Online</button>
        <button type="button" data-filter="puzzle" aria-pressed="false">Puzzle</button>
        <button type="button" data-filter="action" aria-pressed="false">Action &amp; racing</button>
        <button type="button" data-filter="sim" aria-pressed="false">Tycoon &amp; sim</button>
        <button type="button" data-filter="relax" aria-pressed="false">Creative &amp; relax</button>
      </div>
      <p class="count" id="count" aria-live="polite">Showing all {n_dev} games.</p>
      <ul class="games" id="gamelist">
{chr(10).join(card(g) for g in GAMES)}
      </ul>
      <p class="note" style="margin-top:20px"><strong>No ads, ever, and no data collected:</strong> Unjam Lot, Block Buster Match, Flag Triple Match and Cut &amp; Drop have no ad SDK, no analytics, no account and no tracking, and do not request the advertising ID. Every level is open and undo is free. The only thing for sale is an optional one-time tip through Google Play that unlocks supporter skins.</p>
    </section>

    <section id="apps" aria-labelledby="apps-h">
      <h2 id="apps-h">Apps in development</h2>
      <p class="sub">Not every project is a game.</p>
      <div class="apps">
{chr(10).join(f'        <article class="panel"><p class="genre">{a[1]} <span class="status">In development</span></p><h3>{a[0]}</h3><p>{a[2]}</p><p class="links"><a href="{POL}{a[3]}.html">Privacy policy</a></p></article>' for a in APPS)}
      </div>
    </section>

    <section id="studio" aria-labelledby="studio-h">
      <h2 id="studio-h">How we build</h2>
      <p class="sub">A one-person studio with its own tools, so every game can be small, fast and honest about data.</p>
      <div class="tech">
{chr(10).join(f'        <article class="panel"><h3>{t[0]}</h3><p>{t[1]}</p></article>' for t in TECH)}
      </div>
    </section>

    <section id="privacy" aria-labelledby="privacy-h">
      <h2 id="privacy-h">Privacy, at a glance</h2>
      <p class="sub">What each game does with ads, analytics, accounts and purchases. The full policy for each app is at <a href="{POL}">bilalsafdar4130.github.io/privacy-policies</a>; if this summary and a full policy ever differ, the full policy applies.</p>
      <div class="note">Purchases are always optional, one-time and paid through <strong>Google Play</strong>, under Google's terms: we never see your card or billing details, prices are shown by Google Play before you pay, there are no subscriptions and no loot boxes or paid random items, and refunds are handled by Google Play. Data request or question: <a href="mailto:bilalsafdar3014@gmail.com">bilalsafdar3014@gmail.com</a>.</div>
      <div class="tablewrap" tabindex="0" role="region" aria-labelledby="privacy-h">
        <table>
          <caption>&ldquo;None&rdquo; means the game has no such feature: nothing is sent to us or to anyone else.</caption>
          <thead><tr><th scope="col">Game</th><th scope="col">Ads</th><th scope="col">Analytics</th><th scope="col">Account</th><th scope="col">Purchases</th><th scope="col">Policy</th></tr></thead>
          <tbody>
            {(chr(10) + "            ").join(rows)}
          </tbody>
        </table>
      </div>

      <div class="law">
        <article class="panel">
          <h3>EEA, UK and Switzerland</h3>
          <p>Our policies are written for the <strong>GDPR</strong>, the <strong>UK GDPR</strong> and the Swiss <strong>FADP</strong>. The data controller is Bilal Safdar, trading as Enigvra Studio.</p>
          <p><strong>Consent first.</strong> In a game with ads or analytics, Google's consent form (a Google-certified consent platform under the IAB TCF) asks you before any ad or analytics data is collected, and you can change your choice at any time in the game's settings. Games with no ads and no analytics need no consent because they collect nothing.</p>
          <p><strong>Your rights:</strong> access, rectification, erasure, restriction, objection, data portability, and withdrawing consent at any time. You may complain to your national data protection authority, the ICO in the UK or the FDPIC in Switzerland.</p>
          <p><strong>Transfers:</strong> where Google or Cloudflare process data outside Europe, transfers rely on the EU&ndash;US Data Privacy Framework or the European Commission's Standard Contractual Clauses.</p>
        </article>
        <article class="panel">
          <h3>United States</h3>
          <p>Our policies include a notice for California (<strong>CCPA as amended by the CPRA</strong>) and the other US states with comprehensive privacy laws.</p>
          <p><strong>We do not sell personal information for money.</strong> In a game with personalised ads, sharing for cross-context advertising can be switched off through the game's ad privacy settings. Games with no ads share nothing.</p>
          <p><strong>Your rights:</strong> to know, access, correct and delete, to opt out of sale or sharing, and not to be treated differently for using any of them. We answer within 45 days and never ask for a password.</p>
          <p><strong>Children (COPPA):</strong> we do not knowingly collect personal information from children under 13. Online accounts and the games with ads or analytics are for players aged 13 and over; the games with no ads and no data collect nothing from anyone.</p>
        </article>
        <article class="panel">
          <h3>Your data, your control</h3>
          <p><strong>On your phone:</strong> every game has a <em>Delete my data</em> button in its privacy settings that erases what it keeps, on the spot. Uninstalling removes it too.</p>
          <p><strong>Online accounts:</strong> delete in the game's online screen; erased immediately, and from backups within 30 days. Server logs hold no name, player id or IP address and are kept for 7 days.</p>
          <p><strong>Permissions:</strong> our games ask for no location, camera, contacts or files. The microphone is used only by online voice chat, only while you switch it on.</p>
          <p><strong>Requests by email</strong> are answered within 30 days.</p>
        </article>
        <article class="panel">
          <h3>This website</h3>
          <p>This site sets <strong>no cookies</strong>, runs <strong>no analytics or trackers</strong>, and loads no fonts or scripts from other sites, so no cookie banner is needed. It is hosted by GitHub Pages, which may log visitors' IP addresses for security under <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a>.</p>
          <p>Links to Google Play take you to Google's site, under Google's own privacy policy.</p>
        </article>
      </div>
    </section>
    </main>

    <footer id="contact">
      <p><strong>Enigvra Studio</strong> is the trading name of Bilal Safdar, the developer and publisher of the games and apps on this page.</p>
      <p>Contact and data requests: <a href="mailto:bilalsafdar3014@gmail.com">bilalsafdar3014@gmail.com</a> &middot; <a href="{POL}">All privacy policies</a> &middot; <a href="sparklogic/">SparkLogic</a></p>
      <p>&copy; 2026 Bilal Safdar, trading as Enigvra Studio. All rights reserved. The game and app names on this page, their icons, and the Enigvra Studio name and logo are trademarks and works of Bilal Safdar. Google Play and the Google Play logo are trademarks of Google LLC. Games marked &ldquo;In development&rdquo; are not yet released; features and content may change before release.</p>
    </footer>
  </div>
  <script type="module">
    const c = document.getElementById('stage');
    const ok = !matchMedia('(prefers-reduced-motion: reduce)').matches && (() => {{ try {{ return !!c.getContext('webgl2'); }} catch (e) {{ return false; }} }})();
    if (ok) {{
      const T = await import('https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js').catch(() => null);
      if (T) {{
        const r = new T.WebGLRenderer({{ canvas: c, alpha: true, antialias: true }});
        r.setPixelRatio(Math.min(devicePixelRatio, 2));
        const sc = new T.Scene(), cam = new T.PerspectiveCamera(50, 1, .1, 100); cam.position.z = 12;
        const names = ['stickbot-brawl','vertex-racer','spark-logic','unjam-lot','cozy-rooms','gate-and-go','studio-tycoon','cut-and-drop','flag-triple-match','block-buster-match'];
        const loader = new T.TextureLoader(), cards = [];
        const geo = new T.PlaneGeometry(1.6, 1.6, 1, 1);
        names.forEach((n, i) => {{
          const tex = loader.load('assets/games/' + n + '.webp'); tex.colorSpace = T.SRGBColorSpace;
          const m = new T.Mesh(geo, new T.MeshBasicMaterial({{ map: tex, transparent: true, opacity: .92, side: T.DoubleSide }}));
          const a = i / names.length * Math.PI * 2;
          m.userData = {{ a, rad: 6 + (i % 3) * 1.6, y: (Math.random() - .5) * 5, sp: .05 + Math.random() * .05, ph: Math.random() * 6 }};
          sc.add(m); cards.push(m);
        }});
        const N = 600, pos = new Float32Array(N * 3);
        for (let i = 0; i < N * 3; i++) pos[i] = (Math.random() - .5) * 40;
        const pg = new T.BufferGeometry(); pg.setAttribute('position', new T.BufferAttribute(pos, 3));
        const pts = new T.Points(pg, new T.PointsMaterial({{ size: .06, color: 0x8ad8ff, transparent: true, opacity: .7 }}));
        sc.add(pts);
        let mx = 0, my = 0;
        addEventListener('pointermove', e => {{ mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }});
        const size = () => {{ const w = innerWidth, h = c.parentElement.offsetHeight; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }};
        size(); addEventListener('resize', size);
        let vis = true; new IntersectionObserver(e => vis = e[0].isIntersecting).observe(c.parentElement);
        const clock = new T.Clock();
        (function loop() {{
          requestAnimationFrame(loop); if (!vis || document.hidden) return;
          const t = clock.getElapsedTime(), wide = cam.aspect > 1.1;
          cards.forEach(m => {{ const d = m.userData, a = d.a + t * d.sp;
            m.position.set((wide ? 4.5 : 0) + Math.cos(a) * d.rad * (wide ? 1.1 : .5), d.y + Math.sin(t + d.ph) * .4, Math.sin(a) * d.rad * .6 - 3);
            m.rotation.set(Math.sin(t * .5 + d.ph) * .3, Math.cos(a) * .5, Math.sin(t * .3 + d.ph) * .15);
            m.material.opacity = wide ? .92 : .35; }});
          pts.rotation.y = t * .01; cam.position.x += (mx * 2 - cam.position.x) * .04; cam.position.y += (-my * 1.5 - cam.position.y) * .04; cam.lookAt(0, 0, 0);
          r.render(sc, cam);
        }})();
        c.classList.add('on');
      }}
    }}
  </script>
  <script>
    (function () {{
      var buttons = document.querySelectorAll('.filters button');
      var cards = document.querySelectorAll('#gamelist .game');
      var count = document.getElementById('count');
      function apply(f) {{
        var n = 0;
        cards.forEach(function (c) {{
          var show = f === 'all' || (' ' + c.getAttribute('data-f') + ' ').indexOf(' ' + f + ' ') !== -1;
          c.hidden = !show; if (show) n++;
        }});
        buttons.forEach(function (b) {{ b.setAttribute('aria-pressed', String(b.getAttribute('data-filter') === f)); }});
        count.textContent = f === 'all' ? 'Showing all ' + n + ' games.' : 'Showing ' + n + ' of ' + cards.length + ' games.';
      }}
      buttons.forEach(function (b) {{ b.addEventListener('click', function () {{ apply(b.getAttribute('data-filter')); }}); }});
    }})();
  </script>
</body>
</html>
'''
open(OUT, "w").write(html)
print("games", n_dev, "nodata", n_nodata, "online", n_online)
