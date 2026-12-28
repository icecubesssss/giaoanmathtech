"""Vibrant hand-drawn sketchnote SVG illustration library (v2) for MathTech."""

from __future__ import annotations

SVGS: dict[str, str] = {}

# --- Header botanical vines & sparkles (richer, warmer) ---
SVGS["header_leaves_left"] = """
<svg viewBox="0 0 96 60" width="76" height="48" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M6 50 C20 38, 38 28, 70 18" stroke="#4F774B" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M22 39 C10 27, 13 13, 25 11 C34 18, 32 32, 22 39Z" fill="#BFE0B6" stroke="#4F774B" stroke-width="1.6"/>
  <path d="M39 30 C32 16, 39 5, 51 8 C58 17, 51 27, 39 30Z" fill="#D4EBC9" stroke="#4F774B" stroke-width="1.6"/>
  <path d="M34 36 C48 38, 57 48, 50 55 C38 54, 33 44, 34 36Z" fill="#DFEFD7" stroke="#4F774B" stroke-width="1.6"/>
  <path d="M12 8 L14.5 13 L20 14 L14.5 15.5 L12 21 L9.5 15.5 L4 14 L9.5 13 Z" fill="#F8CE5E" stroke="#9B6E14" stroke-width="1"/>
  <circle cx="66" cy="9" r="3.6" fill="#F8B4A4" stroke="#A64B3A" stroke-width="1.1"/>
  <circle cx="79" cy="36" r="2.8" fill="#F8CE5E" stroke="#9B6E14" stroke-width="1"/>
  <path d="M58 46 Q64 40 70 46 T82 46" stroke="#85A7C4" stroke-width="1.4" stroke-linecap="round"/>
</svg>
"""

SVGS["header_leaves_right"] = """
<svg viewBox="0 0 96 60" width="76" height="48" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M90 50 C76 38, 58 28, 26 18" stroke="#4F774B" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M74 39 C86 27, 83 13, 71 11 C62 18, 64 32, 74 39Z" fill="#BFE0B6" stroke="#4F774B" stroke-width="1.6"/>
  <path d="M57 30 C64 16, 57 5, 45 8 C38 17, 45 27, 57 30Z" fill="#D4EBC9" stroke="#4F774B" stroke-width="1.6"/>
  <path d="M62 36 C48 38, 39 48, 46 55 C58 54, 63 44, 62 36Z" fill="#DFEFD7" stroke="#4F774B" stroke-width="1.6"/>
  <path d="M84 8 L86.5 13 L92 14 L86.5 15.5 L84 21 L81.5 15.5 L76 14 L81.5 13 Z" fill="#F8CE5E" stroke="#9B6E14" stroke-width="1"/>
  <circle cx="30" cy="9" r="3.6" fill="#AED3EE" stroke="#3D6B8E" stroke-width="1.1"/>
  <path d="M18 44 C15 39, 9 41, 12 47 C15 51, 18 53, 18 53 C18 53, 21 51, 24 47 C27 41, 21 39, 18 44Z" fill="#F49B8E" stroke="#9A3F32" stroke-width="1.1"/>
</svg>
"""

SVGS["footer_notebook"] = """
<svg viewBox="0 0 64 34" width="48" height="26" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="6" y="6" width="34" height="23" rx="3.5" fill="#FFFDF7" stroke="#334155" stroke-width="1.5" transform="rotate(-6 22 17)"/>
  <line x1="12" y1="12" x2="32" y2="10" stroke="#7D94B0" stroke-width="1.3"/>
  <line x1="13" y1="17" x2="33" y2="15" stroke="#94A3B8" stroke-width="1.3"/>
  <line x1="14" y1="22" x2="27" y2="20.7" stroke="#94A3B8" stroke-width="1.3"/>
  <path d="M41 26 L54 7 L58 10 L45 29 L40 30 Z" fill="#F8D26E" stroke="#334155" stroke-width="1.4" stroke-linejoin="round"/>
</svg>
"""

SVGS["footer_plant"] = """
<svg viewBox="0 0 42 36" width="32" height="28" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M12 19 L30 19 L27 33 L15 33 Z" fill="#CBE0F2" stroke="#334155" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M21 19 C18 11, 10 9, 9 13 C10 18, 16 19, 21 19Z" fill="#9ECA97" stroke="#3F693B" stroke-width="1.4"/>
  <path d="M21 19 C24 11, 32 9, 33 13 C32 18, 26 19, 21 19Z" fill="#BBE0B3" stroke="#3F693B" stroke-width="1.4"/>
  <path d="M21 19 C18 10, 19 4, 21 3 C23 4, 24 10, 21 19Z" fill="#7FB578" stroke="#3F693B" stroke-width="1.4"/>
</svg>
"""

