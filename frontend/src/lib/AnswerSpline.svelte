<script>
  import { secondDerivatives, sampleSpline } from './spline.js'

  let { results = [], visibleCount = 0 } = $props()

  const width = 720
  const height = 260
  const left = 42
  const right = 22
  const top = 20
  const bottom = 34
  const yMin = -0.5
  const yMax = 1.5

  let visibleResults = $derived(results.slice(0, visibleCount))
  let submittedValues = $derived(visibleResults.map((result) => Number(result.answer)))
  let correctValues = $derived(visibleResults.map((result) => Number(result.correctAnswer)))
  let pointCount = $derived(visibleResults.length)
  let x = (value) => pointCount <= 1
    ? (width - left - right) / 2 + left
    : left + (value / (pointCount - 1)) * (width - left - right)
  let y = (value) => top + ((yMax - value) / (yMax - yMin)) * (height - top - bottom)

  function makePath(values) {
    if (values.length < 2) return ''
    const curve = sampleSpline(values, secondDerivatives(values))
    return curve.map(([px, py]) => `${x(px)},${y(py)}`).join(' ')
  }

  let answeredPath = $derived(makePath(submittedValues))
  let correctPath = $derived(makePath(correctValues))
</script>

<section class="spline-panel" aria-label="Answer and correct-answer spline visualization">
  <div class="spline-heading">
    <h2>Answer alignment</h2>
    <div class="spline-legend">
      <span><i class="legend-answer"></i>Your answers</span>
      <span><i class="legend-correct"></i>Correct answers</span>
    </div>
  </div>
  <svg viewBox="0 0 {width} {height}" role="img" aria-label="Cubic spline comparing your answers with the correct answers">
    <line x1={left} x2={width - right} y1={y(0)} y2={y(0)} class="grid-line" />
    <line x1={left} x2={width - right} y1={y(1)} y2={y(1)} class="grid-line" />
    <text x="8" y={y(1) + 4} class="axis-label">TRUE</text>
    <text x="8" y={y(0) + 4} class="axis-label">FALSE</text>
    {#if answeredPath}<polyline points={answeredPath} class="spline-curve curve-answer" fill="none" />{/if}
    {#if correctPath}<polyline points={correctPath} class="spline-curve curve-correct" fill="none" />{/if}
    {#each visibleResults as result, index}
      <circle cx={x(index)} cy={y(Number(result.answer))} r="5" class="plot-point point-answer" />
      <circle cx={x(index)} cy={y(Number(result.correctAnswer))} r="3.5" class="plot-point point-correct" />
    {/each}
  </svg>
  <p class="spline-caption">{visibleCount} of {results.length} answers revealed · curve separation marks differences</p>
</section>
