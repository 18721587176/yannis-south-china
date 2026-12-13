document.documentElement.classList.add("js");

const header = document.querySelector(".site-header");
const navToggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".site-nav");
const backToTop = document.querySelector(".back-to-top");

const closeMenu = () => {
  if (!navToggle || !nav) return;
  navToggle.setAttribute("aria-expanded", "false");
  navToggle.setAttribute("aria-label", "Open navigation");
  nav.classList.remove("is-open");
  document.body.classList.remove("menu-open");
};

if (navToggle && nav) {
  navToggle.addEventListener("click", () => {
    const open = navToggle.getAttribute("aria-expanded") === "true";
    navToggle.setAttribute("aria-expanded", String(!open));
    navToggle.setAttribute("aria-label", open ? "Open navigation" : "Close navigation");
    nav.classList.toggle("is-open", !open);
    document.body.classList.toggle("menu-open", !open);
  });

  nav.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));

  window.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeMenu();
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 900) closeMenu();
  });
}

const setHeaderState = () => {
  if (header) header.classList.toggle("is-scrolled", window.scrollY > 24);
  if (backToTop) backToTop.classList.toggle("is-visible", window.scrollY > 500);
};

setHeaderState();
window.addEventListener("scroll", setHeaderState, { passive: true });

if (backToTop) {
  backToTop.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });
}

const currentPage = window.location.pathname.split("/").pop() || "index.html";
document.querySelectorAll(".site-nav a[href]").forEach((link) => {
  const href = link.getAttribute("href").split("#")[0];
  if (href === currentPage) link.setAttribute("aria-current", "page");
});

const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const revealItems = document.querySelectorAll(".reveal");

if (reduceMotion || !("IntersectionObserver" in window)) {
  revealItems.forEach((item) => item.classList.add("is-visible"));
} else {
  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          revealObserver.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.1, rootMargin: "0px 0px -30px" }
  );

  revealItems.forEach((item) => revealObserver.observe(item));
}

const hero = document.querySelector("[data-hero-slider]");

if (hero && !reduceMotion) {
  const slides = [...hero.querySelectorAll(".hero-slide")];
  const dots = [...hero.querySelectorAll(".hero-dots button")];
  const locationNumber = hero.querySelector("[data-hero-number]");
  const locationName = hero.querySelector("[data-hero-name]");
  const locationChinese = hero.querySelector("[data-hero-chinese]");
  let index = slides.findIndex((slide) => slide.classList.contains("is-active"));
  let timer;

  if (index < 0) index = 0;

  const showSlide = (nextIndex) => {
    index = (nextIndex + slides.length) % slides.length;
    slides.forEach((slide, slideIndex) => slide.classList.toggle("is-active", slideIndex === index));
    dots.forEach((dot, dotIndex) => {
      dot.classList.toggle("is-active", dotIndex === index);
      dot.setAttribute("aria-current", dotIndex === index ? "true" : "false");
    });

    if (locationNumber) locationNumber.textContent = String(index + 1).padStart(2, "0");
    if (locationName) locationName.textContent = slides[index].dataset.name || "";
    if (locationChinese) locationChinese.textContent = slides[index].dataset.chinese || "";
  };

  const startSlider = () => {
    clearInterval(timer);
    timer = window.setInterval(() => showSlide(index + 1), 5200);
  };

  dots.forEach((dot, dotIndex) => {
    dot.addEventListener("click", () => {
      showSlide(dotIndex);
      startSlider();
    });
  });

  showSlide(index);
  startSlider();

  document.addEventListener("visibilitychange", () => {
    if (document.hidden) clearInterval(timer);
    else startSlider();
  });
}

document.querySelectorAll("[data-story-filter]").forEach((button) => {
  button.addEventListener("click", () => {
    const filter = button.dataset.storyFilter;
    document.querySelectorAll("[data-story-filter]").forEach((item) => {
      item.classList.toggle("is-active", item === button);
      item.setAttribute("aria-pressed", item === button ? "true" : "false");
    });
    document.querySelectorAll("[data-story-card]").forEach((card) => {
      card.hidden = filter !== "all" && card.dataset.storyCard !== filter;
    });
  });
});

const tripForm = document.querySelector("#tripForm");
const formSuccess = document.querySelector("#formSuccess");

if (new URLSearchParams(window.location.search).get("sent") === "true" && tripForm && formSuccess) {
  tripForm.hidden = true;
  formSuccess.classList.add("is-visible");
}

document.querySelectorAll("[data-current-year]").forEach((node) => {
  node.textContent = new Date().getFullYear();
});