# --- Lively character / object doodles ---
SVGS["lightbulb"] = """
<svg viewBox="0 0 64 62" width="54" height="52" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="32" cy="27" r="22" fill="#FFF4CC" opacity="0.7"/>
  <path d="M32 11 C23 11, 17 17, 17 25 C17 31, 21 34, 24 39 L40 39 C43 34, 47 31, 47 25 C47 17, 41 11, 32 11Z" fill="#FFE07D" stroke="#2B3A4A" stroke-width="1.8"/>
  <rect x="25" y="39" width="14" height="4.5" rx="2" fill="#DCE4EE" stroke="#2B3A4A" stroke-width="1.5"/>
  <rect x="26.5" y="43.5" width="11" height="4.5" rx="2" fill="#A6B7C9" stroke="#2B3A4A" stroke-width="1.5"/>
  <path d="M28 28 C28 23, 36 23, 36 28" stroke="#9A6B12" stroke-width="1.6" stroke-linecap="round"/>
  <line x1="32" y1="3" x2="32" y2="7.5" stroke="#E09F1F" stroke-width="2" stroke-linecap="round"/>
  <line x1="12" y1="10" x2="15.5" y2="13.5" stroke="#E09F1F" stroke-width="2" stroke-linecap="round"/>
  <line x1="52" y1="10" x2="48.5" y2="13.5" stroke="#E09F1F" stroke-width="2" stroke-linecap="round"/>
  <line x1="6" y1="25" x2="11" y2="25" stroke="#E09F1F" stroke-width="2" stroke-linecap="round"/>
  <line x1="53" y1="25" x2="58" y2="25" stroke="#E09F1F" stroke-width="2" stroke-linecap="round"/>
</svg>
"""

SVGS["warning"] = """
<svg viewBox="0 0 60 60" width="52" height="52" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="30" cy="30" r="24" fill="#FDE1A2" stroke="#2B3A4A" stroke-width="1.8"/>
  <circle cx="30" cy="30" r="19" fill="#FFF3D1" stroke="#D98A2B" stroke-width="1.2" stroke-dasharray="3 2"/>
  <rect x="27" y="15" width="6" height="18" rx="3" fill="#D14434"/>
  <circle cx="30" cy="40.5" r="3.5" fill="#D14434"/>
  <path d="M9 12 L11 15 L14 16 L11 17 L9 20 L7 17 L4 16 L7 15 Z" fill="#F49B8E"/>
</svg>
"""

SVGS["brain_note"] = """
<svg viewBox="0 0 74 68" width="64" height="58" fill="none" xmlns="http://www.w3.org/2000/svg">
  <!-- Cute pink brain -->
  <path d="M22 14 C16 14, 13 19, 15 24 C12 28, 15 34, 21 34 C24 38, 31 39, 35 35 C39 39, 46 38, 49 34 C55 34, 58 28, 55 24 C57 19, 54 14, 48 14 C46 8, 39 7, 35 11 C31 7, 24 8, 22 14Z" fill="#FAD4C8" stroke="#2B3A4A" stroke-width="1.6"/>
  <circle cx="28" cy="23" r="1.7" fill="#2B3A4A"/>
  <circle cx="42" cy="23" r="1.7" fill="#2B3A4A"/>
  <path d="M32 27 Q35 30 38 27" stroke="#2B3A4A" stroke-width="1.4" stroke-linecap="round"/>
  <!-- Notepad held below -->
  <rect x="16" y="34" width="38" height="28" rx="4" fill="#FFFDF5" stroke="#2B3A4A" stroke-width="1.6" transform="rotate(-4 35 48)"/>
  <text x="22" y="53" font-size="11.5" font-family="Mali, sans-serif" font-weight="700" fill="#1E3A5F" transform="rotate(-4 35 48)">NHỚ!</text>
  <circle cx="10" cy="12" r="2.5" fill="#F8CE5E"/>
  <circle cx="62" cy="14" r="2.5" fill="#9BC995"/>
</svg>
"""

