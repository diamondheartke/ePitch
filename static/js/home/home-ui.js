(function () {
  "use strict";
  const toast = (message) => {
    const node = document.getElementById("epitch-toast");
    if (!node) return;
    node.textContent = message;
    node.classList.add("visible");
    window.clearTimeout(window.__epitchToastTimer);
    window.__epitchToastTimer = window.setTimeout(() => node.classList.remove("visible"), 3000);
  };
  window.ePitchUI = { toast };

  const messages = {
    discover: "Player discovery is not connected to the Django backend yet.",
    tournaments: "Tournament listings and registration are not connected yet.",
    squads: "Squad management is not connected to this dashboard yet.",
    tactics: "The squad editor is not connected in this Django dashboard yet.",
    highlights: "Highlight uploads will appear here when that feature is enabled.",
    leaderboards: "Leaderboards are not available yet.",
    friends: "Your friends list will appear here when social connections are enabled.",
    messages: "Messaging is not connected yet.",
    community: "Community spaces are being prepared.",
    activity: "Your personal activity history will appear here as events are recorded.",
    notifications: "You are all caught up. There are no new notifications.",
    profile: "Your account profile page is not connected yet.",
    login: "Account registration is not enabled yet. You are browsing as a guest.",
    "match-details": "This is an illustrative fixture. Match scheduling is not connected yet."
  };

  const openAppearance = () => {
    const dialog = document.querySelector("[data-appearance-dialog]");
    if (dialog && !dialog.open) dialog.showModal();
  };
  const closeDrawer = () => {
    document.querySelector(".sidebar")?.classList.remove("drawer-open");
    document.querySelector(".mobile-scrim")?.classList.remove("visible");
    document.querySelector("[data-open-drawer]")?.setAttribute("aria-expanded", "false");
  };
  const setTheme = (theme) => {
    const allowed = ["elite-arena", "tactical-club", "nextgen-broadcast", "pro-edge"];
    if (!allowed.includes(theme)) return;
    document.documentElement.dataset.theme = theme;
    try { localStorage.setItem("epitch_theme", theme); } catch (_) {}
    document.querySelectorAll("[data-theme-choice]").forEach((button) => {
      const active = button.dataset.themeChoice === theme;
      button.classList.toggle("selected", active);
      const label = button.querySelector(".theme-selected");
      if (label) label.textContent = active ? "✓ Selected" : "Select theme";
    });
    toast(theme.replaceAll("-", " ") + " theme applied.");
  };

  document.addEventListener("DOMContentLoaded", () => {
    try {
      const saved = localStorage.getItem("epitch_theme");
      if (saved) setTheme(saved);
    } catch (_) {}

    document.addEventListener("click", (event) => {
      const target = event.target;
      if (!(target instanceof Element)) return;

      if (target.closest("[data-open-appearance]")) {
        event.preventDefault();
        openAppearance();
        closeDrawer();
        document.querySelector("[data-profile-menu]")?.setAttribute("hidden", "");
        return;
      }
      if (target.closest("[data-close-appearance]")) {
        document.querySelector("[data-appearance-dialog]")?.close();
        return;
      }
      const themeChoice = target.closest("[data-theme-choice]");
      if (themeChoice) {
        setTheme(themeChoice.dataset.themeChoice);
        return;
      }
      if (target.closest("[data-profile-toggle]")) {
        const menu = document.querySelector("[data-profile-menu]");
        const trigger = document.querySelector("[data-profile-toggle]");
        if (menu) {
          const willOpen = menu.hasAttribute("hidden");
          menu.toggleAttribute("hidden", !willOpen);
          trigger?.setAttribute("aria-expanded", String(willOpen));
        }
        return;
      }
      if (target.closest("[data-more-toggle]")) {
        const trigger = target.closest("[data-more-toggle]");
        const menu = document.querySelector("[data-more-menu]");
        const expanded = trigger.getAttribute("aria-expanded") !== "true";
        trigger.setAttribute("aria-expanded", String(expanded));
        if (menu) menu.hidden = !expanded;
        return;
      }
      if (target.closest("[data-open-drawer]")) {
        document.querySelector(".sidebar")?.classList.add("drawer-open");
        document.querySelector(".mobile-scrim")?.classList.add("visible");
        target.closest("[data-open-drawer]")?.setAttribute("aria-expanded", "true");
        return;
      }
      if (target.closest("[data-close-drawer]")) { closeDrawer(); return; }

      const actionControl = target.closest("[data-action]");
      if (actionControl) {
        const action = actionControl.dataset.action;
        if (messages[action]) {
          event.preventDefault();
          toast(messages[action]);
          document.querySelectorAll(".side-link").forEach((item) => item.classList.toggle("active", item === actionControl));
          closeDrawer();
        }
      }
      if (!target.closest(".profile-menu-wrap")) {
        document.querySelector("[data-profile-menu]")?.setAttribute("hidden", "");
        document.querySelector("[data-profile-toggle]")?.setAttribute("aria-expanded", "false");
      }
    });

    const countdown = document.querySelector("[data-countdown]");
    if (countdown) {
      const target = new Date(countdown.dataset.target).getTime();
      const update = () => {
        if (!Number.isFinite(target)) return;
        const distance = target - Date.now();
        if (distance <= 0) { countdown.textContent = "Fixture time has passed · schedule TBC"; return; }
        const days = Math.floor(distance / 86400000);
        const hours = Math.floor((distance % 86400000) / 3600000);
        const minutes = Math.floor((distance % 3600000) / 60000);
        countdown.textContent = days ? `Starts in ${days}d ${hours}h` : `Starts in ${hours}h ${minutes}m`;
      };
      update();
      window.setInterval(update, 60000);
    }
  });
})();