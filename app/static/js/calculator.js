const appliances = [
    { id: "lights", name: "LED Bulbs", watts: 15, count: 6 },
    { id: "fans", name: "Ceiling / Standing Fans", watts: 70, count: 2 },
    { id: "tv", name: "LED Smart TV", watts: 120, count: 1 },
    { id: "fridge", name: "Medium Refrigerator", watts: 200, count: 1 },
    { id: "laptop", name: "Laptop / Wi-Fi Router", watts: 65, count: 2 },
    { id: "ac", name: "1HP Inverter AC", watts: 950, count: 0 }
];

const listContainer = document.getElementById("appliance-list");

function renderAppliances() {
    listContainer.innerHTML = appliances.map((item, idx) => `
        <div class="flex items-center justify-between border-b border-slate-100 pb-4 last:border-none last:pb-0">
            <div>
                <p class="font-bold text-slate-800">${item.name}</p>
                <p class="text-xs text-slate-500">${item.watts}W per unit</p>
            </div>
            <div class="flex items-center gap-3">
                <button onclick="updateCount(${idx}, -1)" class="w-8 h-8 rounded-lg bg-slate-100 hover:bg-slate-200 font-bold text-slate-700">-</button>
                <span class="w-6 text-center font-bold">${item.count}</span>
                <button onclick="updateCount(${idx}, 1)" class="w-8 h-8 rounded-lg bg-slate-100 hover:bg-slate-200 font-bold text-slate-700">+</button>
            </div>
        </div>
    `).join("");
    calculateTotal();
}

function updateCount(index, delta) {
    appliances[index].count = Math.max(0, appliances[index].count + delta);
    renderAppliances();
}

function calculateTotal() {
    const totalWatts = appliances.reduce((sum, item) => sum + (item.watts * item.count), 0);
    document.getElementById("total-watts").textContent = totalWatts;

    let pkgName = "Zentrix Lite";
    let pkgDisplay = "Zentrix Lite (1KW)";
    let note = "Ideal for lights, fans, TV, and small electronics.";

    if (totalWatts > 800 && totalWatts <= 1600) {
        pkgName = "Zentrix Home Pro";
        pkgDisplay = "Zentrix Home Pro (2KW)";
        note = "Best fit for running multiple TVs, fans, and a refrigerator smoothly.";
    } else if (totalWatts > 1600 && totalWatts <= 3200) {
        pkgName = "Zentrix Executive";
        pkgDisplay = "Zentrix Executive (4KW)";
        note = "Handles heavy appliances including an inverter AC and kitchen loads.";
    } else if (totalWatts > 3200) {
        pkgName = "Custom Commercial";
        pkgDisplay = "Custom Commercial (10KW+)";
        note = "High-capacity commercial/estate setup tailored by our engineers.";
    }

    document.getElementById("recommended-pkg").textContent = pkgDisplay;
    document.getElementById("pkg-note").textContent = note;
    document.getElementById("book-pkg-btn").href = `/contact?package=${encodeURIComponent(pkgName)}`;
}

renderAppliances();
