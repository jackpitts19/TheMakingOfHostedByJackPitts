/* Watch and listen buttons that open a player on the page.

   Nothing from YouTube, Apple or Spotify loads until a visitor asks for it.
   Each button is a normal link to the episode on that platform, so it still
   works without JavaScript, with a modifier key, or in a new tab.

   <div data-player>
     <a href="https://..." data-embed="https://..." data-embed-kind="video"
        data-embed-title="...">Watch</a>
     <div data-player-frame hidden></div>
   </div> */
(function () {
  "use strict";

  function openPlayer(root, link) {
    var slot = root.querySelector("[data-player-frame]");
    var open = slot.querySelector("iframe");
    if (open && link.classList.contains("is-open")) {
      // Already playing: go to it, and keep the visitor's place.
      open.focus();
      return;
    }
    var frame = document.createElement("iframe");
    frame.src = link.getAttribute("data-embed");
    frame.title = link.getAttribute("data-embed-title") || "Player";
    frame.className = "is-" + (link.getAttribute("data-embed-kind") || "audio");
    frame.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture; clipboard-write";
    frame.setAttribute("allowfullscreen", "");
    // YouTube refuses to play when the page hides where the request came from.
    frame.referrerPolicy = "strict-origin-when-cross-origin";
    slot.replaceChildren(frame);
    slot.hidden = false;

    root.querySelectorAll("[data-embed]").forEach(function (other) {
      other.classList.toggle("is-open", other === link);
    });
    frame.focus({ preventScroll: true });
    var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
    slot.scrollIntoView({ block: "nearest", behavior: calm ? "auto" : "smooth" });
  }

  document.querySelectorAll("[data-player]").forEach(function (root) {
    if (!root.querySelector("[data-player-frame]")) return;
    root.addEventListener("click", function (event) {
      var link = event.target.closest("a[data-embed]");
      if (!link || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      openPlayer(root, link);
    });
  });
})();
