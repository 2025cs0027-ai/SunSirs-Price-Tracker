
let allPriceRecords = [];
let priceChart = null;


// Fetch price history from Flask
async function fetchPrices() {

    try {
        const response = await fetch("/api/prices");

        if (!response.ok) {
            throw new Error("Unable to fetch price data");
        }

        allPriceRecords = await response.json();

        console.log("Price records:", allPriceRecords);

        updatePriceCards(allPriceRecords);
        updateChart();
        updateSummary();

    } catch (error) {
        console.error("Error:", error);
    }
}


// Update the three commodity cards
function updatePriceCards(records) {

    const materials = ["MTBE", "Aniline", "Bromine"];

    materials.forEach(material => {

        const materialRecords = records
            .filter(record => record.material === material)
            .sort((a, b) => {
    const dateDifference =
        new Date(b.date) - new Date(a.date);

    if (dateDifference !== 0) {
        return dateDifference;
    }

    const aHasPrice =
        typeof a.price === "number" &&
        Number.isFinite(a.price);

    const bHasPrice =
        typeof b.price === "number" &&
        Number.isFinite(b.price);

    return Number(bHasPrice) - Number(aHasPrice);
});

        const latestRecord = materialRecords[0];

        const priceElement = document.getElementById(
            `${material.toLowerCase()}-price`
        );

        const dateElement = document.getElementById(
            `${material.toLowerCase()}-date`
        );

        if (!latestRecord) {
            priceElement.textContent = "No data";
            dateElement.textContent = "Reporting date: --";
            return;
        }

        if (
            latestRecord.price === "Not Available" ||
            latestRecord.price === null ||
            latestRecord.price === ""
        ) {
            priceElement.textContent = "Not Available";
        } else {
            priceElement.textContent =
                Number(latestRecord.price).toLocaleString("en-IN")
                + " " + latestRecord.unit;
        }

        dateElement.textContent =
            "Reporting date: " + latestRecord.date.substring(0, 10);
    });
}

let selectedTimeRange = 7;

// Prepare graph data

function updateChart() {

    const selectedMaterial = document.getElementById(
        "material-selector"
    ).value;

    // Calculate the date range
    const endDate = new Date();
    endDate.setHours(23, 59, 59, 999);

    const startDate = new Date();
    startDate.setDate(startDate.getDate() - selectedTimeRange + 1);
    startDate.setHours(0, 0, 0, 0);

    // Keep only numeric prices within the selected date range
    const materialRecords = allPriceRecords
        .filter(record => {
            const recordDate = new Date(record.date);

            return (
                record.material === selectedMaterial &&
                typeof record.price === "number" &&
                Number.isFinite(record.price) &&
                recordDate >= startDate &&
                recordDate <= endDate
            );
        })
        .sort((a, b) => new Date(a.date) - new Date(b.date));

    const labels = materialRecords.map(record =>
        record.date.substring(0, 10)
    );

    const prices = materialRecords.map(record =>
        record.price
    );

    const chartData = {
        labels: labels,
        datasets: [{
            label: selectedMaterial + " Price (RMB/ton)",
            data: prices,

            borderColor: "#153A40",
            borderWidth: 2.5,

            backgroundColor: "#BD5A19",
            pointBackgroundColor: "#BD5A19",
            pointBorderColor: "#FFFFFF",
            pointBorderWidth: 2,
            pointRadius: 4,
            pointHoverRadius: 7,
            pointHoverBackgroundColor: "#BD5A19",
            pointHoverBorderColor: "#FFFFFF",
            pointHoverBorderWidth: 3,

            tension: 0.35,
            fill: true
        }]
    };

    const chartOptions = {
        responsive: true,
        maintainAspectRatio: false,

        interaction: {
            mode: "nearest",
            intersect: false
        },

        plugins: {
            legend: {
                display: false
            },

            tooltip: {
                enabled: true,
                backgroundColor: "#153A40",
                titleColor: "#FFFFFF",
                bodyColor: "#FFFFFF",
                padding: 12,
                cornerRadius: 8,
                displayColors: false,

                callbacks: {
                    title: function(context) {
                        return context[0].label;
                    },

                    label: function(context) {
                        return context.parsed.y.toLocaleString("en-IN")
                            + " RMB/ton";
                    }
                }
            }
        },

        scales: {
            x: {
                title: {
                    display: true,
                    text: "Reporting Date",
                    color: "#243438",
                    font: {
                        size: 13,
                        weight: "600"
                    }
                },

                ticks: {
                    color: "#647174"
                },

                grid: {
                    color: "rgba(21, 58, 64, 0.08)"
                },

                border: {
                    display: false
                }
            },

            y: {
                beginAtZero: false,

                title: {
                    display: true,
                    text: "Price (RMB/ton)",
                    color: "#243438",
                    font: {
                        size: 13,
                        weight: "600"
                    }
                },

                ticks: {
                    color: "#647174"
                },

                grid: {
                    color: "rgba(21, 58, 64, 0.08)"
                },

                border: {
                    display: false
                }
            }
        }
    };

    const canvas = document.getElementById("price-chart");

    if (priceChart) {
        priceChart.destroy();
    }

    priceChart = new Chart(canvas, {
        type: "line",
        data: chartData,
        options: chartOptions
    });
}



