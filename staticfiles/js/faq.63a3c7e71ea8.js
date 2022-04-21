questions = document.querySelectorAll('.question');

questions.forEach(element => {
  element.addEventListener('click', function(e){

    questions.forEach(t => {
      t.nextElementSibling.classList.remove('showAnswer')
    });

    this.nextElementSibling.classList.add('showAnswer');
  
  })
});