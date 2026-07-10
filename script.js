document.getElementById('bookForm').addEventListener('submit', function(e) {
    e.preventDefault(); // Page reload aagatha padi thaduka

    // Form data-va variables-la edukuroom
    const studentName = document.getElementById('student_name').value;
    const bookTitle = document.getElementById('book_title').value;
    const issueDays = document.getElementById('issue_days').value;

    const msgBox = document.getElementById('msg-box');

    // Data-va object-aa convert pannuroom
    const formData = {
        student_name: studentName,
        book_title: bookTitle,
        issue_days: issueDays
    };

    // Fetch API moolama backend (Flask)-ku data-va anupurorom
    fetch('/issue_book', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(formData) // Data-va JSON string-aa mathuroom
    })
    .then(response => response.json()) // Backend response-ai JSON-aa mathuga
    .then(data => {
        if(data.status === 'success') {
            // Success message kaatuthu
            msgBox.style.display = 'block';
            msgBox.className = 'success';
            msgBox.innerText = data.message;
            
            // Form-ai clear pannidalam
            document.getElementById('bookForm').reset();
        } else {
            // Error vantha kaata
            msgBox.style.display = 'block';
            msgBox.className = 'error-msg'; 
            msgBox.innerText = 'Something went wrong!';
        }
    })
    .catch(error => {
        console.error('Error:', error);
    });
});