/* =====================================
   Upload Page JavaScript
===================================== */

document.addEventListener("DOMContentLoaded", () => {

    initializeFileUpload();

    initializeDragDrop();

});

/* =====================================
   File Upload
===================================== */

function initializeFileUpload(){

    const fileInput =
        document.getElementById(
            "fileInput"
        );

    if(!fileInput){

        return;

    }

    fileInput.addEventListener(
        "change",
        function(){

            displayFiles(
                this.files
            );

        }
    );

}

/* =====================================
   Display Files
===================================== */

function displayFiles(files){

    const fileList =
        document.getElementById(
            "fileList"
        );

    if(!fileList){

        return;

    }

    fileList.innerHTML = "";

    Array.from(files)
        .forEach((file,index)=>{

            const item =
                document.createElement(
                    "div"
                );

            item.classList.add(
                "file-item"
            );

            item.innerHTML = `
                <div>
                    <strong>
                        ${index + 1}.
                        ${file.name}
                    </strong>
                </div>

                <div>
                    ${formatSize(
                        file.size
                    )}
                </div>
            `;

            fileList.appendChild(
                item
            );

        });

}

/* =====================================
   Drag Drop Upload
===================================== */

function initializeDragDrop(){

    const uploadBox =
        document.getElementById(
            "uploadBox"
        );

    if(!uploadBox){

        return;

    }

    uploadBox.addEventListener(
        "dragover",
        (e)=>{

            e.preventDefault();

            uploadBox.classList.add(
                "dragover"
            );

        }
    );

    uploadBox.addEventListener(
        "dragleave",
        ()=>{

            uploadBox.classList.remove(
                "dragover"
            );

        }
    );

    uploadBox.addEventListener(
        "drop",
        (e)=>{

            e.preventDefault();

            uploadBox.classList.remove(
                "dragover"
            );

            const files =
                e.dataTransfer.files;

            document
                .getElementById(
                    "fileInput"
                ).files = files;

            displayFiles(files);

        }
    );

}

/* =====================================
   Validate Upload
===================================== */

function validateFiles(){

    const fileInput =
        document.getElementById(
            "fileInput"
        );

    if(
        !fileInput ||
        fileInput.files.length === 0
    ){

        showError(
            "Please select file"
        );

        return false;

    }

    const allowed =
        [
            ".docx",
            ".pdf"
        ];

    for(
        let file of fileInput.files
    ){

        const name =
            file.name.toLowerCase();

        const valid =
            allowed.some(
                ext =>
                name.endsWith(ext)
            );

        if(!valid){

            showError(
                `Invalid File:
                ${file.name}`
            );

            return false;

        }

    }

    return true;

}

/* =====================================
   Upload Files
===================================== */

function uploadFiles(){

    if(
        !validateFiles()
    ){

        return;
    }

    showLoader();

    const progressBar =
        document.getElementById(
            "progressBar"
        );

    let progress = 0;

    const timer =
        setInterval(()=>{

            progress += 10;

            if(progressBar){

                progressBar.style.width =
                    progress + "%";

            }

            if(progress >= 100){

                clearInterval(
                    timer
                );

                hideLoader();

                showSuccess(
                    "Files Uploaded Successfully"
                );

            }

        },200);

}

/* =====================================
   Generate Excel
===================================== */

function generateExcel(){

    showLoader();

    setTimeout(()=>{

        hideLoader();

        showSuccess(
            "Excel Generated Successfully"
        );

        window.location.href =
            "/download";

    },2000);

}

/* =====================================
   Reset Upload
===================================== */

function resetUpload(){

    const fileInput =
        document.getElementById(
            "fileInput"
        );

    const fileList =
        document.getElementById(
            "fileList"
        );

    const progressBar =
        document.getElementById(
            "progressBar"
        );

    if(fileInput){

        fileInput.value = "";
    }

    if(fileList){

        fileList.innerHTML = "";
    }

    if(progressBar){

        progressBar.style.width =
            "0%";
    }

}

/* =====================================
   File Size Formatter
===================================== */

function formatSize(bytes){

    if(bytes === 0){

        return "0 Bytes";
    }

    const k = 1024;

    const sizes = [
        "Bytes",
        "KB",
        "MB",
        "GB"
    ];

    const i =
        Math.floor(
            Math.log(bytes)
            /
            Math.log(k)
        );

    return (
        parseFloat(
            (
                bytes /
                Math.pow(k,i)
            ).toFixed(2)
        )
        +
        " "
        +
        sizes[i]
    );

}

/* =====================================
   Success Message
===================================== */

function showSuccess(message){

    alert(
        "SUCCESS : " +
        message
    );

}

/* =====================================
   Error Message
===================================== */

function showError(message){

    alert(
        "ERROR : " +
        message
    );

}

/* =====================================
   Loader
===================================== */

function showLoader(){

    const loader =
        document.getElementById(
            "loader"
        );

    if(loader){

        loader.style.display =
            "flex";
    }

}

function hideLoader(){

    const loader =
        document.getElementById(
            "loader"
        );

    if(loader){

        loader.style.display =
            "none";
    }

}