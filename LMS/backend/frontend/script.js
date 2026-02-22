const API = "http://127.0.0.1:5000";

function registerUser() {
    fetch(`${API}/register`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            name: document.getElementById("name").value,
            role: document.getElementById("role").value
        })
    }).then(res => res.json())
      .then(data => alert(data.message));
}

function createCourse() {
    fetch(`${API}/create-course`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            title: document.getElementById("title").value,
            instructor: document.getElementById("instructor").value
        })
    }).then(res => res.json())
      .then(data => alert(data.message));
}

function enrollStudent() {
    fetch(`${API}/enroll`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            student_name: document.getElementById("studentName").value,
            course_title: document.getElementById("courseTitle").value
        })
    }).then(res => res.json())
      .then(data => alert(data.message));
}

function loadCourses() {
    fetch(`${API}/courses`)
    .then(res => res.json())
    .then(data => {
        let list = document.getElementById("courseList");
        list.innerHTML = "";
        data.forEach(course => {
            list.innerHTML += `<li>${course.title} - ${course.instructor}</li>`;
        });
    });
}

window.onload = loadCourses;