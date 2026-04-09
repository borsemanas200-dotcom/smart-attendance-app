# Smart Curriculum Activity & Personalized Attendance System

**Group Members/Name**
*   [Name 1]
*   [Name 2]

---

### Statement about the Problem
Many educational institutions still rely on manual attendance systems, which are time-consuming, prone to error, and eat into valuable instructional hours. Furthermore, students often lack structured guidance during free periods (idle time), leading to unproductive activities and a missed opportunity for skill development. There is a disconnect between a student's daily schedule and their long-term career or personal goals.

### Why is the particular topic chosen?
This topic was chosen to address two critical inefficiencies in the current education system: the administrative burden on teachers and the lack of personalized time management for students. By automating attendance, we save time. By utilizing free time for personalized learning, we align with modern educational goals (like NEP 2020) that emphasize holistic and self-paced development.

### Objective and Scope of the Project
**Objective:**
The objective is to build a comprehensive web application that automates the attendance process and provides intelligent, personalized task recommendations.

**Scope:**
1.  **Secure Authentication System:** For Teachers and Students to access their respective dashboards.
2.  **Dynamic QR Code Attendance:** A real-time, rotating QR code system to ensure security and prevent proxy attendance.
3.  **Real-time Classroom Dashboard:** For instant visibility of present students on a projector screen.
4.  **Smart Schedule Management:** System automatically detects "Free Periods" in the student's routine.
5.  **Recommendation Engine:** Suggests productive tasks (coding, fitness, reading) based on student interests during those free periods.

### Methodology
The project adopts an Agile development methodology with a modular, component-based architecture.

*   **Frontend Interface:** Developed using **Next.js (React)** and **Tailwind CSS**. This ensures a responsive, modern user interface that works seamlessly on both desktop (for teachers) and mobile devices (for students).
*   **Backend Logic:** Built with **FastAPI (Python)**. This provides high-performance, asynchronous API handling for real-time features like the QR code feed.
*   **Database Management:** Uses **SQLAlchemy ORM** with a relational database (SQLite for development, PostgreSQL for production) to efficiently store user profiles, timetables, and attendance logs.

**Project Workflow:**
1.  **Teacher** logs in → Opens Dashboard → Projects dynamic QR Code.
2.  **Student** logs in → Scans QR Code → Attendance marked instantly.
3.  **System** checks schedule → If Student is free → Suggests personalized tasks (e.g., "15-min Python Practice").

### Hardware & Software to be used
**Hardware:**
*   **Server/Teacher Station:** Standard Laptop or PC (Windows/Mac/Linux).
*   **Client Device:** Student Smartphone (Android/iOS) with a working camera and web browser.

**Software:**
*   **Frontend Framework:** Next.js 15, React 19.
*   **Styling:** Tailwind CSS 4.
*   **Backend Framework:** FastAPI (Python 3.12+).
*   **Database:** SQLite (Development) / PostgreSQL (Production).
*   **Libraries:** SQLAlchemy, Pydantic, Bcrypt (Security), PyJWT (Auth), React-QR-Code.

### What contribution would the project make?
*   **Efficiency:** Significantly reduces the administrative workload on teachers (saving ~10 mins per class).
*   **Student Growth:** Promotes self-directed learning by turning idle time into productive upskilling opportunities.
*   **Modernization:** Provides institutions with digital, tamper-proof attendance records and valuable insights into student engagement.

### Conclusion
The "Smart Curriculum Activity & Personalized Attendance System" successfully bridges the gap between administrative automation and student development. The implementation of dynamic QR codes ensures a secure attendance process, while the recommendation engine provides tangible value to the student's daily routine. The project demonstrates a scalable, modern solution to longstanding educational challenges.

### Limitations (if any)
*   **Connectivity:** Requires a stable internet connection for real-time validation.
*   **Device Dpendency:** Users must own a smartphone with a functional camera.
*   **Location Accuracy:** Geofencing reliability depends on the GPS hardware of the user's device.

### Bibliography / References
1.  FastAPI Documentation (https://fastapi.tiangolo.com/)
2.  Next.js Documentation (https://nextjs.org/docs)
3.  React QR Code Library (https://www.npmjs.com/package/react-qr-code)
4.  National Education Policy (NEP) 2020 Recommendations on Technology in Education.
