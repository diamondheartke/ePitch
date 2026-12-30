(function () {
  "use strict";
  const track = document.querySelector("[data-auth-track]");
  const windowEl = document.querySelector("[data-auth-window]");
  const label = document.querySelector("[data-view-label]");
  const indicators = document.querySelectorAll(".view-indicators button");

  function setMobileView(view) {
    if (!track) return;
    const formView = view === "form";
    track.classList.toggle("show-form", formView);
    indicators.forEach((button) => {
      button.classList.toggle("active", button.dataset.authView === view);
    });
    if (label) label.textContent = formView ? "02 / 02 · YOUR ACCOUNT" : "01 / 02 · THE ARENA";
  }

  document.addEventListener("click", (event) => {
    const tab = event.target.closest("[data-auth-tab]");
    if (tab) {
      const active = tab.dataset.authTab;
      document.querySelectorAll("[data-auth-tab][role=tab]").forEach((button) => {
        const selected = button.dataset.authTab === active;
        button.classList.toggle("active", selected);
        button.setAttribute("aria-selected", String(selected));
      });
      document.querySelectorAll("[data-auth-form]").forEach((form) => {
        form.classList.toggle("form-hidden", form.dataset.authForm !== active);
      });
      return;
    }

    const viewButton = event.target.closest("[data-auth-view]");
    if (viewButton) setMobileView(viewButton.dataset.authView);

    const passwordButton = event.target.closest("[data-password-toggle]");
    if (passwordButton) {
      const input = passwordButton.parentElement.querySelector("input");
      if (!input) return;
      const reveal = input.type === "password";
      input.type = reveal ? "text" : "password";
      passwordButton.textContent = reveal ? "HIDE" : "SHOW";
      passwordButton.setAttribute("aria-label", reveal ? "Hide password" : "Show password");
    }
  });

  if (windowEl) {
    let startX = 0;
    let startY = 0;
    windowEl.addEventListener("touchstart", (event) => {
      const touch = event.changedTouches[0];
      startX = touch.clientX;
      startY = touch.clientY;
    }, { passive: true });
    windowEl.addEventListener("touchend", (event) => {
      const touch = event.changedTouches[0];
      const dx = touch.clientX - startX;
      const dy = touch.clientY - startY;
      if (Math.abs(dx) < 55 || Math.abs(dx) < Math.abs(dy) * 1.25) return;
      setMobileView(dx < 0 ? "form" : "arena");
    }, { passive: true });
  }

  if (window.matchMedia("(max-width: 700px)").matches) {
    setMobileView("arena");
    if (document.querySelector("[data-auth-form=register]") &&
        !document.querySelector("[data-auth-form=register]").classList.contains("form-hidden")) {
      setMobileView("form");
    }
  }
})();
