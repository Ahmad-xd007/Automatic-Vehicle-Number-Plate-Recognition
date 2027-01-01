
let socket = io.connect("http://localhost:5000");
console.log("Helo");
window.onbeforeunload  = function () {
    
    socket.emit('release_cam', {release : true})
}

function closeCam () { 
    console.log("Hello");
    document.getElementById("webcam").src = ""

    socket.emit('release_cam', {release : true})
    }
