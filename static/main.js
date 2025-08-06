const fileInput = document.getElementById("file-input");
const extractBtn = document.getElementById("extract-btn");
const resultsDiv = document.getElementById("results");

fileInput.addEventListener("change", () => {
    extractBtn.disabled = !fileInput.files.length;
});

extractBtn.addEventListener("click", async () => {
    const file = fileInput.files[0];
    const checkboxes = document.querySelectorAll('input[type="checkbox"]:checked');
    const options = Array.from(checkboxes).map(cb => cb.value);

    const formData = new FormData();
    formData.append("file", file);
    options.forEach(opt => formData.append("options[]", opt));

    extractBtn.disabled = true;
    resultsDiv.innerHTML = "Processing...";

    try {
        const response = await fetch("/extract", {
            method: "POST",
            body: formData
        });

        const data = await response.json();
        resultsDiv.innerHTML = Object.entries(data).map(([key, value]) =>
            `<p><strong>${key.charAt(0).toUpperCase() + key.slice(1)}:</strong> ${value}</p>`
        ).join('');
    } catch (err) {
        resultsDiv.innerHTML = "Error occurred while processing.";
    } finally {
        extractBtn.disabled = false;
    }
});
