/* Quizzes on certifications/practice-questions/ pages and one-at-a-time
   flashcards on flashcards.md pages. Progressive enhancement: without this
   file every question, option and answer is still on the page. Progress stays
   in this browser (localStorage); nothing is sent anywhere. */
(function () {
  "use strict";

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  function button(text, cls, onClick) {
    var b = el("button", cls, text);
    b.type = "button";
    b.addEventListener("click", onClick);
    return b;
  }

  var key = "z2h-study:" + location.pathname;

  function load() {
    try { return JSON.parse(localStorage.getItem(key)) || {}; } catch (e) { return {}; }
  }

  function save(data) {
    try { localStorage.setItem(key, JSON.stringify(data)); } catch (e) { /* private mode: keep going */ }
  }

  // Short fingerprint of a text, so an edited question or card starts fresh.
  function hash(text) {
    var h = 5381;
    for (var i = 0; i < text.length; i++) h = ((h * 33) ^ text.charCodeAt(i)) >>> 0;
    return h.toString(36);
  }

  /* ---------------------------------------------------------------- quiz */

  function quiz(lists) {
    var saved = load(), onlyMissed = false;

    var items = lists.map(function (ol) {
      var parts = [ol], n = ol.previousElementSibling;
      while (n) {
        parts.unshift(n);
        if (n.tagName === "H3") break;
        n = n.previousElementSibling;
      }
      var details = ol.nextElementSibling;
      parts.push(details);
      if (details.nextElementSibling && details.nextElementSibling.tagName === "HR") parts.push(details.nextElementSibling);
      var q = { ol: ol, answer: ol.dataset.answer, details: details, parts: parts, buttons: [], id: hash(ol.textContent + ol.dataset.answer) };

      Array.prototype.forEach.call(ol.children, function (li, i) {
        var letter = "ABCD"[i];
        var b = button("", "quiz-option", function () { pick(q, letter); });
        b.appendChild(el("span", "quiz-letter", letter));
        var body = el("span", "quiz-text");
        while (li.firstChild) body.appendChild(li.firstChild);
        b.appendChild(body);
        b.appendChild(el("span", "quiz-mark"));
        li.appendChild(b);
        q.buttons.push(b);
      });
      q.result = el("p", "quiz-result");
      q.result.setAttribute("role", "status");
      ol.after(q.result);
      parts.splice(parts.indexOf(details), 0, q.result);
      ol.classList.add("quiz-live");
      return q;
    });

    function show(q) {
      var chosen = saved[q.id];
      q.buttons.forEach(function (b, i) {
        var letter = "ABCD"[i], right = chosen && letter === q.answer, wrong = letter === chosen && !right;
        b.disabled = !!chosen;
        b.classList.toggle("is-right", !!right);
        b.classList.toggle("is-wrong", !!wrong);
        b.lastChild.textContent = right ? "Correct answer" : wrong ? "Your answer" : "";
      });
      q.result.textContent = !chosen ? "" : chosen === q.answer ? "Right." : "Not quite. The answer is " + q.answer + ".";
      q.details.open = !!chosen;
    }

    function pick(q, letter) {
      saved[q.id] = letter;
      save(saved);
      show(q);
      update();
    }

    function missed(q) { return saved[q.id] && saved[q.id] !== q.answer; }

    var bar = el("div", "study-bar"), score = el("p", "study-score");
    score.setAttribute("role", "status");
    var retry = button("Retry the ones I missed", "study-button", function () {
      onlyMissed = true;
      items.forEach(function (q) {
        var again = missed(q);
        q.parts.forEach(function (n) { n.hidden = !again; });
        if (again) { delete saved[q.id]; show(q); }
      });
      save(saved);
      update();
      first();
    });
    var all = button("Show all questions", "study-button", function () { showAll(); update(); });
    var reset = button("Start again", "study-button", function () {
      saved = {};
      save(saved);
      showAll();
      items.forEach(show);
      update();
      first();
    });

    function showAll() {
      onlyMissed = false;
      items.forEach(function (q) { q.parts.forEach(function (n) { n.hidden = false; }); });
    }

    function first() {
      for (var i = 0; i < items.length; i++) {
        if (!items[i].parts[0].hidden) { items[i].buttons[0].focus({ preventScroll: true }); items[i].parts[0].scrollIntoView(); return; }
      }
    }

    function update() {
      var done = 0, right = 0, wrong = 0;
      items.forEach(function (q) {
        if (!saved[q.id]) return;
        done++;
        if (saved[q.id] === q.answer) right++; else wrong++;
      });
      score.textContent = !done ? items.length + " questions. Pick an answer to start."
        : done < items.length ? right + " right of " + done + " answered, " + (items.length - done) + " to go"
        : "Finished: " + right + " of " + items.length + " right (" + Math.round(100 * right / items.length) + "%)";
      retry.hidden = !wrong;
      all.hidden = !onlyMissed;
      reset.hidden = !done;
    }

    [score, retry, all, reset].forEach(function (n) { bar.appendChild(n); });
    items[0].parts[0].before(bar);
    items.forEach(function (q) { if (saved[q.id]) show(q); });
    update();
  }

  /* ---------------------------------------------------------- flashcards */

  function flashcards(nodes) {
    var known = load(), queue = [], current = null;
    var cards = nodes.map(function (d) {
      var q = d.querySelector("summary").textContent, a = d.querySelector("p").textContent;
      return { q: q, a: a, id: hash(q + a) };
    });

    var box = el("section", "study-card");
    box.setAttribute("aria-label", "Study one card at a time");
    var count = el("p", "study-score"), front = el("p", "study-front"), back = el("p", "study-back"), row = el("div", "study-row");
    front.setAttribute("aria-live", "polite");
    back.setAttribute("aria-live", "polite");
    var start = button("Study one at a time", "study-button study-button--main", begin);
    var reveal = button("Show answer", "study-button study-button--main", function () {
      back.textContent = current.a;
      swap([again, got]);
      got.focus();
    });
    var again = button("Again", "study-button", function () { queue.push(current); next(); });
    var got = button("I knew it", "study-button study-button--main", function () { known[current.id] = 1; save(known); next(); });
    var reset = button("Start again", "study-button", function () { known = {}; save(known); begin(); });

    function swap(buttons) { row.replaceChildren.apply(row, buttons); }

    function left() { return cards.filter(function (c) { return !known[c.id]; }); }

    function tally() {
      var n = cards.length - left().length;
      count.textContent = n ? n + " of " + cards.length + " known" : cards.length + " cards, in random order. Cards you miss come back.";
    }

    function begin() {
      queue = left();
      for (var i = queue.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1)), t = queue[i];
        queue[i] = queue[j];
        queue[j] = t;
      }
      next();
    }

    function next() {
      tally();
      back.textContent = "";
      current = queue.shift();
      if (!current) {
        front.textContent = "You know every card in this deck.";
        swap([reset]);
        reset.focus();
        return;
      }
      front.textContent = current.q;
      swap([reveal]);
      reveal.focus();
    }

    [count, front, back, row].forEach(function (n) { box.appendChild(n); });
    tally();
    if (left().length) {
      if (left().length < cards.length) start.textContent = "Carry on studying";
      swap([start]);
    } else {
      swap([reset]);
    }
    var h2 = document.querySelector(".md-content h2");
    h2.before(box);
  }

  var lists = document.querySelectorAll("ol.quiz-options[data-answer]");
  var deck = document.querySelectorAll("details.flashcard");
  if (lists.length) quiz(Array.prototype.slice.call(lists));
  else if (deck.length) flashcards(Array.prototype.slice.call(deck));
})();
