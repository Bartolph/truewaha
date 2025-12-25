document.addEventListener('DOMContentLoaded', function () {
	const loginTab = document.getElementById('loginTab')
	const registerTab = document.getElementById('registerTab')
	const loginForm = document.getElementById('loginForm')
	const registerForm = document.getElementById('registerForm')

	function showLoginForm() {
		loginForm.style.display = 'flex'
		registerForm.style.display = 'none'
		loginTab.classList.add('turned')
		registerTab.classList.remove('turned')
	}

	function showRegisterForm() {
		loginForm.style.display = 'none'
		registerForm.style.display = 'flex'
		registerTab.classList.add('turned')
		loginTab.classList.remove('turned')
	}

	if (loginTab && registerTab && loginForm && registerForm) {
		loginTab.addEventListener('click', showLoginForm)
		registerTab.addEventListener('click', showRegisterForm)
	}
})