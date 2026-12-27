(function () {
  "use strict";
  const state = window.ePitchState || {};
  document.documentElement.dataset.epitchReady = "true";
  if (state && typeof state === "object") {
    window.dispatchEvent(new CustomEvent("epitch:dashboard-ready", { detail: { guest: state.isGuest !== false } }));
  }
})();
