"""The page about video codecs on Linux (/linux-codecs/): Summit for Linux opens it from a video it has no
decoder for and from Preferences (src/core/VideoCodecHelp.cpp, HelpPage: keep the path and the ids fedora,
fedora-atomic, debian-ubuntu and appimage). Written from Summit's docs/linux.md, "Video codecs". The commands
were run on 23 December 2026 in containers of Fedora 42 to 45, Fedora Silverblue 45, Ubuntu 24.04 and 26.04
and Debian 13, and GStreamer listed the decoders afterwards."""

FEDORA = 'sudo dnf install openh264 gstreamer1-plugin-openh264 gstreamer1-plugin-libav'
FEDORA_REPO = 'sudo dnf config-manager setopt fedora-cisco-openh264.enabled=1'
FUSION = ('sudo dnf install https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm\n'
          'sudo dnf install gstreamer1-plugin-libav libavcodec-freeworld')
ATOMIC = 'sudo rpm-ostree override remove noopenh264 --install openh264 --install gstreamer1-plugin-openh264'
DEBIAN = 'sudo apt update\nsudo apt install gstreamer1.0-libav gstreamer1.0-plugins-bad'
CHECK = 'gst-inspect-1.0 | grep -iE "h26[45].*dec"'


def build(h):
    cmd = h.command
    systems = [('fedora', 'Fedora'), ('fedora-atomic', 'Silverblue and Kinoite'), ('debian-ubuntu', 'Debian and Ubuntu'), ('appimage', 'AppImage')]
    jump = ''.join(f'<a class="btn ghost small" href="#{id_}">{name}</a>' for id_, name in systems)

    def card(id_, title, arch, text):
        return (f'<section class="dl-card" id="{id_}"><div class="dl-head"><span class="ficon">{h.plogo("linux")}</span><div><h2>{title}</h2>'
                f'<p class="arch">{arch}</p></div></div>{text}</section>')

    body = f'''<section class="page-hero"><div class="wrap">
{h.eyebrow('Summit for Linux')}<h1>Make every video <span class="grad">play.</span></h1>
<p class="lead">Many sites have their videos only in H.264. Some Linux systems come without a decoder for it, so those videos stay black or never start. The decoders are one command away.</p>
<nav class="dl-jump" aria-label="Go to your system">{jump}</nav></div></section>
<div class="wrap download-page">
<section class="dl-card featured" id="in-summit">
<div class="dl-head"><span class="ficon">{h.icon('download')}</span><div><h2>Let Summit do it</h2><p class="arch">Fedora · Debian · Ubuntu</p></div></div>
<p>Open <strong>Preferences › General › Browsing</strong> and find <strong>Video codecs</strong>. It says what this computer can play. If your distribution has what is missing, <strong>Install…</strong> gets it: your system asks for your password, and Summit never sees it. Then quit Summit and open it again.</p>
<p>If there is no such row, your Summit is older than this feature: update it, or use the commands below.</p></section>

{card('fedora', 'Fedora', 'Workstation, KDE Plasma and other editions', f"""<p>Fedora’s own OpenH264 package is a stand-in that decodes nothing. This replaces it with Cisco’s OpenH264, from a repository that Fedora sets up for it:</p>
{cmd(FEDORA)}
<p>Quit Summit and open it again afterwards. If <code>dnf</code> cannot find <code>openh264</code>, turn that repository on first:</p>
{cmd(FEDORA_REPO)}
<h3 class="dl-os" id="hevc">HEVC (H.265)</h3>
<p class="small muted">Few sites need it. Fedora does not have an HEVC decoder. <a href="https://rpmfusion.org/">RPM Fusion</a>, a repository run by volunteers and not part of Fedora, does. This adds that repository, then FFmpeg’s decoders for HEVC and H.264:</p>
{cmd(FUSION)}""")}

{card('fedora-atomic', 'Fedora Silverblue and Kinoite', 'Image-based editions', f"""<p>The system’s files are read-only here, so Summit cannot install the codecs for you. This swaps the stand-in for Cisco’s OpenH264 in the next system image:</p>
{cmd(ATOMIC)}
<p>Restart the computer to use it.</p>""")}

{card('debian-ubuntu', 'Debian and Ubuntu', 'Also Linux Mint and other systems based on them', f"""<p>Summit’s packages bring decoders for H.264 and HEVC with them. If they are missing, or a video in an older format does not play, this installs them and FFmpeg’s:</p>
{cmd(DEBIAN)}
<p>Quit Summit and open it again afterwards. On Ubuntu both packages are in the <em>universe</em> section, which is on by default.</p>""")}

{card('appimage', 'AppImage', 'Arch, openSUSE and others', f"""<p>The AppImage has an H.264 decoder inside and does not use the codecs of your system, so installing them changes nothing. HEVC plays only if your graphics card can decode it.</p>
<p>On Fedora, Debian and Ubuntu, use <a href="{h.u('/download/')}#linux">Summit’s packages</a> instead: they use the codecs above.</p>""")}

<section class="section dl-extra">
<div class="card"><h3>{h.icon('terminal', 'icon tiny')} See what you have</h3><p>This lists the H.264 and HEVC decoders that GStreamer, which plays Summit’s videos, can find. On Debian and Ubuntu, <code>gst-inspect-1.0</code> is in the package <code>gstreamer1.0-tools</code>. On Fedora the stand-in is listed too, as <code>openh264dec</code>.</p>{cmd(CHECK)}</div>
<div class="card"><h3>{h.icon('shield', 'icon tiny')} Not a codec problem?</h3><p>Some subscription video services encrypt their videos with Widevine, which Summit does not support. Nothing on this page changes that.</p></div>
<div class="card"><h3>{h.icon('spark', 'icon tiny')} Still black?</h3><p>Tell us the site, your distribution and its version, and your graphics card.</p><a class="text-link" href="{h.ISSUES}">Open an issue {h.icon('arrow', 'icon tiny')}</a></div>
</section></div>'''
    h.page('/linux-codecs/', 'Video codecs on Linux', 'Videos stay black or do not start in Summit on Linux? Install the H.264 and HEVC codecs on Fedora, '
           'Fedora Silverblue, Debian and Ubuntu.', body, '/download/')
