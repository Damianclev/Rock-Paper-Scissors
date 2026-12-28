async function sendMove(player) {
    const response = await fetch("/play", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            player: player
        })
    });

    if (!response.ok) {
        throw new Error("Request failed");
    }

    const result = await response.json();

    return result;
}
let wins = 0;
let losses = 0;
let ties = 0;

const buttons = document.querySelectorAll("button[value]");

function updateScore() {
    document.getElementById("score").textContent =
        "Wins: " + wins + " | Losses: " + losses + " | Ties: " + ties;
}

for (const button of buttons) {
    button.addEventListener("click", async function () {

        const player = button.value;
        const result = await sendMove(player);

        document.getElementById("playerChoice").textContent =
            "You chose: " + result.player;

        document.getElementById("computerChoice").textContent =
            "Computer chose: " + result.computer;

        if (result.winner === "user") {
            document.getElementById("result").textContent = "You win!";
            wins += 1;
        }
        else if (result.winner === "computer") {
            document.getElementById("result").textContent = "You lose!";
            losses += 1;
        }
        else {
            document.getElementById("result").textContent = "It's a tie!";
            ties += 1;
        }

        updateScore();
    });
}

document.getElementById("reset").addEventListener("click", function () {
    wins = 0;
    losses = 0;
    ties = 0;
    updateScore();
});