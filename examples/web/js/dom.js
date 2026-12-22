export function el(tag, text) {
  const e = document.createElement(tag)
  e.textContent = text
  return e
}
