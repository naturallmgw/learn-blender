from svg import *
f = Fig(900, 320)
f.text(20, 28, 'Toon shading: lighting squeezed into flat steps, plus a rim light and an outline', size=15, weight=700, mono=False)
f.add('<defs><radialGradient id="sm" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ff8a33"/><stop offset="1" stop-color="#4a1408"/></radialGradient>'
      '<clipPath id="c2"><circle cx="460" cy="175" r="80"/></clipPath><clipPath id="c3"><circle cx="740" cy="175" r="80"/></clipPath></defs>')
def label(x, t, sub):
    f.text(x, 282, t, size=13, weight=700, anchor='middle')
    f.text(x, 300, sub, size=11, fill='mute', anchor='middle', mono=False)
f.add('<circle cx="180" cy="175" r="80" fill="url(#sm)"/>')
label(180, 'Smooth shading', 'Principled BSDF: light fades gradually')
f.add('<circle cx="460" cy="175" r="80" fill="#73200f"/><circle cx="420" cy="135" r="86" fill="#ff7a1a" clip-path="url(#c2)"/>')
label(460, 'Stepped', 'Shader to RGB → Color Ramp (Constant)')
f.add('<circle cx="740" cy="175" r="86" fill="#111"/><circle cx="740" cy="175" r="80" fill="#73200f"/><circle cx="700" cy="135" r="86" fill="#ff7a1a" clip-path="url(#c3)"/>'
      '<path d="M 783.0 113.6 A 75 75 0 0 1 783.0 236.4" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".9"/>')
label(740, 'Plus rim and outline', 'Layer Weight rim; inverted-hull outline')
f.arrow(275, 175, 365, 175, stroke='acc', sw=2.2)
f.arrow(555, 175, 645, 175, stroke='acc', sw=2.2)
f.save('e6-toon')
