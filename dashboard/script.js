/* =========================================
   CRICKET ANALYTICS DASHBOARD
   Python + SQLite + HTML + CSS + JavaScript
========================================= */

const $ = (selector) => document.querySelector(selector);

let allPlayers = [];

// =========================================
// COMMON FUNCTIONS
// =========================================

async function getJSON(path) {
    const response = await fetch(path);

    if (!response.ok) {
        throw new Error("API Error: " + path);
    }

    return await response.json();
}

function showError(id, message) {
    const element = document.getElementById(id);

    if (element) {
        element.innerHTML = `<p class="notice">${message}</p>`;
    }
}

function addBar(container, label, value, maxValue) {
    const percentage = maxValue > 0
        ? (Number(value) / maxValue) * 100
        : 0;

    const row = document.createElement("div");
    row.className = "bar-row";

    row.innerHTML = `
        <div class="bar-label">
            <span>${label}</span>
            <strong>${value}</strong>
        </div>

        <div class="track">
            <div class="fill" style="width:${percentage}%"></div>
        </div>
    `;

    container.appendChild(row);
}


// =========================================
// 1. MATCH INSIGHTS
// =========================================

async function loadInsights() {
    try {
        const data = await getJSON("/api/insights");

        const grid = $("#insightsGrid");
        grid.innerHTML = "";

        const items = [
            ["🥇", "Highest Run Scorer", data.top_scorer],
            ["🎯", "Leading Wicket Taker", data.top_bowler],
            ["🏏", "Most Fours", data.most_fours],
            ["💥", "Most Sixes", data.most_sixes]
        ];

        items.forEach(item => {
            const card = document.createElement("article");
            card.className = "card insight-card";

            const result = item[2] || ["N/A", 0];

            card.innerHTML = `
                <div class="emoji">${item[0]}</div>
                <h3>${item[1]}</h3>
                <div class="big">${result[0]}</div>
                <p>${result[1]}</p>
            `;

            grid.appendChild(card);
        });

        const result = data.match_result || ["Sri Lanka", 5];

        const winner = document.createElement("article");
        winner.className = "card insight-card";

        winner.innerHTML = `
            <div class="emoji">🏆</div>
            <h3>Match Winner</h3>
            <div class="big">${result[0]}</div>
            <p>Won by ${result[1]} runs</p>
        `;

        grid.appendChild(winner);

    } catch (error) {
        console.error("Insights:", error);
        showError("insightsGrid", "Unable to load match insights.");
    }
}


// =========================================
// 2. BATTING PERFORMANCE
// =========================================

