/* Phone menu: shows a "Menu" button that opens and closes the navigation.
   Without JavaScript the links simply stay visible. */
(function () {
	var bar = document.getElementById('menu_bar');
	if (!bar) return;
	var btn = bar.querySelector('.menu_toggle');
	var list = bar.querySelector('ul');
	bar.className += ' has_js';

	btn.addEventListener('click', function () {
		var open = bar.className.indexOf(' open') === -1;
		bar.className = open ? bar.className + ' open' : bar.className.replace(' open', '');
		btn.setAttribute('aria-expanded', open ? 'true' : 'false');
	});

	// mark the page you're on
	var here = location.pathname.split('/').pop() || 'index.html';
	var links = list.getElementsByTagName('a');
	for (var i = 0; i < links.length; i++) {
		if (links[i].getAttribute('href') === here) {
			links[i].setAttribute('aria-current', 'page');
		}
	}
})();
