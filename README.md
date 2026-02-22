**Learning Management System (LMS)**
**Project Overview**

The Learning Management System (LMS) is a full-stack web application developed using Flask, SQLite, HTML, CSS, and JavaScript. The system provides a structured platform where students and instructors can interact through course creation, enrollment management, and academic organization. The application demonstrates backend API development, database integration, and dynamic frontend interaction using RESTful architecture. This project reflects practical implementation of full-stack development concepts in an academic management context.

**Features**

The LMS allows users to register as either students or instructors and supports course creation and enrollment functionality. Instructors can create and manage courses, while students can enroll in available courses. The system maintains structured records of users, courses, and enrollments using a relational database. A responsive dashboard-style user interface ensures smooth interaction between the frontend and backend through REST APIs.

**Technology Stack**

The backend of the application is built using Python with the Flask framework, incorporating Flask-SQLAlchemy for ORM-based database operations and Flask-CORS for handling cross-origin requests. SQLite is used as the database for lightweight and efficient data storage. The frontend is developed using HTML5, CSS3 with modern dashboard styling, and JavaScript utilizing the Fetch API to communicate with backend endpoints.

**Project Structure**

The project follows a clean and modular folder structure separating backend and frontend components. The backend folder contains the main Flask application file, dependency configuration, and database file, while the frontend folder includes the HTML layout, CSS styling, and JavaScript logic for dynamic functionality. This separation ensures scalability, maintainability, and professional project organization.

**Installation and Setup**

To set up the project locally, clone the repository and navigate to the backend directory. It is recommended to create a virtual environment to isolate dependencies. After activating the environment, install the required packages listed in the requirements file. Once dependencies are installed, run the Flask application to start the backend server. The frontend can then be accessed by opening the index.html file in a browser, which connects to the running backend server via API calls.

**API Architecture**

The system follows RESTful API principles to handle user registration, course creation, student enrollment, and course retrieval. The backend exposes endpoints that accept and return JSON data, enabling seamless communication between the client and server. This architecture ensures modular design and makes the application extendable for future enhancements such as authentication or analytics.

**Database Design**

The database consists of three primary models: User, Course, and Enrollment. The User model stores information about registered individuals along with their role. The Course model maintains course details and instructor information. The Enrollment model records the association between students and courses. This relational design ensures organized data storage and efficient retrieval.

**Learning Outcomes**

This project demonstrates the implementation of full-stack development concepts including API development, CRUD operations using an ORM, frontend-backend integration, structured project organization, and responsive UI design. It highlights the ability to design and build scalable academic management systems using modern web development practices.

**Future Enhancements**
The LMS can be extended with additional features such as secure authentication and authorization mechanisms, assignment submission modules, online quiz systems, analytics dashboards, attendance tracking, and cloud deployment for public access. These enhancements would transform the system into a production-level educational platform 

**Author**
username:Madhumitha Ragavan https://github.com/MadhumithaRagavan

**License**
This project is open source and available under the MIT License.
