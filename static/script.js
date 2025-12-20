function debugCode() {
  const code = document.getElementById("code").value;
  const language = document.getElementById("language").value;

  fetch("/debug", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ code, language })
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("resultCard").classList.remove("hidden");

    document.getElementById("error").innerText = data.error;
    document.getElementById("fix").innerText = data.fix;
    document.getElementById("corrected").innerText = data.corrected_code;
    document.getElementById("explanation").innerText = data.explanation;
  });
}
