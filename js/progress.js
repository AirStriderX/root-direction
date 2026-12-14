// progress.js — Root Direction progress and Judge Demo Mode
(function () {
  const STORAGE_KEY = "root_direction_progress_v1";
  const BADGE_KEYS = ["foundations", "tools", "ethics"];

  function createDefaultState() {
    return {
      xp: 0,
      badges: { foundations: false, tools: false, ethics: false },
      challengePassed: false,
      quizBest: null,
      judgeMode: false,
      certName: "",
    };
  }

  function loadState() {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (!stored) return createDefaultState();

    let saved;
    try {
      saved = JSON.parse(stored);
    } catch (error) {
      console.error("Could not read saved Root Direction progress.", error);
      return createDefaultState();
    }
    if (!saved || typeof saved !== "object") return createDefaultState();

    const state = createDefaultState();
    state.xp = Number.isFinite(saved.xp) ? Math.min(400, Math.max(0, saved.xp)) : 0;
    BADGE_KEYS.forEach((key) => {
      state.badges[key] = saved.badges && saved.badges[key] === true;
    });
    state.challengePassed = saved.challengePassed === true;
    state.quizBest = Number.isFinite(saved.quizBest) ? saved.quizBest : null;
    state.judgeMode = saved.judgeMode === true;
    state.certName = typeof saved.certName === "string" ? saved.certName : "";
    return state;
  }

  function saveState(state) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    syncProgressUI(state);
    window.dispatchEvent(new CustomEvent("rootdirection:updated", { detail: state }));
  }

  function getRank(xp) {
    if (xp >= 400) return "AI Architect";
    if (xp >= 200) return "Prompt Strategist";
    return "AI Novice";
  }

  function syncProgressUI(state) {
    const percent = Math.round((state.xp / 400) * 100);
    const navXp = document.getElementById("nav-xp");
    if (navXp) navXp.textContent = `${state.xp} / 400 XP`;

    const rank = document.getElementById("user-rank");
    if (rank) rank.textContent = `Rank: ${getRank(state.xp)}`;

    const xpText = document.getElementById("xp-text");
    if (xpText) xpText.textContent = `${percent}% complete (${state.xp} / 400 XP)`;

    const xpFill = document.getElementById("xp-fill");
    if (xpFill) {
      xpFill.style.width = `${percent}%`;
      const progressBar = xpFill.closest(".progress-bar");
      if (progressBar) {
        progressBar.setAttribute("aria-valuenow", String(state.xp));
        progressBar.setAttribute("aria-valuetext", `${state.xp} of 400 XP, ${percent} percent`);
      }
    }

    BADGE_KEYS.forEach((key) => {
      document.querySelectorAll(`[data-badge-slot="${key}"]`).forEach((slot) => {
        const unlocked = state.badges[key] === true;
        slot.classList.toggle("unlocked", unlocked);
        slot.classList.toggle("is-unlocked", unlocked);
        slot.classList.toggle("is-earned", unlocked);
        const status = slot.querySelector(".badge-status");
        if (status) status.textContent = unlocked ? "Unlocked" : "Locked";
      });
    });

    const judgeToggle = document.getElementById("judge-mode-toggle");
    if (judgeToggle) {
      judgeToggle.checked = state.judgeMode;
      const stateLabel = judgeToggle.parentElement.querySelector(".switch-state");
      if (stateLabel) stateLabel.textContent = state.judgeMode ? "On" : "Off";
    }

    const judgeBanner = document.getElementById("judge-banner");
    if (judgeBanner) {
      judgeBanner.hidden = !state.judgeMode;
      if (state.judgeMode) {
        judgeBanner.innerHTML = 'Judge Demo Mode is on. Explore the course, then <a href="challenge.html#challenge-title">try the Final Challenge</a>.';
      }
    }
  }

  window.PortalProgress = {
    getState() {
      const state = loadState();
      return { ...state, badges: { ...state.badges } };
    },

    completeModule(key) {
      if (!BADGE_KEYS.includes(key)) throw new RangeError(`Unknown module: ${key}`);
      const state = loadState();
      if (state.badges[key]) return;
      state.badges[key] = true;
      state.xp = Math.min(400, state.xp + 100);
      saveState(state);
    },

    recordQuizScore(score) {
      if (!Number.isInteger(score) || score < 0 || score > 10) {
        throw new RangeError("Quiz score must be an integer from 0 to 10.");
      }
      const state = loadState();
      state.quizBest = state.quizBest === null ? score : Math.max(state.quizBest, score);
      if (score >= 8 && !state.challengePassed) {
        state.challengePassed = true;
        state.xp = Math.min(400, state.xp + 100);
      }
      saveState(state);
    },

    setCertName(name) {
      const state = loadState();
      state.certName = String(name).slice(0, 60);
      saveState(state);
    },

    setJudgeMode(enabled) {
      const state = loadState();
      if (enabled) {
        state.judgeMode = true;
        state.xp = 400;
        state.badges = { foundations: true, tools: true, ethics: true };
        state.challengePassed = true;
        if (state.quizBest === null) state.quizBest = 10;
      } else {
        const certName = state.certName;
        Object.assign(state, createDefaultState(), { certName });
      }
      saveState(state);
    },

    reset() {
      saveState(createDefaultState());
    },
  };

  function initializeProgress() {
    const toggle = document.getElementById("judge-mode-toggle");
    if (toggle) {
      toggle.addEventListener("change", () => window.PortalProgress.setJudgeMode(toggle.checked));
    }

    const reset = document.getElementById("reset-progress");
    if (reset) reset.addEventListener("click", () => window.PortalProgress.reset());

    const state = loadState();
    if (localStorage.getItem(STORAGE_KEY) === null) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    }
    syncProgressUI(state);
  }

  document.addEventListener("DOMContentLoaded", initializeProgress);
})();
