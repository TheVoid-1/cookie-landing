import '@fontsource/bagel-fat-one/latin-400.css'
import '@fontsource-variable/bricolage-grotesque/wght.css'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import Lenis from 'lenis'

const root = document.documentElement
const $ = (s, el = document) => el.querySelector(s)
const $$ = (s, el = document) => [...el.querySelectorAll(s)]
const clamp = v => Math.min(1, Math.max(0, v))
const smooth = v => { v = clamp(v); return v * v * (3 - 2 * v) }
const lerp = (a, b, t) => a + (b - a) * t
const SRC_W = 2325 // real pixels in the cut-out: never drawn larger than this

const setDpr = () => root.style.setProperty('--dpr', window.devicePixelRatio || 1)
setDpr(); addEventListener('resize', setDpr)

const reduce = matchMedia('(prefers-reduced-motion: reduce)')
reduce.addEventListener('change', () => location.reload())
if (!reduce.matches) travel()

function travel() {
  root.classList.add('motion')
  gsap.registerPlugin(ScrollTrigger)

  const lenis = new Lenis({ lerp: 0.11, anchors: true })
  lenis.on('scroll', ScrollTrigger.update)
  gsap.ticker.add(t => lenis.raf(t * 1000))
  gsap.ticker.lagSmoothing(0)

  const flyer = $('.flyer'), disc = $('.disc', flyer), shade = $('.shadow', flyer)
  const stations = $$('.station')
  const macro = $('.macro'), macroImg = $('img', macro), plate = $('.plate')
  const intro = { lift: scrollY < 10 ? 1 : 0 }
  let rest = [], vw, vh, max, big
  const words = $$('.hero .poster span, .hero .lede, header .brand, header .btn, .copy h2, .copy p')

  // where the ink really is: line by line for running text, the tight box for the giant words
  function inkRects(el) {
    if (el.matches('.copy h2, .copy p, .lede')) {
      const range = document.createRange()
      range.selectNodeContents(el)
      return [...range.getClientRects()]
    }
    const b = el.getBoundingClientRect()
    if (!el.matches('.poster span')) return [b]
    const em = parseFloat(getComputedStyle(el).fontSize) // ascenders and the g stick out of the line box
    return [{ left: b.left, right: b.right, top: b.top - em * 0.04, bottom: b.bottom + (el.textContent.includes('g') ? em * 0.16 : 0) }]
  }

  // text the travelling cookie is about to reach fades out, so it never covers anything readable
  function clearWords(active, x, y, radius) {
    const fade = vh * 0.03
    words.forEach(el => {
      let o = 1
      if (active > 0) {
        const gap = Math.min(...inkRects(el).map(b => Math.hypot(
          x - Math.max(b.left, Math.min(x, b.right)), y - Math.max(b.top, Math.min(y, b.bottom))))) - radius
        o = 1 - active * (1 - clamp(gap / fade))
      }
      const v = o > 0.995 ? '' : o.toFixed(2)
      if (el.style.opacity !== v) el.style.opacity = v
    })
  }

  function measure() {
    vw = root.clientWidth
    vh = stations[0].firstElementChild.offsetHeight
    const cap = SRC_W / devicePixelRatio
    rest = stations.map(s => {
      const pin = s.firstElementChild, slot = $('.slot', pin)
      return {
        top: s.offsetTop, h: s.offsetHeight,
        x: slot.offsetLeft + slot.offsetWidth / 2, y: slot.offsetTop + slot.offsetHeight / 2,
        d: slot.offsetWidth, r: Number(s.dataset.rot),
      }
    })
    big = Math.min(cap, Math.hypot(vw, vh) * 0.98)
    max = Math.max(big, ...rest.map(r => r.d))
    flyer.style.setProperty('--fd', max + 'px')
    $$('source', flyer).forEach(s => (s.sizes = Math.ceil(max) + 'px'))
  }

  function draw() {
    const y = lenis.animatedScroll ?? scrollY
    let i = 0
    while (i < rest.length - 1 && y >= rest[i + 1].top) i++
    const a = rest[i], b = rest[i + 1]
    const hold = a.h - vh
    const inHold = clamp((y - a.top) / hold)
    let { x, y: cy, d, r } = a
    r += inHold * 16
    let moving = 0
    if (b) {
      const s = clamp((y - a.top - hold) / vh)
      const t = smooth(s)
      moving = clamp(s / 0.02) * clamp((1 - s) / 0.02)
      x = lerp(a.x, b.x, t); cy = lerp(a.y, b.y, t); d = lerp(a.d, b.d, t)
      r = lerp(r, b.r, t)
      // a small hop as it crosses the split
      // on tall screens it ducks smaller instead, so it covers less of the words
      d *= 1 + Math.sin(t * Math.PI) * (vw > vh ? 0.07 : -0.28)
    }

    // close-up: cookie comes at the camera, then the macro photograph takes over
    const last = rest[rest.length - 1]
    const p = clamp((y - last.top) / (last.h - vh))
    if (!b) { d = lerp(last.d, big, smooth(p / 0.45)); r = last.r + smooth(p / 0.6) * 24 }
    const reveal = smooth((p - 0.34) / 0.3)
    const radius = lerp(0, 75, reveal)
    macro.style.clipPath = `circle(${radius}% at 50% 50%)`
    macro.style.visibility = reveal > 0 ? 'visible' : 'hidden'
    macroImg.style.transform = `scale(${lerp(1.04, 1, smooth((p - 0.3) / 0.6))})`
    const pl = smooth((p - 0.64) / 0.14)
    plate.style.transform = `translateY(${(1 - pl) * 101}%)`

    const lift = intro.lift
    d = Math.min(d * (1 + lift * 0.22), max)
    const past = y > last.top + last.h
    flyer.style.visibility = past || (!b && reveal >= 1) ? 'hidden' : 'visible'
    const k = d / max
    flyer.style.transform = `translate3d(${x - d / 2}px, ${cy - d / 2 - lift * vh * 0.9}px, 0) scale(${k})`
    disc.style.transform = `rotate(${r}deg)`
    // the light stays put while the cookie turns: offset the shadow in screen space
    shade.style.transform = `translate(${-lift * 4}%, ${lift * 60}%) rotate(${r}deg) scale(${1 + lift * 0.3})`
    shade.style.opacity = 1 - lift * 0.6
    clearWords(moving, x, cy - lift * vh * 0.9, d * 0.5)
  }

  measure()
  gsap.ticker.add(draw)
  ScrollTrigger.addEventListener('refresh', measure)
  addEventListener('resize', measure)
  document.fonts.ready.then(measure)

  // the one orchestrated moment: it lands, and the words feel it
  if (intro.lift) {
    const img = $('.disc img', flyer)
    Promise.race([img.decode().catch(() => {}), new Promise(r => setTimeout(r, 1500))]).then(() => {
      gsap.timeline()
        .to(intro, { lift: 0, duration: 0.55, ease: 'power3.in' })
        .fromTo('.poster', { y: 0 }, { y: () => vh * 0.014, duration: 0.07, yoyo: true, repeat: 1, ease: 'power1.out' })
    })
  }
}

