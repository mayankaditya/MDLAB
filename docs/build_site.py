#!/usr/bin/env python3
"""Build the MDLAB website pages from the Markdown documents.

GitHub runs this by itself after an edit (.github/workflows/website.yml).
To run it by hand (needs pandoc):
    python3 docs/build_site.py
Writes index.html, manual.html, guide.html and sitemap.xml in docs/.
"""
import datetime, json, pathlib, re, subprocess

DOCS = pathlib.Path(__file__).resolve().parent
REPO = "https://github.com/mayankaditya/MDLAB"
SITE = "https://mayankaditya.github.io/MDLAB/"
DOI = "https://doi.org/10.1016/j.cpc.2025.109982"
MAIL = "mayankaditya@gmail.com"
# GoatCounter site code (the "xxx" of https://xxx.goatcounter.com), counting website visits without
# cookies. Leave empty to switch counting off. For the visits badge, tick "Allow adding visitor
# counts on your website" in the GoatCounter settings.
GOATCOUNTER = "mayankaditya"


def visits():
    """GoatCounter script and visits badge (empty when GOATCOUNTER is not set)."""
    if not GOATCOUNTER:
        return "", "", ""
    gc = f"https://{GOATCOUNTER}.goatcounter.com"
    script = f'<script data-goatcounter="{gc}/count" async src="//gc.zgo.at/count.js"></script>\n'
    badge = ('\n<img src="https://img.shields.io/badge/dynamic/json?url=' + gc.replace(':', '%3A').replace('/', '%2F')
             + '%2Fcounter%2FTOTAL.json&amp;query=%24.count&amp;label=website%20visits&amp;color=2563eb" '
             'alt="Website visits" height="20">')
    note = ' Visits are counted with <a href="https://www.goatcounter.com">GoatCounter</a>, without cookies.'
    return script, badge, note


def page(name, title, desc, body, extra=""):
    url = SITE + ("" if name == "index.html" else name)
    gc_script, gc_badge, gc_note = visits()
    html = f"""<!DOCTYPE html>
<!-- Made by build_site.py. Edit the Markdown files or that script, not this page. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}images/banner.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="site.css">
{gc_script}{extra}</head>
<body>
<header class="top"><nav class="wrap" aria-label="Main">
<a class="name" href="./">MDLAB</a>
<a href="guide.html">Feature guide</a>
<a href="manual.html">User manual</a>
<a href="{REPO}/tree/main/Examples">Examples</a>
<a href="{DOI}">Paper</a>
<a href="{REPO}">GitHub</a>
</nav></header>
{body}
<footer><div class="wrap"><p class="stats">
<img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmayankaditya%2FMDLAB%2Fstats%2Fviews.json" alt="Repository views" height="20">
<img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmayankaditya%2FMDLAB%2Fstats%2Fdownloads.json" alt="Downloads" height="20">
<img src="https://img.shields.io/github/stars/mayankaditya/MDLAB?style=flat&amp;color=e3b341" alt="GitHub stars" height="20">{gc_badge}</p>
MDLAB is written by M. K. Gupta.
Contact: <a href="mailto:{MAIL}">{MAIL}</a>.{gc_note}</div></footer>
</body>
</html>
"""
    (DOCS / name).write_text(html, encoding="utf-8")


def convert(md):
    """GitHub Markdown to HTML, with equations as MathML."""
    md = re.sub(r"```math\n(.*?)\n```", lambda m: "$$" + m[1].strip() + "$$", md, flags=re.S)
    # GitHub alert boxes
    def alert(m):
        text = re.sub(r"^> ?", "", m[2], flags=re.M)
        return f'<div class="note">\n<strong class="kind">{m[1].capitalize()}</strong>\n\n{text}\n\n</div>\n'
    md = re.sub(r"^> \[!(\w+)\]\n((?:>.*\n?)+)", alert, md, flags=re.M)
    html = subprocess.run(
        ["pandoc", "-f", "gfm+tex_math_dollars", "-t", "html5", "--mathml", "--no-highlight", "--wrap=none"],
        input=md, capture_output=True, text=True, check=True).stdout

    def link(m):
        t = m[1]
        if re.match(r"(https?:|mailto:|#)", t):
            return m[0]
        t = t.replace("USER_MANUAL.md", "manual.html").replace("FEATURE_GUIDE.md", "guide.html")
        if t == "../README.md":
            t = "./"
        elif t.startswith("../"):
            path = t[3:]
            kind = "blob" if re.search(r"(\.\w+|INP_MDLAB)$", path) else "tree"
            t = f"{REPO}/{kind}/main/{path}"
        return f'href="{t}"'
    html = re.sub(r'href="([^"]*)"', link, html)
    return html.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")


