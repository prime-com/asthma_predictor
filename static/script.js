const startMonth = document.getElementById("startMonth");
const durationStay = document.getElementById("durationStay");

startMonth.addEventListener("change", () => {

    const selectedMonth = parseInt(startMonth.value);

    const maxDuration = 13 - selectedMonth;

    durationStay.innerHTML = `
        <option value="">Duration of Stay</option>
    `;

    for(let i = 1; i <= maxDuration; i++){

        const option = document.createElement("option");

        option.value = i;

        option.textContent = `${i} Month${i > 1 ? "s" : ""}`;

        durationStay.appendChild(option);
    }

});


// Clear old prediction result

const form = document.querySelector(".prediction-form");

const resultText = document.querySelector(".result-text");

if(form && resultText){

    form.addEventListener("change", () => {

        resultText.style.display = "none";

    });

}