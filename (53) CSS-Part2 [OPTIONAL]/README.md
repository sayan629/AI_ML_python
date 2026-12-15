<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&color=0:7c3aed,50:ec4899,100:f97316&height=300&section=header&text=CSS%20-%20Part%202&fontSize=78&fontColor=ffffff&animation=twinkling&fontAlignY=40&stroke=ffffff&strokeWidth=1" alt="CSS Part 2 banner" width="100%"/>

## 🎨 Optional for AI/ML

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=900&color=EC4899&center=true&vCenter=true&width=780&height=50&lines=Modern+CSS+Beyond+the+Basics;Cascade+%E2%80%A2+Flexbox+%E2%80%A2+Grid+%E2%80%A2+Container+Queries;Animations+%E2%80%A2+Dark+Mode+%E2%80%A2+Accessibility;Styling+AI+and+ML+Apps" alt="Typing SVG" />
</a>

<br/>

<img src="https://img.shields.io/badge/CSS3-Advanced-7c3aed?style=for-the-badge&logo=css3&logoColor=white"/>
<img src="https://img.shields.io/badge/Modern-CSS-ec4899?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Part-2-f97316?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Includes-AI%20and%20ML%20Tips-2ea44f?style=for-the-badge"/>

</div>

<br/>

> [!NOTE]
> **Part 2** goes beyond the basics from Part 1. It covers the **cascade, modern selectors, math functions, gradients, Flexbox and Grid in depth, container queries, transforms, animations, dark mode, accessibility, performance and architecture**, plus a section on **styling AI/ML apps** such as chat UIs, dashboards and Streamlit demos.