def doc(src, name, title, desc):
    md = (DOCS / src).read_text(encoding="utf-8")
    md = re.sub(r"^\[← [^\n]*\n", "", md, count=1, flags=re.M)   # the site has its own navigation
    page(name, title, desc, f'<main class="wrap doc">\n{convert(md)}</main>')


doc("FEATURE_GUIDE.md", "guide.html", "MDLAB feature guide: equations, inputs and outputs for all 18 features",
    "How MDLAB calculates S(Q,E), QENS, phonon density of states, linewidths, diffusion, PDF and diffuse "
    "scattering from LAMMPS, VASP and GPUMD trajectories.")
doc("USER_MANUAL.md", "manual.html", "MDLAB user manual: installation, input file and troubleshooting",
    "User manual for MDLAB: installation, trajectory files, the INP_MDLAB input file, choosing a calculation, "
    "plotting and troubleshooting.")

desc = ("MDLAB calculates neutron and X-ray scattering (S(Q,E), INS, QENS), phonon lifetimes, thermal "
        "conductivity, ion diffusion and structure from LAMMPS, VASP, GPUMD and DL-POLY trajectories.")
ld = {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": "MDLAB",
      "alternateName": "Molecular Dynamics Post-Processing Suite", "description": desc, "url": SITE,
      "codeRepository": REPO, "programmingLanguage": "Fortran", "runtimePlatform": "Linux x86-64",
      "author": {"@type": "Person", "name": "M. K. Gupta"},
      "citation": DOI}
