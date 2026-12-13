(function () {
    "use strict";

    // Sticky Navbar & Back-to-top visibility
    var navBar = document.querySelector(".nav-bar");
    var topBar = document.querySelector(".top-bar");
    var backToTop = document.querySelector(".back-to-top");

    function onScroll() {
        var scrollY = window.scrollY || window.pageYOffset || 0;
        var trigger = topBar ? topBar.offsetHeight : 90;

        if (navBar) {
            if (scrollY > trigger) {
                if (!navBar.classList.contains("nav-sticky")) {
                    document.body.style.paddingTop = navBar.offsetHeight + "px";
                    navBar.classList.add("nav-sticky");
                }
            } else {
                if (navBar.classList.contains("nav-sticky")) {
                    navBar.classList.remove("nav-sticky");
                    document.body.style.paddingTop = "0";
                }
            }
        }

        if (backToTop) {
            backToTop.style.display = scrollY > 220 ? "block" : "none";
        }
    }

    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    if (backToTop) {
        backToTop.addEventListener("click", function (e) {
            e.preventDefault();
            window.scrollTo({ top: 0, behavior: "smooth" });
        });
    }

    // Copy Prompt Buttons ([data-copy])
    document.addEventListener("click", function (e) {
        var btn = e.target.closest("[data-copy]");
        if (!btn) return;
        var box = document.getElementById(btn.getAttribute("data-copy"));
        if (!box) return;
        var text = box.innerText;
        var done = function () {
            var old = btn.textContent;
            btn.textContent = "Copiado";
            setTimeout(function () {
                btn.textContent = old;
            }, 1600);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(text).then(done, function () {
                fallbackCopy(text, done);
            });
        } else {
            fallbackCopy(text, done);
        }
    });

    function fallbackCopy(text, done) {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        try {
            document.execCommand("copy");
        } catch (err) {}
        document.body.removeChild(ta);
        done();
    }

    // Active TOC Highlight on Scroll
    var tocLinks = Array.prototype.slice.call(document.querySelectorAll("nav.toc a[href^='#']"));
    if (tocLinks.length > 0 && "IntersectionObserver" in window) {
        var linkById = {};
        tocLinks.forEach(function (a) {
            var id = a.getAttribute("href").slice(1);
            linkById[id] = a;
        });

        var observer = new IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        var active = linkById[entry.target.id];
                        if (active) {
                            tocLinks.forEach(function (l) {
                                l.classList.remove("active-toc");
                            });
                            active.classList.add("active-toc");
                        }
                    }
                });
            },
            { rootMargin: "-15% 0px -70% 0px", threshold: 0 }
        );

        Object.keys(linkById).forEach(function (id) {
            var el = document.getElementById(id);
            if (el) observer.observe(el);
        });
    }

    // Index Corpus Live Filter (when present on index.html)
    var filterInput = document.getElementById("corpusFilter");
    if (filterInput) {
        var items = Array.prototype.slice.call(document.querySelectorAll(".linklist a"));
        var counter = document.getElementById("corpusFilterCount");
        var updateCount = function (visible) {
            if (counter) {
                counter.textContent = visible + " de " + items.length + " documentos";
            }
        };
        updateCount(items.length);

        filterInput.addEventListener("input", function () {
            var q = filterInput.value.trim().toLowerCase();
            var visible = 0;
            items.forEach(function (item) {
                var match = !q || item.innerText.toLowerCase().indexOf(q) !== -1;
                item.style.display = match ? "flex" : "none";
                if (match) visible++;
            });
            updateCount(visible);
        });
    }
})();
