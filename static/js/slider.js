const slides = document.querySelector('.slides')
const slider = document.querySelector('.slider')
const slideCount = document.querySelectorAll('.slide').length
let currentIndex = 0
let autoPlayInterval
function goToSlide(index) {
	if (index < 0) {
		index = slideCount - 1
	} else if (index >= slideCount) {
		index = 0
	}
	currentIndex = index
	slides.style.transform = `translateX(${-index * 100/3}%)`
}
function startAutoPlay() {
	autoPlayInterval = setInterval(() => {
		goToSlide(currentIndex + 1)
	}, 6000)
}
function stopAutoPlay() {
	clearInterval(autoPlayInterval)
}
startAutoPlay()
