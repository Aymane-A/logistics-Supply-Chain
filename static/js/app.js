(function () {
  "use strict";
  const THEME_KEY = "lsc-theme";
  const SIDEBAR_KEY = "lsc-sidebar-collapsed";
  const shell = document.getElementById("appShell");
  const sidebar = document.getElementById("appSidebar");
  const backdrop = document.getElementById("sidebarBackdrop");
  const metaTheme = document.getElementById("metaThemeColor");

  function getTheme() {
    return document.documentElement.getAttribute("data-theme") || "light";
  }

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    if (metaTheme) {
      metaTheme.setAttribute("content", theme === "dark" ? "#1F3B60" : "#F5EAD8");
    }
    try {
      localStorage.setItem(THEME_KEY, theme);
    } catch (_) {}
    document.querySelectorAll("[data-theme-toggle]").forEach((button) => {
      button.setAttribute("aria-pressed", String(theme === "dark"));
      button.setAttribute(
        "aria-label",
        theme === "dark" ? "Switch to light mode" : "Switch to dark mode"
      );
    });
    document.querySelectorAll("[data-set-theme]").forEach((button) => {
      button.setAttribute("aria-pressed", String(button.dataset.setTheme === theme));
    });
  }

  document.querySelectorAll("[data-theme-toggle]").forEach((button) => {
    button.addEventListener("click", () => {
      applyTheme(getTheme() === "dark" ? "light" : "dark");
    });
  });

  document.querySelectorAll("[data-set-theme]").forEach((button) => {
    button.addEventListener("click", () => {
      applyTheme(button.dataset.setTheme === "dark" ? "dark" : "light");
    });
  });

  applyTheme(getTheme());

  // Sidebar collapse (desktop)
  try {
    if (localStorage.getItem(SIDEBAR_KEY) === "true" && shell) {
      shell.classList.add("is-sidebar-collapsed");
    }
  } catch (_) {}

  document.querySelectorAll("[data-sidebar-collapse]").forEach((button) => {
    button.addEventListener("click", () => {
      if (!shell) return;
      const collapsed = shell.classList.toggle("is-sidebar-collapsed");
      button.setAttribute("aria-expanded", String(!collapsed));
      try {
        localStorage.setItem(SIDEBAR_KEY, String(collapsed));
      } catch (_) {}
    });
  });

  // Mobile drawer
  function setMobileDrawer(open) {
    if (!sidebar || !backdrop) return;
    sidebar.classList.toggle("is-open", open);
    backdrop.classList.toggle("is-open", open);
    document.querySelectorAll("[data-mobile-menu]").forEach((button) => {
      button.setAttribute("aria-expanded", String(open));
    });
  }

  document.querySelectorAll("[data-mobile-menu]").forEach((button) => {
    button.addEventListener("click", () => {
      setMobileDrawer(!sidebar?.classList.contains("is-open"));
    });
  });

  if (backdrop) {
    backdrop.addEventListener("click", () => setMobileDrawer(false));
  }

  // Accessible dropdowns
  function closeAllDropdowns(except) {
    document.querySelectorAll(".dropdown.is-open").forEach((dropdown) => {
      if (dropdown === except) return;
      dropdown.classList.remove("is-open");
      dropdown.querySelector("[data-dropdown-toggle]")?.setAttribute("aria-expanded", "false");
    });
  }

  document.querySelectorAll("[data-dropdown-toggle]").forEach((toggle) => {
    toggle.addEventListener("click", (event) => {
      event.stopPropagation();
      const dropdown = toggle.closest(".dropdown");
      if (!dropdown) return;
      const open = !dropdown.classList.contains("is-open");
      closeAllDropdowns(dropdown);
      dropdown.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
    });
  });

  document.addEventListener("click", (event) => {
    if (!event.target.closest(".dropdown")) closeAllDropdowns(null);
  });

  // Global search filter + "/" shortcut
  const searchInput = document.getElementById("globalSearchInput");
  if (searchInput) {
    searchInput.addEventListener("input", () => {
      const query = searchInput.value.trim().toLowerCase();
      document.querySelectorAll("table tbody tr").forEach((row) => {
        if (row.querySelector(".empty-cell")) return;
        row.style.display = row.textContent.toLowerCase().includes(query) ? "" : "none";
      });
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) {
        event.preventDefault();
        searchInput.focus();
      }
    });
  }

  // Local table filters
  document.querySelectorAll("[data-local-filter]").forEach((input) => {
    input.addEventListener("input", () => {
      const table = document.getElementById(input.dataset.localFilter);
      if (!table) return;
      const query = input.value.trim().toLowerCase();
      table.querySelectorAll("tbody tr").forEach((row) => {
        row.style.display = row.textContent.toLowerCase().includes(query) ? "" : "none";
      });
    });
  });

  // Stock movement chart tooltips
  const chartWrap = document.getElementById("movementChartWrap");
  const chartTip = document.getElementById("movementTooltip");
  if (chartWrap && chartTip) {
    chartWrap.querySelectorAll("[data-chart-tip]").forEach((group) => {
      group.addEventListener("mouseenter", () => {
        chartTip.textContent = group.getAttribute("data-chart-tip");
        chartTip.classList.add("is-visible");
      });
      group.addEventListener("mousemove", (event) => {
        const rect = chartWrap.getBoundingClientRect();
        chartTip.style.left = `${Math.min(event.clientX - rect.left + 12, Math.max(8, rect.width - 180))}px`;
        chartTip.style.top = `${Math.max(event.clientY - rect.top - 32, 4)}px`;
      });
      group.addEventListener("mouseleave", () => {
        chartTip.classList.remove("is-visible");
      });
    });
  }

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      closeAllDropdowns(null);
      setMobileDrawer(false);
    }
  });
})();
