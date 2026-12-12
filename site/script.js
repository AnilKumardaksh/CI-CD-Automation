// Small interactive enhancement for the CI/CD learning website.
document.addEventListener("DOMContentLoaded", () => {
  const year = new Date().getFullYear();
  const footer = document.querySelector("footer");
  if (footer) {
    const yearLabel = document.createElement("span");
    yearLabel.textContent = `© ${year}`;
    footer.appendChild(yearLabel);
  }
});
