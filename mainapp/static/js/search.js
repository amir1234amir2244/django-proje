document.addEventListener("DOMContentLoaded", function () {
  const searchInput = document.querySelector(".search-box input");
  const searchBox = document.querySelector(".search-box");

  // ساختن باکس نتایج
  const resultBox = document.createElement("ul");
  resultBox.classList.add("search-results");
  searchBox.appendChild(resultBox);

  // دیتای پروژه‌ها + صفحات
  const data = [
    { title: "خانه", link: "index.php" },
    { title: "پروژه‌ها", link: "projects.html" },
    { title: "دوره‌ها", link: "courses.html" },
    { title: "درباره ما", link: "about.html" },
    { title: "تماس", link: "contact.html" },
    { title: "پروژه شماره 1", link: "projects/project1.html" },
    { title: "پروژه شماره 2", link: "projects/project2.html" },
    { title: "HTML", link: "#" },
    { title: "CSS", link: "#" },
    { title: "JavaScript", link: "#" },
    { title: "Python", link: "#" }
  ];

  // گوش دادن به تایپ
  searchInput.addEventListener("input", function () {
    const query = searchInput.value.trim().toLowerCase();
    resultBox.innerHTML = "";

    if (query === "") {
      resultBox.style.display = "none";
      return;
    }

    const filtered = data.filter(item =>
      item.title.toLowerCase().includes(query)
    );

    if (filtered.length > 0) {
      filtered.forEach(item => {
        const li = document.createElement("li");
        li.className = "result-item";
        li.textContent = item.title;

        li.addEventListener("click", () => {
          window.location.href = item.link;
        });

        resultBox.appendChild(li);
      });
    } else {
      const li = document.createElement("li");
      li.className = "result-item no-result";
      li.textContent = "نتیجه‌ای یافت نشد";
      resultBox.appendChild(li);
    }

    resultBox.style.display = "block";
  });

  // بستن لیست وقتی بیرون کلیک شد
  document.addEventListener("click", e => {
    if (!searchBox.contains(e.target)) {
      resultBox.style.display = "none";
    }
  });
});
