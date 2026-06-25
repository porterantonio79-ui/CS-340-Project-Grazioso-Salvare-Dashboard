# CS 340 Project: Grazioso Salvare Animal Rescue Dashboard

## Project Overview
This repository contains the final dashboard and CRUD Python module developed for Grazioso Salvare, an international rescue-animal training company. The dashboard allows users to filter and visualize animal shelter data to identify dogs suitable for search-and-rescue training.

## Artifacts in This Repository
- **ProjectTwoDashboard.ipynb**: Interactive web dashboard built with Dash
- **CRUD_Python_Module.py**: Python module for MongoDB database operations
- **README_ProjectTwo.docx**: Full project documentation with screenshots

## Reflection Questions

### 1. How do you write programs that are maintainable, readable, and adaptable?

**The CRUD Python Module and Its Advantages**

In this project, I developed a CRUD Python module that handled all database interactions for the dashboard. This approach created a clear separation between the database logic (the model) and the dashboard interface (the view), following the MVC design pattern.

Writing maintainable code means thinking about the person who will read it later — including my future self. I followed industry best practices by:
- Using clear, descriptive variable names (like `animal_data` instead of `x`)
- Adding in-line comments to explain non-obvious logic
- Implementing exception handling to make the code fail gracefully
- Creating reusable functions rather than repeating code

The advantages of working this way were clear during Project Two. Instead of rewriting database queries for each dashboard callback, I simply imported the CRUD module and called methods like `crud.read(query)`. This made my dashboard code shorter and easier to debug. When I needed to fix a database issue, I only had to change code in one place — the CRUD module — rather than searching through the entire dashboard.

**Future Uses for This CRUD Module**

This CRUD module is adaptable to many other use cases. I could use it for:
- Any Python application that needs to connect to MongoDB
- A web application built with Flask or Django
- Data analysis projects that need to pull data from a NoSQL database
- A mobile application backend that requires database operations
- Automation scripts that update database records

The object-oriented design means I can extend it easily — I could add new methods, support different database collections, or connect to multiple databases without rewriting the core functionality.

---

### 2. How do you approach a problem as a computer scientist?

**My Approach to the Grazioso Salvare Project**

When Grazioso Salvare presented their requirements, I approached the problem systematically. First, I analyzed their needs: they wanted to identify dogs suitable for different types of rescue training. This required filtering data by breed, age, and other characteristics.

My process for this project was:
1. **Understand the data**: I explored the Austin Animal Center dataset to understand what information was available and how it was structured.
2. **Define the requirements**: I identified the three rescue types (Water, Mountain, Disaster) and the specific criteria for each.
3. **Build incrementally**: I started with a working database connection, then added CRUD operations, then the dashboard interface.
4. **Test continuously**: I verified each component worked before moving to the next.

**How This Project Differed from Previous Assignments**

Unlike many previous assignments that focused on isolated components, this project required building a full-stack application. I had to consider how the database, the Python module, and the web dashboard all worked together. This required thinking about:
- How data flows from the database to the user interface
- How user interactions trigger database queries
- How errors should be handled at each layer

**Future Approaches**

In the future, I would use the same systematic approach but might add a few enhancements:
- Create a detailed design document before coding to clarify requirements
- Write tests earlier to verify each component as I build it
- Use version control (Git) more consistently throughout development

---

### 3. What do computer scientists do, and why does it matter?

**The Role of Computer Scientists**

Computer scientists solve problems by creating technology solutions. We analyze needs, design systems, write code, and test solutions. But more importantly, we think critically about how technology can help people achieve their goals.

In this project, I helped Grazioso Salvare solve a real problem: how to efficiently identify dogs for rescue training. Before this application, staff likely had to manually search through records to find suitable dogs. My solution turns that process into a few clicks.

**How This Work Helps Companies Like Grazioso Salvare**

This project helps Grazioso Salvare work better in several ways:

| Benefit | How It Helps |
|---------|--------------|
| **Efficiency** | Staff can find suitable dogs in seconds instead of hours |
| **Accuracy** | The system applies the same criteria every time, reducing human error |
| **Visualization** | The map and chart help users see patterns and make informed decisions |
| **Scalability** | As the shelter adds more animals, the system handles it automatically |

Ultimately, this work matters because it saves time and helps rescue dogs find meaningful work saving lives. The technology I built supports the important mission of matching dogs with search-and-rescue training.

---

## Conclusion

This project demonstrates my ability to build a full-stack web application with database connectivity. It shows my understanding of object-oriented programming, MongoDB, and web development frameworks. More importantly, it represents my ability to take a client's needs and turn them into a working solution.

---

## Technologies Used
- **MongoDB**: NoSQL database for animal shelter data
- **PyMongo**: Python driver for MongoDB
- **Dash**: Web application framework
- **Dash Leaflet**: Interactive mapping
- **Plotly Express**: Data visualization
- **Python**: Programming language
- **Jupyter Notebook**: Development environment

## Contact
**Student:** Antonio Porter
**Course:** CS 340 - Client/Server Development
**Date:** June 25, 2026
