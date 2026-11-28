<script>
  const questions = [
    {
      id: 'sqrt_2_is_irrational',
      text: '√2 is an irrational number.',
    },
    {
      id: 'all_primes_are_odd',
      text: 'Every prime number is odd.',
    },
    {
      id: 'goldbach_conjecture',
      text: 'Every even integer greater than 2 is the sum of two primes (Goldbach conjecture).',
    },
    {
      id: 'continuous_functions_are_differentiable',
      text: 'Every continuous function is differentiable.',
    },
  ]

  let answers = $state(Object.fromEntries(questions.map(({ id }) => [id, null])))
  let submitting = $state(false)
  let response = $state('')
  let error = $state('')

  async function submitAnswers(event) {
    event.preventDefault()
    submitting = true
    response = ''
    error = ''

    try {
      const result = await fetch('http://127.0.0.1:8000/answers', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ answers }),
      })

      const body = await result.json()
      if (!result.ok) throw new Error(body.detail ?? `Request failed (${result.status})`)
      response = 'Answers submitted successfully.'
    } catch (cause) {
      error = `${cause.message}. Check that the backend is running at 127.0.0.1:8000.`
    } finally {
      submitting = false
    }
  }
</script>

<svelte:head>
  <title>True or False — Math</title>
  <meta name="description" content="Answer a few true or false math questions." />
</svelte:head>

<main>
  <h1>True or false?</h1>
  <p class="intro">Choose an answer for each mathematical statement.</p>

  <form onsubmit={submitAnswers}>
    {#each questions as question, index}
      <fieldset>
        <legend><span class="number">{String(index + 1).padStart(2, '0')}</span>{question.text}</legend>
        <div class="choices">
          <label>
            <input type="radio" name={question.id} value={true} bind:group={answers[question.id]} required />
            True
          </label>
          <label>
            <input type="radio" name={question.id} value={false} bind:group={answers[question.id]} required />
            False
          </label>
        </div>
      </fieldset>
    {/each}

    <button type="submit" disabled={submitting}>
      {submitting ? 'Submitting…' : 'Submit answers'}
    </button>
  </form>

  {#if response}<p class="message success" role="status">{response}</p>{/if}
  {#if error}<p class="message error" role="alert">{error}</p>{/if}
</main>
