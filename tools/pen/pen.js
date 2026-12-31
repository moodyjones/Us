/* one pen for the whole app. A broad nib held at an angle, a hand that presses and lifts:
   thick on the way down, thin across, thin where it lands and leaves. p: points [x,y] every few px. */
function wedoPen(P, o){
  o = o || {}; var n = P.length; if(n < 3) return {ink: "", hi: ""}; var W = o.w || 9, lo = o.lo == null ? .34 : o.lo, nib = o.nib == null ? -.72 : o.nib, i, k, A = [], w = [], s = [0], sd = o.seed || 0;
  for(i = 1; i < n; i++) s[i] = s[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]);
  var L = s[n - 1], ta = o.t0 == null ? W * 3.2 : o.t0, tz = o.t1 == null ? W * 5 : o.t1, ea = o.e0 == null ? .22 : o.e0, ez = o.e1 == null ? .1 : o.e1;
  for(i = 0; i < n; i++){ var a = P[Math.max(0, i - 1)], b = P[Math.min(n - 1, i + 1)]; A[i] = Math.atan2(b[1] - a[1], b[0] - a[0]);
    var c = Math.abs(Math.sin(A[i] - nib)); w[i] = W * (lo + (1 - lo) * c * c) * (1 + (o.live == null ? .1 : o.live) * Math.sin(s[i] / (W * 5.3) + sd) + .05 * Math.sin(s[i] / (W * 2.1) + sd * 2)); if(o.p) w[i] *= o.p(s[i] / L); }
  for(k = 0; k < (o.soft || 3); k++) w = w.map(function(x, i){ return ((w[i - 1] || x) + 2 * x + (w[i + 1] || x)) / 4; });
  function ease(u){ u = Math.max(0, Math.min(1, u)); return Math.sin(u * Math.PI / 2); }
  var l = [], r = [], h = [];
  for(i = 0; i < n; i++){ var q = w[i] * (ta ? ea + (1 - ea) * ease(s[i] / ta) : 1) * (tz ? ez + (1 - ez) * ease((L - s[i]) / tz) : 1) / 2, x = Math.sin(A[i]), y = -Math.cos(A[i]); l.push([P[i][0] + x * q, P[i][1] + y * q]); r.push([P[i][0] - x * q, P[i][1] - y * q]);
    var g = x * -.6 + y * -.8 > 0 ? 1 : -1, f = Math.abs(x * -.6 + y * -.8); h.push([P[i][0] + x * q * .5 * g * f, P[i][1] + y * q * .5 * g * f]); }
  function R(v){ return Math.round(v * 10) / 10; }
  function curve(z, st){ var d = (st || "M") + R(z[0][0]) + " " + R(z[0][1]); for(var i = 1; i < z.length - 1; i++) d += "Q" + R(z[i][0]) + " " + R(z[i][1]) + " " + R((z[i][0] + z[i + 1][0]) / 2) + " " + R((z[i][1] + z[i + 1][1]) / 2); return d + "L" + R(z[z.length - 1][0]) + " " + R(z[z.length - 1][1]); }
  function cap(a, b){ var q = Math.hypot(a[0] - b[0], a[1] - b[1]) / 2; return "A" + R(q) + " " + R(q) + " 0 0 1 " + R(b[0]) + " " + R(b[1]); }
  var rr = r.slice().reverse(); return {ink: curve(l) + cap(l[n - 1], rr[0]) + curve(rr, "L") + cap(rr[n - 1], l[0]) + "Z", hi: curve(h), len: L};
}
