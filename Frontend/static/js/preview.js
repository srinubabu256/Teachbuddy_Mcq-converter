/* =====================================
   Preview Page JavaScript
===================================== */

document.addEventListener("DOMContentLoaded", () => {

    loadQuestionCount();

    initializeSearch();

});

/* =====================================
   Total Question Count
===================================== */

function loadQuestionCount(){

    const questions =
        document.querySelectorAll(
            ".question-card"
        );

    const totalElement =
        document.getElementById(
            "totalQuestions"
        );

    if(totalElement){

        totalElement.innerText =
            questions.length;

    }

}

/* =====================================
   Search Questions
===================================== */

function initializeSearch(){

    const searchInput =
        document.getElementById(
            "searchQuestion"
        );

    if(!searchInput){

        return;

    }

    searchInput.addEventListener(
        "keyup",
        function(){

            const value =
                this.value.toLowerCase();

            const questions =
                document.querySelectorAll(
                    ".question-card"
                );

            questions.forEach(card => {

                const text =
                    card.innerText
                    .toLowerCase();

                if(
                    text.includes(value)
                ){

                    card.style.display =
                        "block";

                }else{

                    card.style.display =
                        "none";

                }

            });

        }
    );

}

/* =====================================
   Edit Answer
===================================== */

function editAnswer(id){

    const answerElement =
        document.getElementById(
            `answer-${id}`
        );

    if(!answerElement){

        return;

    }

    const currentAnswer =
        answerElement.innerText;

    const newAnswer =
        prompt(
            "Enter Correct Answer (A/B/C/D)",
            currentAnswer
        );

    if(
        newAnswer &&
        ["A","B","C","D"]
        .includes(
            newAnswer.toUpperCase()
        )
    ){

        answerElement.innerText =
            newAnswer.toUpperCase();

        showMessage(
            "Answer Updated Successfully",
            "success"
        );

    }
    else if(newAnswer){

        showMessage(
            "Invalid Option. Use A/B/C/D",
            "error"
        );

    }

}

/* =====================================
   Delete Question
===================================== */

function deleteQuestion(id){

    const confirmDelete =
        confirm(
            "Delete this question?"
        );

    if(!confirmDelete){

        return;

    }

    const questionCard =
        document.getElementById(
            `question-${id}`
        );

    if(questionCard){

        questionCard.remove();

        loadQuestionCount();

        showMessage(
            "Question Deleted",
            "success"
        );

    }

}

/* =====================================
   Expand Question
===================================== */

function toggleQuestion(id){

    const body =
        document.getElementById(
            `body-${id}`
        );

    if(!body){

        return;

    }

    if(
        body.style.display === "none"
    ){

        body.style.display =
            "block";

    }else{

        body.style.display =
            "none";

    }

}

/* =====================================
   Preview Statistics
===================================== */

function showStatistics(){

    const total =
        document.querySelectorAll(
            ".question-card"
        ).length;

    let easy = 0;
    let medium = 0;
    let hard = 0;

    document
        .querySelectorAll(
            ".difficulty"
        )
        .forEach(item => {

            const value =
                item.innerText
                .toUpperCase();

            if(value === "EASY"){
                easy++;
            }

            if(value === "MEDIUM"){
                medium++;
            }

            if(value === "HARD"){
                hard++;
            }

        });

    alert(
        `Total: ${total}
Easy: ${easy}
Medium: ${medium}
Hard: ${hard}`
    );

}

/* =====================================
   Export Preview
===================================== */

function exportPreview(){

    alert(
        "Generating Excel..."
    );

    window.location.href =
        "/generate-excel";

}

/* =====================================
   Print Preview
===================================== */

function printQuestions(){

    window.print();

}

/* =====================================
   Message Box
===================================== */

function showMessage(
    message,
    type
){

    const msg =
        document.createElement(
            "div"
        );

    msg.style.position =
        "fixed";

    msg.style.top =
        "20px";

    msg.style.right =
        "20px";

    msg.style.padding =
        "12px 20px";

    msg.style.color =
        "#fff";

    msg.style.borderRadius =
        "6px";

    msg.style.zIndex =
        "9999";

    if(type === "success"){

        msg.style.background =
            "#16a34a";

    }else{

        msg.style.background =
            "#dc2626";

    }

    msg.innerText =
        message;

    document.body.appendChild(
        msg
    );

    setTimeout(() => {

        msg.remove();

    },3000);

}

/* =====================================
   Select All Questions
===================================== */

function selectAllQuestions(){

    const checkboxes =
        document.querySelectorAll(
            ".question-checkbox"
        );

    checkboxes.forEach(box => {

        box.checked = true;

    });

}

/* =====================================
   Unselect All Questions
===================================== */

function unselectAllQuestions(){

    const checkboxes =
        document.querySelectorAll(
            ".question-checkbox"
        );

    checkboxes.forEach(box => {

        box.checked = false;

    });

}