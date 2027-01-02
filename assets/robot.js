(() => {
  'use strict'
  const zh = document.documentElement.lang.startsWith('zh')
  const t = (cn, en) => zh ? cn : en
  const url = new URL(location.href)
  function updateRoute() {
    history.replaceState(null, '', url)
    window.dispatchEvent(new Event('ir:route'))
  }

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
        updateRoute()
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
        updateRoute()
      }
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

  // Keep the source links and full-size image URLs usable without scripts.
  const plates = Array.from(document.querySelectorAll('.ir-source-figure .ir-enlarge'))
  if (plates.length && typeof HTMLDialogElement !== 'undefined' && HTMLDialogElement.prototype.showModal) {
    const viewer = document.createElement('dialog')
    viewer.className = 'ir-photo'
    viewer.setAttribute('aria-labelledby', 'ir-photo-name')
    viewer.innerHTML = `
      <div class="ir-photo-head">
        <strong id="ir-photo-name" aria-live="polite"></strong>
        <span data-count></span>
        <button type="button" data-close autofocus aria-label="${t('关闭原图','Close image')}">×</button>
      </div>
      <div class="ir-photo-pan"><img alt=""></div>
      <div class="ir-photo-foot">
        <a target="_blank" rel="noopener noreferrer"></a>
        <button type="button" data-zoom></button>
        <button type="button" data-prev aria-label="${t('上一张','Previous image')}">←</button>
        <button type="button" data-next aria-label="${t('下一张','Next image')}">→</button>
      </div>`
    document.body.append(viewer)
    const find = sel => viewer.querySelector(sel)
    const picture = find('img')
    const pan = find('.ir-photo-pan')
    const zoom = find('[data-zoom]')
    const source = find('a')
    let current = 0
    function fit() {
      picture.removeAttribute('style')
      zoom.textContent = t('放大','Zoom')
      zoom.setAttribute('aria-pressed', 'false')
    }
    function magnify() {
      if (picture.hasAttribute('style')) return fit()
      if (!picture.naturalWidth) return
      const scale = 2 * Math.min(pan.clientWidth / picture.naturalWidth, pan.clientHeight / picture.naturalHeight)
      picture.style.width = (picture.naturalWidth * scale) + 'px'
      picture.style.height = (picture.naturalHeight * scale) + 'px'
      zoom.textContent = t('还原','Fit')
      zoom.setAttribute('aria-pressed', 'true')
      pan.scrollLeft = (pan.scrollWidth - pan.clientWidth) / 2
      pan.scrollTop = (pan.scrollHeight - pan.clientHeight) / 2
    }
    function showPlate(index) {
      current = (index + plates.length) % plates.length
      const plate = plates[current]
      const caption = plate.closest('figure').querySelector('figcaption')
      const link = caption.querySelector('a')
      picture.alt = plate.querySelector('img').alt
      picture.src = plate.href
      source.textContent = link.textContent
      source.href = link.href
      find('#ir-photo-name').textContent = caption.querySelector('b').textContent
      find('[data-count]').textContent = (current + 1) + ' / ' + plates.length
      fit()
      if (!viewer.open) viewer.showModal()
    }
    plates.forEach((plate, index) => {
      plate.setAttribute('aria-haspopup', 'dialog')
      plate.addEventListener('click', e => {
        if (e.button || e.altKey || e.ctrlKey || e.shiftKey || e.metaKey) return
        e.preventDefault()
        showPlate(index)
      })
    })
    zoom.addEventListener('click', magnify)
    picture.addEventListener('click', magnify)
    find('[data-close]').addEventListener('click', () => viewer.close())
    find('[data-prev]').addEventListener('click', () => showPlate(current - 1))
    find('[data-next]').addEventListener('click', () => showPlate(current + 1))
    viewer.addEventListener('click', e => { if (e.target === viewer) viewer.close() })
    viewer.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
        if (picture.hasAttribute('style')) return
        e.preventDefault()
        showPlate(current + (e.key === 'ArrowRight' ? 1 : -1))
      }
    })
    window.addEventListener('resize', () => { if (viewer.open) fit() })
  }
})()
