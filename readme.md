##### SDLC Overview for the Student Enrollment System

##### NAME : CHUKWUMA MICHEAL NKACHUKWU

##### MATRIC: 24/15970

##### DEPARTMENT: CYBER SECURITY

##### 

###### 1\. Requirements Analysis

Primary Goal: Build a system that allows a registrar to manage students, courses, and enrollments.



Core Entities:



Student → student\_id, full\_name, email



Course → course\_id, course\_name, credit\_hours



Enrollment → enrollment\_id, student\_id, course\_id, semester



Functional Requirements:



Add, update, delete students.



Add, update, delete courses.



Enroll students in courses.



View all enrollments for a student or course.



Non-Functional Requirements:



Simple command-line interface for demonstration.



Data persistence using in-memory structures (for simplicity).



Clear error handling and validation.



###### 2\. System Design

###### Architecture:



Layered design:



Data Layer → stores students, courses, enrollments.



Business Logic Layer → handles operations like adding students, enrolling, etc.



Presentation Layer → command-line interface for interaction.



Data Structures:



Use Python dictionaries and lists to store entities.

Naming Conventions:



Class names: Student, Course, Enrollment.



Functions: add\_student(), add\_course(), enroll\_student().



Variables: students, courses, enrollments.

###### 4\. Testing

###### Unit Tests:



Add a student → verify student exists in students.



Add a course → verify course exists in courses.



Enroll student → verify enrollment added to enrollments.



Integration Tests:



Add multiple students and courses, then enroll them.



Check that relationships are consistent.



###### 5\. Deployment

###### For this assignment, deployment means running the Python script locally.

###### 

Future deployment could involve:



Web-based interface using Flask/Django.



Database persistence with MySQL/PostgreSQL.



###### 6\. Maintenance

###### Add features like:

###### 

Drop a course.



Update student details.



Generate reports (e.g., number of students per course).