async function loadBatting() {
    try {
        const data = await getJSON("/api/dashboard");
        const players = data.players || [];

        const table = document.createElement("table");

        table.innerHTML = `
            <thead>
                <tr>
                    <th>Rank</th>
                    <th>Player</th>
                    <th>Runs</th>
                    <th>Fours</th>
                    <th>Sixes</th>
                </tr>
            </thead>
        `;

        const tbody = document.createElement("tbody");

        players.forEach((player, index) => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${index + 1}</td>
                <td>${player[0]}</td>
                <td>${player[1]}</td>
                <td>${player[2]}</td>
                <td>${player[3]}</td>
            `;

            tbody.appendChild(row);
        });

        table.appendChild(tbody);

        document.getElementById("battingTable").innerHTML = "";
        document.getElementById("battingTable").appendChild(table);

    } catch (error) {
        console.error("Batting Error:", error);
        document.getElementById("battingTable").innerHTML =
            "<p>Unable to load batting performance.</p>";
    }
}

async function loadPlayerDropdown() {
    try {
        const data = await getJSON("/api/dashboard");
        const players = data.players || [];

        const dropdown = document.getElementById("playerName");

        dropdown.innerHTML = '<option value="">Select a Player</option>';

        players.forEach(player => {
            const option = document.createElement("option");
            option.value = player[0];
            option.textContent = player[0];
            dropdown.appendChild(option);
        });

    } catch (error) {
        console.error("Player Dropdown Error:", error);
    }
}

// =========================================
// 3. BOWLING PERFORMANCE
// =========================================

async function loadBowling() {
    try {
        const data = await getJSON("/api/bowling");
        const bowlers = data.bowling || [];

        let html = `
            <table>
                <thead>
                    <tr>
                        <th>Bowler</th>
                        <th>Wickets</th>
                        <th>Runs</th>
                        <th>Overs</th>
                        <th>Economy</th>
                    </tr>
                </thead>
                <tbody>
        `;

        bowlers.forEach(bowler => {
            html += `
                <tr>
                    <td>${bowler.bowler}</td>
                    <td>${bowler.wickets}</td>
                    <td>${bowler.runs_conceded}</td>
                    <td>${bowler.overs}</td>
                    <td>${bowler.economy}</td>
                </tr>
            `;
        });

        html += `
                </tbody>
            </table>
        `;

        document.getElementById("bowlingGrid").innerHTML = html;

    } catch (error) {
        console.error("Bowling Error:", error);
    }
}

// =========================================
// 4. TEAM COMPARISON
// =========================================

async function loadTeamComparison() {
    try {
        const data = await getJSON("/api/team-comparison");

        const teams =
            data.team_comparison ||
            data.teams ||
            [];

        const grid = $("#teamGrid");
        grid.innerHTML = "";

        teams.forEach(team => {

            const card = document.createElement("article");
            card.className = "card";

            card.innerHTML = `
                <h3>${team.team}</h3>

                <div class="metric">${team.runs} Runs</div>

                <p>
                    ${team.fours} Fours |
                    ${team.sixes} Sixes |
                    ${team.extras} Extras
                </p>

                <p>
                    Top Batsman:
                    ${team.top_batsman}
                    (${team.top_runs})
                </p>
            `;

            grid.appendChild(card);
        });

    } catch (error) {
        console.error("Team Comparison:", error);
        showError("teamGrid", "Unable to load team comparison.");
    }
}


// =========================================
// 5. RUN DISTRIBUTION
// =========================================

async function loadRunDistribution() {
    try {
        const response = await getJSON("/api/run-distribution");

        const teams = Array.isArray(response)
            ? response
            : response.teams ||
              response.run_distribution ||
              response.distribution ||
              [];

        const grid = $("#distributionGrid");
        grid.innerHTML = "";

        teams.forEach(team => {

            const card = document.createElement("article");
            card.className = "panel";

            const title = document.createElement("h3");

            title.textContent =
                `${team.team} - ${team.total_runs} Runs`;

            const parts = [
                {
                    label: "Fours",
                    count: team.fours,
                    value: team.fours_runs,
                    color: "#00d4ff"
                },
                {
                    label: "Sixes",
                    count: team.sixes,
                    value: team.sixes_runs,
                    color: "#00ffb3"
                },
                {
                    label: "Other Runs",
                    count: team.other_runs,
                    value: team.other_runs,
                    color: "#ffc857"
                },
                {
                    label: "Extras",
                    count: team.extras,
                    value: team.extras,
                    color: "#ff8c69"
                }
            ];

            const total = Number(team.total_runs) || 1;

            const pie = document.createElement("div");
            pie.className = "pie";

            let current = 0;

            const stops = parts.map(part => {
                const start = current;

                current +=
                    (Number(part.value) / total) * 100;

                return `${part.color} ${start}% ${current}%`;
            });

            pie.style.background =
                `conic-gradient(${stops.join(",")})`;

            const row = document.createElement("div");
            row.className = "pie-row";

            const legend = document.createElement("div");
            legend.className = "legend";

            parts.forEach(part => {

                const line = document.createElement("p");

                const dot = document.createElement("span");
                dot.className = "dot";
                dot.style.background = part.color;

                line.append(
                    dot,
                    document.createTextNode(
                        `${part.label}: ${part.count} (${part.value} runs)`
                    )
                );

                legend.appendChild(line);
            });

            row.append(pie, legend);

            card.append(title, row);

            grid.appendChild(card);
        });

    } catch (error) {
        console.error("Run Distribution:", error);
        showError("distributionGrid", "Unable to load run distribution.");
    }
}


// =========================================
// 6. OVER BY OVER ANALYSIS
// =========================================

async function loadOverAnalysis() {
    try {
        const data = await getJSON("/api/over-analysis");

        const overs = data.over_analysis || [];

        const groups = {};

        overs.forEach(item => {
            if (!groups[item.team]) {
                groups[item.team] = [];
            }

            groups[item.team].push(item);
        });

        const grid = $("#overGrid");
        grid.innerHTML = "";

        Object.entries(groups).forEach(([team, list]) => {

            list.sort((a, b) => Number(a.over) - Number(b.over));

            const card = document.createElement("article");
            card.className = "panel";

            const title = document.createElement("h3");
            title.textContent = team;

            const total = list.reduce(
                (sum, item) => sum + Number(item.runs),
                0
            );

            const summary = document.createElement("p");
            summary.className = "notice";
            summary.textContent = `${total} Total Runs`;

            const chart = document.createElement("div");
            chart.className = "over-chart";

            const max = Math.max(
                ...list.map(item => Number(item.runs)),
                1
            );

            list.forEach(item => {

                const box = document.createElement("div");
                box.className = "over-item";

                const value = document.createElement("small");
                value.textContent = item.runs;

                const bar = document.createElement("div");
                bar.className = "over-bar";

                bar.style.height =
                    Math.max(4, Number(item.runs) / max * 125) + "px";

                const label = document.createElement("small");
                label.textContent = item.over;

                box.append(value, bar, label);

                chart.appendChild(box);
            });

            card.append(title, summary, chart);
            grid.appendChild(card);
        });

        buildProgression(groups);

    } catch (error) {
        console.error("Over Analysis:", error);

        showError("overGrid", "Unable to load over analysis.");
        showError("progressionChart", "Unable to load scoring progression.");
    }
}


// =========================================
// 7. SCORING PROGRESSION GRAPH
// =========================================

function buildProgression(groups) {

    const series = Object.entries(groups).map(([team, list]) => {

        list.sort((a, b) => Number(a.over) - Number(b.over));

        let total = 0;

        const points = list.map(item => {
            total += Number(item.runs);

            return {
                over: Number(item.over),
                runs: total
            };
        });

        return { team, points, total };
    });

    if (!series.length) return;

    const W = 850;
    const H = 350;
    const L = 55;
    const R = 25;
    const T = 25;
    const B = 55;

    const maxOver = Math.max(
        ...series.flatMap(s => s.points.map(p => p.over)),
        1
    );

    const axisMaxOver = Math.ceil(maxOver / 5) * 5;

    const maxRuns = Math.max(
        ...series.flatMap(s => s.points.map(p => p.runs)),
        1
    );

    const x = over =>
        L + over / axisMaxOver * (W - L - R);

    const y = runs =>
        T + (H - T - B) -
        runs / (maxRuns * 1.1) * (H - T - B);

    let content = "";

    // Horizontal grid lines
    for (let i = 0; i <= 5; i++) {

        const value = Math.round(maxRuns * i / 5);
        const yy = y(value);

        content += `
            <line x1="${L}" y1="${yy}"
                x2="${W - R}" y2="${yy}"
                stroke="#34445c"
                stroke-dasharray="4 5"/>

            <text x="${L - 10}" y="${yy + 4}"
                text-anchor="end"
                fill="#a9b9cb"
                font-size="11">${value}</text>
        `;
    }

    // Vertical grid lines and over labels
    for (let over = 0; over <= axisMaxOver; over += 5) {

        const xx = x(over);

        content += `
            <line x1="${xx}" y1="${T}"
                x2="${xx}" y2="${H - B}"
                stroke="#34445c"
                stroke-dasharray="4 5"/>

            <text x="${xx}" y="${H - B + 18}"
                text-anchor="middle"
                fill="#a9b9cb"
                font-size="11">${over}</text>
        `;
    }

    const colors = ["#00d4ff", "#00ffb3"];

    series.forEach((team, index) => {

        const color = colors[index % 2];

        const points = team.points
            .map(p => `${x(p.over)},${y(p.runs)}`)
            .join(" ");

        content += `
            <polyline points="${points}"
                fill="none"
                stroke="${color}"
                stroke-width="3.5"/>
        `;

        team.points.forEach(p => {

            content += `
                <circle cx="${x(p.over)}"
                    cy="${y(p.runs)}"
                    r="3"
                    fill="${color}"/>
            `;
        });
    });

    const chart = $("#progressionChart");

    chart.innerHTML = `
        <div style="overflow-x:auto">

            <svg viewBox="0 0 ${W} ${H}"
                style="width:100%; min-width:600px;">

                ${content}

                <line x1="${L}" y1="${T}"
                    x2="${L}" y2="${H - B}"
                    stroke="#a9b9cb"/>

                <line x1="${L}" y1="${H - B}"
                    x2="${W - R}" y2="${H - B}"
                    stroke="#a9b9cb"/>

                <text x="${W / 2}" y="${H - 8}"
                    text-anchor="middle"
                    fill="#a9b9cb"
                    font-size="14">Overs</text>

            </svg>

        </div>
    `;
}

// =========================================
// 8. PLAYER OPTIONS
// =========================================

async function loadPlayerOptions() {
    try {
        const data = await getJSON("/api/player?name=");

        allPlayers = data.players || [];

        const first = $("#playerOne");
        const second = $("#playerTwo");

        first.innerHTML = '<option value="">Select Player</option>';
        second.innerHTML = '<option value="">Select Player</option>';

        allPlayers.forEach(player => {

            [first, second].forEach(select => {

                const option = document.createElement("option");

                option.value = player.player;
                option.textContent = player.player;

                select.appendChild(option);
            });
        });

        if (second.options.length > 1) {
            second.selectedIndex = 1;
        }

    } catch (error) {
        console.error("Player Options:", error);
        $("#comparisonResult").textContent =
            "Player list could not be loaded.";
    }
}


// =========================================
// 9. PLAYER SEARCH
// =========================================

async function searchPlayer() {

    const name = $("#playerName").value.trim();

    const output = $("#playerResults");

    if (!name) {
        output.textContent = "Please enter a player name.";
        return;
    }

    output.textContent = "Searching...";

    try {
        const data = await getJSON(
            `/api/player?name=${encodeURIComponent(name)}`
        );

        output.innerHTML = "";

        if (!data.players || data.players.length === 0) {
            output.textContent = "Player not found.";
            return;
        }

        data.players.forEach(player => {

            const card = document.createElement("article");
            card.className = "card";

            card.innerHTML = `
                <h3>${player.player}</h3>

                <p>Runs: ${player.runs}</p>
                <p>Fours: ${player.fours}</p>
                <p>Sixes: ${player.sixes}</p>
                <p>Balls Faced: ${player.balls_faced}</p>
                <p>Strike Rate: ${player.strike_rate}</p>
            `;

            output.appendChild(card);
        });

    } catch (error) {
        console.error("Player Search:", error);
        output.textContent = "Unable to load player data.";
    }
}


// =========================================
// 10. PLAYER COMPARISON
// =========================================

function comparePlayers() {

    const p1 = allPlayers.find(
        player => player.player === $("#playerOne").value
    );

    const p2 = allPlayers.find(
        player => player.player === $("#playerTwo").value
    );

    const output = $("#comparisonResult");

    if (!p1 || !p2) {
        output.textContent = "Please select two players.";
        return;
    }

    if (p1.player === p2.player) {
        output.textContent = "Choose two different players.";
        return;
    }

    const metrics = [
        ["Runs", "runs"],
        ["Fours", "fours"],
        ["Sixes", "sixes"],
        ["Balls Faced", "balls_faced"],
        ["Strike Rate", "strike_rate"]
    ];

    const table = document.createElement("table");

    table.innerHTML = `
        <thead>
            <tr>
                <th>${p1.player}</th>
                <th>Metric</th>
                <th>${p2.player}</th>
            </tr>
        </thead>
    `;

    const tbody = document.createElement("tbody");

    metrics.forEach(([label, key]) => {

        const row = document.createElement("tr");

        [p1[key] ?? 0, label, p2[key] ?? 0].forEach(value => {

            const cell = document.createElement("td");
            cell.textContent = value;

            row.appendChild(cell);
        });

        tbody.appendChild(row);
    });

    table.appendChild(tbody);

    output.innerHTML = "";

    const wrapper = document.createElement("div");
    wrapper.className = "table-wrap";

    wrapper.appendChild(table);
    output.appendChild(wrapper);
}


// =========================================
// 11. INITIALIZE DASHBOARD
// =========================================

document.addEventListener("DOMContentLoaded", () => {

    loadInsights();

    loadBatting();

    loadPlayerDropdown();

    loadBowling();

    loadTeamComparison();

    loadRunDistribution();

    loadOverAnalysis();

    loadPlayerOptions();

    $("#searchPlayer").addEventListener(
        "click",
        searchPlayer
    );

    $("#playerName").addEventListener(
        "keydown",
        event => {
            if (event.key === "Enter") {
                searchPlayer();
            }
        }
    );

    $("#comparePlayers").addEventListener(
        "click",
        comparePlayers
    );

    const top = $("#backTop");

    if (top) {

        window.addEventListener("scroll", () => {
            top.style.display =
                window.scrollY > 450 ? "block" : "none";
        });

        top.addEventListener("click", () => {
            window.scrollTo({
                top: 0,
                behavior: "smooth"
            });
        });
    }

});