SVGS["notebook"] = """
<svg viewBox="0 0 66 60" width="56" height="50" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="6" width="38" height="47" rx="4.5" fill="#FFFDF7" stroke="#2B3A4A" stroke-width="1.7"/>
  <rect x="14" y="10" width="30" height="8" rx="2" fill="#E7F1E5"/>
  <text x="18" y="16.5" font-size="7.5" font-family="Mali, sans-serif" font-weight="700" fill="#2D5A2A">NOTE</text>
  <line x1="16" y1="24" x2="41" y2="24" stroke="#64748B" stroke-width="1.4"/>
  <line x1="16" y1="31" x2="41" y2="31" stroke="#94A3B8" stroke-width="1.3"/>
  <line x1="16" y1="38" x2="36" y2="38" stroke="#94A3B8" stroke-width="1.3"/>
  <line x1="16" y1="45" x2="32" y2="45" stroke="#94A3B8" stroke-width="1.3"/>
  <circle cx="10" cy="14" r="2.2" fill="#CBD5E1" stroke="#2B3A4A" stroke-width="1.2"/>
  <circle cx="10" cy="24" r="2.2" fill="#CBD5E1" stroke="#2B3A4A" stroke-width="1.2"/>
  <circle cx="10" cy="34" r="2.2" fill="#CBD5E1" stroke="#2B3A4A" stroke-width="1.2"/>
  <circle cx="10" cy="44" r="2.2" fill="#CBD5E1" stroke="#2B3A4A" stroke-width="1.2"/>
  <path d="M44 43 L58 17 L62 19.5 L48 45.5 L43 47.5 Z" fill="#F8CE5E" stroke="#2B3A4A" stroke-width="1.4" stroke-linejoin="round"/>
</svg>
"""

SVGS["balance_scale"] = """
<svg viewBox="0 0 84 62" width="74" height="54" fill="none" xmlns="http://www.w3.org/2000/svg">
  <line x1="42" y1="12" x2="42" y2="54" stroke="#2B3A4A" stroke-width="2"/>
  <rect x="26" y="52" width="32" height="5" rx="2.5" fill="#B8D4E8" stroke="#2B3A4A" stroke-width="1.4"/>
  <line x1="14" y1="22" x2="70" y2="14" stroke="#2B3A4A" stroke-width="2" stroke-linecap="round"/>
  <circle cx="42" cy="18" r="3.2" fill="#F8CE5E" stroke="#2B3A4A" stroke-width="1.4"/>
  <path d="M14 22 L7 38 L21 38 Z" fill="#FCE59A" stroke="#2B3A4A" stroke-width="1.3"/>
  <path d="M70 14 L63 30 L77 30 Z" fill="#CFE2C9" stroke="#2B3A4A" stroke-width="1.3"/>
  <text x="10" y="36" font-size="8.5" font-weight="700" fill="#1E3A5F">a</text>
  <text x="67" y="28" font-size="8.5" font-weight="700" fill="#1E3A5F">b</text>
</svg>
"""

SVGS["target_10"] = """
<svg viewBox="0 0 64 64" width="54" height="54" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="30" cy="34" r="22" fill="#FADAD2" stroke="#C94A38" stroke-width="1.6"/>
  <circle cx="30" cy="34" r="14" fill="#FFFDF7" stroke="#C94A38" stroke-width="1.5"/>
  <circle cx="30" cy="34" r="6.5" fill="#F8CE5E" stroke="#9B6E14" stroke-width="1.4"/>
  <line x1="30" y1="34" x2="54" y2="10" stroke="#1E3A5F" stroke-width="2" stroke-linecap="round"/>
  <polygon points="54,10 47,11 53,17" fill="#1E3A5F"/>
  <text x="25" y="37" font-size="8.5" font-weight="700" fill="#7A4F08">10</text>
</svg>
"""

SVGS["calculator_deg"] = """
<svg viewBox="0 0 62 66" width="52" height="56" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="6" width="46" height="54" rx="7" fill="#DCE8F2" stroke="#2B3A4A" stroke-width="1.7"/>
  <rect x="14" y="12" width="34" height="14" rx="3" fill="#E9F5E6" stroke="#4F774B" stroke-width="1.3"/>
  <text x="18" y="22" font-size="9" font-family="Mali, sans-serif" font-weight="700" fill="#1E3A5F">DEG ✓</text>
  <rect x="14" y="31" width="9" height="7" rx="2" fill="#FFFDF7" stroke="#475569" stroke-width="1.1"/>
  <rect x="26.5" y="31" width="9" height="7" rx="2" fill="#FFFDF7" stroke="#475569" stroke-width="1.1"/>
  <rect x="39" y="31" width="9" height="7" rx="2" fill="#FCE59A" stroke="#475569" stroke-width="1.1"/>
  <rect x="14" y="42" width="9" height="7" rx="2" fill="#FFFDF7" stroke="#475569" stroke-width="1.1"/>
  <rect x="26.5" y="42" width="9" height="7" rx="2" fill="#FFFDF7" stroke="#475569" stroke-width="1.1"/>
  <rect x="39" y="42" width="9" height="7" rx="2" fill="#F8B4A4" stroke="#475569" stroke-width="1.1"/>
</svg>
"""

