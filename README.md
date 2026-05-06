🚀 FakeStore Performance Testing
📌 Overview

This project focuses on performance and load testing of a FakeStore web application using automated testing techniques.

The goal was to simulate different user traffic levels, measure application response times, and analyze system behavior under varying workloads.

🎯 Project Objectives
Perform load and stress testing on a web application
Measure response times under different traffic conditions
Compare normal and heavy user loads
Analyze performance bottlenecks
Generate performance reports and charts
🛠️ Technologies Used
Python
Locust
Requests library
VS Code
⚙️ Test Scenarios
Basic Load Test

Simulates normal user traffic interacting with the application.

Heavy Load Test

Simulates increased traffic levels to evaluate system stability and performance degradation under stress.

Performance Metrics Collected
Response time
Request throughput
Failure rate
Concurrent user behavior
📊 Reporting

Performance reports and charts were generated to visualize:

Average response times
Request success/failure rates
System performance under load
🚀 How to Run
1. Install Dependencies
pip install -r requirements.txt
2. Start Locust
locust -f scripts/locustfile.py
3. Open Web Interface
http://localhost:8089
📁 Project Structure
fakestore-performance-testing/
│
├── scripts/
│   ├── locustfile.py
│   ├── locustfile_basic.py
│   └── locustfile_heavy.py
│
├── reports/
│   ├── Performance_Test_Report.pdf
│   └── charts.pdf
│
├── requirements.txt
└── README.md
💡 Key Takeaways
Learned how performance testing differs from functional testing
Gained experience simulating concurrent users
Understood how increased traffic impacts response times
Learned to analyze performance metrics and bottlenecks
👤 Author

Jeffrey Hood
Master’s Student – Software Engineering
