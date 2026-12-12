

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

General UML syntax:
```bash
visibility attributeName: DataType
```

Example
```bash 
- studentId: int
- name: String
- email: String
+ universityName: String
```

Interpretation:

* `- studentId: int` means studentId is private and stores an integer.
* `- name: String` means name is private and stores text.
* `+ universityName:` String means universityName is public.


**C. Methods / Operations**
Methods describe the actions a class can perform.

For example, a Student can:
- Register for a course.
- View examination results.
- Update personal information.

General Syntax:

```bash 
visibility methodName(parameterName: DataType): ReturnType
```


```bash 
+ registerCourse(courseId: int): boolean
+ calculateGPA(): double
- validateEmail(email: String): boolean
# updateProfile(): void
~ generateReport(): String
```

Interpretation:
- `registerCourse` accepts an integer and returns a boolean.
- `calculateGPA` returns a decimal number.
- `validateEmail` is private and can only be accessed within its defining class.


## Visibility symbols — extremely important
Visibility defines who can access an attribute or method.

These symbols must be implemented correctly in both your UML diagrams and PlantUML code.
Symbol	Visibility	Meaning
* `+` Public Accessible from any class
* `-` Private Accessible only within the defining class
* `#` Protected	Accessible within the class and its subclasses
* `~` Package Accessible within the same package

### Understanding each visibility level

#### 1. Public (+)

Accessible from anywhere.

Example:

```bash 
+ login(): boolean
```

A Student, Lecturer or Administrator can call this method if they have access to the object.

#### 2. Private (-)

Accessible only inside the class where it is declared.

Example:
```bash 
- password: String
- validatePassword(): boolean
```

Other classes cannot directly access the private password or validation method.

#### 3. Protected (#)

Accessible within the defining class and its subclasses.

Example:
```bash 
# employeeId: int
# calculateSalary(): double
```
An Employee subclass, such as Lecturer, can inherit and access protected members.

#### 4. Package (~)

Accessible to classes within the same package.

Example:

```bash 
~ departmentCode: String
~ generateInternalReport(): void
```


This is useful when organising classes into packages or modules.

### Practical Implementation of all four symbols

```bash 
@startuml

class Student
{
    ###Attributes
    + studentId: int
    - password:  String
    # email:     String
    ~ departmentCode: String

    ### Methods 
    + login(): boolean
    - validatePassword(): boolean
    # updateProfile(): void
    ~ generateReport(): String

}
@enduml
```

The visibility symbols must appear immediately before the attribute or method name.

Correct:

```bash 
+ studentId: int
- password: String
# calculateSalary(): double
~ generateReport(): void
```

Incorrect:

```bash 
studentId: int +
password: String private
calculateSalary(): double #
```

## Understanding data types in UML
Every attribute and method parameter can have a data type.

| Data type | Meaning | Example |
| --- | --- | --- |
| `int` | Whole number | `age: int` |
| `double` | Decimal number | `balance: double` |
| `float` | Decimal number | `price: float` |
| `String` | Text | `name: String` |
| `boolean` | True or false | `isActive: boolean` |
| `Date` | Date value | `registrationDate: Date` |
| `void` | No return value | `login(): void` |


Important distinction:

Attributes store information, while methods perform actions.

For example:
```bash 
- balance: double
+ deposit(amount: double): void
```

- balance is information stored in the object.
- deposit() is an operation performed on that information.


## Understanding class relationships

Relationships explain how different classes are connected.

This is one of the most important areas of Class UML.

There are five major relationship types you should understand.


### A. Association
An association represents a general relationship between two classes.

Example: A Student registers for a Course.


<img src=img/association.png alt='association relationship' width=500>


### B. Inheritance (Generalisation)
Inheritance means one class inherits attributes and methods from another class.

Example:
- Student is a general class.
- UndergraduateStudent is a specialised class.
- PostgraduateStudent is another specialised class.


<img src=img/inheritance.png alt='inheritance relationship' width=500>

**Interpretation**:
- `UndergraduateStudent` inherits from Student.
- `PostgraduateStuden`t inherits from Student.
- Both subclasses can use inherited accessible members.
- The hollow triangle points towards the parent class.

In programming, this is commonly implemented using extends.


### C. Composition
Composition represents a strong whole-part relationship.

The part depends on the whole for its lifecycle.

Example:

An Order contains OrderItems.

An OrderItem belongs to its Order. If the order is permanently deleted, its order items are also removed in this model.

<img src=img/composition.png alt='composition relationship' width=500>


## Multiplicity (Cardinality)
Multiplicity specifies how many instances of one class can be associated with another class.

This is frequently tested in UML examinations.
| Multiplicity | Meaning | Example |
| --- | --- | --- |
| `1` | Exactly one | One person has one passport |
| `0..1` | Zero or one | A student may have a locker |
| `*` | Zero or many | A customer has many orders |
| `0..*` | Zero or many | A lecturer teaches zero or many courses |
| `1..*` | One or many | An order has at least one item |
| `2..5` | Between two and five | A team has 2–5 members |



Read the multiplicities carefully:

- 1 beside Customer means each Order has exactly one Customer.
- 0..* beside Order means one Customer can place zero or many Orders.

**Exam tip**: Always read multiplicity from both directions. Do not assume that the number on the left describes the left class's participation without considering the opposite endpoint.




























