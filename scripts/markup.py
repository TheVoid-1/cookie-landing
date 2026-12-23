import os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def pic(name, widths, sizes, w, h, alt, cls='', eager=False, attrs=''):
    ss = lambda e: ', '.join(f'/img/{name}-{x}.{e} {x}w' for x in widths)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture class="{cls}"><source type="image/avif" srcset="{ss("avif")}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{ss("webp")}" sizes="{sizes}">'
            f'<img src="/img/{name}-{widths[min(2,len(widths)-1)]}.webp" width="{w}" height="{h}" alt="{alt}" {load} decoding="async" {attrs}></picture>')
CW = [600, 900, 1400, 1800, 2325]
ALT = 'A thick chocolate chip cookie seen from above'
def cookie(sizes, alt='', eager=False):
    return ('<img class="shadow" src="/img/shadow.webp" width="1040" height="1037" alt="" loading="%s">' % ('eager' if eager else 'lazy')
            + pic('cookie', CW, sizes, 2325, 2314, alt, 'disc', eager))
def slot(sizes, alt='', eager=False):
    return f'<div class="slot"><div class="still">{cookie(sizes, alt, eager)}</div></div>'

def poster(tone, hidden):
    tag = 'div' if hidden else 'h1'
    a = ' aria-hidden="true"' if hidden else ' aria-label="One big cookie"'
    return (f'<{tag} class="poster {tone}"{a}><span class="w1">one</span> <span class="w2">big</span> <span class="w3">cookie</span></{tag}>')

flav = [
 ('original', 'The Original', 'Brown butter, dark chocolate, a soft middle.', 3.50),
 ('salted', 'Salted Milk', 'Milk chocolate drops under flakes of sea salt.', 3.75),
 ('chunk', 'Dark Chunk', 'Brown sugar dough with big, blunt chunks.', 4.00),
]
photos = (
 pic('warm', [640,960,1440,2160,2400], '(max-width: 820px) 100vw, 50vw', 2400, 3000, 'A chocolate chip cookie cooling on a wire rack', 'shot is-on', attrs='data-f="original"')
 + pic('macro-tall', [640,960,1440,2160], '(max-width: 820px) 100vw, 50vw', 2160, 3240, 'Close view of a milk chocolate drop topped with sea salt', 'shot', attrs='data-f="salted"')
 + pic('chunk', [640,960,1440,2160,2880], '(max-width: 820px) 100vw, 50vw', 2880, 3600, 'Stacked cookies with dark chocolate chunks', 'shot', attrs='data-f="chunk"'))
options = ''.join(f'''<label class="flavour"><input type="radio" name="flavour" value="{k}" form="order-form" data-price="{p}" data-name="{n}"{' checked' if i==0 else ''}>
<span class="name">{n}</span><span class="price">£{p:.2f}</span><span class="desc">{d}</span></label>''' for i,(k,n,d,p) in enumerate(flav))

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thud: one big cookie</title>
<meta name="description" content="Thud bakes thick brown butter cookies. A concept site for a fictional bakery.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#2b140c">
<link rel="icon" href="/img/cookie-600.webp">
<script type="module" src="/src/main.js"></script>
<link rel="stylesheet" href="/src/style.css">
</head>
<body>
<a class="skip" href="#order">Skip to ordering</a>
<main>
<section class="station hero" data-rot="-14">
  <div class="pin">
    <header><a class="brand" href="#" aria-label="Thud, back to top">thud</a><a class="btn" href="#order">Order a box</a></header>
    {poster('on-butter', False)}
    {poster('on-choc', True)}
    <p class="lede">Baked thick, sold warm and heavier than it looks.</p>
    {slot('(max-width: 820px) 100vw, 45vw', ALT, True)}
  </div>
</section>

<section class="station butter" data-rot="112">
  <div class="pin">
    <div class="copy">
      <h2>Brown butter goes in first</h2>
      <p>We cook it until the kitchen smells like toffee. Then two kinds of dark chocolate go in, and nobody is allowed to be stingy.</p>
    </div>
    {slot('(max-width: 820px) 100vw, 55vw')}
  </div>
</section>

<section class="station edges" data-rot="236">
  <div class="pin">
    <div class="copy">
      <h2>Loud edges, quiet middle</h2>
      <p>It snaps at the rim and bends in the centre. Eat it from the outside in, or don't. We're not your mum.</p>
    </div>
    {slot('(max-width: 820px) 100vw, 55vw')}
  </div>
</section>

