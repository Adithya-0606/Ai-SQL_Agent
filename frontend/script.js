const submitBtn = document.getElementById("submitBtn");
const questionInput = document.getElementById("questionInput");

const sqlOutput = document.getElementById("sqlOutput");
const resultTable = document.getElementById("resultTable");
const historyList = document.getElementById("historyList");
const loading = document.getElementById("loading");


// fixed session id for memory

const sessionId = "user1";


// store query history

let history = [];



submitBtn.addEventListener("click", async () => {

    const question = questionInput.value;

    if (!question) {
        alert("Enter a question");
        return;
    }


    loading.style.display = "block";

    sqlOutput.textContent = "";

    resultTable.innerHTML = "";



    try {

        const response = await fetch(
            "http://127.0.0.1:8000/query",
            {
                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({
                    session_id: sessionId,
                    question: question
                })
            }
        );


        const data = await response.json();


        // show generated sql

        sqlOutput.textContent = data.sql;



        // render table

        renderTable(data.result);



        // add history

        history.push(question);

        renderHistory();



        questionInput.value = "";

    }

    catch (error) {

        alert("Something went wrong");

        console.log(error);
    }


    loading.style.display = "none";

});



function renderTable(data) {

    resultTable.innerHTML = "";


    if (!data || data.length === 0) {

        resultTable.innerHTML =
            "<tr><td>No results</td></tr>";

        return;
    }


    // headers

    const headers = Object.keys(data[0]);

    let headerRow = "<tr>";

    headers.forEach(header => {

        headerRow +=
            `<th>${header}</th>`;
    });

    headerRow += "</tr>";

    resultTable.innerHTML += headerRow;



    // rows

    data.forEach(row => {

        let rowHtml = "<tr>";

        headers.forEach(header => {

            rowHtml +=
                `<td>${row[header]}</td>`;
        });

        rowHtml += "</tr>";

        resultTable.innerHTML += rowHtml;
    });

}



function renderHistory() {

    historyList.innerHTML = "";


    history.forEach(item => {

        historyList.innerHTML +=
            `<li>${item}</li>`;
    });

}