# scene.json (1080x1920, times in seconds)
- `preset`: "purple-gradient" | "red-burn" | "lime-glow". `theme` overrides `accent, base, hero, small, script, y`.
- `duration`: used only without `--video`. `fps`: default 30.
- `captions[]`: `start, end, y?, behind?, exit?:"cut", lines[]`
  - line: `role?: "small"|"hero"|"script"`, `words[{t, at, color?:"accent"}]`, `dx?` (sideways px), `size?`, `overlap?`, `color?:"accent"`, `strikeAt?`
- `cutaways[]`: `start, end, title[{t,at}], items[{src | label, x, y, w?, at}]`
- `elements[]`: `{type:"hud_rec",start,end}` | `{type:"pill",start,end,y,text,icon?,cps?}` | `{type:"ring",start,end,x,y,r?}`
- `punches[]`: `{at, until, scale}` (1.08 to 1.18)
- `transitions[]`: `{at}` blur-zoom, about 0.28 s
