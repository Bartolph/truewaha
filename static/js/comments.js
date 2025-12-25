document.addEventListener('DOMContentLoaded', function () {
	document.querySelectorAll('.toggle-comments-btn').forEach(button => {
		button.addEventListener('click', function () {
			const postId = this.getAttribute('data-post-id')
			const commentsSection = document.getElementById(`comments-section-${postId}`)
			const commentsList = document.getElementById(`comments-list-${postId}`)

			if (commentsSection.style.display === 'none' || commentsSection.style.display === '') {
				commentsSection.style.display = 'block'

				if (commentsList.innerHTML === '') {
					loadComments(postId)
				}
			} else {
				commentsSection.style.display = 'none'
			}
		})
	})

	document.querySelectorAll('.comment-form').forEach(form => {
		form.addEventListener('submit', function (e) {
			e.preventDefault()

			const postId = this.getAttribute('data-post-id')
			const textarea = this.querySelector('textarea')
			const content = textarea.value.trim()
			const csrfToken = this.querySelector('[name=csrfmiddlewaretoken]').value

			if (!content) {
				return
			}

			addComment(postId, content, csrfToken)
			textarea.value = ''
		})
	})
})

function loadComments(postId) {
	fetch(`/posts/comments/${postId}/`)
		.then(response => response.json())
		.then(data => {
			if (data.success) {
				const commentsList = document.getElementById(`comments-list-${postId}`)
				commentsList.innerHTML = data.comments_html

				const commentBtn = document.querySelector(
					`.toggle-comments-btn[data-post-id="${postId}"] p`
				)
				if (commentBtn) {
					commentBtn.textContent = data.comments_count
				}
			}
		})
		.catch(error => {
			console.error('Error loading comments:', error)
		})
}

function addComment(postId, content, csrfToken) {
	const formData = new FormData()
	formData.append('content', content)
	formData.append('csrfmiddlewaretoken', csrfToken)

	fetch(`/posts/comment/add/${postId}/`, {
		method: 'POST',
		body: formData,
	})
		.then(response => response.json())
		.then(data => {
			if (data.success) {
				const commentsList = document.getElementById(`comments-list-${postId}`)

				if (commentsList.querySelector('.no-comments')) {
					commentsList.innerHTML = data.comment_html
				} else {
					commentsList.insertAdjacentHTML('beforeend', data.comment_html)
				}

				const commentBtn = document.querySelector(
					`.toggle-comments-btn[data-post-id="${postId}"] p`
				)
				if (commentBtn) {
					commentBtn.textContent = data.comments_count
				}
			}
		})
}

function deleteComment(commentId) {
	const formData = new FormData()
	formData.append('csrfmiddlewaretoken', document.querySelector('[name=csrfmiddlewaretoken]').value)

	fetch(`/posts/comment/delete/${commentId}/`, {
		method: 'POST',
		body: formData,
	})
		.then(response => response.json())
		.then(data => {
			if (data.success) {
				const commentElement = document.querySelector(`.comment[data-comment-id="${commentId}"]`)
				if (commentElement) {
					commentElement.remove()
				}

				const postElement = commentElement.closest('.post')
				if (postElement) {
					const postId = postElement
						.querySelector('.toggle-comments-btn')
						?.getAttribute('data-post-id')
					if (postId) {
						const commentBtn = document.querySelector(
							`.toggle-comments-btn[data-post-id="${postId}"] p`
						)
						if (commentBtn) {
							commentBtn.textContent = data.comments_count
						}
					}
				}
			}
		})
}