> [!TIP]
> Some newer features need a recent browser. Check support on [Can I Use](https://caniuse.com) before shipping them to production.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧭 Table of Contents

<div align="center">

| | | |
|:---:|:---:|:---:|
| **🧬 01**<br/>[Cascade and Layers](#-1-cascade-inheritance-and-layers) | **🔍 02**<br/>[Modern Selectors](#-2-modern-selectors-and-combinators) | **🧮 03**<br/>[Math Functions](#-3-math-functions-and-fluid-sizing) |
| **🌈 04**<br/>[Backgrounds and Shadows](#-4-backgrounds-gradients-and-shadows) | **⚡ 05**<br/>[Flexbox Deep Dive](#-5-flexbox-deep-dive) | **🧩 06**<br/>[Grid Deep Dive](#-6-grid-deep-dive) |
| **📱 07**<br/>[Modern Responsive](#-7-modern-responsive-design) | **🔄 08**<br/>[Transforms](#-8-transforms) | **🎬 09**<br/>[Animations Deep Dive](#-9-animations-deep-dive) |
| **🌗 10**<br/>[Dark Mode](#-10-dark-mode-and-theming) | **🧱 11**<br/>[Nesting and Modern Features](#-11-nesting-and-modern-features) | **♿ 12**<br/>[Accessibility](#-12-accessibility) |
| **🚀 13**<br/>[Performance](#-13-performance) | **📚 14**<br/>[Architecture and Tooling](#-14-architecture-and-tooling) | **🤖 15**<br/>[CSS for AI and ML](#-15-css-for-ai-and-ml-projects) |
| **🎤 16**<br/>[Interview Questions](#-16-interview-questions) | **🧰 17**<br/>[Mini Project Ideas](#-17-mini-project-ideas) | |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧬 1. Cascade, Inheritance and Layers

### 🏆 Who wins when rules conflict?

The browser sorts competing declarations in this order. The first rule that decides the winner stops the process.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#f3e8ff','primaryBorderColor':'#7c3aed','lineColor':'#7c3aed','fontSize':'15px'}}}%%
flowchart TD
    A["1️⃣ Importance and origin<br/>(!important wins)"] --> B["2️⃣ Inline styles"]
    B --> C["3️⃣ Cascade layers<br/>(@layer)"]
    C --> D["4️⃣ Specificity<br/>(ID > class > element)"]
    D --> E["5️⃣ Source order<br/>(the last rule wins)"]
    style A fill:#fecaca,stroke:#ef4444
    style E fill:#bbf7d0,stroke:#22c55e
```

### 🧬 Inheritance

Some properties pass from parent to child automatically; others do not.

<div align="center">

| ✅ Usually inherited | ❌ Not inherited |
|:---|:---|
| `color`, `font-family`, `font-size`, `line-height`, `text-align`, `visibility`, `cursor` | `margin`, `padding`, `border`, `background`, `width`, `height`, `display`, `position` |

</div>

You can control it explicitly with keywords:

<div align="center">

| Keyword | Meaning |
|:---:|:---|
| `inherit` | Take the parent's value |
| `initial` | Reset to the CSS default value |
| `unset` | `inherit` if the property is normally inherited, otherwise `initial` |
| `revert` | Roll back to the browser's default stylesheet |

</div>

```css
a {
  color: inherit;   /* links take the surrounding text color */
}
```

### 🥞 Cascade layers with `@layer`

Layers let you decide priority **by layer order**, not by fighting with specificity.

```css
@layer reset, base, components, utilities;

@layer reset {
  * { margin: 0; box-sizing: border-box; }
}

@layer components {
  .btn { background: royalblue; color: white; }
}

@layer utilities {
  .hidden { display: none; }    /* beats earlier layers, even with lower specificity */
}
```

> [!IMPORTANT]
> Styles that are **not** in any layer beat styles that are in a layer. Layers listed **later** beat layers listed earlier.

### 🎚️ `:is()` and `:where()` specificity

<div align="center">

| Selector | Specificity behavior |
|:---|:---|
| `:is(h1, h2, h3)` | Takes the specificity of its **most specific** argument |
| `:where(h1, h2, h3)` | Always **zero** specificity, so it is easy to override |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔍 2. Modern Selectors and Combinators

### 🔗 Combinators

<div align="center">

| Combinator | Example | Selects |
|:---:|:---|:---|
| (space) | `div p` | Any `p` **inside** a `div` (descendant) |
| `>` | `ul > li` | `li` that are **direct children** of `ul` |
| `+` | `h2 + p` | The `p` **immediately after** an `h2` |
| `~` | `h2 ~ p` | **All** `p` siblings after an `h2` |

</div>

### 🎯 Useful pseudo-classes

```css
li:first-child { font-weight: bold; }
li:last-child  { border-bottom: none; }
li:nth-child(odd)  { background: #f3f4f6; }   /* zebra stripes */
li:nth-child(3n)   { color: crimson; }        /* every 3rd item */

a:not(.button)     { text-decoration: underline; }

input:focus-visible { outline: 3px solid dodgerblue; }  /* keyboard focus only */
form:focus-within   { box-shadow: 0 0 0 3px #bfdbfe; }  /* any child has focus  */
```

### 🪄 The `:has()` selector (a "parent selector")

```css
/* Style a card differently when it contains an image */
.card:has(img) {
  padding: 0;
}

/* Highlight a label when its checkbox is checked */
label:has(input:checked) {
  background: #dcfce7;
}
```

### ✨ Pseudo-elements

```css
.quote::before { content: "“"; font-size: 2rem; }
.quote::after  { content: "”"; }

::selection        { background: #fde68a; }   /* highlighted text */
input::placeholder { color: #9ca3af; }
```

> [!TIP]
> `::before` and `::after` only appear when `content` is set. Use `content: ""` for purely decorative shapes.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧮 3. Math Functions and Fluid Sizing

<div align="center">

| Function | Purpose | Example |
|:---:|:---|:---|
| `calc()` | Mix units in one expression | `width: calc(100% - 2rem);` |
| `min()` | Pick the **smaller** value | `width: min(90%, 1200px);` |
| `max()` | Pick the **larger** value | `font-size: max(1rem, 2vw);` |
| `clamp()` | Value that stays between a **min and max** | `font-size: clamp(1rem, 2.5vw, 2rem);` |

</div>

### 📐 `clamp(min, preferred, max)`: fluid typography without media queries

```css
h1 {
  font-size: clamp(1.75rem, 4vw + 1rem, 3.5rem);
}

.container {
  width: min(92%, 1100px);
  margin-inline: auto;          /* center it */
  padding: clamp(1rem, 3vw, 3rem);
}
```

### 🎨 Handy color helpers

```css
.btn {
  background: royalblue;
  border: 2px solid currentColor;                 /* uses the element's text color */
}

.overlay { background: rgb(0 0 0 / 0.5); }        /* 50% transparent black */
.soft    { background: color-mix(in srgb, royalblue 20%, white); }
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🌈 4. Backgrounds, Gradients and Shadows

### 🖼️ Background properties

```css
.hero {
  background-image: url("hero.jpg");
  background-size: cover;        /* fill the box, crop if needed */
  background-position: center;
  background-repeat: no-repeat;
}
```

### 🌅 Gradients

```css
.linear  { background: linear-gradient(135deg, #264de4, #ec4899); }
.radial  { background: radial-gradient(circle at top, #fde68a, #f97316); }
.conic   { background: conic-gradient(red, yellow, green, blue, red); }
.overlay { background: linear-gradient(rgb(0 0 0 / .6), rgb(0 0 0 / .6)), url("hero.jpg"); }
```

<div align="center">

| Type | Direction of color change |
|:---:|:---|
| `linear-gradient` | Along a straight line (angle or `to right`) |
| `radial-gradient` | Outward from a center point |
| `conic-gradient` | Around a center point, like a pie chart |

</div>

### 🔲 Borders, radius and outline

```css
.card   { border: 1px solid #e5e7eb; border-radius: 16px; }
.avatar { border-radius: 50%; }          /* perfect circle on a square box */
.btn:focus-visible { outline: 3px solid dodgerblue; outline-offset: 3px; }
```

> `outline` is drawn **outside** the box and does **not** change the layout; `border` does.

### 🌑 Shadows

```css
.card {
  box-shadow: 0 10px 25px rgb(0 0 0 / 0.15);   /* x  y  blur  color */
}

h1 {
  text-shadow: 2px 2px 6px rgb(0 0 0 / 0.4);
}
```

### 🧊 Glassmorphism (frosted glass)

```css
.glass {
  background: rgb(255 255 255 / 0.15);
  backdrop-filter: blur(12px);
  border: 1px solid rgb(255 255 255 / 0.3);
  border-radius: 16px;
}
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## ⚡ 5. Flexbox Deep Dive

### 🧭 Container properties

<div align="center">

| Property | Common values | What it controls |
|:---|:---|:---|
| `flex-direction` | `row`, `column`, `row-reverse`, `column-reverse` | The **main axis** |
| `flex-wrap` | `nowrap`, `wrap` | Whether items wrap to a new line |
| `justify-content` | `flex-start`, `center`, `space-between`, `space-around`, `space-evenly` | Alignment on the **main axis** |
| `align-items` | `stretch`, `center`, `flex-start`, `flex-end`, `baseline` | Alignment on the **cross axis** (one line) |
| `align-content` | same as `justify-content` | Spacing between **multiple lines** |
| `gap` | `1rem`, `10px 20px` | Space between items |

</div>

### 🧱 Item properties

<div align="center">

| Property | Meaning |
|:---|:---|
| `flex-grow` | How much extra space the item takes |
| `flex-shrink` | How willing the item is to shrink |
| `flex-basis` | The starting size before growing or shrinking |
| `flex: 1` | Shorthand for `grow shrink basis` (items share space equally) |
| `align-self` | Override `align-items` for one item |
| `order` | Change the visual order |

</div>

```css
.toolbar {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  align-items: center;
}

.toolbar .spacer { flex: 1; }          /* pushes the items after it to the far end */
.toolbar .logout { align-self: flex-end; }
```

### 🎯 Centering cheat sheet

<div align="center">

| Technique | Code |
|:---|:---|
| **Flexbox** | `display: flex; justify-content: center; align-items: center;` |
| **Grid** (shortest) | `display: grid; place-items: center;` |
| **Horizontal only** | `margin-inline: auto;` (needs a set `width`) |
| **Absolute** | `position: absolute; inset: 0; margin: auto;` (needs a set size) |

</div>

### 🦶 Sticky footer pattern

```css
body {
  min-height: 100dvh;
  display: flex;
  flex-direction: column;
}

main { flex: 1; }     /* main grows, footer stays at the bottom */
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧩 6. Grid Deep Dive

### 🧰 Key ideas

<div align="center">

| Feature | Example | Meaning |
|:---|:---|:---|
| **`fr` unit** | `1fr 2fr` | A share of the free space |
| **`repeat()`** | `repeat(3, 1fr)` | Repeat a track pattern |
| **`minmax()`** | `minmax(200px, 1fr)` | A track with a min and max size |
| **Spanning** | `grid-column: span 2;` | Item covers 2 columns |
| **Full row** | `grid-column: 1 / -1;` | From the first to the last line |
| **Shortcut** | `place-items: center;` | Aligns items in both directions |

</div>

### 🪄 Responsive grid with no media queries

```css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
}
```

The browser fits as many 250px+ columns as it can, and the cards reflow on their own.

<div align="center">

| `auto-fit` | `auto-fill` |
|:---|:---|
| Empty tracks **collapse**, so items stretch to fill the row | Empty tracks are **kept**, so items keep their size |

</div>

### 🗺️ Named areas

```css
.layout {
  display: grid;
  grid-template-columns: 220px 1fr;
  grid-template-areas:
    "header  header"
    "sidebar main"
    "footer  footer";
  min-height: 100dvh;
}

header  { grid-area: header; }
aside   { grid-area: sidebar; }
main    { grid-area: main; }
footer  { grid-area: footer; }
```

> [!TIP]
> **Flexbox vs Grid:** use **Flexbox** for one-dimensional rows or columns (navbars, button groups) and **Grid** for two-dimensional page and card layouts.
> Nested grids can inherit parent tracks with `subgrid`; check browser support first.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📱 7. Modern Responsive Design

<div align="center">
  <img src="assets/breakpoints.svg" alt="Mobile-first breakpoints" width="90%"/>
</div>

### 🧱 Mobile-first breakpoints

```css
.grid { display: grid; gap: 1rem; }                       /* mobile: 1 column  */

@media (min-width: 768px)  { .grid { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .grid { grid-template-columns: repeat(3, 1fr); } }
```

### 📦 Container queries

Media queries look at the **screen**. Container queries look at the **parent's size**, which makes components reusable anywhere.

```css
.card-wrapper {
  container-type: inline-size;
}

@container (min-width: 400px) {
  .card {
    display: flex;          /* switch to a horizontal card when there is room */
    gap: 1rem;
  }
}
```

### 🖼️ Responsive media

```css
img, video {
  max-width: 100%;
  height: auto;
}

.thumb {
  aspect-ratio: 16 / 9;
  object-fit: cover;        /* crop instead of stretching */
}
```

### 📏 Newer viewport units

<div align="center">

| Unit | Meaning |
|:---:|:---|
| `svh` | **Small** viewport height (browser toolbars visible) |
| `lvh` | **Large** viewport height (toolbars hidden) |
| `dvh` | **Dynamic** viewport height (updates as toolbars show and hide) |

</div>

```css
.hero { min-height: 100dvh; }   /* avoids the mobile address-bar jump seen with 100vh */
```

### 🎛️ User-preference media features

```css
@media (prefers-color-scheme: dark)   { /* user prefers a dark theme   */ }
@media (prefers-reduced-motion: reduce){ /* user wants less animation  */ }
@media (hover: hover)                  { /* device has a real hover    */ }
@media (orientation: landscape)        { /* wider than tall            */ }
@media print                           { /* styles for printing       */ }
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔄 8. Transforms

<div align="center">
  <img src="assets/transforms.svg" alt="CSS transforms: translate, rotate, scale, skew" width="95%"/>
</div>

```css
.box {
  transform: translate(20px, 10px) rotate(15deg) scale(1.2);
  transform-origin: center;       /* the pivot point */
}
```

<div align="center">

| Function | Effect |
|:---|:---|
| `translate(x, y)` | Move without affecting layout |
| `rotate(deg)` | Spin around `transform-origin` |
| `scale(n)` | Grow or shrink |
| `skew(deg)` | Slant the element |

</div>

> [!IMPORTANT]
> **Order matters.** `translate() rotate()` and `rotate() translate()` give different results, because each function works in the coordinate system left by the previous one.

### 🧊 3D and perspective

```css
.scene { perspective: 800px; }

.card {
  transition: transform 0.6s;
  transform-style: preserve-3d;
}

.card:hover { transform: rotateY(180deg); }    /* a flip effect */
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎬 9. Animations Deep Dive

### 🧩 The animation properties

<div align="center">

| Property | Purpose | Example |
|:---|:---|:---|
| `animation-name` | Which `@keyframes` to use | `pulse` |
| `animation-duration` | How long one cycle takes | `2s` |
| `animation-timing-function` | The speed curve | `ease-in-out`, `cubic-bezier(...)`, `steps(4)` |
| `animation-delay` | Wait before starting | `0.5s` |
| `animation-iteration-count` | How many times | `3`, `infinite` |
| `animation-direction` | Play direction | `normal`, `alternate` |
| `animation-fill-mode` | Styles before or after | `forwards`, `both` |
| `animation-play-state` | Pause or run | `paused`, `running` |

</div>

```css
.dot {
  animation: pulse 1.5s ease-in-out infinite alternate;
}

@keyframes pulse {
  0%   { transform: scale(1);   opacity: 1; }
  50%  { transform: scale(1.3); opacity: .7; }
  100% { transform: scale(1);   opacity: 1; }
}
```

### 🔄 A loading spinner

```css
.spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #e5e7eb;
  border-top-color: #7c3aed;
  border-radius: 50%;
  animation: spin 0.9s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
```

### ⚡ Smooth and cheap animations

<div align="center">

| ✅ Animate these (cheap) | ❌ Avoid animating these (cause layout) |
|:---|:---|
| `transform`, `opacity` | `width`, `height`, `top`, `left`, `margin` |

</div>

### 🙏 Respect users who prefer less motion

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🌗 10. Dark Mode and Theming

Build themes on **CSS variables** so one change restyles the whole page.

```css
:root {
  color-scheme: light dark;       /* lets the browser theme form controls and scrollbars */
  --bg: #ffffff;
  --text: #111827;
  --card: #f3f4f6;
  --accent: #7c3aed;
}

/* Follow the operating system */
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0f172a;
    --text: #e2e8f0;
    --card: #1e293b;
  }
}

/* Or a manual toggle: <html data-theme="dark"> */
[data-theme="dark"] {
  --bg: #0f172a;
  --text: #e2e8f0;
  --card: #1e293b;
}

body { background: var(--bg); color: var(--text); }
.card { background: var(--card); }
```

```js
// Toggle button
document.documentElement.dataset.theme =
  document.documentElement.dataset.theme === "dark" ? "light" : "dark";
```

> [!TIP]
> Variables can have **fallbacks**: `color: var(--accent, royalblue);`

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧱 11. Nesting and Modern Features

### 🪆 Native CSS nesting

No preprocessor needed in modern browsers:

```css
.card {
  padding: 1rem;

  &:hover { box-shadow: 0 8px 20px rgb(0 0 0 / .15); }

  .title { font-weight: 700; }

  @media (min-width: 768px) {
    padding: 2rem;
  }
}
```

### 🌍 Logical properties

They adapt to writing direction (left-to-right or right-to-left languages).

<div align="center">

| Physical | Logical |
|:---|:---|
| `margin-left` / `margin-right` | `margin-inline-start` / `margin-inline-end` |
| `margin-left` + `margin-right` | `margin-inline` |
| `padding-top` + `padding-bottom` | `padding-block` |
| `top`, `right`, `bottom`, `left` | `inset` |

</div>

### 📜 Scroll features

```css
html { scroll-behavior: smooth; }

.carousel {
  display: flex;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
}
.slide {
  flex: 0 0 100%;
  scroll-snap-align: start;
}

header {
  position: sticky;
  top: 0;
  z-index: 10;
}
```

### 🛡️ Feature queries with `@supports`

```css
.layout { display: block; }

@supports (display: grid) {
  .layout { display: grid; }
}
```

### 🎛️ Form styling helpers

```css
input[type="checkbox"], input[type="range"] {
  accent-color: #7c3aed;     /* theme native controls with one line */
}
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## ♿ 12. Accessibility

<div align="center">

| ✅ Do | ❌ Don't |
|:---|:---|
| Keep a **visible focus style** (`:focus-visible`) | Remove `outline` without a replacement |
| Use text/background **contrast** of at least **4.5:1** (3:1 for large text) | Use color alone to show meaning |
| Size text in **`rem`** so users' font settings work | Lock font sizes with `px` everywhere |
| Respect **`prefers-reduced-motion`** | Autoplay large, flashing animations |
| Make click targets comfortably large | Pack tiny links tightly together |

</div>

### 🙈 Visually hidden, but readable by screen readers

```css
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}
```

### 👁️ Hiding techniques compared

<div align="center">

| Technique | Takes up space? | Clickable? | Read by screen readers? |
|:---|:---:|:---:|:---:|
| `display: none` | ❌ No | ❌ No | ❌ No |
| `visibility: hidden` | ✅ Yes | ❌ No | ❌ No |
| `opacity: 0` | ✅ Yes | ✅ **Yes** | ✅ Yes |
| `.sr-only` | ❌ No | n/a | ✅ Yes |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🚀 13. Performance

<div align="center">

| 🏎️ Tip | Why it helps |
|:---|:---|
| **Minify** and compress your CSS | Smaller files download faster |
| Inline **critical CSS**, load the rest later | Faster first paint |
| Animate **`transform` and `opacity`** only | Avoids expensive layout work |
| Avoid layout thrashing (reading and writing layout in a loop) | Prevents repeated reflows |
| Use `content-visibility: auto` on long off-screen sections | Skips rendering until needed |
| Use `font-display: swap` in `@font-face` | Text shows immediately |
| Use `will-change` **sparingly** | Too many hints waste memory |
| Keep selectors **short and flat** | Cheaper to match |

</div>

```css
.long-section {
  content-visibility: auto;
  contain-intrinsic-size: 800px;   /* placeholder height while skipped */
}

@font-face {
  font-family: "MyFont";
  src: url("myfont.woff2") format("woff2");
  font-display: swap;
}
```

### 🔁 Reflow vs repaint

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#f3e8ff','primaryBorderColor':'#7c3aed','lineColor':'#7c3aed','fontSize':'15px'}}}%%
flowchart LR
    A["📐 Layout (reflow)<br/>size or position changes<br/>🐢 expensive"] --> B["🖌️ Paint (repaint)<br/>color or shadow changes<br/>🚶 medium"] --> C["🧩 Composite<br/>transform or opacity<br/>⚡ cheapest"]
    style A fill:#fecaca,stroke:#ef4444
    style B fill:#fde68a,stroke:#f59e0b
    style C fill:#bbf7d0,stroke:#22c55e
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📚 14. Architecture and Tooling

### 🧼 A small modern reset

```css
*, *::before, *::after { box-sizing: border-box; }

body {
  margin: 0;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

img, picture, video, svg { display: block; max-width: 100%; }
input, button, textarea, select { font: inherit; }
```

### 🏷️ Naming with BEM

**Block \_\_ Element -- Modifier**

```css
.card           { }   /* block    */
.card__title    { }   /* element  */
.card__button   { }   /* element  */
.card--featured { }   /* modifier */
```

### 🧭 Ways to organize CSS

<div align="center">

| Approach | Idea | Typical use |
|:---|:---|:---|
| **BEM** | Strict naming convention | Plain CSS or SASS projects |
| **Utility-first** (Tailwind CSS) | Compose small classes in the HTML | Fast UI building in React and similar |
| **CSS Modules** | Scoped class names per component | React and Next.js apps |
| **CSS-in-JS** | Styles written in JavaScript | Component libraries |

</div>

### 🧰 Helpful tools

<div align="center">

| Tool | What it does |
|:---|:---|
| **Browser DevTools** | Inspect, edit and debug styles live |
| **PostCSS + Autoprefixer** | Adds vendor prefixes automatically |
| **Stylelint** | Finds mistakes and enforces style rules |
| **SASS / SCSS** | Variables, nesting, mixins (see Part 1) |
| **Can I Use** | Checks browser support |

</div>

### 📁 A simple folder layout

```text
styles/
├── base/        reset.css, typography.css
├── components/  button.css, card.css, navbar.css
├── layouts/     grid.css, header.css
├── utilities/   spacing.css, helpers.css
└── main.css     imports everything
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🤖 15. CSS for AI and ML Projects

CSS is not required to train models, but it makes **demos, dashboards and chat apps** look professional.

### 💬 Chat interface layout

```css
.chat {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  max-width: 720px;
  margin-inline: auto;
}

.msg {
  max-width: 80%;
  padding: 0.75rem 1rem;
  border-radius: 16px;
}

.msg.user { align-self: flex-end;   background: #7c3aed; color: #fff; }
.msg.bot  { align-self: flex-start; background: #1e293b; color: #e2e8f0; }
```

### ⏳ "Model is thinking" indicator

```css
.typing span {
  display: inline-block;
  width: 8px;
  height: 8px;
  margin: 0 2px;
  border-radius: 50%;
  background: #94a3b8;
  animation: bounce 1.2s infinite ease-in-out;
}
.typing span:nth-child(2) { animation-delay: 0.15s; }
.typing span:nth-child(3) { animation-delay: 0.30s; }

@keyframes bounce {
  0%, 80%, 100% { transform: translateY(0); }
  40%           { transform: translateY(-8px); }
}
```

### 📊 Metrics dashboard grid

```css
.metrics {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 1rem;
}

.metric-card {
  padding: 1.25rem;
  border-radius: 16px;
  background: var(--card);
}
```

Great for cards such as **Accuracy**, **Loss**, **Latency** and **Tokens used**.

### 🐍 Custom CSS in Python tools

**Streamlit**

```python
import streamlit as st

st.markdown(
    """
    <style>
    .stApp { background: #0f172a; }
    h1 { color: #e2e8f0; }
    </style>
    """,
    unsafe_allow_html=True,
)
```

**Jupyter Notebook**

```python
from IPython.display import HTML

HTML("<style>.output_area { font-size: 16px; }</style>")
```

> [!NOTE]
> Other tools such as **Gradio** also accept custom CSS. Check the documentation for your installed version to see where to pass it.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎤 16. Interview Questions

<div align="center">

| ❓ Question | 💡 Short answer |
|:---|:---|
| **`em` vs `rem`?** | `em` is relative to the **parent** font size; `rem` to the **root** font size. |
| **`display: none` vs `visibility: hidden`?** | `none` removes the element from layout; `hidden` keeps its space. |
| **Pseudo-class vs pseudo-element?** | A pseudo-class selects a **state** (`:hover`); a pseudo-element selects a **part** (`::before`). |
| **What is margin collapse?** | Adjacent vertical margins can merge into one, using the larger value. |
| **Flexbox vs Grid?** | Flexbox is **1D**; Grid is **2D**. |
| **How do you center a div?** | `display: grid; place-items: center;` or flex with `justify-content` and `align-items`. |
| **What is specificity?** | The scoring system that decides which rule wins a conflict. |
| **Why isn't `z-index` working?** | It needs a positioned element, or a **stacking context** is trapping it. |
| **`absolute` vs `fixed`?** | `absolute` follows the nearest positioned ancestor; `fixed` follows the viewport. |
| **Reflow vs repaint?** | Reflow recalculates **layout**; repaint redraws **pixels**. Reflow costs more. |
| **What is `box-sizing: border-box`?** | `width` includes padding and border. |
| **Why use CSS variables?** | One value, reused everywhere, and changeable at runtime (themes). |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧰 17. Mini Project Ideas

<div align="center">

| # | Project | Skills practiced |
|:---:|:---|:---|
| 1 | **Glassmorphism login card** | Gradients, `backdrop-filter`, shadows |
| 2 | **Responsive card gallery** | Grid `auto-fit`, `aspect-ratio`, `object-fit` |
| 3 | **Dark mode toggle** | CSS variables, `prefers-color-scheme` |
| 4 | **Chatbot UI** | Flexbox, bubbles, typing indicator |
| 5 | **Pricing section** | Grid, hover transforms, `clamp()` |
| 6 | **Metrics dashboard** | Grid, variables, animations |
| 7 | **Image carousel** | Scroll snap, `overflow`, flex |
| 8 | **Loading screen** | Keyframes, transforms |

</div>

### 🏁 Final advice

- Learn the **cascade** and **specificity** before reaching for `!important`.
- Prefer **Grid + Flexbox**, **variables** and **modern units**.
- Build **mobile-first**, then test on real screens.
- Design for **accessibility** from the start.
- Check **browser support** for newer features.
- Build small projects often. That is how CSS sticks.

> **🚀 With Parts 1 and 2 you now have a strong, modern CSS foundation.**

<br/>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7c3aed,50:ec4899,100:f97316&height=140&section=footer" width="100%"/>

### ✍️ Made with ❤️ by **Sayan Pal**

<a href="https://www.linkedin.com/in/sayanpal04/">
  <img src="https://img.shields.io/badge/Connect%20on%20LinkedIn-Sayan%20Pal-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
</a>

<br/><br/>

<sub>⭐ If this guide helped you, drop a star on the repo and share it with a friend!</sub>

</div>
