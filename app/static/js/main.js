// C7 · Ümumi skript (T5).
// Planşetdə düymə tez-tez iki dəfə basılır: forma bir dəfədən artıq göndərilməsin.
// Göndərilən formanın düymələri boz görünür (aria-disabled), səhifə yenilənəndə hər şey əvvəlki kimidir.
document.addEventListener('submit', function (e) {
  var forma = e.target;
  if (forma.dataset.gonderilib) {
    e.preventDefault();
    return;
  }
  forma.dataset.gonderilib = '1';
  forma.querySelectorAll('button[type="submit"], button:not([type])').forEach(function (duyme) {
    duyme.setAttribute('aria-disabled', 'true');
  });
});

// Navbar dropdown menyular
(function () {
  "use strict";

  var dropdowns = document.querySelectorAll('.hd-menyu-dropdown');
  var dropdownContents = document.querySelectorAll('.hd-menyu-dropdown-content');
  var menuToggle = document.querySelector('.hd-menu-toggle');
  var menuMobile = document.querySelector('.hd-menyu-mobile');

  // Bir düyməyə aid alt-menyu blocunu tapır (öncə sonra_ELEMENT, sonra id atributu)
  function dropdownContentFor(btn) {
    var content = btn.nextElementSibling;
    if (content && content.classList.contains('hd-menyu-dropdown-content')) {
      return content;
    }
    var qrup = btn.getAttribute('data-qrup');
    if (qrup) {
      return document.getElementById('dropdown-' + String(qrup).replace(/\s+/g, '-').toLowerCase());
    }
    return null;
  }

  // Bütün açıq alt menyuları bağla
  function closeAllDropdowns() {
    dropdowns.forEach(function (b) {
      b.classList.remove('open');
      b.setAttribute('aria-expanded', 'false');
    });
    dropdownContents.forEach(function (c) {
      c.classList.remove('open');
    });
  }

  // Kliklə aç / bağla: ilk klik açır, ikinci klik bağlar,
  // digər menyuya klik əvvəlkini bağlar və yenisini açır.
  function toggleDropdown(btn) {
    var wasOpen = btn.classList.contains('open');
    closeAllDropdowns();
    if (!wasOpen) {
      btn.classList.add('open');
      btn.setAttribute('aria-expanded', 'true');
      var content = dropdownContentFor(btn);
      if (content) {
        content.classList.add('open');
      }
    }
  }

  // Dəstəkli düymələrə klik
  dropdowns.forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      toggleDropdown(btn);
    });
  });

  // Kənara klikləyəndə bağla (düymə/menyu intérieure klikdə bağlamayır)
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.hd-menyu') && !e.target.closest('.hd-menu-toggle')) {
      closeAllDropdowns();
    }
  });

  // Escape düyməsi ilə bağla
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      closeAllDropdowns();
      if (menuToggle && menuMobile) {
        menuToggle.classList.remove('open');
        menuMobile.classList.remove('open');
        menuToggle.setAttribute('aria-expanded', 'false');
      }
    }
  });

  // Mobil menyu (hamburger) toggle
  if (menuToggle && menuMobile) {
    menuToggle.addEventListener('click', function (e) {
      e.stopPropagation();
      var isOpen = menuToggle.classList.toggle('open');
      menuMobile.classList.toggle('open');
      menuToggle.setAttribute('aria-expanded', String(isOpen));
      closeAllDropdowns();
    });

    // Mobil menyu içindeki linklərə klikləyəndə menyni bağla
    menuMobile.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        menuToggle.classList.remove('open');
        menuMobile.classList.remove('open');
        menuToggle.setAttribute('aria-expanded', 'false');
      });
    });
  }
})();
