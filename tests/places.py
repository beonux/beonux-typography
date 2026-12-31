"""Where the opening of every Beonux site stands, and the script that measures it."""

# Where the opening of every Beonux site stands, so that nothing jumps from one site to the other: the height of the
# header, the left edge of the logo, the top of title and button, and left, top and width of the computers.
# This table is the same in all repositories. Change it in all of them, or in none.
PLACES = {
    (1920, 945): (65, 106, 126, 361, 326, 430, 1268),
    (1440, 900): (65, 79, 124, 344, 120, 412, 1200),
    (1280, 720): (65, 70, 117, 307, 215, 371, 850),
    (820, 1106): (61, 45, 124, 292, 46, 437, 727),
    (390, 664): (61, 20, 112, 339, 12, 449, 367),
}
NAMES = ("header height", "logo", "title", "button", "left of the computers", "top of the computers", "width of the computers")
PLACES_JS = """(async () => {
  await document.fonts.ready;
  scrollTo(0, 0);
  await new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)));
  const box = name => document.querySelector(name)?.getBoundingClientRect();
  const title = document.querySelector('.opening h1'), computers = box('.opening .machines');
  if (!title || !computers) return null;
  const words = document.createRange();
  words.selectNodeContents(title.lastChild);
  return [box('.site-header').height, box('.site-header .brand').left, words.getBoundingClientRect().top,
          box('.opening .btn').top, computers.left, computers.top, computers.width];
})()"""