SVGS["clock_120"] = """
<svg viewBox="0 0 62 62" width="52" height="52" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="31" cy="33" r="22" fill="#FFF7DF" stroke="#2B3A4A" stroke-width="1.8"/>
  <circle cx="31" cy="33" r="18" fill="#FFFDF7" stroke="#D9A944" stroke-width="1.1" stroke-dasharray="2.5 2"/>
  <line x1="31" y1="33" x2="31" y2="20" stroke="#1E3A5F" stroke-width="2" stroke-linecap="round"/>
  <line x1="31" y1="33" x2="41" y2="37" stroke="#C94A38" stroke-width="1.8" stroke-linecap="round"/>
  <circle cx="31" cy="33" r="2.2" fill="#1E3A5F"/>
  <path d="M23 9 L39 9" stroke="#2B3A4A" stroke-width="2.2" stroke-linecap="round"/>
  <text x="19" y="47" font-size="7.5" font-weight="700" fill="#8C5A10">120′</text>
</svg>
"""

# --- Math diagrams (bigger, richer pastel fills) ---
SVGS["system_lines"] = """
<svg viewBox="0 0 120 80" width="110" height="74" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="4" y="4" width="112" height="72" rx="6" fill="#F8FBFE" stroke="#D5E3EE" stroke-width="1"/>
  <line x1="12" y1="66" x2="108" y2="66" stroke="#64748B" stroke-width="1.3"/>
  <line x1="22" y1="72" x2="22" y2="10" stroke="#64748B" stroke-width="1.3"/>
  <line x1="14" y1="58" x2="102" y2="16" stroke="#2B5B84" stroke-width="2.2" stroke-linecap="round"/>
  <line x1="18" y1="18" x2="100" y2="60" stroke="#C95A49" stroke-width="2.2" stroke-linecap="round"/>
  <circle cx="58" cy="37" r="4.2" fill="#F8CE5E" stroke="#1E293B" stroke-width="1.5"/>
  <text x="64" y="34" font-size="9.5" font-family="Mali, sans-serif" font-weight="700" fill="#1E293B">(x₀; y₀)</text>
  <text x="103" y="63" font-size="9" font-weight="700" fill="#475569">x</text>
  <text x="13" y="16" font-size="9" font-weight="700" fill="#475569">y</text>
</svg>
"""

SVGS["ineq_ray"] = """
<svg viewBox="0 0 156 46" width="144" height="42" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="2" width="152" height="42" rx="6" fill="#F9FCF8" stroke="#D5E5D2" stroke-width="1"/>
  <line x1="10" y1="26" x2="146" y2="26" stroke="#334155" stroke-width="1.8"/>
  <polygon points="146,26 138,22 138,30" fill="#334155"/>
  <line x1="16" y1="19" x2="24" y2="33" stroke="#C95A49" stroke-width="1.5"/>
  <line x1="27" y1="19" x2="35" y2="33" stroke="#C95A49" stroke-width="1.5"/>
  <line x1="38" y1="19" x2="46" y2="33" stroke="#C95A49" stroke-width="1.5"/>
  <line x1="49" y1="19" x2="57" y2="33" stroke="#C95A49" stroke-width="1.5"/>
  <line x1="60" y1="19" x2="68" y2="33" stroke="#C95A49" stroke-width="1.5"/>
  <line x1="75" y1="26" x2="138" y2="26" stroke="#2D7A4F" stroke-width="3.6"/>
  <path d="M78 15 L72 15 L72 37 L78 37" stroke="#2D7A4F" stroke-width="2" fill="none"/>
  <text x="69" y="13" font-size="10" font-weight="700" fill="#1E293B">a</text>
  <text x="98" y="17" font-size="10" font-weight="700" fill="#2D7A4F">x ≥ a</text>
</svg>
"""

