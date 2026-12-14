// Browser port of simplifier.py: swaps difficult words for simpler ones.
const replacements = {
  utilization: "use",
  significantly: "greatly",
  contemporary: "modern",
  demonstrate: "show",
  approximately: "about",
  purchase: "buy",
  assist: "help",
  require: "need",
  obtain: "get",
  commence: "start",
  terminate: "end",
  sufficient: "enough",
  numerous: "many",
  individual: "person",
  additional: "extra",
  attempt: "try",
  important: "needed",
  difficult: "hard",
  complete: "finish",
  communicate: "talk",
  information: "details",
  necessary: "need",
  select: "choose",
  construct: "build",
  discover: "find",
  explain: "describe",
};

function simplifyText(text) {
  for (const [difficult, simple] of Object.entries(replacements)) {
    text = text.replace(new RegExp("\\b" + difficult + "\\b", "gi"), simple);
  }
  return text;
}

if (typeof module !== "undefined") module.exports = { simplifyText };
