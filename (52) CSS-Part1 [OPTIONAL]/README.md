<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&color=0:264de4,50:7c3aed,100:ec4899&height=300&section=header&text=CSS%20-%20Part%201&fontSize=78&fontColor=ffffff&animation=twinkling&fontAlignY=40&stroke=ffffff&strokeWidth=1" alt="CSS Part 1 banner" width="100%"/>

## 🎨 Optional for AI/ML

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=900&color=7C3AED&center=true&vCenter=true&width=760&height=50&lines=From+Beginner+to+Advanced;Selectors+%E2%80%A2+Box+Model+%E2%80%A2+Flexbox+%E2%80%A2+Grid;Responsive+Design+and+Animations;Theory+%2B+Practical+Code+Examples" alt="Typing SVG" />
</a>

<br/>

<img src="https://img.shields.io/badge/CSS3-264de4?style=for-the-badge&logo=css3&logoColor=white"/>
<img src="https://img.shields.io/badge/Frontend-Development-2ea44f?style=for-the-badge&logo=html5&logoColor=white"/>
<img src="https://img.shields.io/badge/Level-Beginner%20to%20Advanced-f97316?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Includes-Mini%20Projects-8b5cf6?style=for-the-badge"/>

</div>

<br/>

> [!NOTE]
> A practical CSS guide covering **theory, mental models, common pitfalls and production patterns**, with a code example for every major topic. It is marked *optional for AI/ML*, but it is handy when you build dashboards, demos and front ends for your models.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧭 Table of Contents

<div align="center">

