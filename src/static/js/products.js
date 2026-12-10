function openCreateProductModal() {
    let elems = document.getElementById('modal')
    elems.style.display = 'block'
}

function formatDateCreated(id, date) {
    document.getElementById(id).textContent = formatRelativeDate(date)
}