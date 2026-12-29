// The 89 ring numbers from puzzle page 3, repeated in shrinking rings.
// Pointing at a button turns the rings, each by a different amount, like a combination lock.
(function () {
  const D = '3 1 6 8 4 10 2 5 7 4 9 2 7 1 8 5 10 3 6 9 4 1 8 2 7 10 5 3 6 3 8 1 6 9 4 10 2 7 5 6 1 9 3 8 10 4 2 7 5 1 6 9 3 8 10 2 4 7 5 3 9 1 6 8 4 10 2 7 5 9 1 3 8 6 10 4 2 5 7 1 9 3 6 8 10 4 2 7 5'.replace(/ /g, '');
  const NS = 'http://www.w3.org/2000/svg', svg = document.getElementById('rings'), rings = [];
  for (let k = 0; k < 11; k++) {
    const r = 128 * Math.pow(1.165, k), g = document.createElementNS(NS, 'g');
    [...D].forEach((c, i) => {
      const t = document.createElementNS(NS, 'text');
      t.setAttribute('transform', `rotate(${(360 * i / D.length + k * 47).toFixed(2)}) translate(0 ${(-r).toFixed(1)})`);
      t.setAttribute('font-size', (r * 0.1039).toFixed(1));
      t.textContent = c;
      g.appendChild(t);
    });
    svg.appendChild(g); rings.push(g);
  }
  const turn = n => rings.forEach((g, k) => { g.style.transform = `rotate(${n * (k % 2 ? -1 : 1) * (6 + k * 2.2)}deg)`; });
  document.querySelectorAll('.buttons a').forEach((a, i) => ['pointerenter', 'focus'].forEach(e => a.addEventListener(e, () => turn(i + 1))));
})();