function updateSummary() {

    const selectedMaterial = document.getElementById(
        "material-selector"
    ).value;

    const records = allPriceRecords
        .filter(record => record.material === selectedMaterial)
        .sort((a, b) => {
    const dateDifference =
        new Date(b.date) - new Date(a.date);

    if (dateDifference !== 0) {
        return dateDifference;
    }

    const aHasPrice =
        typeof a.price === "number" &&
        Number.isFinite(a.price);

    const bHasPrice =
        typeof b.price === "number" &&
        Number.isFinite(b.price);

    return Number(bHasPrice) - Number(aHasPrice);
});
    const latestRecord = records[0];

    const latestPriceElement = document.getElementById("latest-price");
    const previousPriceElement = document.getElementById("previous-price");
    const changeElement = document.getElementById("price-change");
    const dateElement = document.getElementById("reporting-date");

    if (!latestRecord) {
        latestPriceElement.textContent = "No data";
        previousPriceElement.textContent = "--";
        changeElement.textContent = "--";
        dateElement.textContent = "--";
        return;
    }

    const isValidPrice = record =>
        typeof record.price === "number" &&
        Number.isFinite(record.price);

    const previousRecord = records.find(record =>
        new Date(record.date) < new Date(latestRecord.date) &&
        isValidPrice(record)
    );

    // Display latest price
    if (isValidPrice(latestRecord)) {
        latestPriceElement.textContent =
            latestRecord.price.toLocaleString("en-IN")
            + " " + latestRecord.unit;
    } else {
        latestPriceElement.textContent = "Not Available";
    }

    // Display previous available price
    if (previousRecord) {
        previousPriceElement.textContent =
            previousRecord.price.toLocaleString("en-IN")
            + " " + previousRecord.unit;
    } else {
        previousPriceElement.textContent = "--";
    }

    // Calculate percentage change only when latest price is available
    if (isValidPrice(latestRecord) && previousRecord) {

        const change =
            ((latestRecord.price - previousRecord.price)
            / previousRecord.price) * 100;

        const direction = change > 0 ? "↑" : change < 0 ? "↓" : "";

        if (change > 0) {
        changeElement.style.color = "#278653";
        changeElement.textContent =
        "↑ " + change.toFixed(2) + "%";

    } else if (change < 0) {
        changeElement.style.color = "#D14B4B";
        changeElement.textContent =
            "↓ " + Math.abs(change).toFixed(2) + "%";

    } else {
        changeElement.style.color = "#777777";
        changeElement.textContent = "0.00%";
    }

    }  else {
    changeElement.style.color = "#888888";
    changeElement.textContent = "Not Available";
 }

    // Display reporting date
    dateElement.textContent =
        latestRecord.date.substring(0, 10);
}


// Change graph when a different material is selected
document.getElementById("material-selector").addEventListener(
    "change",
    () => {
        updateChart();
        updateSummary();
    }
);


// Load data when the dashboard opens
fetchPrices();

// Handle time range button clicks
document.querySelectorAll(".time-filter").forEach(button => {

    button.addEventListener("click", function() {

        selectedTimeRange = Number(this.dataset.range);

        // Update active button styling
        document.querySelectorAll(".time-filter").forEach(btn => {
            btn.classList.remove("active");
        });

        this.classList.add("active");

        // Refresh graph
        updateChart();
    });

});