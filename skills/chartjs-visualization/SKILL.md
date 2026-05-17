---
name: Chart.js Visualization
description: Create Chart.js data visualizations for research documents. Landscape format, dark theme, minimal height. For bar charts, line charts, dual-dataset comparisons.
trigger: "add chart", "create chart", "visualize data", "chart.js", "make a graph"
---

# Chart.js Visualization Skill

## Landscape-First Rule (HARD)

**Charts should be landscape format by default. Use short heights:**

| Chart Type | Default Height | Max Height |
|-----------|---------------|------------|
| Simple bar/line (≤8 data points) | 220px | 260px |
| Multi-series bar (2 datasets) | 240px | 280px |
| Horizontal bar chart (many items) | Calculated | 400px |
| Complex multi-series | 300px | 380px |

**Never use height values above 420px.** If you have that much data, split it into multiple charts.

## Dependencies

Chart.js is available at `/libs/chart.min.js` in this repository. No CDN needed.

```html
<script src="../libs/chart.min.js"></script>
```

## Dark Theme Configuration

All charts in this repo use a dark background (`#0d1117`). Apply these defaults:

```js
Chart.defaults.color = '#8b949e';
Chart.defaults.borderColor = '#21262d';
Chart.defaults.font.family = '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif';
```

## Chart Container Styling

Wrap charts in a styled container matching repo conventions:

```html
<div class="chart-container">
  <h3>Chart Title Here</h3>
  <canvas id="chartId" height="240"></canvas>
</div>
```

```css
.chart-container { background: #161b22; border: 1px solid #21262d; border-radius: 10px; padding: 1.2rem; margin: 1.5rem 0; }
.chart-container h3 { margin-top: 0; color: #e6edf3; font-size: 1.05rem; }
canvas { max-width: 100%; }
```

## Chart Types & Patterns

### 1. Horizontal Bar Chart (Many Items, Long Labels)

Use when labels are long or you have 10+ items. Set height proportional to item count (20px per item base).

```js
new Chart(document.getElementById('chartId'), {
  type: 'bar',
  data: {
    labels: ['Label1','Label2','Label3',...],
    datasets: [{
      label: 'Data Series',
      data: [98, 92, 91, ...],
      backgroundColor: ['#f85149','#f0883e','#d2991d','#3fb950',...],
      borderRadius: 3
    }]
  },
  options: {
    indexAxis: 'y',
    plugins: { legend: { display: false } },
    scales: { x: { max: 100, title: { display: true, text: '% of Global Capacity' } } }
  }
});
```

### 2. Vertical Bar Chart (Few Items, Simple Comparison)

Use for 3-6 data points with short labels.

```html
<canvas id="chartId" height="240"></canvas>
```

```js
new Chart(document.getElementById('chartId'), {
  type: 'bar',
  data: {
    labels: ['2024','2025E','2026E'],
    datasets: [
      { label: 'Supply', data: [27.2, 27.8, 28.2], backgroundColor: '#3fb950', borderRadius: 3 },
      { label: 'Demand', data: [27.5, 28.4, 29.0], backgroundColor: '#f85149', borderRadius: 3 }
    ]
  },
  options: {
    plugins: { tooltip: { callbacks: { label: function(ctx) { return ctx.dataset.label + ': ' + ctx.raw + ' Mt'; } } } },
    scales: { y: { title: { display: true, text: 'Million Metric Tonnes' } } }
  }
});
```

### 3. Line Chart (Price Trends, Time Series)

```html
<canvas id="chartId" height="220"></canvas>
```

```js
new Chart(document.getElementById('chartId'), {
  type: 'line',
  data: {
    labels: ['Jan','Mar','May','Jul','Sep','Nov'],
    datasets: [{
      label: 'Price ($/ton)',
      data: [12000, 14000, 22000, 38000, 40000, 55000],
      borderColor: '#d2991d',
      backgroundColor: 'rgba(210,153,29,0.1)',
      fill: true,
      tension: 0.3
    }]
  },
  options: {
    scales: { y: { title: { display: true, text: 'Price (USD/metric ton)' } } }
  }
});
```

## Color Palette

```js
const COLORS = {
  critical: '#f85149',  // Red — Chinese-controlled, high risk
  warning:  '#d2991d',  // Gold — significant foreign control
  neutral:  '#f0883e',  // Orange — partial dependency
  secure:   '#3fb950',  // Green — US/allied control
};
```

## Checklist

- [ ] Chart height ≤ 400px (prefer 220-260px)
- [ ] Dark theme defaults applied
- [ ] Container has `.chart-container` class with heading
- [ ] Chart loads from `/libs/chart.min.js` (no CDN)
- [ ] Axes have labels where non-obvious
- [ ] Tooltips have formatted values (units, context)
