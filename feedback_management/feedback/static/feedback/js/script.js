// Feedback Desk — small, purposeful interactions.
// Counts up stat numbers once on load and grows the bar-chart fills,
// so the dashboard feels alive without anything looping or distracting.

document.addEventListener("DOMContentLoaded", () => {
  // Count-up for stat stubs
  document.querySelectorAll("[data-countup]").forEach((el) => {
    const target = parseFloat(el.dataset.countup);
    const isFloat = !Number.isInteger(target);
    const duration = 700;
    const start = performance.now();

    function tick(now) {
      const progress = Math.min((now - start) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      const value = target * eased;
      el.textContent = isFloat ? value.toFixed(2) : Math.round(value);
      if (progress < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  });

  // Grow bar-chart fills from 0 to their data-width
  document.querySelectorAll(".bar-fill").forEach((bar) => {
    const width = bar.dataset.width || "0%";
    requestAnimationFrame(() => {
      bar.style.width = width;
    });
  });

  // Rating dial conic-gradient fill (computed from data-rating, 1-5)
  document.querySelectorAll("[data-rating]").forEach((dial) => {
    const rating = parseFloat(dial.dataset.rating);
    const pct = (rating / 5) * 100;
    dial.style.setProperty("--pct", pct + "%");
  });

  // Auto-dismiss flash messages after a few seconds
  document.querySelectorAll(".alert[data-autodismiss]").forEach((alert) => {
    setTimeout(() => {
      alert.style.transition = "opacity 0.4s ease";
      alert.style.opacity = "0";
      setTimeout(() => alert.remove(), 400);
    }, 4500);
  });

  // Mobile nav toggle
  const navToggle = document.querySelector(".nav-toggle");
  const navLinks = document.querySelector(".nav-links");
  if (navToggle && navLinks) {
    navToggle.addEventListener("click", () => {
      navLinks.classList.toggle("open");
    });
  }
});
