// Preserve historical root scene bookmarks without accepting arbitrary redirect URLs.
const legacy = new URLSearchParams(window.location.search);
if (legacy.has('scene')) window.location.replace('/heritage.html' + window.location.search + window.location.hash);
