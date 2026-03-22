const API_URL = "http://127.0.0.1:8000";

var tag = document.createElement('script');
tag.src = "https://www.youtube.com/iframe_api";
var firstScriptTag = document.getElementsByTagName('script')[0];
firstScriptTag.parentNode.insertBefore(tag, firstScriptTag);

var player;
let videoQueue = [];
let currentVideoIndex = 0;
let isTryingNext = false;

function onYouTubeIframeAPIReady() {
    player = new YT.Player('player', {
        height: '360',
        width: '640',
        playerVars: {
            playsinline: 1,
        },
        events: {
            onError: onPlayerError
        }
    });
}

function playVideoByIndex(index) {
    if (!player || !player.loadVideoById) return;

    if (index >= videoQueue.length) {
        document.getElementById('response-area').innerText =
            "No YouTube video can be played for the recommended music";
        return;
    }

    currentVideoIndex = index;
    isTryingNext = false;

    const videoId = videoQueue[index];
    console.log("Trying to play video id:", videoId);
    player.loadVideoById(videoId);
}

function tryNextVideo() {
    if (isTryingNext) return; 
    isTryingNext = true;
    playVideoByIndex(currentVideoIndex + 1);
}

function onPlayerError(event) {
    const code = event.data;
    console.log("YouTube player error:", code);

    if ([2, 5, 100, 101, 150, 153].includes(code)) {
        tryNextVideo();
    }
}

async function sendRecommendationRequest() {
    const t0 = performance.now();
    const responseDiv = document.getElementById('response-area');
    responseDiv.innerText = "Calculating similarity...";

    const payload = {
        genre: 'none',
        valence: parseFloat(document.getElementById('valence').value),
        energy: parseFloat(document.getElementById('energy').value),
        danceability: parseFloat(document.getElementById('danceability').value),
        tempo: parseFloat(document.getElementById('tempo').value),
        acousticness: parseFloat(document.getElementById('acousticness').value),
        instrumentalness: parseFloat(document.getElementById('instrumentalness').value),
        speechiness: parseFloat(document.getElementById('speechiness').value)
    };

    try {
        const response = await fetch(`${API_URL}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }

        const data = await response.json();
        responseDiv.innerText = JSON.stringify(data, null, 2);
        console.log(data);

        videoQueue = Array.isArray(data.video) ? data.video.filter(Boolean) : [];
        currentVideoIndex = 0;

        if (videoQueue.length > 0) {
            playVideoByIndex(0);
        } else {
            responseDiv.innerText += "\n\nNo video IDs were returned by the backend.";
        }

        const t1 = performance.now();
        console.log(`Function ran in ${t1 - t0} milliseconds.`);
    } catch (error) {
        console.error("Error:", error);
        responseDiv.innerText = "Error fetching recommendations: " + error.message;
    }
}
