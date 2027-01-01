let webcam = true
        


function testScoket () { 
    let socket = io.connect("http://localhost:5000");
    socket.on("connect", data => {
        console.log("Hello");
    })
    console.log("Helo");
    document.getElementById("webcam").src = ""
    socket.emit('test', {release : true})
}

 async function upload_picture(){ 
    let input = await  document.createElement("input");
    await input.setAttribute("type", "file");
    await input.setAttribute("accept", "image/*");
    await input.click();
    input.addEventListener("change", async() => {
        let formdata = new FormData();
        formdata.append("image", input.files[0]);

        await fetch("http://localhost:5000/upload", {
            method: "POST",
            body: formdata 
        })
            .then(async res => {
                res.json()
                    .then(data => {
                    openDialog()
                    let bytestring = data['status']
					let image = bytestring.split('\'')[1]
                    document.getElementById("processed-img").setAttribute('src' , 'data:image/jpg;base64,'+image);
                })
                
                
            })
            .catch(err => {
                console.log(err);
                alert(err)})
    });
    
 }  

 function openDialog() {
            var overlay = document.getElementById('overlay');
            var dialogBox = document.getElementById('dialog-box');
            overlay.style.display = 'block';
            dialogBox.style.display = 'block';
        }

        // Function to close the dialog and hide the overlay
        function closeDialog() {
            var overlay = document.getElementById('overlay');
            var dialogBox = document.getElementById('dialog-box');
            overlay.style.display = 'none';
            dialogBox.style.display = 'none';
        }

        // Close the dialog when the close button is clicked
        var closeButton = document.getElementById('close-button');
        closeButton.addEventListener('click', closeDialog);

        // Close the dialog when the overlay is clicked
