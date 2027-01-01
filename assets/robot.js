(() => {
  'use strict'
  const zh = document.documentElement.lang.startsWith('zh')
  const t = (cn, en) => zh ? cn : en
  const url = new URL(location.href)
  const alternate = document.querySelector('.ir-lang')
  // Preserve a selected project or filter without passing unrelated query data.
  function syncLink() {
    if (!alternate) return
    const target = new URL(alternate.href)
    target.search = ''
    for (const k of ['q', 'type', 'award', 'year', 'x', 'from']) {
      if (url.searchParams.has(k)) target.searchParams.set(k, url.searchParams.get(k))
    }
    target.hash = location.hash
    alternate.href = target.toString()
  }
  window.addEventListener('hashchange', syncLink)
  syncLink()

  // Carry the current reading list across languages and the return link.
  function carryFilters(link) {
    const target = new URL(link.href)
    for (const name of ['q', 'type', 'year', 'award']) {
      const value = url.searchParams.get(name)
      if (value) target.searchParams.set(name, value)
      else target.searchParams.delete(name)
    }
    link.href = target.toString()
  }
  document.querySelectorAll('[data-story-back][href*="/cases/"]').forEach(link => {
    if (link.dataset.categoryBack && url.searchParams.get('from') === 'categories') {
      link.href = link.dataset.categoryBack
      link.textContent = t('← 返回学科实例', '← Back to category examples')
    } else carryFilters(link)
  })

  const arm = document.querySelector('[data-arm]')
  if (arm) {
    const slider = arm.querySelector('input')
    const set = (selector, property, value) => arm.querySelector(selector).setAttribute(property, value)
    const lengthA = 280, lengthB = 220, height = 110, scale = 0.76
    const pos = url.searchParams.get('x')
    if (pos && /^\d+$/.test(pos)) slider.value = pos
    function update(writeURL) {
      const x = slider.valueAsNumber
      const distance = Math.hypot(x, height)
      const reachable = distance >= Math.abs(lengthA - lengthB) && distance <= lengthA + lengthB
      const d = Math.min(lengthA + lengthB, Math.max(distance, Math.abs(lengthA - lengthB)))
      const clamp = v => Math.max(-1, Math.min(1, v))
      const alpha = Math.atan2(height, x) + Math.acos(clamp((lengthA ** 2 + d ** 2 - lengthB ** 2) / (2 * lengthA * d)))
      const beta = -Math.acos(clamp((d ** 2 - lengthA ** 2 - lengthB ** 2) / (2 * lengthA * lengthB)))
      const elbowX = 82 + scale * lengthA * Math.cos(alpha)
      const elbowY = 264 - scale * lengthA * Math.sin(alpha)
      const targetX = 82 + x * scale, targetY = 264 - height * scale
      set('[data-link1]', 'transform', 'translate(82 264) rotate(' + -alpha * 180 / Math.PI + ')')
      set('[data-elbow]', 'transform', 'translate(' + elbowX + ' ' + elbowY + ')')
      set('[data-link2]', 'transform', 'rotate(' + -(alpha + beta) * 180 / Math.PI + ')')
      set('[data-point]', 'transform', 'translate(' + targetX + ' ' + targetY + ')')
      set('[data-reach]', 'd', 'M82 264L' + targetX + ' ' + targetY)
      set('[data-xy]', 'd', 'M82 ' + targetY + 'H' + targetX + 'V264')
      set('[data-xs]', 'x', Math.max(162, (targetX + 82) / 2))
      arm.querySelector('[data-xs]').textContent = x + ' mm'
      arm.querySelector('output').value = x + ' mm'
      arm.dataset.state = reachable ? 'inside' : 'outside'
      arm.querySelector('[data-status]').textContent = reachable ? t('可达', 'Reachable') : t('超出范围', 'Out of reach')
      if (writeURL) {
        url.searchParams.set('x', x)
        history.replaceState(null, '', url)
        syncLink()
      }
    }
    slider.addEventListener('input', () => update(true))
    update(false)
  }

  const library = document.querySelector('[data-library]')
  if (library) {
    const form = library.querySelector('form')
    form.hidden = false
    const cards = Array.from(library.querySelectorAll('[data-year]'))
    const total = library.querySelector('[data-total]')
    const none = library.querySelector('[data-empty]')
    const inputs = Array.from(form.querySelectorAll('[name]'))
    const norm = str => str.normalize('NFKC').toLowerCase()
    const text = cards.map(c => norm(c.textContent + ' ' + c.dataset.terms))
    for (const input of inputs) {
      const value = url.searchParams.get(input.name)
      if (value && (input.type === 'search' || Array.from(input.options).some(o => o.value === value))) input.value = value
    }
    function filter(writeURL) {
      const data = new FormData(form)
      const terms = norm(data.get('q').trim()).split(/\s+/)
      let count = 0
      cards.forEach((card, i) => {
        const matched = ['year', 'type', 'award'].every(k => {
          const selected = data.get(k)
          if (!selected || selected === card.dataset[k]) return true
          if (k === 'year' && selected === '2025-2026') return ['2025', '2026'].includes(card.dataset.year)
          if (k === 'award' && selected === 'winner') return ['grand', 'special'].includes(card.dataset.award)
          return false
        })
        card.hidden = !matched || !terms.every(v => text[i].includes(v))
        if (!card.hidden) count++
      })
      total.textContent = t('显示 ' + count + ' / ' + cards.length + ' 项', count + ' of ' + cards.length + ' projects')
      none.hidden = count !== 0
      if (writeURL) {
        for (const [k,v] of data) v ? url.searchParams.set(k,v) : url.searchParams.delete(k)
        url.hash = ''
        history.replaceState(null, '', url)
        syncLink()
      }
      library.querySelectorAll('.ir-story-link, .ir-read').forEach(carryFilters)
    }
    form.addEventListener('submit', event => { event.preventDefault(); filter(true) })
    form.addEventListener('input', () => filter(true))
    form.addEventListener('reset', () => setTimeout(() => filter(true), 0))
    filter(false)
    const selected = document.getElementById(location.hash.slice(1))
    if (selected && selected.matches('.ir-card')) {
      if (selected.hidden) { form.reset(); filter(true) }
      requestAnimationFrame(() => selected.scrollIntoView({block: 'start'}))
    }
  }
})()
