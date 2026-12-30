(function () {
	"use strict";

	var root = document.documentElement;
	var THEME_KEY = "ns-theme";

	// The <head> of every page sets data-theme synchronously (inline script)
	// before CSS paints, to avoid a flash of the wrong theme. This file only
	// needs to sync the toggle button/meta tag to whatever was already set,
	// and handle clicks.

	function syncControls(theme) {
		var toggle = document.getElementById("theme-toggle");
		if (toggle) {
			toggle.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
			var label = toggle.querySelector(".theme-toggle-label");
			if (label) {
				label.textContent = theme === "dark" ? "Dark" : "Light";
			}
		}
		var themeColor = document.getElementById("theme-color-meta");
		if (themeColor) {
			themeColor.setAttribute("content", theme === "dark" ? "#171D14" : "#6C7C59");
		}
	}

	document.addEventListener("DOMContentLoaded", function () {
		syncControls(root.getAttribute("data-theme") || "dark");

		var toggle = document.getElementById("theme-toggle");
		if (toggle) {
			toggle.addEventListener("click", function () {
				var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
				root.setAttribute("data-theme", next);
				try {
					localStorage.setItem(THEME_KEY, next);
				} catch (e) {
					/* ignore if storage is blocked */
				}
				syncControls(next);
			});
		}

		var now = new Date();
		var year = now.getFullYear();
		document.querySelectorAll(".current-year").forEach(function (node) {
			node.textContent = year;
		});

		// Seasonal notices (e.g. Christmas closure) are in the HTML with the
		// `hidden` attribute and only appear between data-show-from and
		// data-show-until (YYYY-MM-DD, inclusive, visitor's local date), so
		// they switch themselves on and off without anyone editing the page.
		var today = year + "-" + ("0" + (now.getMonth() + 1)).slice(-2) + "-" + ("0" + now.getDate()).slice(-2);
		document.querySelectorAll("[data-show-from][data-show-until]").forEach(function (node) {
			if (today >= node.getAttribute("data-show-from") && today <= node.getAttribute("data-show-until")) {
				node.hidden = false;
			}
		});

		var navToggle = document.getElementById("nav-toggle");
		var navLinks = document.getElementById("nav-links");
		if (navToggle && navLinks) {
			var closeMenu = function () {
				navToggle.setAttribute("aria-expanded", "false");
				navLinks.classList.remove("is-open");
			};
			navToggle.addEventListener("click", function () {
				var isOpen = navLinks.classList.toggle("is-open");
				navToggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
			});
			navLinks.addEventListener("click", function (event) {
				if (event.target.closest("a")) {
					closeMenu();
				}
			});
			document.addEventListener("keydown", function (event) {
				if (event.key === "Escape") {
					closeMenu();
				}
			});
			var dropdown = navLinks.querySelector(".nav-dropdown details");
			if (dropdown) {
				document.addEventListener("click", function (event) {
					if (!dropdown.contains(event.target)) {
						dropdown.removeAttribute("open");
					}
				});
				document.addEventListener("keydown", function (event) {
					if (event.key === "Escape") {
						dropdown.removeAttribute("open");
					}
				});
			}
			window.addEventListener("resize", function () {
				if (window.innerWidth > 1180) {
					closeMenu();
				}
			});
		}
	});
})();
(function () {
	"use strict";

	// A browser counts spaces as an answer, so a required box holding nothing else is refused here.
	document.querySelectorAll("form [required]").forEach(function (box) {
		if (!box.matches("textarea, input[type='text']")) {
			return;
		}
		function check() {
			var onlySpaces = box.value !== "" && box.value.trim() === "";
			box.setCustomValidity(onlySpaces ? "Please fill in this box. It only has spaces in it." : "");
		}
		box.addEventListener("input", check);
		check();
	});
})();
