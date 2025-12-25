document.addEventListener('DOMContentLoaded', function () {
	const createPostForm = document.getElementById('createPostForm')
	const selectedFactionsInput = document.getElementById('selectedFactionsInput')
	const selectedFactionsContainer = document.getElementById('selectedFactionsContainer')
	let selectedFactions = []

	document.querySelectorAll('.icons img').forEach(icon => {
		icon.addEventListener('click', function (e) {
			e.preventDefault()
			e.stopPropagation()

			const factionId = this.getAttribute('data-faction-id')
			const factionName = this.getAttribute('data-faction')

			this.classList.toggle('iconActive')

			if (this.classList.contains('iconActive')) {

				if (!selectedFactions.includes(factionId)) {
					selectedFactions.push(factionId)
				}
			} else {

				const index = selectedFactions.indexOf(factionId)
				if (index > -1) {
					selectedFactions.splice(index, 1)
				}
			}


			selectedFactionsInput.value = selectedFactions.join(',')


			updateSelectedFactionsDisplay()
		})
	})

	function updateSelectedFactionsDisplay() {
		selectedFactionsContainer.innerHTML = ''

		selectedFactions.forEach(factionId => {
			const icon = document.querySelector(`.icons img[data-faction-id="${factionId}"]`)
			if (icon) {
				const factionName = icon.getAttribute('data-faction')
				const factionElement = document.createElement('div')
				factionElement.className = 'selectedFaction'
				factionElement.innerHTML = `
                    <span>${factionName}</span>
                    <button type="button" class="removeFaction" onclick="removeFaction('${factionId}', event)">×</button>
                `
				selectedFactionsContainer.appendChild(factionElement)
			}
		})
	}

	window.removeFaction = function (factionId, event) {
		if (event) {
			event.preventDefault()
			event.stopPropagation()
		}

		const index = selectedFactions.indexOf(factionId)
		if (index > -1) {
			selectedFactions.splice(index, 1)

			const icon = document.querySelector(`.icons img[data-faction-id="${factionId}"]`)
			if (icon) {
				icon.classList.remove('iconActive')
			}

			selectedFactionsInput.value = selectedFactions.join(',')
			updateSelectedFactionsDisplay()
		}
	}

	const fileInput = document.getElementById('fileInput')
	const imagePreview = document.getElementById('imagePreview')

	fileInput.addEventListener('change', function (e) {
		const files = e.target.files
		imagePreview.innerHTML = ''

		for (let i = 0; i < files.length; i++) {
			const file = files[i]
			const reader = new FileReader()

			reader.onload = function (e) {
				const previewItem = document.createElement('div')
				previewItem.className = 'previewItem'
				previewItem.innerHTML = `
                    <img src="${e.target.result}" alt="Превью">
                    <button type="button" class="removeImage" onclick="removeImage(this)">×</button>
                `
				imagePreview.appendChild(previewItem)
			}

			reader.readAsDataURL(file)
		}
	})

	window.removeImage = function (button) {
		button.parentElement.remove()
	}

	const uploadArea = document.querySelector('.uploadArea')

	uploadArea.addEventListener('dragover', function (e) {
		e.preventDefault()
		this.style.borderColor = '#4e4caf'
	})

	uploadArea.addEventListener('dragleave', function (e) {
		e.preventDefault()
		this.style.borderColor = '#2e2e2e'
	})

	uploadArea.addEventListener('drop', function (e) {
		e.preventDefault()
		this.style.borderColor = '#2e2e2e'

		const files = e.dataTransfer.files

		const dataTransfer = new DataTransfer()
		const existingFiles = fileInput.files
		for (let i = 0; i < existingFiles.length; i++) {
			dataTransfer.items.add(existingFiles[i])
		}
		for (let i = 0; i < files.length; i++) {
			dataTransfer.items.add(files[i])
		}

		fileInput.files = dataTransfer.files
		const event = new Event('change', { bubbles: true })
		fileInput.dispatchEvent(event)
	})
})