SVGS["right_triangle"] = """
<svg viewBox="0 0 132 90" width="122" height="84" fill="none" xmlns="http://www.w3.org/2000/svg">
  <polygon points="22,72 22,16 114,72" fill="#E8F4E5" stroke="#2B3A4A" stroke-width="2" stroke-linejoin="round"/>
  <polyline points="22,61 33,61 33,72" stroke="#2B3A4A" stroke-width="1.5"/>
  <path d="M90,72 A24,24 0 0,1 94,60" stroke="#C95A49" stroke-width="1.8" fill="none"/>
  <text x="10" y="16" font-size="11" font-weight="700" fill="#1E293B">C</text>
  <text x="10" y="79" font-size="11" font-weight="700" fill="#1E293B">A</text>
  <text x="117" y="79" font-size="11" font-weight="700" fill="#1E293B">B</text>
  <text x="79" y="67" font-size="10.5" font-weight="700" fill="#C95A49">α</text>
  <text x="3" y="48" font-size="9.5" font-weight="700" fill="#2B5B84">đối</text>
  <text x="58" y="85" font-size="9.5" font-weight="700" fill="#2D7A4F">kề</text>
  <text x="62" y="38" font-size="9.5" font-weight="700" fill="#9A4838" transform="rotate(31 62 38)">huyền</text>
</svg>
"""

SVGS["angle_elev"] = """
<svg viewBox="0 0 138 80" width="128" height="74" fill="none" xmlns="http://www.w3.org/2000/svg">
  <line x1="10" y1="66" x2="128" y2="66" stroke="#475569" stroke-width="1.7"/>
  <rect x="100" y="14" width="18" height="52" rx="2" fill="#D5E7F5" stroke="#2B3A4A" stroke-width="1.6"/>
  <rect x="104" y="21" width="4" height="5" fill="#FFFDF7"/><rect x="111" y="21" width="4" height="5" fill="#FFFDF7"/>
  <rect x="104" y="31" width="4" height="5" fill="#FFFDF7"/><rect x="111" y="31" width="4" height="5" fill="#FFFDF7"/>
  <line x1="20" y1="66" x2="100" y2="14" stroke="#C95A49" stroke-width="1.8" stroke-dasharray="4 2.5"/>
  <path d="M40,66 A20,20 0 0,0 37,55" stroke="#2D7A4F" stroke-width="1.8"/>
  <text x="43" y="61" font-size="10" font-weight="700" fill="#2D7A4F">α</text>
  <text x="122" y="44" font-size="10.5" font-weight="700" fill="#2B5B84">h</text>
  <text x="56" y="77" font-size="10" font-weight="700" fill="#475569">d</text>
</svg>
"""

SVGS["circle_tangent"] = """
<svg viewBox="0 0 120 88" width="108" height="80" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="46" cy="44" r="30" fill="#EEF6FC" stroke="#2B5B84" stroke-width="1.9"/>
  <circle cx="46" cy="44" r="2.5" fill="#1E293B"/>
  <line x1="76" y1="6" x2="76" y2="82" stroke="#C95A49" stroke-width="2"/>
  <line x1="46" y1="44" x2="76" y2="44" stroke="#2D7A4F" stroke-width="1.8"/>
  <polyline points="68,44 68,36 76,36" stroke="#2B3A4A" stroke-width="1.4"/>
  <circle cx="76" cy="44" r="3" fill="#C95A49"/>
  <text x="34" y="47" font-size="10" font-weight="700" fill="#1E293B">O</text>
  <text x="57" y="40" font-size="10" font-weight="700" fill="#2D7A4F">R</text>
  <text x="81" y="47" font-size="10" font-weight="700" fill="#C95A49">H</text>
  <text x="82" y="18" font-size="10" font-weight="700" fill="#C95A49">d</text>
</svg>
"""

SVGS["two_tangents"] = """
<svg viewBox="0 0 130 84" width="118" height="76" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="42" cy="42" r="26" fill="#EEF6FC" stroke="#2B5B84" stroke-width="1.9"/>
  <circle cx="42" cy="42" r="2.4" fill="#1E293B"/>
  <line x1="118" y1="42" x2="52" y2="18" stroke="#C95A49" stroke-width="2"/>
  <line x1="118" y1="42" x2="52" y2="66" stroke="#C95A49" stroke-width="2"/>
  <line x1="42" y1="42" x2="118" y2="42" stroke="#2D7A4F" stroke-width="1.5" stroke-dasharray="3.5 2"/>
  <line x1="42" y1="42" x2="52" y2="18" stroke="#64748B" stroke-width="1.3"/>
  <line x1="42" y1="42" x2="52" y2="66" stroke="#64748B" stroke-width="1.3"/>
  <circle cx="118" cy="42" r="3" fill="#1E293B"/>
  <text x="30" y="45" font-size="10" font-weight="700" fill="#1E293B">O</text>
  <text x="50" y="13" font-size="10" font-weight="700" fill="#1E293B">A</text>
  <text x="50" y="79" font-size="10" font-weight="700" fill="#1E293B">B</text>
  <text x="116" y="34" font-size="10.5" font-weight="700" fill="#C95A49">M</text>
</svg>
"""

