function toTitleCase(text) {
    const words = text.split(' ')
    let result = ''
    for (const w of words) {
        result += w[0].toUpperCase()
        result += w.slice(1).toLowerCase()
        result += ' '
    }
    return result
}

function pluralise(word) {
    if (word.endsWith('y')) return word.slice(0, -1) + 'ies';
    if (/(s|x|z|ch|sh)$/.test(word)) return word + 'es';
    return word + 's';
}

function formatRelativeDate(date) {
    if (!(date instanceof Date)) {
        date = new Date(date)
    }
    const today = new Date()
    const diffTime = Math.abs(today - date);
    const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24));
    let value = ''
    switch (diffDays) {
        case 0:
            value = 'Today'
            break
        case 1:
            value = 'Yesterday'
            break
        case 2:
            value = '2 days ago'
            break
        case 3:
            value = '3 days ago'
            break
        case 7:
            value = 'A week ago'
            break
        default:
            if (diffDays < 7) {
                value = `${diffDays} days ago`
            } else if (diffDays < 14) {
                value = 'Last week'
            } else if (diffDays < 30) {
                value = `${Math.floor(diffDays / 7)} weeks ago`
            } else if (diffDays < 60) {
                value = 'Last month'
            } else if (diffDays < 365) {
                value = `${Math.floor(diffDays / 30)} months ago`
            } else if (diffDays < 730) {
                value = 'Last year'
            } else {
                value = `${Math.floor(diffDays / 365)} years ago`
            }
    }
    return value
}