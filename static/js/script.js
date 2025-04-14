'use strict';

/**
 * navbar variables
 */

const navToggleBtn = document.querySelector("[data-nav-toggle-btn]");
const header = document.querySelector("[data-header]");

navToggleBtn.addEventListener("click", function () {
  header.classList.toggle("active");
});

/**
 * reset button
 */
function resetSlider() {
  document.getElementById("myRange").value = 50000;
}

/**
 * bottom navbar in homepage
 */

var navbar = document.getElementById("navbar");
var content = document.getElementById("content");
var lastScrollTop = 0;

window.onscroll = function() {
  var st = window.pageYOffset || document.documentElement.scrollTop;
  if (st > lastScrollTop){
      // downscroll code
      navbar.style.height = (60 + st) + "px"; /* Adjust as needed */
      content.style.display = "block";
  } else {
      // upscroll code
      if(st == 0) {
          navbar.style.height = "60px"; /* Adjust as needed */
          content.style.display = "none";
      } else {
          navbar.style.height = (60 + st) + "px"; /* Adjust as needed */
          content.style.display = "block";
      }
    }
    lastScrollTop = st <= 0 ? 0 : st; // For Mobile or negative scrolling
};


// SORTING 

const priceRangeInput = document.getElementById("myRange");
const propertyList = document.querySelector(".projects"); // Assuming the class for the property list container

function filterProperties(currentValue) {
  const properties = propertyList.querySelectorAll(".real-estate-container");
  for (const property of properties) {
    const propertyPrice = parseInt(property.querySelector(".price span").textContent.slice(3)); // Extract price value (assuming format: Ksh XXXX)
    if (propertyPrice < currentValue) {
      property.classList.remove("hidden");
    } else {
      property.classList.add("hidden");
    }
  }
}


priceRangeInput.addEventListener("input", (event) => {
  const currentPrice = event.target.value;
  filterProperties(currentPrice);
});
