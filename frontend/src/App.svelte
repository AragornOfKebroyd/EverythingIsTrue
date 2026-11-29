<script>
  import { onMount } from 'svelte'
  import AnswerSpline from './lib/AnswerSpline.svelte'

  const apiUrl = 'http://127.0.0.1:8000'
  let questions = $state([])
  let questionIndex = $state(0)
  let submitting = $state(false)
  let submittedAnswer = $state(null)
  let correctAnswer = $state(null)
  let showCorrection = $state(false)
  let answerResults = $state([])
  let revealedResults = $state(0)
  let proof = $state('')
  let error = $state('')
  let view = $state('loading')
  let copied = $state(false)
  let copyTimeout
  let correctionTimeout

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
      answerResults = []
      questionIndex = 0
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
      showCorrection = false
      proof = body.proof ?? ''
      answerResults[questionIndex] = {
        question: question.text,
        answer: value,
        correctAnswer: body.correct_answer,
      }
      view = 'result'
      clearTimeout(correctionTimeout)
      correctionTimeout = setTimeout(() => {
        showCorrection = true
      }, 850)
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
    if (questionIndex === questions.length - 1) {
      revealedResults = 0
      view = 'summary'
      revealNextResult()
      return
    }

    questionIndex += 1
    submittedAnswer = null
    correctAnswer = null
    showCorrection = false
    clearTimeout(correctionTimeout)
    proof = ''
    error = ''
    copied = false
    clearTimeout(copyTimeout)
    view = 'question'
  }

  function revealNextResult() {
    if (revealedResults < answerResults.length) {
      setTimeout(() => {
        revealedResults += 1
        revealNextResult()
      }, 1040)
    }
  }

  let allResultsRevealed = $derived(revealedResults >= answerResults.length)
  let wrongCount = $derived(answerResults.filter((result) => result.answer !== result.correctAnswer).length)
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
  {:else if view === 'summary'}
    <section class="summary-panel" aria-live="polite">
      {#if allResultsRevealed}
        <div class="sync-banner" class:out-of-sync={wrongCount > questions.length / 2}>
          {#if wrongCount > questions.length / 2}
            <span class="sync-label">OUT OF SYNC</span>
            <h1>You were out of sync.</h1>
          {:else}
            <span class="sync-label">ROUND COMPLETE</span>
            <h1>You got {questions.length - wrongCount} of {questions.length} right.</h1>
          {/if}
        </div>
      {:else}
        <div class="sync-banner result-progress" aria-live="polite">
          <span class="sync-label">REVEALING RESULTS</span>
          <h1>{revealedResults} / {answerResults.length}</h1>
        </div>
      {/if}
      <ol class="answer-review">
        {#each answerResults.slice(0, revealedResults) as result, index}
          <li class:incorrect={result.answer !== result.correctAnswer} class="revealed-row" style={`--row-index: ${index}`}>
            <span class="review-number">{String(index + 1).padStart(2, '0')}</span>
            <span class="review-question">{result.question}</span>
            <span class="review-status" aria-label={result.answer === result.correctAnswer ? 'Correct' : 'Incorrect'}>
              {result.answer === result.correctAnswer ? 'CORRECT' : 'INCORRECT'}
            </span>
          </li>
        {/each}
      </ol>
      <AnswerSpline results={answerResults} visibleCount={revealedResults} />
      {#if allResultsRevealed}<button class="next" onclick={loadQuestions}>PLAY AGAIN <span aria-hidden="true">↻</span></button>{/if}
    </section>
  {:else}
    <section class="result-panel" aria-live="polite">
      <span class="result-kicker">ANSWER REVEALED</span>
      <h1 class="answer-first-line">You selected {submittedAnswer ? 'True' : 'False'}.</h1>
      {#if showCorrection}
        <p class:answer-correct={submittedAnswer === correctAnswer} class="correction-line">
          {submittedAnswer === correctAnswer
            ? 'Correct.'
            : `Unfortunately, the answer was ${correctAnswer ? 'True' : 'False'}.`}
        </p>
      {:else}
        <p class="correction-line correction-placeholder" aria-hidden="true">Revealing the answer…</p>
      {/if}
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
      <button class="next" onclick={nextQuestion}>{questionIndex === questions.length - 1 ? 'SEE RESULTS' : 'NEXT QUESTION'} <span aria-hidden="true">→</span></button>
    </section>
  {/if}
</main>
