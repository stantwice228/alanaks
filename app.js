window.Telegram.WebApp.ready();
const user = window.Telegram.WebApp.initDataUnsafe.user;
const userInfoDiv = document.getElementById('user-info');
if (user) {
    userInfoDiv.innerHTML = `<p>Welcome, <b>${user.first_name}</b>!</p>`;
} else {
    userInfoDiv.innerHTML = '<p>Welcome, guest!</p>';
}
document.getElementById('close-btn').onclick = () => {
    window.Telegram.WebApp.close();
};
