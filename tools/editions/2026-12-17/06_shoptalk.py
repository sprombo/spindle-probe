# Shop Talk, Thu Dec 17, 2026. Explainer 1 ties to the Pulse (Dirty Wrap);
# explainer 2 ties to the Deep Dive (ram air turbine). Worked numbers are the
# staff's own, with assumptions stated.

def cube_chart():
    w, h = 800, 320
    left, bot, top = 70, 270, 30
    speeds = [100, 150, 200, 250]
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif"><rect width="%d" height="%d" fill="#fff"/>' % (w, h, w, h, w, h)]
    o.append('<line x1="%d" y1="%d" x2="760" y2="%d" stroke="#000" stroke-width="2"/>' % (left, bot, bot))
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="2"/>' % (left, top, left, bot))
    maxp = 250 ** 3
    for i, s in enumerate(speeds):
        frac = s ** 3 / float(maxp)
        x = left + 40 + i * 170
        hh = (bot - top - 20) * frac
        o.append('<rect x="%d" y="%.1f" width="90" height="%.1f" fill="#555"/>' % (x, bot - hh, hh))
        o.append('<text x="%d" y="%d" font-size="17" text-anchor="middle">%d knots</text>' % (x + 45, bot + 24, s))
        o.append('<text x="%d" y="%.1f" font-size="17" text-anchor="middle" font-weight="bold">%d%%</text>' % (x + 45, bot - hh - 8, round(100 * frac)))
    o.append('<text x="30" y="150" font-size="16" transform="rotate(-90 30 150)" text-anchor="middle">power available</text>')
    o.append('</svg>')
    return "".join(o)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Two explainers. First, how a bug in the Linux kernel's encryption code lets an ordinary user overwrite a file they're only allowed to read, which is the same trick, in a new costume, as two of the most famous Linux exploits ever. Second, the little propeller that kept Flight 143's controls alive, and why its power falls off a cliff when the airplane slows down.",
 "stories": [
  {"id": "dirtywrap", "label": "Explainer · Based on early reports of CVE-2026-145930; details preliminary",
   "headline": "Dirty Wrap: how you get root by writing to a file you can only read",
   "condensed": """**The news:** a researcher disclosed **CVE-2026-145930, "Dirty Wrap,"** a bug in the Linux kernel's built-in TLS encryption (kTLS) that, by early reports, lets an unprivileged local user **write into the kernel's cached copy of a file they can only read**. Point it at a program like **/bin/su**, which runs as root, and the next person to run su runs your code as root. Reports say it affects kernels back to **v4.20 (2018)**, a public proof of concept works on major distributions in their default setup, and **containers are at risk** where the host can load the tls module.

**The fix:** patched stable kernels are out (reports list 6.1.195, 6.6.165, 6.12.122, 6.18.68 and 7.3.9), with distribution kernels following. **The stopgap:** stop the module from loading, with a line like `install tls /bin/false` in a file under /etc/modprobe.d/, and unload it if it's already loaded. Phones are probably fine; Android doesn't typically enable kTLS.

**The idea in one sentence:** the kernel keeps one shared copy of each file in memory, the page cache, and if any code path lets you scribble on that copy, you've changed the file for everyone, permissions or no.""",
   "full": [
    ("The page cache: one copy for everyone", """When a program reads a file on Linux, the kernel doesn't go to the disk every time. It reads the file into memory once, in 4-kilobyte chunks called pages, and keeps them there in the page cache. Every later read of that file, by any program and any user, is served from those same pages. That's why opening a big file the second time is so much faster than the first.

The page cache is shared. If you and root both run /bin/su, you're both executing the same pages in memory. The kernel enforces permissions at the door: your attempt to open /bin/su for writing is refused, because you only have read permission. But once a page is in the cache, the kernel itself can move data in and out of it, and some of the fastest ways to move data hand the kernel references to those very pages rather than copies."""),
    ("Zero-copy: the speed trick with a sharp edge", """Copying data is slow. If a web server wants to send a file over the network, the naive way is to read the file into the program's memory, then write it to the socket, copying it twice. Linux has system calls, notably sendfile() and splice(), that skip the copies: they tell the kernel to send the file's pages straight from the page cache to the network.

Now add encryption. kTLS lets the kernel do TLS encryption itself, so a server can use sendfile() on an encrypted connection. To encrypt, the kernel has to transform the data, and the safe way is to encrypt into a separate buffer. Dirty Wrap, by the early reports, is a bug in the transmit path's bookkeeping, a stale or unchecked "cursor" that tracks where in the data the kernel is. Under the right sequence of calls, the kernel writes encrypted or attacker-controlled bytes back into a page it thinks is its own scratch buffer, but which is actually still a page-cache page of the original file. Sources differ on the exact mechanism, and the full write-up wasn't readable from here, so take the specifics as preliminary.

The result is the same either way: bytes you control end up in the cached copy of a file you can only read. The disk copy isn't changed, so a reboot clears it. But until then, everyone who runs that file runs your version."""),
    ("Third time's the pattern", """If this sounds familiar, it should. In 2016, Dirty COW (CVE-2016-5195) used a race condition in the kernel's copy-on-write logic to write to read-only memory mappings, including the page cache of files like /etc/passwd. In 2022, Dirty Pipe (CVE-2022-0847), found by Max Kellermann, used a flag that wasn't initialized in the kernel's pipe buffers to let splice()-ed page-cache pages be overwritten through a pipe. Dirty Wrap's name tells you the researcher knows the lineage.

Each time, the lesson is the same. Zero-copy designs work by sharing pages across trust boundaries. Every code path that touches a shared page has to be perfectly correct about whether it's allowed to write to it, and the kernel has thousands of such paths written by different people over decades. One wrong assumption, a missing check, a cursor that isn't reset, and the trust boundary has a hole in it."""),
    ("Why it's urgent now, and what to do", """A local privilege escalation needs the attacker to already be running code on the machine, which sounds like a high bar. It isn't, in 2026. Shared hosting, CI build runners, container platforms and any server with a web application bug all hand strangers a way to run code as an ordinary user. A root exploit turns that small foothold into the whole machine, and, on a container host, possibly every other container on it.

The forum detail that matters for servers: Ubuntu 22.04 and 24.04 and SLES on AWS reportedly load the tls module by themselves, so "we don't use kTLS" isn't a defense. For a home Linux box, update when your distribution ships the patched kernel, and add the modprobe line in the meantime if you're comfortable doing so. For anything that runs other people's code, patch now."""),
   ],
   "sources": ["Phoenix Security, CodeSource, Aviatrix, Threatlandscape and Sam James on CVE-2026-145930, Dec 16-17, 2026, via search summaries", "oss-security mailing list post, Dec 16, 2026, as linked from Hacker News", "Dirty COW (CVE-2016-5195) and Dirty Pipe (CVE-2022-0847) public advisories, general reference"]},

  {"id": "rat", "label": "Explainer · Staff worked estimate with stated assumptions",
   "headline": "The ram air turbine: a windmill that runs on airspeed, and why slowing down costs you so much",
   "condensed": """When both of Flight 143's engines stopped, a small propeller dropped out of the 767's belly into the airstream: the **ram air turbine, or RAT**. Spun by the wind of the airplane's own motion, it drives a hydraulic pump that keeps the flight controls working. On many airliners it also drives a generator for essential electronics.

The physics is the same as a wind turbine's: the power available in moving air goes with the **cube of its speed**. Double the airspeed and you get eight times the power; slow down by a fifth and you lose almost half. That's why airspeed was life for Pearson and Quintal twice over: it kept them gliding, and it kept the RAT turning. And it's why the sideslip at the end was so frightening: it partly blanked the airflow to the turbine just as the controls got heavier.""",
   "art": [(cube_chart(), "Relative power available to a ram air turbine at four airspeeds, as a share of the power at 250 knots, at the same altitude. Power scales with speed cubed. Staff chart.")],
   "full": [
    ("The equation", """The kinetic power in a stream of air flowing through an area A at speed v is

> P = ½ ρ A v³

where ρ (rho) is the air's density. A turbine can capture only a fraction of that, called its power coefficient, Cp. Albert Betz proved in 1919 that no open rotor can capture more than 16/27, about 59 percent; real turbines do well to get half that.

The cube comes from two places. The air's kinetic energy goes with v squared, and the amount of air passing through the rotor each second goes with v. Multiply them and you get v cubed."""),
    ("A worked example (assumptions stated)", """I don't have the 767's RAT specifications to hand, so here's an illustrative turbine, not the real one. Assume a rotor 0.8 metres across (area about 0.5 square metres), at 10,000 feet where air density is about 0.905 kg per cubic metre, with a power coefficient of 0.3.

At 220 knots, about 113 metres per second: the air carries about 330 kilowatts through that disk, and the turbine captures about 100 kilowatts.

At 155 knots, about 80 metres per second: about 35 kilowatts captured.

At 110 knots, half the original speed: about 12 kilowatts, one-eighth.

Real RATs have governors that change blade pitch to hold a steady rotor speed, so they don't produce 100 kilowatts at high speed; they're designed to deliver their rated output down to some minimum airspeed and are protected above it. But below that minimum, the cube law takes over and the output collapses. That's the design problem: the turbine has to be small enough to fold into the fuselage and large enough to work at the slowest speed you'll fly on final approach."""),
    ("Where else you'll find one", """RATs are standard on most modern airliners, including the Airbus A380, whose RAT is famously large, and the Boeing 787. Military jets carry them too, and some crop dusters once used small wind-driven pumps on the same principle. On an airliner the RAT is a last-ditch system: in most of the airplane's life it is never deployed in flight except for tests. When it is, it usually means a very bad day, and it has been the difference between a story and a tragedy more than once. US Airways Flight 1549, which ditched in the Hudson in 2009, deployed its RAT after a bird strike took out both engines."""),
   ],
   "sources": ["Betz, A. (1920), 'Das Maximum der theoretisch möglichen Ausnützung des Windes durch Windmotoren,' general reference for the Betz limit", "US Standard Atmosphere (1976) for air density at 10,000 feet", "NTSB, Loss of Thrust in Both Engines, US Airways Flight 1549 (2010)", "Worked numbers are the staff's illustrative estimate; the rotor size and power coefficient are assumptions, not the 767's specifications"]},
 ]}
