// Kod bloklarına "Kopyala" düğmesi ve yazdırma düğmesi
document.querySelectorAll('pre > code').forEach(function (code) {
  var btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'copy-btn';
  btn.textContent = 'Kopyala';
  btn.addEventListener('click', function () {
    var done = function (msg) {
      btn.textContent = msg;
      setTimeout(function () { btn.textContent = 'Kopyala'; }, 1500);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(code.innerText).then(
        function () { done('Kopyalandı'); },
        function () { done('Kopyalanamadı'); }
      );
    } else {
      done('Kopyalanamadı');
    }
  });
  code.parentElement.appendChild(btn);
});

document.querySelectorAll('[data-print]').forEach(function (b) {
  b.addEventListener('click', function () {
    document.querySelectorAll('details').forEach(function (d) { d.open = true; });
    window.print();
  });
});
