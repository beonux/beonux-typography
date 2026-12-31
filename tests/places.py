"""Where the opening of every Beonux site stands, and the script that measures it."""

# Where the opening of every Beonux site stands, so that nothing jumps from one site to the other: the height of the
# header, the left edge of the logo, the top of title and button, and left, top and width of the computers.
# This table is the same in all repositories. Change it in all of them, or in none.
PLACES = {
    (1920, 945): (65, 106, 126, 361, 416, 430, 1088),
    (1440, 900): (65, 79, 124, 344, 205, 412, 1029),
    (1280, 720): (65, 70, 117, 307, 275, 371, 729),
    (820, 1106): (61, 45, 124, 292, 88, 437, 644),
    (390, 664): (61, 20, 112, 339, 12, 439, 367),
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
