(function () {
  const QUESTIONS = [
    { question: "Why do large language models sometimes invent fake citations?", answers: ["They predict likely word sequences rather than querying a verified fact database", "Their hard drives run out of storage", "They are programmed to lie on purpose"], correct: 0 },
    { question: "Which visual clue commonly exposes an AI-generated image?", answers: ["High contrast", "Warped background text and asymmetrical hands", "JPEG compression"], correct: 1 },
    { question: "What is the best way to ground an AI summary in accurate facts?", answers: ["Ask it to guess creatively", "Paste the verified source text directly into the prompt", "Use all capital letters"], correct: 1 },
    { question: "What does 'human-in-the-loop' mean when using AI tools?", answers: ["Letting AI publish automatically", "A qualified human reviews and verifies AI output before use", "Training AI without data"], correct: 1 },
    { question: "Which practice protects student privacy when using public AI chatbots?", answers: ["Pasting full names and student IDs", "Removing personally identifiable information (PII) before prompting", "Sharing passwords in chat"], correct: 1 },
    { question: "What is a deepfake?", answers: ["A broken website link", "Synthetic audio, video, or images manipulated by AI to impersonate someone", "An encrypted database"], correct: 1 },
    { question: "Why is lateral reading effective for verifying AI claims?", answers: ["It opens new tabs to check what independent trusted sources say", "It reads the text from bottom to top", "It relies solely on the AI's own confidence score"], correct: 0 },
    { question: "What is algorithmic bias?", answers: ["When a computer overheats", "Systematic unfairness caused by skewed training data or design", "Faster internet speeds"], correct: 1 },
    { question: "Which prompt instruction helps prevent fabricated answers?", answers: ["Never admit uncertainty", "If the provided text does not contain the answer, say you do not know", "Make it sound academic"], correct: 1 },
    { question: "When citing AI assistance in academic or TSA work, what should you do?", answers: ["Hide all AI usage", "Transparently document which AI tools were used and verify all facts", "List the AI as the sole author"], correct: 1 },
  ];

  function renderQuiz(container) {
    if (container.dataset.rendered === "true") return;
    container.dataset.rendered = "true";

    let questionIndex = 0;
    const answers = [];
    const form = document.createElement("form");
    form.id = "challenge-quiz-form";
    form.autocomplete = "off";
    form.noValidate = true;
    container.replaceChildren(form);

    function showQuestion() {
      const item = QUESTIONS[questionIndex];
      form.innerHTML = `
        <div class="quiz-meta" aria-live="polite">
          <span>Question ${questionIndex + 1} of ${QUESTIONS.length}</span>
          <span>${questionIndex} answered</span>
        </div>
        <div class="quiz-bar" role="progressbar" aria-label="Quiz progress" aria-valuemin="0" aria-valuemax="${QUESTIONS.length}" aria-valuenow="${questionIndex}">
          <span style="width:${(questionIndex / QUESTIONS.length) * 100}%"></span>
        </div>
        <fieldset class="quiz-question">
          <legend tabindex="-1">${item.question}</legend>
          <div class="quiz-answers">
            ${item.answers.map((answer, answerIndex) => `
              <label class="quiz-answer">
                <input type="radio" name="question-${questionIndex}" value="${answerIndex}" required />
                <span>${answer}</span>
              </label>
            `).join("")}
          </div>
        </fieldset>
        <p class="quiz-feedback" id="quiz-feedback" role="status" aria-live="polite"></p>
        <button type="submit" class="btn-primary" disabled>
          ${questionIndex === QUESTIONS.length - 1 ? "Submit challenge" : "Next question"}
        </button>
      `;

      const submit = form.querySelector('button[type="submit"]');
      form.querySelectorAll('input[type="radio"]').forEach((input) => {
        input.checked = false;
        input.addEventListener("change", () => {
          form.querySelectorAll(".quiz-answer").forEach((answer) => answer.classList.remove("is-selected"));
          input.closest(".quiz-answer").classList.add("is-selected");
          submit.disabled = false;
        });
      });

      form.onsubmit = (event) => {
        event.preventDefault();
        const selected = form.querySelector('input[type="radio"]:checked');
        if (!selected) {
          form.querySelector("#quiz-feedback").textContent = "Choose an answer before continuing.";
          return;
        }

        answers[questionIndex] = Number(selected.value);
        questionIndex++;
        if (questionIndex < QUESTIONS.length) {
          showQuestion();
        } else {
          showResults();
        }
      };

      form.querySelector("legend").focus();
    }

    function showResults() {
      const score = QUESTIONS.reduce((total, item, index) => total + (answers[index] === item.correct ? 1 : 0), 0);
      window.PortalProgress.recordQuizScore(score);
      container.innerHTML = `
        <section class="quiz-result" aria-live="polite" tabindex="-1">
          <h3>${score >= 8 ? "Challenge passed" : "Keep practicing"}</h3>
          <p>Score: ${score}/${QUESTIONS.length}. ${score >= 8 ? "You passed the Final Challenge." : "You need at least 8/10 to pass."}</p>
          <button type="button" class="btn-primary" id="quiz-retry">Try again</button>
        </section>
      `;
      container.querySelector(".quiz-result").focus();
      container.querySelector("#quiz-retry").addEventListener("click", () => {
        container.dataset.rendered = "false";
        renderQuiz(container);
      });
    }

    showQuestion();
  }

  function syncChallenge() {
    const state = window.PortalProgress.getState();
    const allBadgesEarned = ["foundations", "tools", "ethics"].every((key) => state.badges[key]);
    const locked = document.getElementById("challenge-locked");
    const challenge = document.getElementById("challenge-quiz");
    const quiz = document.getElementById("quiz");
    if (locked && challenge && quiz) {
      const unlocked = allBadgesEarned || state.judgeMode;
      locked.hidden = unlocked;
      challenge.hidden = !unlocked;
      if (unlocked) renderQuiz(quiz);
    }

    const certificate = document.getElementById("certificate-section");
    if (certificate) certificate.hidden = !(state.challengePassed || state.judgeMode);

    const demoStamp = document.getElementById("cert-demo-stamp");
    if (demoStamp) demoStamp.hidden = !state.judgeMode;

    const nameInput = document.getElementById("cert-name");
    const nameDisplay = document.getElementById("cert-name-display");
    if (nameInput && nameInput.value !== state.certName) nameInput.value = state.certName;
    if (nameDisplay) {
      const name = state.certName.trim();
      nameDisplay.textContent = name || "Your name here";
      nameDisplay.classList.toggle("is-placeholder", !name);
    }

    const quizBest = document.getElementById("quiz-best");
    if (quizBest) {
      quizBest.textContent = state.quizBest === null
        ? "Pass mark: 8 of 10"
        : `Best score: ${state.quizBest}/10`;
    }

    const certDate = document.getElementById("cert-date");
    if (certDate) certDate.textContent = new Intl.DateTimeFormat(undefined, { year: "numeric", month: "short", day: "numeric" }).format(new Date());

    const certRank = document.getElementById("cert-rank");
    if (certRank) certRank.textContent = state.xp >= 400 ? "AI Architect" : state.xp >= 200 ? "Prompt Strategist" : "AI Novice";
  }

  function initializeChallenge() {
    syncChallenge();

    const nameInput = document.getElementById("cert-name");
    if (nameInput) {
      nameInput.addEventListener("input", () => window.PortalProgress.setCertName(nameInput.value));
    }

    const printButton = document.getElementById("print-cert");
    if (printButton) printButton.addEventListener("click", () => window.print());
  }

  document.addEventListener("DOMContentLoaded", initializeChallenge);
  window.addEventListener("rootdirection:updated", syncChallenge);
})();