SVGS["inscribed_angle"] = """
<svg viewBox="0 0 108 86" width="96" height="76" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="54" cy="44" r="34" fill="#FFFDF7" stroke="#2B5B84" stroke-width="1.9"/>
  <circle cx="54" cy="44" r="2.4" fill="#1E293B"/>
  <line x1="54" y1="10" x2="26" y2="63" stroke="#2D7A4F" stroke-width="1.8"/>
  <line x1="54" y1="10" x2="82" y2="63" stroke="#2D7A4F" stroke-width="1.8"/>
  <line x1="54" y1="44" x2="26" y2="63" stroke="#C95A49" stroke-width="1.6" stroke-dasharray="3 2"/>
  <line x1="54" y1="44" x2="82" y2="63" stroke="#C95A49" stroke-width="1.6" stroke-dasharray="3 2"/>
  <path d="M45,52 A13,13 0 0,0 63,52" stroke="#C95A49" stroke-width="1.6" fill="none"/>
  <path d="M48,21 A13,13 0 0,0 60,21" stroke="#2D7A4F" stroke-width="1.6" fill="none"/>
  <text x="58" y="12" font-size="10" font-weight="700" fill="#2D7A4F">M</text>
  <text x="50" y="39" font-size="9.5" font-weight="700" fill="#1E293B">O</text>
  <text x="14" y="71" font-size="10" font-weight="700" fill="#1E293B">A</text>
  <text x="84" y="71" font-size="10" font-weight="700" fill="#1E293B">B</text>
</svg>
"""

SVGS["parabola_both"] = """
<svg viewBox="0 0 136 80" width="124" height="72" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="2" width="132" height="76" rx="6" fill="#FBFDF9" stroke="#DCE5D7" stroke-width="1"/>
  <line x1="8" y1="58" x2="62" y2="58" stroke="#64748B" stroke-width="1.2"/>
  <line x1="35" y1="69" x2="35" y2="10" stroke="#64748B" stroke-width="1.2"/>
  <path d="M14 14 Q35 102 56 14" stroke="#2B5B84" stroke-width="2.2" fill="none"/>
  <text x="20" y="74" font-size="9.5" font-weight="700" fill="#2B5B84">a &gt; 0</text>
  <line x1="74" y1="22" x2="128" y2="22" stroke="#64748B" stroke-width="1.2"/>
  <line x1="101" y1="69" x2="101" y2="10" stroke="#64748B" stroke-width="1.2"/>
  <path d="M80 65 Q101 -22 122 65" stroke="#C95A49" stroke-width="2.2" fill="none"/>
  <text x="86" y="74" font-size="9.5" font-weight="700" fill="#C95A49">a &lt; 0</text>
</svg>
"""

SVGS["parabola_line"] = """
<svg viewBox="0 0 108 80" width="98" height="72" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="2" width="104" height="76" rx="6" fill="#F8FBFE" stroke="#D5E3EE" stroke-width="1"/>
  <line x1="10" y1="64" x2="98" y2="64" stroke="#64748B" stroke-width="1.2"/>
  <line x1="54" y1="72" x2="54" y2="8" stroke="#64748B" stroke-width="1.2"/>
  <path d="M18 12 Q54 116 90 12" stroke="#2B5B84" stroke-width="2.1" fill="none"/>
  <line x1="12" y1="50" x2="96" y2="18" stroke="#C95A49" stroke-width="1.9"/>
  <circle cx="33" cy="42" r="3.4" fill="#F8CE5E" stroke="#1E293B" stroke-width="1.3"/>
  <circle cx="79" cy="24.5" r="3.4" fill="#F8CE5E" stroke="#1E293B" stroke-width="1.3"/>
  <text x="17" y="39" font-size="9.5" font-weight="700" fill="#1E293B">A</text>
  <text x="83" y="21" font-size="9.5" font-weight="700" fill="#1E293B">B</text>
</svg>
"""

