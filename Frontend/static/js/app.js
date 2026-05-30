/* =====================================
   MCQ Converter - Global App JS
===================================== */

document.addEventListener("DOMContentLoaded", () => {

    console.log("MCQ Converter Loaded Successfully");

    initializeTooltips();

    initializeSidebar();

    initializeAlerts();

});

/* =====================================
   Sidebar Active Menu
===================================== */

function initializeSidebar(){

    const currentPath = window.location.pathname;

    const links = document.querySelectorAll(".sidebar-menu a");

    links.forEach(link => {

        const href = link.getAttribute("href");

        if(href === currentPath){

            link.classList.add("active");

        }

    });

}

/* =====================================
   Alert Messages
===================================== */

function showSuccess(message){

    createAlert(
        message,
        "success"
    );

}

function showError(message){

    createAlert(
        message,
        "danger"
    );

}

function showWarning(message){

    createAlert(
        message,
        "warning"
    );

}

function createAlert(message,type){

    const alertBox =
        document.createElement("div");

    alertBox.className =
        `alert alert-${type}`;

    alertBox.innerText =
        message;

    document.body.prepend(
        alertBox
    );

    setTimeout(() => {

        alertBox.remove();

    },3000);

}

/* =====================================
   Loading Overlay
===================================== */

function showLoader(){

    let loader =
        document.getElementById(
            "loader"
        );

    if(loader){

        loader.style.display =
            "flex";

    }

}

function hideLoader(){

    let loader =
        document.getElementById(
            "loader"
        );

    if(loader){

        loader.style.display =
            "none";

    }

}

/* =====================================
   Confirm Delete
===================================== */

function confirmDelete(message){

    return confirm(
        message ||
        "Are you sure?"
    );

}

/* =====================================
   Date Time
===================================== */

function getCurrentDateTime(){

    const now = new Date();

    return now.toLocaleString();

}

/* =====================================
   File Size Formatter
===================================== */

function formatFileSize(bytes){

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

    const i = Math.floor(
        Math.log(bytes) /
        Math.log(k)
    );

    return parseFloat(
        (bytes / Math.pow(k,i))
        .toFixed(2)
    ) + " " + sizes[i];

}

/* =====================================
   Search Filter
===================================== */

function filterTable(
    inputId,
    tableId
){

    const input =
        document.getElementById(
            inputId
        );

    const table =
        document.getElementById(
            tableId
        );

    const rows =
        table.getElementsByTagName(
            "tr"
        );

    input.addEventListener(
        "keyup",
        function(){

            const value =
                this.value.toLowerCase();

            for(
                let i = 1;
                i < rows.length;
                i++
            ){

                const row =
                    rows[i];

                const text =
                    row.innerText
                    .toLowerCase();

                if(
                    text.includes(value)
                ){

                    row.style.display =
                        "";

                }else{

                    row.style.display =
                        "none";

                }

            }

        }
    );

}

/* =====================================
   Copy Text
===================================== */

function copyToClipboard(text){

    navigator.clipboard
        .writeText(text)
        .then(() => {

            showSuccess(
                "Copied Successfully"
            );

        });

}

/* =====================================
   Download File
===================================== */

function downloadFile(url){

    window.location.href = url;

}

/* =====================================
   Tooltips
===================================== */

function initializeTooltips(){

    const elements =
        document.querySelectorAll(
            "[data-tooltip]"
        );

    elements.forEach(el => {

        el.addEventListener(
            "mouseenter",
            () => {

                const tooltip =
                    document.createElement(
                        "span"
                    );

                tooltip.className =
                    "custom-tooltip";

                tooltip.innerText =
                    el.dataset.tooltip;

                document.body.appendChild(
                    tooltip
                );

            }
        );

    });

}

/* =====================================
   Logout
===================================== */

function logout(){

    const confirmLogout =
        confirm(
            "Do you want to logout?"
        );

    if(confirmLogout){

        window.location.href =
            "/logout";

    }

}