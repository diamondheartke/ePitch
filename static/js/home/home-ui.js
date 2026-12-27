(function () {
  "use strict";
  const toast = (message) => {
    const node = document.getElementById("epitch-toast");
    if (!node) return;
    node.textContent = message;
    node.classList.add("visible");
    window.clearTimeout(window.__epitchToastTimer);
    window.__epitchToastTimer = window.setTimeout(() => node.classList.remove("visible"), 2800);
  };
  window.ePitchUI = { toast };
  document.addEventListener("click", (event) => {
    const control = event.target.closest("[data-action]");
    if (!control) return;
    const action = control.dataset.action;
    const messages = {
      home: "You are already on the ePitch home dashboard.",
      matchday: "Matchday matchmaking is a planned feature and is not connected yet.",
      tactics: "The interactive squad editor is not connected in this Django dashboard yet.",
      tournaments: "Tournament registration and brackets are coming in a future release.",
      spectator: "Live streaming is a planned feature; no stream is connected yet.",
      login: "Account registration is not enabled yet. You are browsing as a guest."
    };
    if (messages[action]) {
      event.preventDefault();
      toast(messages[action]);
      document.querySelectorAll(".nav-item").forEach((item) => item.classList.toggle("active", item.dataset.action === action));
    }
  });
})();
