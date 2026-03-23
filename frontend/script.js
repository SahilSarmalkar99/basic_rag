async function upload() {
  const fileInput = document.getElementById("fileInput");
  const file = fileInput.files[0];

  const formData = new FormData();
  formData.append("file", file);

  await fetch("http://localhost:5000/upload", {
    method: "POST",
    body: formData
  });

  alert("Uploaded & processed!");
}


async function ask() {
  const query = document.getElementById("question").value;

  const res = await fetch("http://localhost:5000/ask", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ query })
  });

  const data = await res.json();

  document.getElementById("answer").innerText = data.answer;
}