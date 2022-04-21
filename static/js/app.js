const nav = document.querySelector('.nav');

window.addEventListener('scroll', function(){
  // console.log(window.scrollY);
  if (window.scrollY > 200){
    nav.classList.add('navSticky')
  } else {
    nav.classList.remove('navSticky')
  }
});

document.querySelector('.menu-btn').addEventListener('click', function(){
  console.log('Working Class')
  document.querySelector('.nav__links').classList.toggle('showStuff')
})