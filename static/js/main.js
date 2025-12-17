function predict() {

    const payload = {
        ANNUAL: parseFloat(document.getElementById("annual").value),
        BWEL_M: parseFloat(document.getElementById("bwel").value),
        RICE: parseFloat(document.getElementById("rice").value)
    };

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
    })
    .then(res => res.json())
    .then(data => {
        localStorage.setItem("prediction", JSON.stringify(data));
        window.location.href = "/result";
    })
    .catch(err => {
        alert("Prediction failed");
        console.error(err);
    });
}
