document.addEventListener("DOMContentLoaded", function () {
  const slides = document.querySelector('.slides');
  const slideItems = document.querySelectorAll('.slide');
  const prevBtn = document.querySelector('.prev');
  const nextBtn = document.querySelector('.next');
  let currentIndex = 0;

  function showSlide(index) {
    if (index < 0) {
      currentIndex = slideItems.length - 1;
    } else if (index >= slideItems.length) {
      currentIndex = 0;
    } else {
      currentIndex = index;
    }

    const offset = -currentIndex * 100; // حرکت به درصد
    slides.style.transform = `translateX(${offset}%)`;
  }

  if (prevBtn) {
    prevBtn.addEventListener('click', () => {
      showSlide(currentIndex - 1);
    });
  }

  if (nextBtn) {
    nextBtn.addEventListener('click', () => {
      showSlide(currentIndex + 1);
    });
  }

  // حرکت اتوماتیک هر 5 ثانیه
  setInterval(() => {
    showSlide(currentIndex + 1);
  }, 50000);
});
