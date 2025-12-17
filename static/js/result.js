const data = JSON.parse(localStorage.getItem("prediction"));

if (!data) {
    window.location.href = "/";
}

const text = document.getElementById("resultText");
const suggestion = document.getElementById("suggestion");

text.innerText = data.meaning;

if (data.cluster === 0) {
    suggestion.innerText =
        "Suggestions: Adopt micro-irrigation, rainwater harvesting, reduce groundwater extraction.";
} else {
    suggestion.innerText =
        "Suggestions: Maintain sustainable practices and improve water storage capacity.";
}
