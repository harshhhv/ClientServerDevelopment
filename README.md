# CS 340 – Client/Server Development Portfolio Reflection

## Project Overview

As part of CS 340, I developed a database-driven application for Grazioso Salvare, an organization specializing in training rescue animals. The project involved designing and implementing a MongoDB database, developing a reusable Python CRUD module, and integrating the database with an interactive web dashboard using the Dash framework.

The application enables users to explore animal shelter records, filter animals based on specific rescue-training requirements, and visualize relevant information through an interactive data table and graphical components, including geolocation visualization.

This project provided practical experience in database management, backend development, client-server architecture, software modularity, authentication, and interactive data visualization.

## 1. How do you write programs that are maintainable, readable, and adaptable?

I approach software development with an emphasis on modularity, readability, reusability, and separation of responsibilities. Rather than writing an entire application as a single block of code, I prefer dividing functionality into smaller, logically organized components with clearly defined responsibilities.

The CRUD Python module developed during Project One was a practical example of this approach. I implemented an object-oriented `AnimalShelter` class that encapsulated the database connection and provided separate methods for Create, Read, Update, and Delete operations. Each method was responsible for a specific database operation, allowing the dashboard and other Python applications to interact with MongoDB without needing to understand the underlying database implementation.

I also incorporated appropriate naming conventions, input validation, exception handling, and inline documentation to make the module easier to understand and maintain. Using PyMongo allowed the application to communicate directly with MongoDB through Python while keeping the database operations organized within a reusable interface.

One of the biggest advantages of this approach was that the same CRUD module could be imported into different applications without rewriting the database connectivity and query logic. For example, in Project Two, I reused the module to populate the dashboard's data table and retrieve records based on the selected rescue categories.

This architecture also makes future modifications considerably easier. If the database structure, authentication configuration, or query requirements change, the relevant modifications can be made within the CRUD module rather than throughout the entire dashboard.

I could reuse this module in future applications involving inventory management, healthcare records, asset tracking, customer management, or other systems requiring database-backed functionality. With additional configuration options, environment-based credentials, logging, and more sophisticated query handling, it could also serve as the foundation for a broader database access library.

## 2. How do you approach a problem as a computer scientist?

My approach to solving problems as a computer scientist begins with understanding the actual requirements, identifying the underlying problem, and breaking it into smaller technical components that can be independently developed, tested, and integrated.

In the Grazioso Salvare project, the objective was not simply to display animal shelter records. The actual requirement was to develop a system that could help an organization identify suitable animals for different rescue-training categories. This required understanding the relationship between the available dataset, animal characteristics, database queries, and the client's operational requirements.

I approached the project incrementally. First, I imported and examined the Austin Animal Center dataset using MongoDB. I then explored the database structure, implemented indexes to optimize relevant queries, and established database authentication. Following this, I developed the Python CRUD module and eventually integrated it with the Dash dashboard.

One important aspect was translating the client's rescue-training requirements into accurate database queries. Different rescue categories required different combinations of breed, animal type, sex, and age criteria. These requirements needed to be translated into MongoDB queries and connected to intuitive dashboard controls.

The dashboard then brought these components together through an MVC-inspired architecture:

- **Model:** MongoDB stored the animal shelter records.
- **Controller:** The Python CRUD module and Dash callbacks handled database interactions, queries, and application logic.
- **View:** Dash components presented the records through an interactive table, filtering controls, and visualizations.

Compared with some of my previous programming assignments, this project required considerably more attention to integration and the overall system architecture. Instead of developing an isolated program to solve a narrowly defined problem, I had to consider how multiple components would communicate, how data would flow through the application, and how the final interface would support actual users.

Another important learning experience was troubleshooting practical integration issues, particularly database authentication, MongoDB connection configuration, Python dependencies, and dashboard execution within the Codio environment. Resolving these issues reinforced the importance of systematically identifying problems rather than applying temporary workarounds.

For future database projects, I would follow a similar structured approach: understand the client's requirements, examine the available data, define the database schema and access patterns, establish security requirements, implement reusable backend components, and validate the complete application against realistic use cases. I would also prioritize scalability, performance, data integrity, and maintainability from the beginning rather than treating them as later considerations.

## 3. What do computer scientists do, and why does it matter?

Computer scientists apply computational thinking, programming, algorithms, data structures, and software engineering principles to solve problems and develop systems that create practical value.

Their work extends beyond writing code. It involves understanding complex requirements, designing efficient solutions, managing information, developing reliable systems, and continuously improving how technology can support individuals, businesses, and society.

The Grazioso Salvare project demonstrates how these principles can be applied to a real-world operational challenge.

Animal shelters maintain considerable amounts of information about animals, including their breeds, ages, medical and outcome-related information, and other identifying characteristics. However, simply having access to this information does not necessarily make it easy for an organization to identify suitable candidates for specialized rescue training.

The application addresses this challenge by making the information more accessible and actionable. Rather than manually examining large datasets, Grazioso Salvare personnel can use predefined filtering options to identify animals matching particular rescue-training requirements. The interactive table provides access to relevant records, while the geolocation chart and additional visualizations provide another perspective on the retrieved information.

This can help reduce the time spent manually reviewing records, improve the consistency of candidate identification, and make the organization's decision-making process more efficient.

More broadly, this project illustrates how computer science can bridge the gap between raw data and meaningful operational decisions. A properly designed database, reusable backend module, and intuitive user interface can collectively transform an otherwise difficult information-management task into a more efficient and structured workflow.

Ultimately, I believe the value of computer science lies in its ability to solve meaningful problems through well-engineered technological solutions. Whether the application involves animal rescue, industrial automation, healthcare, education, or other domains, the underlying principles remain relevant: understand the problem, design an appropriate solution, implement it reliably, and continuously improve it based on real-world requirements.

---

## Project Technologies

- **Python:** Application logic and backend development.
- **MongoDB:** NoSQL database for storing and querying animal shelter records.
- **PyMongo:** Python driver for MongoDB integration.
- **Dash:** Interactive web application and dashboard framework.
- **Plotly:** Data visualization.
- **Dash Leaflet:** Geographical visualization and location-based interaction.
- **Jupyter Notebook:** Development, execution, and testing environment.
- **Git and GitHub:** Version control, source-code management, and portfolio publication.

## Project Artifacts

This repository contains the following project deliverables:

- `ProjectTwoDashboard.ipynb` – Interactive dashboard implementation.
- `CRUD_Python_Module.py` – Reusable Python module implementing MongoDB CRUD functionality.
- `README.docx` – Project documentation, implementation details, and dashboard screenshots.

