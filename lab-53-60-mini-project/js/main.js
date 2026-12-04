// Name: Prabhav Mittal
const form = document.getElementById("contactForm");
if (form) {
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.checkValidity()) {
      form.classList.add("was-validated");
      return;
    }
    document.getElementById("result").classList.remove("d-none");
    form.reset();
    form.classList.remove("was-validated");
  });
}
