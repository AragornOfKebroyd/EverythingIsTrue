export function secondDerivatives(values) {
  const n = values.length - 1
  const second = new Array(n + 1).fill(0)
  if (n < 2) return second

  const interiorCount = n - 1
  const c = new Array(interiorCount)
  const d = new Array(interiorCount)

  c[0] = 1 / 4
  d[0] = 6 * (values[2] - 2 * values[1] + values[0]) / 4
  for (let i = 1; i < interiorCount; i += 1) {
    const rhs = 6 * (values[i + 2] - 2 * values[i + 1] + values[i])
    const denominator = 4 - c[i - 1]
    c[i] = 1 / denominator
    d[i] = (rhs - d[i - 1]) / denominator
  }

  second[interiorCount] = d[interiorCount - 1]
  for (let i = interiorCount - 2; i >= 0; i -= 1) {
    second[i + 1] = d[i] - c[i] * second[i + 2]
  }
  return second
}

export function sampleSpline(values, second, steps = 32) {
  if (values.length < 2) return values.map((value, index) => [index, value])

  const points = []
  for (let i = 0; i < values.length - 1; i += 1) {
    const b = values[i + 1] - values[i] - (2 * second[i] + second[i + 1]) / 6
    for (let step = 0; step <= steps; step += 1) {
      const t = step / steps
      const y = values[i] + b * t + (second[i] / 2) * t ** 2 + ((second[i + 1] - second[i]) / 6) * t ** 3
      points.push([i + t, y])
    }
  }
  return points
}
