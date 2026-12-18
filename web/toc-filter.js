const filter = document.querySelector(".toc-filter");
const input = filter.querySelector("input");
const status = filter.querySelector("[role=status]");
const groups = Array.from(document.querySelectorAll("#cac-muc .toc-group"));
const normalize = (text) => text.toLowerCase().normalize("NFD").replace(/\p{M}/gu, "").replace(/đ/g, "d");

filter.hidden = false;
input.addEventListener("input", () => {
  const words = normalize(input.value.trim()).split(/\s+/);
  let matches = 0;
  for (const group of groups) {
    const entries = Array.from(group.querySelectorAll("li"));
    for (const entry of entries) {
      const name = normalize(entry.textContent);
      entry.hidden = !words.every((word) => name.includes(word));
      if (!entry.hidden) matches += 1;
    }
    group.hidden = entries.every((entry) => entry.hidden);
  }
  status.textContent = input.value.trim() ? `${matches} ${filter.dataset.results || "kết quả"}` : "";
});
