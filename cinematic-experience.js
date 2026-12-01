// Sky Tablet's public cinematic player deliberately has no WebGL dependency.
// Source footage and stills are interpretations, not archaeological reconstructions.
(() => {
  'use strict';
  const $ = selector => document.querySelector(selector);
  const root = $('#world');
  const viewport = $('#sceneViewport');
  const caption = $('#caption');
  const mode = $('#mode');
  const skyMeaning = $('#skyMeaning');
  const tabletPrompts = $('#tabletPrompts');
  const tabletCard = $('#tabletCard');
  const exploreHint = $('#exploreHint');
  const legend = $('#legend');
  const connectPanel = $('#connectPanel');
  const connectButton = $('#connect');
  const evidenceButton = $('#evidence');
  const scenes = [...document.querySelectorAll('.scene')];
  const videos = [...document.querySelectorAll('.scene video')];
  const mediaMode = $('#mediaMode');
  let filmMotion = false;
  const reducedMotion = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ?? false;
  const orderedViews = ['gate', 'gardens', 'temple', 'sky'];
  const views = {
    gate: {title: 'THE CITY GATE', caption: 'A monumental entrance, reimagined through a short cinematic scene.'},
    gardens: {title: 'TERRACES · ARTISTIC INTERPRETATION', caption: 'An imagined terraced landscape opens beyond the city.'},
    tablet: {title: 'TABLET ENCOUNTER', caption: 'Read the note on the stone, then continue when you are ready.'},
    temple: {title: 'TEMPLE · INTERPRETIVE VIEW', caption: 'A stepped temple rests on the horizon. Its exact form and setting are interpretive.'},
    sky: {title: 'WIDE SKY · ILLUSTRATIVE', caption: 'From clay to cosmos: MUL means “star”. This is not a historical sky chart.'}
  };
  const journey = [
    {view: 'gate', duration: 6},
    {view: 'gardens', duration: 6},
    {view: 'tablet', pause: true},
    {view: 'temple', duration: 7},
    {view: 'sky', duration: 8}
  ];

  let state = 'idle', current = 'gate', journeyIndex = 0, timer = null;
  let remainingMs = 0, deadline = 0, noteInterruptedTour = false;
  let pausedByVisibility = false, previousFocus = null, startPoint = null;

  function clearTimer() {
    if (timer !== null) window.clearTimeout(timer);
    timer = null;
    deadline = 0;
  }
  function setState(next) {
    state = next;
    root.dataset.mode = next;
    exploreHint.hidden = next !== 'explore';
  }
  function updateVideo() {
    for (const video of videos) {
      const active = video.closest('.scene').dataset.view === current && !document.hidden && !reducedMotion && filmMotion;
      if (active && video.dataset.failed !== 'true') {
        const playback = video.play();
        if (playback?.catch) playback.catch(() => {}); // Poster remains usable when autoplay is restricted.
      } else video.pause();
    }
  }
  function showScene(view) {
    if (!views[view]) return;
    current = view;
    root.dataset.scene = view;
    mode.textContent = views[view].title;
    caption.textContent = views[view].caption;
    for (const layer of scenes) {
      const active = layer.dataset.view === view;
      layer.classList.toggle('active', active);
      layer.setAttribute('aria-hidden', String(!active));
    }
    skyMeaning.hidden = view !== 'sky';
    tabletPrompts.hidden = view !== 'tablet' || !tabletCard.hidden;
    updateVideo();
  }
  function showConnect(show = true) {
    connectPanel.hidden = !show;
    connectButton.setAttribute('aria-expanded', String(show));
  }
  function resetEvidence() {
    evidenceButton.setAttribute('aria-pressed', 'false');
    legend.hidden = true;
  }
  function closeNote(restoreFocus = true) {
    if (tabletCard.hidden) return;
    tabletCard.hidden = true;
    tabletPrompts.hidden = current !== 'tablet';
    if (noteInterruptedTour && state === 'tour') {
      noteInterruptedTour = false;
      scheduleAdvance(remainingMs);
    }
    if (restoreFocus) (previousFocus?.isConnected ? previousFocus : $('#stoneHint')).focus();
  }
  function openNote() {
    if (state === 'tour' && timer !== null) {
      remainingMs = Math.max(0, deadline - performance.now());
      noteInterruptedTour = true;
      clearTimer();
    }
    previousFocus = document.activeElement;
    tabletCard.hidden = false;
    tabletPrompts.hidden = true;
    $('#closeTablet').focus();
  }
  function home() {
    clearTimer();
    closeNote(false);
    noteInterruptedTour = false;
    resetEvidence();
    showConnect(false);
    setState('idle');
    showScene('gate');
  }
  function explore(view = current) {
    clearTimer();
    closeNote(false);
    noteInterruptedTour = false;
    showConnect(false);
    setState('explore');
    showScene(view);
    caption.textContent = views[view].caption + ' Swipe left or right to change scenes.';
  }
  function shiftView(direction) {
    if (state !== 'explore' || !tabletCard.hidden || !connectPanel.hidden) return;
    const index = orderedViews.indexOf(current);
    explore(orderedViews[(index + direction + orderedViews.length) % orderedViews.length]);
  }
  function scheduleAdvance(delay) {
    clearTimer();
    deadline = performance.now() + delay;
    timer = window.setTimeout(() => {
      timer = null;
      showJourneyStep(journeyIndex + 1);
    }, delay);
  }
  function showJourneyStep(index) {
    journeyIndex = index;
    const shot = journey[index];
    if (!shot) {
      setState('explore');
      showScene('sky');
      caption.textContent = 'The sky opens beyond the city. Explore the views or talk with Andrew.';
      showConnect();
      return;
    }
    setState(shot.pause ? 'tablet' : 'tour');
    showScene(shot.view);
    if (!shot.pause) scheduleAdvance(shot.duration * 1000);
  }
  function startTour() {
    clearTimer();
    closeNote(false);
    noteInterruptedTour = false;
    showConnect(false);
    showJourneyStep(0);
  }
  function continueJourney() {
    if (state !== 'tablet') return;
    closeNote(false);
    showJourneyStep(journeyIndex + 1);
  }
  function toggleEvidence() {
    const opening = evidenceButton.getAttribute('aria-pressed') !== 'true';
    evidenceButton.setAttribute('aria-pressed', String(opening));
    legend.hidden = !opening;
    if (opening) openNote();
    else closeNote();
  }
  mediaMode.addEventListener('click', () => {
    if (reducedMotion) return;
    filmMotion = !filmMotion;
    root.dataset.media = filmMotion ? 'film' : 'still';
    mediaMode.setAttribute('aria-pressed', String(filmMotion));
    mediaMode.textContent = filmMotion ? 'Use still artwork' : 'Enable film motion';
    updateVideo();
  });
  $('#start').addEventListener('click', startTour);
  $('#free').addEventListener('click', () => explore('gate'));
  $('#home').addEventListener('click', home);
  $('#templeView').addEventListener('click', () => explore('temple'));
  $('#wideSky').addEventListener('click', () => explore('sky'));
  $('#stoneHint').addEventListener('click', openNote);
  $('#continueJourney').addEventListener('click', continueJourney);
  $('#closeTablet').addEventListener('click', () => closeNote());
  evidenceButton.addEventListener('click', toggleEvidence);
  connectButton.addEventListener('click', () => showConnect(connectPanel.hidden));
  $('#closeConnect').addEventListener('click', () => {
    showConnect(false);
    connectButton.focus();
  });
  viewport.addEventListener('pointerdown', event => {
    if (state !== 'explore' || event.button > 0) return;
    startPoint = {x: event.clientX, y: event.clientY, id: event.pointerId};
  });
  viewport.addEventListener('pointerup', event => {
    if (!startPoint || event.pointerId !== startPoint.id) return;
    const dx = event.clientX - startPoint.x, dy = event.clientY - startPoint.y;
    startPoint = null;
    if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(dy) * 1.25) shiftView(dx < 0 ? 1 : -1);
  });
  viewport.addEventListener('pointercancel', () => { startPoint = null; });
  viewport.addEventListener('keydown', event => {
    if (state === 'explore' && ['ArrowLeft', 'ArrowRight'].includes(event.key)) {
      event.preventDefault();
      shiftView(event.key === 'ArrowRight' ? 1 : -1);
    }
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      if (!tabletCard.hidden) closeNote();
      else if (!connectPanel.hidden) showConnect(false);
      return;
    }
    if (tabletCard.hidden || event.key !== 'Tab') return;
    const items = [...tabletCard.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]):not([tabindex="-1"])')]
      .filter(el => el.getClientRects().length);
    if (!items.length) return;
    const first = items[0], last = items.at(-1);
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault(); last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault(); first.focus();
    }
  });
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      pausedByVisibility = state === 'tour' && timer !== null;
      if (pausedByVisibility) {
        remainingMs = Math.max(0, deadline - performance.now());
        clearTimer();
      }
      updateVideo();
    } else {
      updateVideo();
      if (pausedByVisibility && state === 'tour' && tabletCard.hidden) scheduleAdvance(remainingMs);
      pausedByVisibility = false;
    }
  });
  for (const video of videos) video.addEventListener('error', () => {
    video.dataset.failed = 'true'; // CSS background and exported poster remain visible.
  });

  const signupWrap = $('#evidenceSignupWrap'), signupForm = $('#evidenceSignup');
  const signupEmail = $('#evidenceEmail'), signupWebsite = $('#evidenceWebsite');
  const signupSubmit = $('#evidenceSubmit'), signupStatus = $('#evidenceStatus');
  fetch('/api/evidence-updates').then(response => response.ok ? response.json() : null)
    .then(data => {
      if (data?.configured) signupWrap.hidden = false;
      else signupStatus.textContent = 'Email updates are not available yet. All build notes remain public.';
    }).catch(() => {
      signupStatus.textContent = 'Email updates are temporarily unavailable. All build notes remain public.';
    });
  signupForm.addEventListener('submit', async event => {
    event.preventDefault();
    if (!signupEmail.reportValidity()) return;
    signupSubmit.disabled = true;
    signupSubmit.textContent = 'Sending…';
    signupStatus.textContent = '';
    signupStatus.dataset.error = 'false';
    try {
      const response = await fetch('/api/evidence-updates', {
        method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({email: signupEmail.value.trim(), website: signupWebsite.value})
      });
      if (!response.ok) throw new Error('Subscription failed');
      signupStatus.textContent = 'Check your email to confirm your subscription.';
      signupSubmit.textContent = 'Requested';
      signupEmail.disabled = true;
    } catch {
      signupStatus.textContent = 'Could not subscribe. Please try again.';
      signupStatus.dataset.error = 'true';
      signupSubmit.disabled = false;
      signupSubmit.textContent = 'Subscribe';
    }
  });
  if (new URLSearchParams(location.search).get('scene') === 'tablet') {
    journeyIndex = 2;
    setState('tablet');
    showScene('tablet');
  } else {
    setState('idle');
    showScene('gate');
  }
})();
