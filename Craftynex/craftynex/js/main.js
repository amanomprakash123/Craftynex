const header = document.querySelector("[data-header]");
const revealItems = document.querySelectorAll(".reveal");
const navToggle = document.querySelector("[data-nav-toggle]");
const navMenu = document.querySelector("[data-nav-menu]");
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const canUsePointerMotion = window.matchMedia("(hover: hover) and (pointer: fine)");

const progressBar = document.createElement("div");
progressBar.className = "scroll-progress";
progressBar.setAttribute("aria-hidden", "true");
document.body.prepend(progressBar);

const textureLayer = document.createElement("div");
textureLayer.className = "site-texture";
textureLayer.setAttribute("aria-hidden", "true");
document.body.prepend(textureLayer);

if (!document.querySelector(".floating-contact")) {
  const floatingContact = document.createElement("a");
  floatingContact.className = "floating-contact";
  floatingContact.href =
    "https://wa.me/917028804515?text=Hi%20CraftyNex%21%20I%20visited%20your%20website%20and%20want%20to%20know%20more.";
  floatingContact.target = "_blank";
  floatingContact.rel = "noopener";
  floatingContact.textContent = "WhatsApp";
  document.body.append(floatingContact);
}

revealItems.forEach((item, index) => {
  item.style.setProperty("--reveal-delay", `${(index % 6) * 70}ms`);
});

const syncHeader = () => {
  if (!header) return;
  header.classList.toggle("is-scrolled", window.scrollY > 16);
};

const syncProgress = () => {
  const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
  const progress = maxScroll > 0 ? window.scrollY / maxScroll : 0;
  progressBar.style.transform = `scaleX(${Math.min(1, Math.max(0, progress))})`;
};

const syncPageMotion = () => {
  syncHeader();
  syncProgress();
};

syncPageMotion();
window.addEventListener("scroll", syncPageMotion, { passive: true });
window.addEventListener("resize", syncPageMotion);

const closeNav = () => {
  if (!navToggle || !navMenu) return;
  navToggle.setAttribute("aria-expanded", "false");
  navMenu.classList.remove("is-open");
};

if (navToggle && navMenu) {
  navToggle.addEventListener("click", () => {
    const isOpen = navToggle.getAttribute("aria-expanded") === "true";
    navToggle.setAttribute("aria-expanded", String(!isOpen));
    navMenu.classList.toggle("is-open", !isOpen);
  });

  navMenu.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeNav));

  document.addEventListener("click", (event) => {
    if (!navMenu.classList.contains("is-open")) return;
    if (navMenu.contains(event.target) || navToggle.contains(event.target)) return;
    closeNav();
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeNav();
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 980) closeNav();
  });
}

document.querySelectorAll(".nav-links a").forEach((link) => {
  const linkUrl = new URL(link.getAttribute("href"), window.location.href);
  const currentPath = window.location.pathname.split("/").pop() || "index.html";
  const linkPath = linkUrl.pathname.split("/").pop() || "index.html";

  if (linkPath === currentPath) {
    link.setAttribute("aria-current", "page");
  }
});

if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15 }
  );

  revealItems.forEach((item) => observer.observe(item));
} else {
  revealItems.forEach((item) => item.classList.add("is-visible"));
}

document.querySelectorAll("[data-fill-program]").forEach((trigger) => {
  trigger.addEventListener("click", () => {
    const program = trigger.getAttribute("data-fill-program");
    const programField = document.querySelector("[data-program-select]");

    if (!program || !programField) return;

    if (programField.matches("select")) {
      const option = Array.from(programField.options).find((item) => item.value === program);
      if (option) programField.value = program;
    } else {
      programField.value = program;
    }
  });
});