| | | |
|:---:|:---:|:---:|
| **🧠 01**<br/>[Intro and Mental Model](#-1-introduction-and-mental-model) | **🎯 02**<br/>[Selectors and Specificity](#-2-selectors-and-specificity) | **🎨 03**<br/>[Colors and Units](#-3-colors-and-units) |
| **📦 04**<br/>[Box Model](#-4-box-model) | **🔤 05**<br/>[Typography](#-5-typography) | **📍 06**<br/>[Display and Positioning](#-6-display-and-positioning) |
| **⚡ 07**<br/>[Flexbox](#-7-flexbox) | **🧩 08**<br/>[Grid](#-8-grid) | **📱 09**<br/>[Responsive Design](#-9-responsive-design) |
| **🎬 10**<br/>[Transitions and Animations](#-10-transitions-and-animations) | **🔬 11**<br/>[Advanced CSS](#-11-advanced-css) | **🧪 12**<br/>[CSS Variables](#-12-css-variables) |
| **💅 13**<br/>[SASS](#-13-sass) | **✅ 14**<br/>[Best Practices](#-14-best-practices) | **🧱 15**<br/>[Mini Projects](#-15-mini-projects) |

</div>

### 📚 Official Documentation

<div align="center">

| Resource | Link |
|:---|:---|
| **MDN CSS Docs** | [developer.mozilla.org/en-US/docs/Web/CSS](https://developer.mozilla.org/en-US/docs/Web/CSS) |
| **CSS-Tricks** | [css-tricks.com](https://css-tricks.com) |
| **W3C Specs** | [w3.org/Style/CSS](https://www.w3.org/Style/CSS/) |
| **Can I Use** | [caniuse.com](https://caniuse.com) |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧠 1. Introduction and Mental Model

**CSS (Cascading Style Sheets)** is used to style HTML elements.

```html
<p>Hello World</p>
```

```css
p {
  color: blue;
}
```

> [!IMPORTANT]
> CSS is **not just styling**. It is a **layout engine + rendering system**.

### 🧱 Think in 3 layers

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#e0e7ff','primaryBorderColor':'#4f46e5','lineColor':'#4f46e5','fontSize':'15px'}}}%%
flowchart LR
    A["🏗️ Structure<br/>HTML"] --> B["📐 Layout<br/>flow, flex, grid"] --> C["🎨 Paint<br/>colors, shadows, animations"]
    style A fill:#dbeafe,stroke:#3b82f6
    style B fill:#ede9fe,stroke:#8b5cf6
    style C fill:#fce7f3,stroke:#ec4899
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎯 2. Selectors and Specificity

### ✍️ Syntax

```css
selector {
  property: value;
}
```

### 🔎 Types of selectors

<div align="center">

| # | Selector | Example | Targets |
|:---:|:---|:---|:---|
| 1 | **Universal** | `* { margin: 0; }` | Every element |
| 2 | **Element** | `p { color: red; }` | All `<p>` elements |
| 3 | **Class** | `.box { background: yellow; }` | Elements with `class="box"` |
| 4 | **ID** | `#header { font-size: 24px; }` | The element with `id="header"` |
| 5 | **Attribute** | `input[type="text"] { border: 1px solid black; }` | Elements matching an attribute |
| 6 | **Pseudo-class** | `a:hover { color: green; }` | An element in a certain state |
| 7 | **Pseudo-element** | `p::first-letter { font-size: 30px; }` | A part of an element |

</div>

### ⚔️ Specificity: a priority battle

CSS decides conflicts with a priority system:

> **Inline style > ID > Class > Element**

```css
#id    { }   /* strongest of the three  */
.class { }   /* medium                  */
div    { }   /* weakest                 */
```

<div align="center">

| Selector | IDs | Classes | Elements | Score |
|:---|:---:|:---:|:---:|:---:|
| `div` | 0 | 0 | 1 | `0-0-1` |
| `.box` | 0 | 1 | 0 | `0-1-0` |
| `#header` | 1 | 0 | 0 | `1-0-0` |
| `div.container p.text` | 0 | 2 | 2 | `0-2-2` |

</div>

> [!WARNING]
> `!important` overrides almost everything, so avoid it in real projects.
>
> ```css
> p { color: blue !important; }
> ```

<div align="center">

| 🪤 Pitfall | 💡 Insight |
|:---|:---|
| Overusing IDs kills scalability | Specificity conflicts cause most CSS bugs |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎨 3. Colors and Units

### 🌈 Color formats

```css
color: red;                 /* keyword */
color: #ff0000;             /* hex     */
color: rgb(255, 0, 0);      /* RGB     */
color: hsl(0, 100%, 50%);   /* HSL     */
```

### 📏 Units

<div align="center">

| Unit | Meaning | Good for |
|:---:|:---|:---|
| `px` | Pixels | Borders, fine details |
| `%` | Percentage of the parent | Fluid widths |
| `em` | Relative to the parent font size | Component-level spacing |
| `rem` | Relative to the root font size | **Scalable** text and spacing |
| `vw` / `vh` | Viewport width / height | **Responsive** sections |

</div>

```css
width: 50%;
font-size: 2rem;
```

> [!TIP]
> Using `px` everywhere is a pitfall. Prefer `rem` for scalable sizes and `vw`/`vh` for responsive ones.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📦 4. Box Model

Every element is a **rectangular box** made of four layers: **Content → Padding → Border → Margin**.

<div align="center">
  <img src="assets/box-model.svg" alt="The CSS box model" width="85%"/>
</div>

```css
.box {
  width: 200px;
  padding: 20px;
  border: 5px solid black;
  margin: 10px;
}
```

### 🐞 A classic bug

With the default sizing, `width: 200px` plus `padding: 20px` on each side gives a real width of **240px** (before the border). The fix is:

```css
* {
  box-sizing: border-box;   /* width now INCLUDES padding and border */
}
```

<div align="center">

| 🛠️ Debug strategy | 🪤 Pitfall |
|:---|:---|
| Use browser **DevTools** and check the computed size | **Margin collapse**: vertical margins can merge |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔤 5. Typography

```css
body {
  font-family: Arial, sans-serif;
  font-size: 16px;
  line-height: 1.5;
}

h1 {
  font-weight: bold;
}
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📍 6. Display and Positioning

### 🧱 Display

```css
display: block;         /* full width, starts a new line */
display: inline;        /* flows within text             */
display: inline-block;  /* inline, but accepts width/height */
display: none;          /* removed from the page         */
```

### 📌 Positioning

<div align="center">

| Value | Behavior |
|:---:|:---|
| `static` | Default, normal flow |
| `relative` | Moves **relative to itself** |
| `absolute` | Moves relative to the **nearest positioned parent** |
| `fixed` | Stays fixed to the **viewport** |
| `sticky` | Hybrid: scrolls, then sticks |

</div>

> **Mental model:** `absolute` looks for the nearest ancestor whose `position` is not `static`.

```css
.parent {
  position: relative;
}
.child {
  position: absolute;
  top: 0;
}
```

> [!WARNING]
> If no positioned parent exists, the element is placed relative to the page itself (the initial containing block).

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## ⚡ 7. Flexbox

> **Flexbox** is a **1D layout system**: it lays items out in a row **or** a column.

```css
.container {
  display: flex;
  justify-content: center;   /* main axis  */
  align-items: center;       /* cross axis */
}

.item {
  flex: 1;                   /* share the free space equally */
}
```

### 🧭 Real example: a navbar

```css
.nav {
  display: flex;
  justify-content: space-between;
}
```

<div align="center">

| 🪤 Pitfall | 🎤 Interview tip |
|:---|:---|
| Confusing `align-items` with `align-content` | Flex is best for **components**, not full-page layouts |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧩 8. Grid

> **Grid** is a **2D layout system**: it controls rows **and** columns together.

<div align="center">
  <img src="assets/flex-vs-grid.svg" alt="Flexbox versus Grid" width="90%"/>
</div>

```css
.container {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
}
```

### 🖥️ Dashboard layout

```css
.dashboard {
  display: grid;
  grid-template-areas:
    "header header"
    "sidebar main";
}
```

> [!TIP]
> Don't choose between them. Use **Grid for the page layout** and **Flexbox inside the components**.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📱 9. Responsive Design

### 📲 Mobile-first strategy

Write the **small-screen** styles first, then enhance for larger screens.

```css
.container {
  width: 100%;
}

@media (min-width: 768px) {
  .container {
    width: 80%;
  }
}
```

### 🔽 Max-width media query

```css
@media (max-width: 768px) {
  body {
    background: lightblue;
  }
}
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎬 10. Transitions and Animations

### 🔁 Transition

```css
button {
  transition: all 0.3s ease;
}

button:hover {
  background: red;
}
```

### 🎞️ Animation

```css
@keyframes fade {
  from { opacity: 0; }
  to   { opacity: 1; }
}

.card {
  animation: fade 1s ease;
}
```

<div align="center">

| ✨ Real uses | 🪤 Pitfall |
|:---|:---|
| Hover effects, loading spinners | Too many animations cause a **performance drop** |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔬 11. Advanced CSS

Topics to explore: **Specificity · z-index · Overflow · object-fit · Filters**

```css
img {
  filter: grayscale(100%);
}
```

### 🥞 Stacking context

A stacking context controls how `z-index` behaves. A new one is created by:

- `position` together with `z-index`
- `opacity` below 1
- `transform`

> [!WARNING]
> If `z-index` isn't working, the cause is usually a **stacking context** issue.

### 🖼️ Rendering pipeline

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#e0e7ff','primaryBorderColor':'#4f46e5','lineColor':'#4f46e5','fontSize':'15px'}}}%%
flowchart LR
    A["📄 DOM"] --> B["🎨 CSSOM"] --> C["📐 Layout"] --> D["🖌️ Paint"] --> E["🧩 Composite"]
    style A fill:#dbeafe,stroke:#3b82f6
    style C fill:#ede9fe,stroke:#8b5cf6
    style E fill:#bbf7d0,stroke:#22c55e
```

### 🚀 Performance tips

- Avoid **layout thrashing**.
- Use `transform` instead of `top` / `left` when animating.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧪 12. CSS Variables

```css
:root {
  --main-color: blue;
}

p {
  color: var(--main-color);
}
```

> Change the value once in `:root` and every element that uses it updates.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 💅 13. SASS

**SASS** is a CSS preprocessor that adds variables, nesting and more. It compiles to plain CSS.

```scss
$primary: blue;

body {
  color: $primary;
}
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## ✅ 14. Best Practices

<div align="center">

| ✅ Do | ❌ Avoid |
|:---|:---|
| Use **semantic class names** | Inline CSS |
| Keep code **modular** | Overusing IDs and `!important` |
| Use **Flexbox / Grid** for layout | Using `px` for everything |
| **Optimize performance** | Piling on heavy animations |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧱 15. Mini Projects

<div align="center">

| # | Project | Skills practiced |
|:---:|:---|:---|
| 1 | **Responsive Navbar** | Flexbox, media queries |
| 2 | **Dashboard Layout** | CSS Grid |
| 3 | **Card Component** | Box model, shadows |
| 4 | **Animated Button** | Transitions |

</div>

### 🏁 Final advice

- Think in **layout systems**.
- **Debug visually** with DevTools.
- Avoid overcomplication.
- Practice with **real UI builds**.

> **🚀 You are now on the path to CSS mastery.** Practice consistently and build projects to strengthen your understanding.

<br/>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:264de4,50:7c3aed,100:ec4899&height=140&section=footer" width="100%"/>

### ✍️ Made with ❤️ by **Sayan Pal**

<a href="https://www.linkedin.com/in/sayanpal04/">
  <img src="https://img.shields.io/badge/Connect%20on%20LinkedIn-Sayan%20Pal-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
</a>

<br/><br/>

<sub>⭐ If this guide helped you, drop a star on the repo and share it with a friend!</sub>

</div>
