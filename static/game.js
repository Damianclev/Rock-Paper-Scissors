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

sendMove("rock").then(console.log).catch(console.error);