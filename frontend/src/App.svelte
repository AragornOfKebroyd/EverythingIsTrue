<script>
  import { onMount } from 'svelte'

  const apiUrl = 'http://127.0.0.1:8000'
  let questions = $state([])
  let questionIndex = $state(0)
  let submitting = $state(false)
  let submittedAnswer = $state(null)
  let correctAnswer = $state(null)
  let proof = $state('')
  let error = $state('')
  let view = $state('loading')
  let copied = $state(false)
  let copyTimeout

  let question = $derived(questions[questionIndex])

  onMount(loadQuestions)

  async function loadQuestions() {
    view = 'loading'
    error = ''
    try {
      const response = await fetch(`${apiUrl}/questions`)
      if (!response.ok) throw new Error(`Request failed (${response.status})`)
      questions = await response.json()
      if (questions.length === 0) throw new Error('The backend has no questions.')
      view = 'question'
    } catch (cause) {
      error = `${cause.message}. Check that the backend is running at 127.0.0.1:8000.`
      view = 'error'
    }
  }

  async function answer(value) {
    if (submitting || submittedAnswer !== null) return

    submitting = true
    error = ''

    try {
      const response = await fetch(`${apiUrl}/answer`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question_id: question.id, answer: value }),
      })

      const body = await response.json()
      if (!response.ok) throw new Error(body.detail ?? `Request failed (${response.status})`)

      submittedAnswer = value
      correctAnswer = body.correct_answer
      proof = body.proof ?? ''
      view = 'result'
    } catch (cause) {
      error = `${cause.message}. Check that the backend is running at 127.0.0.1:8000.`
    } finally {
      submitting = false
    }
  }

  async function copyProof() {
    const textToCopy = proof.trim()
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(textToCopy)
      } else {
        const textArea = document.createElement('textarea')
        textArea.value = textToCopy
        textArea.style.position = 'fixed'
        textArea.style.opacity = '0'
        document.body.appendChild(textArea)
        textArea.focus()
        textArea.select()
        document.execCommand('copy')
        document.body.removeChild(textArea)
      }
      copied = true
      clearTimeout(copyTimeout)
      copyTimeout = setTimeout(() => {
        copied = false
      }, 2000)
    } catch (cause) {
      console.error('Failed to copy proof to clipboard:', cause)
    }
  }

  function nextQuestion() {
    questionIndex = (questionIndex + 1) % questions.length
    submittedAnswer = null
    correctAnswer = null
    proof = ''
    error = ''
    copied = false
    clearTimeout(copyTimeout)
    view = 'question'
  }
</script>

<svelte:head>
  <title>True or False — Math</title>
  <meta name="description" content="Answer mathematical statements one at a time." />
</svelte:head>

<main>
  {#if view === 'loading'}
    <section class="result-panel" aria-live="polite"><h1>Loading questions…</h1></section>
  {:else if view === 'error'}
    <section class="result-panel" aria-live="polite">
      <h1>Could not load questions</h1>
      <p class="error" role="alert">{error}</p>
      <button class="next" onclick={loadQuestions}>RETRY</button>
    </section>
  {:else if view === 'question'}
    <section class="question-panel" aria-live="polite">
      <h1>{question.text}</h1>
      {#if submitting}<p class="feedback">Submitting your answer…</p>{/if}
      {#if error}<p class="error" role="alert">{error}</p>{/if}
    </section>

    <section class="answers" aria-label="Choose true or false">
      <button class="answer true" onclick={() => answer(true)} disabled={submitting}>
        <span>TRUE</span>
      </button>
      <button class="answer false" onclick={() => answer(false)} disabled={submitting}>
        <span>FALSE</span>
      </button>
    </section>
  {:else}
    <section class="result-panel" aria-live="polite">
      <h1>{submittedAnswer === correctAnswer
        ? `You picked ${submittedAnswer ? 'True' : 'False'}. Correct.`
        : `You picked ${submittedAnswer ? 'True' : 'False'}. Unfortunately, the answer was ${correctAnswer ? 'True' : 'False'}.`}</h1>
      <p class="result-question">{question.text}</p>
      {#if proof}
        <div class="proof-panel">
          <div class="proof-header">
            <h2>Proof</h2>
            <button
              type="button"
              class="copy-button copy-btn"
              onclick={copyProof}
              aria-label={copied ? 'Copied to clipboard' : 'Copy to clipboard'}
              title="Copy to clipboard"
            >
              {#if copied}
                <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                  <polyline points="20 6 9 17 4 12"></polyline>
                </svg>
                <span>Copied!</span>
              {:else}
                <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                  <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
                  <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path>
                </svg>
                <span>Copy</span>
              {/if}
            </button>
          </div>
          <pre>{proof.trim()}</pre>
        </div>
      {/if}
      {#if error}<p class="error" role="alert">{error}</p>{/if}
      <button class="next" onclick={nextQuestion}>NEXT QUESTION <span aria-hidden="true">→</span></button>
    </section>
  {/if}
</main>
