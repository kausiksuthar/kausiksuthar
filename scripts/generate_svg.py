import os

os.makedirs("assets", exist_ok=True)

banner_svg = """<svg width="850" height="230" viewBox="0 0 850 230" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050816"/>
      <stop offset="50%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#1e1b4b"/>
    </linearGradient>
    <linearGradient id="neon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#a855f7"/>
      <stop offset="100%" stop-color="#ec4899"/>
    </linearGradient>
  </defs>

  <!-- Cosmic Card Background -->
  <rect width="850" height="230" rx="18" fill="url(#bg)" stroke="#334155" stroke-width="1.5"/>

  <!-- Animated Stars / Particles -->
  <circle cx="95" cy="45" r="2.5" fill="#38bdf8">
    <animate attributeName="cy" values="45;30;45" dur="4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="750" cy="65" r="3" fill="#ec4899">
    <animate attributeName="cy" values="65;45;65" dur="5s" repeatCount="indefinite"/>
  </circle>
  <circle cx="160" cy="185" r="2" fill="#a855f7">
    <animate attributeName="opacity" values="0.2;1;0.2" dur="3s" repeatCount="indefinite"/>
  </circle>
  <circle cx="680" cy="180" r="2.5" fill="#38bdf8">
    <animate attributeName="opacity" values="0.9;0.2;0.9" dur="3.5s" repeatCount="indefinite"/>
  </circle>

  <!-- Main Name -->
  <text x="425" y="95" font-family="Segoe UI, Arial, sans-serif" font-size="36" font-weight="bold" fill="url(#neon)" text-anchor="middle">
    Hi, I'm Kaushik Suthar 👋
  </text>

  <!-- Role / Tagline -->
  <text x="425" y="138" font-family="Consolas, monospace" font-size="16" fill="#e2e8f0" text-anchor="middle">
    Python Developer • Creative Coder • Visual Builder
  </text>

  <!-- Animated Neon Pulse Bar -->
  <rect x="225" y="168" width="400" height="3.5" rx="2" fill="url(#neon)">
    <animate attributeName="width" values="120;420;120" dur="5s" repeatCount="indefinite"/>
    <animate attributeName="x" values="365;215;365" dur="5s" repeatCount="indefinite"/>
  </rect>
</svg>"""

with open("assets/banner.svg", "w", encoding="utf-8") as f:
    f.write(banner_svg)

print("Animated SVG banner generated!")
