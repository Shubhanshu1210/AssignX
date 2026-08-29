const logbase = document.querySelector('.logbase');
const loginlink = document.querySelector('.login-link');
const registerlink = document.querySelector('.register-link');

registerlink.addEventListener('click',() => {logbase.classList.add('active');});

loginlink.addEventListener('click',() => {logbase.classList.remove('active');});


