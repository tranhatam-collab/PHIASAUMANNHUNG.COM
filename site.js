const menu = document.querySelector(".menu-button");
const navigation = document.getElementById("nav");

if (menu && navigation) {
  const compact = window.matchMedia("(max-width: 48rem)");

  function setOpen(open) {
    menu.setAttribute("aria-expanded", String(open));
    navigation.hidden = compact.matches && !open;
  }

  function adaptMenu() {
    menu.hidden = !compact.matches;
    setOpen(false);
  }

  menu.addEventListener("click", () => setOpen(menu.getAttribute("aria-expanded") !== "true"));
  navigation.addEventListener("click", (event) => {
    const link = event.target.closest("a[href^='#']");
    if (!link || !compact.matches) return;
    setOpen(false);
    const target = document.getElementById(link.hash.slice(1));
    if (target) {
      target.tabIndex = -1;
      target.focus({ preventScroll: true });
    }
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && compact.matches && !navigation.hidden) {
      setOpen(false);
      menu.focus();
    }
  });
  compact.addEventListener("change", adaptMenu);
  adaptMenu();
}