SVGS["bar_chart"] = """
<svg viewBox="0 0 124 78" width="114" height="72" fill="none" xmlns="http://www.w3.org/2000/svg">
  <line x1="14" y1="64" x2="114" y2="64" stroke="#334155" stroke-width="1.7"/>
  <line x1="14" y1="64" x2="14" y2="10" stroke="#334155" stroke-width="1.7"/>
  <rect x="24" y="40" width="16" height="24" rx="2" fill="#AED3EE" stroke="#2B5B84" stroke-width="1.4"/>
  <rect x="47" y="16" width="16" height="48" rx="2" fill="#BFE0B6" stroke="#3F693B" stroke-width="1.4"/>
  <rect x="70" y="28" width="16" height="36" rx="2" fill="#FDE18E" stroke="#9B6E14" stroke-width="1.4"/>
  <rect x="93" y="46" width="16" height="18" rx="2" fill="#F8B9AA" stroke="#A64B3A" stroke-width="1.4"/>
</svg>
"""

SVGS["pie_chart"] = """
<svg viewBox="0 0 88 80" width="84" height="76" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="44" cy="40" r="31" fill="#C4E2BD" stroke="#2B3A4A" stroke-width="1.7"/>
  <path d="M44 40 L44 9 A31 31 0 0 1 73 52 Z" fill="#AED3EE" stroke="#2B3A4A" stroke-width="1.5"/>
  <path d="M44 40 L73 52 A31 31 0 0 1 26 65 Z" fill="#FDE18E" stroke="#2B3A4A" stroke-width="1.5"/>
  <text x="50" y="30" font-size="9" font-weight="700" fill="#1E293B">35%</text>
  <text x="19" y="36" font-size="9" font-weight="700" fill="#1E293B">40%</text>
  <text x="40" y="59" font-size="9" font-weight="700" fill="#1E293B">25%</text>
</svg>
"""

SVGS["dice_coin"] = """
<svg viewBox="0 0 116 70" width="108" height="64" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="12" width="42" height="42" rx="8" fill="#FFFDF7" stroke="#2B3A4A" stroke-width="1.8"/>
  <circle cx="21" cy="23" r="3.2" fill="#D14434"/>
  <circle cx="41" cy="23" r="3.2" fill="#D14434"/>
  <circle cx="31" cy="33" r="3.2" fill="#D14434"/>
  <circle cx="21" cy="43" r="3.2" fill="#D14434"/>
  <circle cx="41" cy="43" r="3.2" fill="#D14434"/>
  <circle cx="85" cy="34" r="22" fill="#FDE18E" stroke="#9B6E14" stroke-width="1.8"/>
  <circle cx="85" cy="34" r="17" fill="none" stroke="#C99A2E" stroke-width="1.2" stroke-dasharray="3 2"/>
  <text x="74" y="38" font-size="12" font-weight="700" fill="#7A5B14">S/N</text>
</svg>
"""

SVGS["tree_prob"] = """
<svg viewBox="0 0 124 72" width="114" height="66" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="14" cy="36" r="5" fill="#F8CE5E" stroke="#2B3A4A" stroke-width="1.4"/>
  <line x1="19" y1="34" x2="50" y2="18" stroke="#2B5B84" stroke-width="1.6"/>
  <line x1="19" y1="38" x2="50" y2="54" stroke="#C95A49" stroke-width="1.6"/>
  <circle cx="55" cy="18" r="7" fill="#D5E7F5" stroke="#2B5B84" stroke-width="1.4"/>
  <text x="52" y="21" font-size="8.5" font-weight="700" fill="#1E3A5F">S</text>
  <circle cx="55" cy="54" r="7" fill="#FADAD2" stroke="#C95A49" stroke-width="1.4"/>
  <text x="51.5" y="57" font-size="8.5" font-weight="700" fill="#8C3325">N</text>
  <line x1="62" y1="16" x2="94" y2="10" stroke="#4F774B" stroke-width="1.4"/>
  <line x1="62" y1="20" x2="94" y2="26" stroke="#4F774B" stroke-width="1.4"/>
  <line x1="62" y1="52" x2="94" y2="46" stroke="#4F774B" stroke-width="1.4"/>
  <line x1="62" y1="56" x2="94" y2="62" stroke="#4F774B" stroke-width="1.4"/>
  <text x="98" y="13" font-size="8.5" font-weight="700" fill="#1E293B">SS</text>
  <text x="98" y="29" font-size="8.5" font-weight="700" fill="#1E293B">SN</text>
  <text x="98" y="49" font-size="8.5" font-weight="700" fill="#1E293B">NS</text>
  <text x="98" y="65" font-size="8.5" font-weight="700" fill="#1E293B">NN</text>
</svg>
"""