/* flavour choice and order form (concept only: nothing leaves the page) */
const form = $('#order-form')
const picked = () => $('input[name=flavour]:checked')
function sum() {
  const f = picked(), n = Number(new FormData(form).get('size'))
  const off = n === 12 ? 0.9 : 1
  $('#summary').textContent = `${n} × ${f.dataset.name}${off < 1 ? ', 10% off a dozen' : ''}`
  $('#total').textContent = '£' + (n * Number(f.dataset.price) * off).toFixed(2)
  $('#done').textContent = ''
}
$$('input[name=flavour]').forEach(i => i.addEventListener('change', () => {
  $$('.shot').forEach(s => s.classList.toggle('is-on', $('img', s).dataset.f === i.value))
  sum()
}))
form.addEventListener('change', sum)

/* pickup day: our own calendar. It opens in the flow of the form, so nothing can clip it */
const dateBtn = $('#f-date'), dateText = $('#date-text'), cal = $('#cal'), body = $('tbody', cal)
const iso = d => new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10)
const day = (y, m, d) => new Date(y, m, d, 12) // noon, so a clock change never shifts the date
const now = new Date()
const min = day(now.getFullYear(), now.getMonth(), now.getDate() + 1)
const long = new Intl.DateTimeFormat('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' })
const short = new Intl.DateTimeFormat('en-GB', { weekday: 'long', day: 'numeric', month: 'long' })
const monthName = new Intl.DateTimeFormat('en-GB', { month: 'long', year: 'numeric' })
let cursor = min

