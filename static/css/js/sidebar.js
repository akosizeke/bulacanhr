const sidebar = document.getElementById('sidebar');
const toggle = document.getElementById('toggleSidebar');
const content = document.querySelector('.content');

toggle.addEventListener('click', ()=>{
  sidebar.classList.toggle('hidden');
  content.classList.toggle('full');
});
