

# Understanding UML (Unified Modeling Language)

## What is UML?

UML stands for Unified Modeling Language.

It is a standard visual language used to represent, design and understand software systems before or during development.

Think of UML as an architectural blueprint for a software application.

- Just as an architect draws a house before construction, a software developer uses UML diagrams to understand how a system should work before writing code.

**Example**

Imagine building a university management system. It needs to:
- Register students. 
- Manage lecturers.
- Record examination results.
- Manage courses.
- Generate reports.

Instead of immediately writing coded, we can use UML to illustrate how these components interact.

## Why do we use UML?

UML helps developers and stakeholders to:
1. **Visualise** – See how a software system is structured.
2. **Understand** – Understand how different components interact.
3. **Design** – Plan a system before implementation.
4. **Communicate** – Provide a common language between developers, clients and designers.
5. **Document** – Maintain records of how a system works.


## Types of UML Diagrams 

UML Diagrams 

### Structural Diagrams 
Shows what the system looks like:

- Class Diagram - Classes, attributes, and relationships.
- Object Diagram - Instance of classes.
- Component Diagram - Software components.
- Package Diagram - Groups related elements.
- Deployment Diagrams - Hardware Diagrams. 

### Behavioural Diagrams
- Use Case Diagram - What users do with the system.
- Sequence Diagram - Interactions over time. 
- Communication Diagram - Interactions between objects.  
- Activity Diagram - Workflow and processes.
- State Machine Diagram - Changes in an object's state.


<img src=img/uml_diagrams.png alt='UML Diagrams' width=500>

**Note**

* Structural - What does the system look like?

* Behavioural - What does the system do?


## The Most Important UML Diagrams

### Use Case Diagrams

Behavioural diagram - what users do with the system. 

- Purpose: Shows what users (actors) can do in a system.

An actor is someone or something that interacts with the system.

Example:
* Customer 
* Administrator
* Payment gateway



<img src=img/use_case_diagram.png alt='Use Case Diagrams' width=500>

| Symbol | Meaning |
| --- | --- |
| Stick figure | Actor |
| Oval | Use case/function |
| Rectangle | System boundary |
| Solid line | Association |
| Dashed arrow with `<<include>>` | Mandatory reused behaviour |
| Dashed arrow with `<<extend>>` | Optional/conditional behaviour |


**Understanding include vs extend**

- `<<include>>`: A use case MUST perform another use case as part of its behaviour.

Example:

* Checkout include Calculate Total.

- `<<extend>>`: An additional behaviour happens only under certain conditions.

Example:

*  Apply Discount extends Checkout (only when a discount is available).


Remember: Include = compulsory; Extend = optional or conditional.  

### Class Diagram

Structural Diagram.  

**Purpose**: Shows the structure of a system, including classes, attributes, methods and relationships.

A class is a blueprint for creating objects.



<img src=img/class_diagram.png alt='Class Diagrams' width=500>


Example: A Student class can have:
- Attributes: name, registrationNumber, email.
- Methods: registerCourse(), viewResults().

**Structure of a class**

A UML class is represented by a rectangle divided into three sections:

It shows:
- Classes in the system.
- Attributes (data stored by each class).
- Methods/operations (what each class can do).
-  Relationships between classes.
- Visibility and access levels.
- Multiplicity (how many objects participate in a relationship). 

Think of a class diagram as a blueprint for a software application.

For example, in a university system, we might have:
* Students
* Lecturer
* Courses
* Department
* Examination 


Each class has its own attributes, methods and relationships

### Understanding the structure of a class

A UML class is represented by a rectangle divided into three compartments.

<img src=img/classs_diagram_implementataion.png alt='Class Diagrams Implementation' width=500>

**A. Class name**

The name identifies the entity being represented.

Examples:
- Student
- Employee
- Product
- BankAccount
- Order

Convention: Class names generally use `PascalCase`, meaning each word starts with a capital letter.

**B. Attributes**

Attributes describe the properties or data belonging to a class.

For example, a Student has:
- studentId
- name
- email
- registrationDate

Genr




