function render() {
  const y = cursor.getFullYear(), m = cursor.getMonth(), value = form.elements.date.value
  $('#cal-month').textContent = monthName.format(cursor)
  $('[data-step="-1"]', cal).disabled = y === min.getFullYear() && m === min.getMonth()
  const lead = (day(y, m, 1).getDay() + 6) % 7, length = day(y, m + 1, 0).getDate()
  body.textContent = ''
  let row
  for (let i = 0; i < Math.ceil((lead + length) / 7) * 7; i++) {
    if (i % 7 === 0) row = body.insertRow()
    const cell = row.insertCell(), n = i - lead + 1
    if (n < 1 || n > length) continue
    const d = day(y, m, n), b = document.createElement('button')
    b.type = 'button'
    b.textContent = n
    b.dataset.date = iso(d)
    b.setAttribute('aria-label', long.format(d))
    b.disabled = d < min
    b.tabIndex = n === cursor.getDate() ? 0 : -1
    cell.setAttribute('aria-selected', b.dataset.date === value)
    cell.append(b)
  }
}
const focusDay = () => $('button[tabindex="0"]', body).focus()
function move(to) { cursor = to < min ? min : to; render() }
function addMonths(n) {
  const y = cursor.getFullYear(), m = cursor.getMonth() + n
  move(day(y, m, Math.min(cursor.getDate(), day(y, m + 1, 0).getDate())))
}
function open(show) {
  cal.hidden = !show
  dateBtn.setAttribute('aria-expanded', show)
  if (!show) return
  const value = form.elements.date.value
  move(value ? new Date(value + 'T12:00') : min)
  focusDay()
  cal.scrollIntoView({ block: 'nearest' })
}
dateBtn.addEventListener('click', () => open(cal.hidden))
cal.addEventListener('click', e => {
  const b = e.target.closest('button')
  if (!b) return
  if (b.dataset.step) return addMonths(Number(b.dataset.step))
  form.elements.date.value = b.dataset.date
  dateText.textContent = short.format(new Date(b.dataset.date + 'T12:00'))
  open(false)
  dateBtn.focus()
  if (dateBtn.getAttribute('aria-invalid') === 'true') check('date')
  sum()
})
cal.addEventListener('keydown', e => {
  if (e.key === 'Escape') { e.preventDefault(); open(false); return dateBtn.focus() }
  if (!e.target.dataset.date) return
  const c = cursor, step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7,
    Home: -((c.getDay() + 6) % 7), End: 6 - ((c.getDay() + 6) % 7) }[e.key]
  if (step !== undefined) move(day(c.getFullYear(), c.getMonth(), c.getDate() + step))
  else if (e.key === 'PageUp') addMonths(e.shiftKey ? -12 : -1)
  else if (e.key === 'PageDown') addMonths(e.shiftKey ? 12 : 1)
  else return
  e.preventDefault()
  focusDay()
})
cal.parentElement.addEventListener('focusout', e => {
  // tabbing or clicking away closes it; re-rendering the grid (no related target) does not
  if (e.relatedTarget && !e.currentTarget.contains(e.relatedTarget)) open(false)
})

const checks = {
  name: v => (v.trim() ? '' : 'Add a name for the box.'),
  email: v => (/^\S+@\S+\.\S{2,}$/.test(v.trim()) ? '' : 'Enter an email like name@example.com.'),
  date: v => (!v ? 'Choose a pickup day.' : v < iso(min) ? 'Pick a day from tomorrow onwards.' : ''),
}
function check(name) {
  const input = form.elements[name], msg = checks[name](input.value)
  const el = name === 'date' ? dateBtn : input
  el.setAttribute('aria-invalid', Boolean(msg))
  $('#e-' + name).textContent = msg
  return !msg
}
Object.keys(checks).forEach(n => form.elements[n].addEventListener('input', () => {
  if (form.elements[n].getAttribute('aria-invalid') === 'true') check(n)
}))
form.addEventListener('submit', e => {
  e.preventDefault()
  const bad = Object.keys(checks).filter(n => !check(n))
  if (bad.length) return (bad[0] === 'date' ? dateBtn : form.elements[bad[0]]).focus()
  sum()
  $('#done').textContent = `Looks good, ${form.elements.name.value.trim()}. This is a concept site, so nothing was sent and no box is waiting.`
})
sum()
