/* The "Try them" box: changes the class of the font, the weight and the size. */
(function () {
  document.querySelectorAll("[data-type-try]").forEach(function (box) {
    var sample = box.querySelector(".type-try-sample");
    var get = function (name) { return box.querySelector('[data-try="' + name + '"]'); };
    var apply = function () {
      sample.className = "type-try-sample " + get("font").value;
      sample.style.fontWeight = get("weight").value;
      sample.style.fontSize = get("size").value + "px";
    };
    ["font", "weight", "size"].forEach(function (name) { get(name).addEventListener("input", apply); });
    apply();
  });
})();