ex = lambda d, t: f'<li><a href="{REPO}/tree/main/Examples/{d}">{t}</a></li>'
body = f"""<div class="hero"><div class="wrap">
<h1>MDLAB: molecular dynamics <span class="nb">post-processing</span> for neutron scattering, thermal and transport properties</h1>
<p>Calculate scattering spectra, phonon lifetimes, thermal conductivity and ion diffusion directly from your LAMMPS, VASP, GPUMD or DL-POLY trajectory.</p>
<a class="btn" href="{REPO}">Open on GitHub</a><a class="btn alt" href="guide.html">Read the feature guide</a>
</div></div>
<main class="wrap">
<h2>What MDLAB calculates</h2>
<p>One trajectory and one text file, <code>INP_MDLAB</code>, give you spectra to compare with inelastic (INS) and quasielastic (QENS) neutron scattering, together with the thermal, transport and structural properties behind them.</p>
<div class="cols">
<div><h3>Neutron and X-ray scattering</h3><ul>
{ex("05_2_SQE", "Single-crystal S(Q,E)")}
{ex("05_4_SQE_Powder", "Powder-averaged S(|Q|,E)")}
{ex("05_1_QENS", "QENS spectra")}
{ex("03_Diffraction", "Diffraction")}
{ex("17_1_Diffuse", "Diffuse scattering")}
</ul></div>
<div><h3>Lattice dynamics and thermal transport</h3><ul>
{ex("01_DOS", "Phonon density of states")}
{ex("05_3_SED", "Spectral energy density")}
{ex("10_1_Linewidth", "Phonon linewidths, lifetimes and thermal conductivity")}
{ex("05_5_TA_LA", "Transverse and longitudinal modes")}
{ex("15_ADP", "Atomic displacement tensors")}
</ul></div>
<div><h3>Ion transport and structure</h3><ul>
{ex("06_MSD", "Mean squared displacement and diffusion")}
{ex("07_Van_Hove", "Van Hove functions")}
{ex("04_PDF", "Pair distribution function")}, <a href="{REPO}/tree/main/Examples/16_3D_PDF">also in 3D</a>
{ex("08_Probability", "Atomic probability density")}
{ex("02_Bond_Angle", "Bond-angle distribution")}
</ul></div>
</div>
<p>Each link opens a ready-to-run example.</p>
<h2>Results from the included examples</h2>
<figure><img src="images/gallery.png" width="1820" height="1066" loading="lazy" alt="Six MDLAB results: single-crystal S(Q,E) of SnTe, spectral energy density of LiAlSiO4, and the neutron-weighted phonon density of states, mean squared displacement, pair distribution function and diffraction pattern of Na3PS4">
<figcaption>S(Q,E) of SnTe, spectral energy density of LiAlSiO<sub>4</sub>, and four properties of the sodium-ion conductor Na<sub>3</sub>PS<sub>4</sub>.</figcaption></figure>
<h2>Supported MD codes</h2>
<div class="scroll"><table><thead><tr><th>MD code</th><th>Trajectory file</th></tr></thead><tbody>
<tr><td>LAMMPS</td><td><code>trajectory.lammpstrj</code>, <code>velocity.lammpstrj</code></td></tr>
<tr><td>VASP</td><td><code>XDATCAR</code></td></tr>
<tr><td>GPUMD</td><td><code>dump.xyz</code></td></tr>
<tr><td>DL-POLY</td><td><code>HISTORY</code></td></tr>
</tbody></table></div>
<p>The <a href="guide.html#2-trajectory-formats">trajectory format guide</a> shows the layout of each file.</p>
<h2>Get MDLAB</h2>
<p>Download the ready-to-run program for 64-bit Linux (and Windows 10/11 through WSL2). Nothing needs to be installed or compiled.</p>
<pre><code>mkdir -p ~/bin &amp;&amp; cd ~/bin
wget {REPO}/raw/main/src/MDLAB
chmod +x MDLAB
export PATH=$HOME/bin:$PATH</code></pre>
<p><strong>Running in parallel.</strong> The executable uses OpenMP only. Start it directly as <code>MDLAB</code>, with <code>OMP_NUM_THREADS</code> set to the number of cores. Do not start it with <code>mpirun</code>: <code>mpirun -np 4</code> would run four identical copies of the same job. The <code>mpirun</code> commands in the feature guide are only for copies compiled from source with MPI.</p>
<p><a href="{REPO}/tree/main/src">Download page and instructions</a>. Then follow the <a href="manual.html">user manual</a> and start with the <a href="{REPO}/tree/main/Examples/01_DOS">density of states example</a>. Questions: <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>Cite MDLAB</h2>
<p>M. K. Gupta, <cite>A molecular dynamics postprocessing tool for analyzing the structure and dynamics of materials</cite>, Computer Physics Communications <strong>320</strong>, 109982 (2026). <a href="{DOI}">doi:10.1016/j.cpc.2025.109982</a></p>
<pre><code>@article{{Gupta2026MDLAB,
  author  = {{Gupta, M. K.}},
  title   = {{A molecular dynamics postprocessing tool for analyzing the structure and dynamics of materials}},
  journal = {{Computer Physics Communications}},
  volume  = {{320}},
  pages   = {{109982}},
  year    = {{2026}},
  doi     = {{10.1016/j.cpc.2025.109982}}
}}</code></pre>
</main>"""
body = re.sub(r'</li>(, <a [^\n]*</a>)', r'\1</li>', body)
page("index.html", "MDLAB: molecular dynamics post-processing for neutron scattering, thermal and transport properties", desc, body,
     f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')

today = datetime.date.today().isoformat()
(DOCS / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>\n" for p in ("", "guide.html", "manual.html"))
    + "</urlset>\n", encoding="utf-8")