const trackData = {
  uiux: {
    icon: "UX",
    title: "UI/UX Design Internship",
    duration: "4-6 months",
    summary: "Design experiences users love. Build real client interfaces & product flows.",
    tools: "Figma, Wireframing, Prototyping",
    output: "4-6 portfolio-ready projects",
  },
  web: {
    icon: "JS",
    title: "Web Development Internship",
    duration: "3-6 months",
    summary: "Build modern, scalable websites from scratch with responsive & performance-optimized design.",
    tools: "HTML/CSS/JS, React, Next.js",
    output: "5+ production-grade websites",
  },
  android: {
    icon: "APP",
    title: "Android App Development Internship",
    duration: "4-6 months",
    summary: "Create real Android apps used in the real world with offline support & optimizations.",
    tools: "Kotlin, Jetpack Compose, Firebase",
    output: "3+ complete Android applications",
  },
  python: {
    icon: "PY",
    title: "Software Development Internship (Python)",
    duration: "3-6 months",
    summary: "Build real software, not just scripts. Develop REST APIs & modular backend services.",
    tools: "Python, REST APIs, SQL/NoSQL",
    output: "Real software modules",
  },
  data: {
    icon: "SQL",
    title: "Data Analyst Internship",
    duration: "3-5 months",
    summary: "Turn data into business decisions using real case studies and insights.",
    tools: "Excel, SQL, Python, dashboards",
    output: "Real analytics projects and professional dashboards",
  },
  marketing: {
    icon: "SEO",
    title: "Digital Marketing & SEO Internship",
    duration: "3-5 months",
    summary: "Grow brands using data-driven marketing and real website performance improvements.",
    tools: "SEO, Google tools, social media strategy",
    output: "Live marketing campaigns and SEO reports",
  },
};

document.querySelectorAll("[data-track-finder]").forEach((finder) => {
  const options = finder.querySelectorAll("[data-track-option]");
  const icon = finder.querySelector("[data-track-icon]");
  const duration = finder.querySelector("[data-track-duration]");
  const title = finder.querySelector("[data-track-title]");
  const summary = finder.querySelector("[data-track-summary]");
  const tools = finder.querySelector("[data-track-tools]");
  const output = finder.querySelector("[data-track-output]");
  const apply = finder.querySelector("[data-track-apply]");

  const setTrack = (trackKey) => {
    const track = trackData[trackKey];
    if (!track) return;

    options.forEach((option) => {
      const isActive = option.getAttribute("data-track") === trackKey;
      option.classList.toggle("is-active", isActive);
      option.setAttribute("aria-selected", String(isActive));
    });

    icon.textContent = track.icon;
    duration.textContent = track.duration;
    title.textContent = track.title;
    summary.textContent = track.summary;
    tools.textContent = track.tools;
    output.textContent = track.output;
    if (apply) apply.setAttribute("data-fill-program", track.title);
  };

  options.forEach((option) => {
    option.addEventListener("click", () => setTrack(option.getAttribute("data-track")));
  });
});

document.querySelectorAll("[data-ajax-form], .contact-form[action*='formspree.io']").forEach((form) => {
  let status = form.querySelector("[data-form-status]");
  const submitButton = form.querySelector("[data-submit-button], button[type='submit']");
  const defaultButtonText = submitButton ? submitButton.innerHTML : "";

  if (!status) {
    status = document.createElement("p");
    status.className = "form-status";
    status.setAttribute("data-form-status", "");
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");

    if (submitButton) submitButton.before(status);
    else form.append(status);
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    status.textContent = "";
    status.classList.remove("is-success", "is-error");

    if (submitButton) {
      submitButton.disabled = true;
      submitButton.innerHTML = "Submitting...";
    }

    try {
      const response = await fetch(form.action, {
        method: form.method,
        body: new FormData(form),
        headers: { Accept: "application/json" },
      });

      if (!response.ok) throw new Error("Form submission failed");

      form.reset();
      status.textContent = "Submitted successfully. CraftyNex will contact you soon.";
      status.classList.add("is-success");
    } catch (error) {
      status.textContent = "Something went wrong. Please check your details and try again.";
      status.classList.add("is-error");
    } finally {
      if (submitButton) {
        submitButton.disabled = false;
        submitButton.innerHTML = defaultButtonText;
      }
    }
  });
});

if (!reducedMotion.matches && canUsePointerMotion.matches) {
  document
    .querySelectorAll(".service-card, .package-card, .program-card, .catalog-card, .work-card, .info-panel")
    .forEach((card) => {
      card.addEventListener("pointermove", (event) => {
        const rect = card.getBoundingClientRect();
        const x = event.clientX - rect.left;
        const y = event.clientY - rect.top;
        const tiltY = (x / rect.width - 0.5) * 8;
        const tiltX = (0.5 - y / rect.height) * 8;

        card.style.setProperty("--tilt-x", `${tiltX.toFixed(2)}deg`);
        card.style.setProperty("--tilt-y", `${tiltY.toFixed(2)}deg`);
      });

      card.addEventListener("pointerleave", () => {
        card.style.setProperty("--tilt-x", "0deg");
        card.style.setProperty("--tilt-y", "0deg");
      });
    });
}
