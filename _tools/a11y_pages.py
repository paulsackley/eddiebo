#!/usr/bin/env python3
"""Site-wide accessibility fixes. Usage: python3 -I a11y_pages.py <site_dir>"""
import re, sys, os, glob

SITE = sys.argv[1]
TITLES = {
    'index.html': 'The Official Eddie Bo Web Site',
    'bio.html': 'Biography &ndash; Eddie Bo',
    'discography.html': 'Discography &ndash; Eddie Bo',
    'merch.html': 'Merchandise &ndash; Eddie Bo',
    'video.html': 'Videos &ndash; Eddie Bo',
    'discography/asftr_rec_notes.html': 'Recording notes: A Shoot From the Root &ndash; Eddie Bo',
    'discography/but_rec_notes.html': 'Recording notes: Back Up This Train &ndash; Eddie Bo',
}
LIVE = {'index.html', 'bio.html', 'discography.html', 'merch.html', 'video.html'}

files = glob.glob(os.path.join(SITE, '*.htm*')) + glob.glob(os.path.join(SITE, 'discography', '*.html'))
for path in sorted(files):
    rel = os.path.relpath(path, SITE)
    s = open(path, 'rb').read().decode('latin-1')
    orig = s

    # 1. page language (WCAG 3.1.1)
    s = re.sub(r'<html(?![^>]*\blang=)([^>]*)>', r'<html lang="en"\1>', s, count=1)

    # 2. descriptive titles (2.4.2)
    if rel in TITLES:
        s = re.sub(r'(?is)<title>.*?</title>', '<title>%s</title>' % TITLES[rel], s, count=1)

    if 'id="page_header"' in s:
        # 3. skip link (2.4.1) and page regions (1.3.1)
        if 'class="skip_link"' not in s:
            s = re.sub(r'(<body[^>]*>)', r'\1\n<a class="skip_link" href="#left_side">Skip to main content</a>', s, count=1)
        s = s.replace('<div id="page_header">', '<div id="page_header" role="banner">')
        s = s.replace('<div id="menu_bar">', '<div id="menu_bar" role="navigation" aria-label="Main">')
        s = s.replace('<div id="left_side">', '<div id="left_side" role="main" tabindex="-1">')
        s = s.replace('<div id="right_side">', '<div id="right_side" role="complementary">')
        s = s.replace('<div id="page_footer">', '<div id="page_footer" role="contentinfo">')
        # the banner text is the site name, not a heading (1.3.1)
        s = re.sub(r'<h1>Eddie Bo</h1>(\s*)<h2>(The legendary piano giant of New Orleans, Louisiana USA)</h2>',
                   r'<span class="site_name">Eddie Bo</span>\1<span class="site_tagline">\2</span>', s)

    if rel in LIVE:
        # each page's own title becomes its main heading
        s = re.sub(r'(<div id="left_side"[^>]*>\s*)<h3>(.*?)</h3>', r'\1<h1 class="page_title">\2</h1>', s, count=1, flags=re.S)
        # sidebar headings sit one level below
        i = s.find('<div id="right_side"')
        if i >= 0:
            j = s.find('<div id="spacer">', i)
            j = j if j >= 0 else len(s)
            s = s[:i] + re.sub(r'<h3>(.*?)</h3>', r'<h2 class="side_heading">\1</h2>', s[i:j]) + s[j:]
        # video titles: h4 -> h2 (directly under the page title)
        s = re.sub(r'<h4 class="video_title">(.*?)</h4>', r'<h2 class="video_title">\1</h2>', s)

    if s != orig:
        open(path, 'wb').write(s.encode('latin-1'))
        print('updated', rel)
