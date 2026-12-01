/* Mini podcast: reproductor propio para los audios de iVoox.
   Sin JavaScript, cada carátula abre el episodio en iVoox. */
(function () {
  'use strict';
  var repro = document.getElementById('repro'), audio = document.getElementById('rAudio');
  if (!repro || !audio) return;
  var albums = Array.prototype.slice.call(document.querySelectorAll('.album[data-audio]'));
  var $ = function (id) { return document.getElementById(id); };
  var play = $('rPlay'), pos = $('rPos'), act = $('rAct'), tot = $('rTot'), vel = $('rVel');
  var actual = null, arrastrando = false, velocidades = [1, 1.25, 1.5, 2], iv = 0;

  function mmss(t) { t = Math.max(0, Math.floor(t || 0)); return Math.floor(t / 60) + ':' + ('0' + (t % 60)).slice(-2); }

  function pintar() {
    var sonando = !audio.paused && !audio.ended;
    repro.classList.toggle('sonando', sonando);
    play.setAttribute('aria-label', sonando ? 'Pausar' : 'Reproducir');
    albums.forEach(function (a) {
      var es = a === actual || (actual && a.dataset.audio === actual.dataset.audio);
      a.classList.toggle('actual', !!es);
      a.classList.toggle('sonando', !!es && sonando);
    });
  }

  function cargar(a) {
    actual = a;
    audio.src = a.dataset.audio;
    audio.playbackRate = velocidades[iv];
    $('rArt').src = a.dataset.img; $('rTit').textContent = a.dataset.titulo;
    $('rAut').textContent = a.dataset.autor || 'Isidro Huerta';
    $('rIvoox').href = a.href;
    pos.value = 0; act.textContent = '0:00'; tot.textContent = '0:00'; play.style.setProperty('--p', 0);
    if (repro.hidden) { repro.hidden = false; document.body.classList.add('con-repro'); }
    if ('mediaSession' in navigator) {
      navigator.mediaSession.metadata = new MediaMetadata({
        title: a.dataset.titulo, artist: a.dataset.autor || 'Isidro Huerta', album: 'Isidro Huerta · Cenit Comunicaciones',
        artwork: [{ src: a.dataset.img, sizes: '800x800', type: 'image/jpeg' }]
      });
    }
  }

  function alternar(a) {
    if (!actual || a.dataset.audio !== actual.dataset.audio) { cargar(a); audio.play(); }
    else if (audio.paused) audio.play(); else audio.pause();
  }

  albums.forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return; // abrir en iVoox en otra pestaña
      e.preventDefault(); alternar(a);
    });
  });

  play.addEventListener('click', function () { if (audio.paused) audio.play(); else audio.pause(); });
  $('rAtras').addEventListener('click', function () { audio.currentTime = Math.max(0, audio.currentTime - 15); });
  $('rAdelante').addEventListener('click', function () { if (audio.duration) audio.currentTime = Math.min(audio.duration - 1, audio.currentTime + 15); });
  vel.addEventListener('click', function () {
    iv = (iv + 1) % velocidades.length; audio.playbackRate = velocidades[iv];
    vel.textContent = String(velocidades[iv]).replace('.', '.') + '×';
  });
  $('rCerrar').addEventListener('click', function () {
    audio.pause(); repro.hidden = true; document.body.classList.remove('con-repro'); actual = null; pintar();
  });

  pos.addEventListener('input', function () { arrastrando = true; if (audio.duration) act.textContent = mmss(pos.value / 1000 * audio.duration); });
  pos.addEventListener('change', function () { if (audio.duration) audio.currentTime = pos.value / 1000 * audio.duration; arrastrando = false; });

  audio.addEventListener('loadedmetadata', function () { tot.textContent = mmss(audio.duration); });
  audio.addEventListener('timeupdate', function () {
    if (!audio.duration) return;
    var p = audio.currentTime / audio.duration;
    play.style.setProperty('--p', p.toFixed(4));
    if (!arrastrando) { pos.value = Math.round(p * 1000); act.textContent = mmss(audio.currentTime); }
    pos.style.setProperty('--p', (p * 100).toFixed(2) + '%');
  });
  ['play', 'pause', 'ended'].forEach(function (ev) { audio.addEventListener(ev, pintar); });
  // Al terminar, sigue el siguiente episodio visible
  audio.addEventListener('ended', function () {
    var visibles = albums.filter(function (a) { return a.offsetParent !== null; });
    var i = visibles.indexOf(actual); if (i >= 0 && i < visibles.length - 1) alternar(visibles[i + 1]);
  });

  if ('mediaSession' in navigator) {
    navigator.mediaSession.setActionHandler('play', function () { audio.play(); });
    navigator.mediaSession.setActionHandler('pause', function () { audio.pause(); });
    navigator.mediaSession.setActionHandler('seekbackward', function () { audio.currentTime = Math.max(0, audio.currentTime - 15); });
    navigator.mediaSession.setActionHandler('seekforward', function () { audio.currentTime = audio.currentTime + 15; });
  }
})();