<section class="station close" data-rot="360">
  <div class="pin">
    <picture class="macro">
      <source media="(orientation: portrait)" type="image/avif" srcset="/img/macro-tall-640.avif 640w, /img/macro-tall-960.avif 960w, /img/macro-tall-1440.avif 1440w, /img/macro-tall-2160.avif 2160w" sizes="max(100vw, 67svh)">
      <source media="(orientation: portrait)" type="image/webp" srcset="/img/macro-tall-640.webp 640w, /img/macro-tall-960.webp 960w, /img/macro-tall-1440.webp 1440w, /img/macro-tall-2160.webp 2160w" sizes="max(100vw, 67svh)">
      <source type="image/avif" srcset="/img/macro-wide-960.avif 960w, /img/macro-wide-1600.avif 1600w, /img/macro-wide-2560.avif 2560w, /img/macro-wide-3200.avif 3200w, /img/macro-wide-3840.avif 3840w, /img/macro-wide-4000.avif 4000w" sizes="max(100vw, 178svh)">
      <source type="image/webp" srcset="/img/macro-wide-960.webp 960w, /img/macro-wide-1600.webp 1600w, /img/macro-wide-2560.webp 2560w, /img/macro-wide-3200.webp 3200w, /img/macro-wide-3840.webp 3840w, /img/macro-wide-4000.webp 4000w" sizes="max(100vw, 178svh)">
      <img src="/img/macro-wide-2560.webp" width="4000" height="2250" alt="Extreme close-up of cookie crumb around a chocolate drop with sea salt" loading="lazy" decoding="async">
    </picture>
    {slot('100vw')}
    <div class="plate"><h2>Get closer</h2><p>Every crumb, every flake of salt.</p></div>
  </div>
</section>
</main>

<section class="flavours" id="flavours" aria-labelledby="fl-h">
  <div class="shots">{photos}</div>
  <fieldset>
    <legend id="fl-h">Pick your thud</legend>
    {options}
  </fieldset>
</section>

<section class="order" id="order" aria-labelledby="order-h">
  <div class="order-art" aria-hidden="true">{cookie('(max-width: 820px) 80vw, 45vw')}</div>
  <div class="order-body">
    <h2 id="order-h">Box it up</h2>
    <p>This bakery is made up, so the form sends nothing.</p>
    <form id="order-form" novalidate>
      <fieldset class="sizes">
        <legend>Box size</legend>
        <label><input type="radio" name="size" value="4" checked><span>4 cookies</span></label>
        <label><input type="radio" name="size" value="6"><span>6 cookies</span></label>
        <label><input type="radio" name="size" value="12"><span>12 cookies</span></label>
      </fieldset>
      <p class="field"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required aria-describedby="e-name"><span class="err" id="e-name"></span></p>
      <p class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required aria-describedby="e-email"><span class="err" id="e-email"></span></p>
      <div class="field">
        <span class="label" id="date-label">Pickup day</span>
        <button type="button" class="date-btn" id="f-date" aria-expanded="false" aria-controls="cal" aria-labelledby="date-label date-text" aria-describedby="e-date"><span id="date-text">Choose a day</span></button>
        <input type="hidden" name="date">
        <div class="cal" id="cal" role="dialog" aria-label="Choose a pickup day" hidden>
          <div class="cal-head">
            <button type="button" data-step="-1" aria-label="Previous month">&#8249;</button>
            <p id="cal-month" aria-live="polite"></p>
            <button type="button" data-step="1" aria-label="Next month">&#8250;</button>
          </div>
          <table role="grid" aria-labelledby="cal-month"><thead><tr><th scope="col" abbr="Monday">Mo</th><th scope="col" abbr="Tuesday">Tu</th><th scope="col" abbr="Wednesday">We</th><th scope="col" abbr="Thursday">Th</th><th scope="col" abbr="Friday">Fr</th><th scope="col" abbr="Saturday">Sa</th><th scope="col" abbr="Sunday">Su</th></tr></thead><tbody></tbody></table>
        </div>
        <span class="err" id="e-date"></span>
      </div>
      <p class="total"><span id="summary">4 × The Original</span> <output id="total">£14.00</output></p>
      <button class="btn big" type="submit">Reserve my box</button>
      <p class="done" role="status" id="done"></p>
    </form>
  </div>
</section>

<footer>
  <span class="brand">thud</span>
  <p>A concept site for a fictional cookie bakery. Photographs from Pexels, including work by Mirlind Krasniqi.</p>
  <noscript><p>The order form needs JavaScript.</p></noscript>
</footer>

<div class="flyer" aria-hidden="true">{cookie('100vw', eager=True)}</div>
</body>
</html>
'''
open(f'{root}/index.html','w').write(html)
