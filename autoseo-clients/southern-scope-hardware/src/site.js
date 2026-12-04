/* Southern Scope Hardware: live open/closed tag from the verified hours, in Malaysia time. Content is readable without JS. */
(function () {
  var order = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'];
  function myNow() {
    var d = new Date();
    var utc = d.getTime() + d.getTimezoneOffset() * 60000;
    return new Date(utc + 8 * 3600000);
  }
  function mins(t) { var p = t.split(':'); return +p[0] * 60 + +p[1]; }
  var now = myNow(), dayKey = order[now.getDay()], m = now.getHours() * 60 + now.getMinutes();
  document.querySelectorAll('.hours tr[data-day="' + dayKey + '"]').forEach(function (tr) { tr.classList.add('today'); });
  document.querySelectorAll('[data-status]').forEach(function (el) {
    var s; try { s = JSON.parse(el.getAttribute('data-status')); } catch (e) { return; }
    var h = s.h[dayKey], txt, open = false;
    if (h && m >= mins(h[0]) && m < mins(h[1])) { open = true; txt = s.open + ', ' + s.closes + ' ' + h[1]; }
    else if (h && m < mins(h[0])) { txt = s.closed + ', ' + s.opens + ' ' + h[0] + ' ' + s.today; }
    else {
      for (var i = 1; i <= 7; i++) {
        var k = order[(now.getDay() + i) % 7];
        if (s.h[k]) { txt = s.closed + ', ' + s.opens + ' ' + (i === 1 ? s.tomorrow : s.days[k]) + ' ' + s.h[k][0]; break; }
      }
    }
    var span = el.querySelector('span'); if (span && txt) span.textContent = txt;
    el.classList.add(open ? 'is-open' : 'is-closed');
  });
  // close the phone menu after a tap on a link
  document.querySelectorAll('.menu .sheet a').forEach(function (a) {
    a.addEventListener('click', function () { var d = a.closest('details'); if (d) d.open = false; });
  });
})();