SVGS["cyclic_quad"] = """
<svg viewBox="0 0 104 86" width="96" height="80" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="52" cy="43" r="34" fill="#F2F8FC" stroke="#2B5B84" stroke-width="1.8"/>
  <polygon points="33,15 78,22 80,61 25,64" fill="#E3F2DF" fill-opacity="0.78" stroke="#2D7A4F" stroke-width="1.9" stroke-linejoin="round"/>
  <text x="23" y="14" font-size="10.5" font-weight="700" fill="#1E293B">A</text>
  <text x="80" y="20" font-size="10.5" font-weight="700" fill="#1E293B">B</text>
  <text x="84" y="67" font-size="10.5" font-weight="700" fill="#1E293B">C</text>
  <text x="12" y="69" font-size="10.5" font-weight="700" fill="#1E293B">D</text>
</svg>
"""

SVGS["circum_in_circle"] = """
<svg viewBox="0 0 104 86" width="96" height="80" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="52" cy="44" r="35" fill="#F4F9FD" stroke="#2B5B84" stroke-width="1.8"/>
  <polygon points="52,9 21,62 83,62" fill="#FFFDF7" fill-opacity="0.85" stroke="#2B3A4A" stroke-width="1.8" stroke-linejoin="round"/>
  <circle cx="52" cy="44" r="17.5" fill="#E6F3E3" fill-opacity="0.8" stroke="#C95A49" stroke-width="1.6" stroke-dasharray="3.5 2"/>
  <circle cx="52" cy="44" r="2.4" fill="#1E293B"/>
  <text x="56" y="47" font-size="9.5" font-weight="700" fill="#1E293B">O</text>
</svg>
"""

SVGS["cylinder"] = """
<svg viewBox="0 0 96 88" width="88" height="80" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M20 20 L20 67 A28 10 0 0 0 76 67 L76 20 Z" fill="#D5E8F6" stroke="#2B5B84" stroke-width="1.8"/>
  <ellipse cx="48" cy="20" rx="28" ry="10" fill="#EEF7FD" stroke="#2B5B84" stroke-width="1.8"/>
  <path d="M20 67 A28 10 0 0 1 76 67" stroke="#2B5B84" stroke-width="1.3" stroke-dasharray="3 2.5"/>
  <line x1="48" y1="20" x2="76" y2="20" stroke="#C95A49" stroke-width="1.8"/>
  <line x1="48" y1="20" x2="48" y2="67" stroke="#2D7A4F" stroke-width="1.6" stroke-dasharray="3.5 2"/>
  <text x="58" y="16" font-size="10" font-weight="700" fill="#C95A49">R</text>
  <text x="36" y="48" font-size="10" font-weight="700" fill="#2D7A4F">h</text>
</svg>
"""

SVGS["cone"] = """
<svg viewBox="0 0 96 88" width="88" height="80" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M48 10 L18 67 A30 10 0 0 0 78 67 Z" fill="#DFF0DC" stroke="#3F6E3B" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M18 67 A30 10 0 0 1 78 67" stroke="#3F6E3B" stroke-width="1.3" stroke-dasharray="3 2.5"/>
  <line x1="48" y1="10" x2="48" y2="67" stroke="#2B5B84" stroke-width="1.6" stroke-dasharray="3.5 2"/>
  <line x1="48" y1="67" x2="78" y2="67" stroke="#C95A49" stroke-width="1.8"/>
  <text x="37" y="47" font-size="10" font-weight="700" fill="#2B5B84">h</text>
  <text x="59" y="63" font-size="10" font-weight="700" fill="#C95A49">R</text>
  <text x="67" y="38" font-size="10" font-weight="700" fill="#3F6E3B">l</text>
</svg>
"""

SVGS["sphere"] = """
<svg viewBox="0 0 92 88" width="84" height="80" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="46" cy="44" r="32" fill="#FDEBD2" stroke="#9A5B25" stroke-width="1.8"/>
  <ellipse cx="46" cy="44" rx="32" ry="11" fill="none" stroke="#9A5B25" stroke-width="1.3" stroke-dasharray="3.5 2.5"/>
  <circle cx="46" cy="44" r="2.4" fill="#1E293B"/>
  <line x1="46" y1="44" x2="78" y2="44" stroke="#C95A49" stroke-width="1.8"/>
  <text x="59" y="40" font-size="10.5" font-weight="700" fill="#C95A49">R</text>
</svg>
"""
