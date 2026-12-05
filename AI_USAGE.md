# AI Usage Reflection

## AI Tools Used

Throughout the development of PayPlan, I used OpenAI's ChatGPT as an AI-assisted programming tool. I used it to help brainstorm project ideas, plan the application, generate code, troubleshoot errors, develop automated tests, configure GitHub Actions, and draft project documentation.

Although ChatGPT generated substantial portions of the application's initial source code and test suite, I reviewed the generated code to understand its functionality and ensure it aligned with the goals of my project. Rather than simply copying the code and assuming it worked, I tested the application throughout development, identified issues, and implemented necessary corrections.

My responsibilities included selecting the project, reviewing and implementing the suggested code, testing its functionality, verifying calculations, troubleshooting errors, and managing the GitHub repository.

## Project Planning

I initially used ChatGPT to brainstorm potential applications that would relate to my personal interests and educational background. I selected a paycheck planning application because budgeting and saving money are relevant to my personal financial goals.

AI helped break the project into manageable development phases, which included:

- Core budgeting calculations
- Command-line interface
- JSON data storage
- Recurring bill management
- Savings goal projections
- Automated testing
- Continuous integration
- Documentation

This approach helped me maintain an organized development process and create a meaningful Git commit history rather than submitting the entire application in one commit.

## Where AI Was Helpful

### Code Development

ChatGPT helped generate Python functions for allocating paychecks, validating financial inputs, calculating recurring expenses, and projecting savings goals.

One useful suggestion was using Python's Decimal module rather than standard floating-point numbers for financial calculations. This helped improve monetary precision.

### Troubleshooting

AI helped me troubleshoot several issues during development, including virtual environment activation, Git Bash commands, Python indentation errors, and unexpected application behavior.

### Automated Testing

ChatGPT helped generate 28 automated tests covering financial calculations, invalid inputs, recurring bills, savings projections, JSON storage, and command-line behavior.

I ran the tests locally using pytest and verified that all 28 tests passed. I also configured GitHub Actions and confirmed that the automated testing workflow completed successfully.

## Problems and Limitations Encountered

### Development Environment Setup

At the beginning of the project, ChatGPT provided instructions for setting up the development environment using Windows PowerShell. These instructions resulted in an error because PowerShell restricted the execution of the virtual environment activation script.

However, my intention from the beginning was to use Git Bash as my development terminal. I clarified this preference to ChatGPT, which then provided the appropriate commands for creating and activating the virtual environment using Git Bash on Windows.

This experience demonstrated that AI can make incorrect assumptions about a user's preferred development environment. Providing clear instructions and correcting those assumptions is important when working with AI-assisted development tools.

### Delayed Input Validation

In the initial command-line interface, invalid financial inputs were not identified until after the application collected all of the required information.

During manual testing, I entered an invalid paycheck amount and noticed that the application continued asking for additional information before displaying an error.

Although the application did not crash, this was not ideal for the user experience. The implementation was updated to validate individual monetary inputs immediately.

### Python Indentation Error

While implementing recurring bill management, I encountered an IndentationError after inserting a new conditional statement into the existing code.

The problem was identified through the Python error message and corrected by properly indenting the conditional block.

This demonstrated the importance of reviewing code placement and formatting when integrating AI-generated snippets into an existing application.

### Duplicate Application Entry Points

One of the most significant problems occurred after implementing savings goal projections.

During manual testing, I discovered that selecting the exit option did not immediately close the application. Instead, I had to select the exit option three times.

Using the following Git Bash command:

```bash
grep -n 'main()' main.py
```

I identified three separate calls to the main() function. Duplicate application entry points had accumulated while integrating code changes.

I removed the duplicate calls and verified that the application exited after selecting the exit option once.

An automated regression test was then added to ensure that the application exits correctly and that this issue does not return.

This was an important example of why manually testing AI-assisted code is necessary, even when individual functions appear to work correctly.

## Verification of AI-Generated Code

I did not rely solely on AI's statements that the code should work. I reviewed the generated source code to understand how the different functions operated and how they interacted with other components of the application.

I verified functionality by running the application, entering test information, reviewing the calculated outputs, and testing invalid inputs.

I also used automated tests to verify expected behavior.

The final test suite contained 28 tests:

- 20 budgeting and financial logic tests
- 5 JSON storage tests
- 3 command-line interface tests

All 28 tests passed locally, and the GitHub Actions workflow completed successfully.

## What I Would Do Differently

If I were to complete a similar project again, I would write automated tests earlier in the development process rather than waiting until most application features were implemented.

I would also review the entire file after incorporating AI-generated code snippets to ensure that duplicate functions or application entry points are not introduced.

Additionally, I would specify my preferred development environment and terminal at the beginning of the project to prevent AI from making incorrect assumptions and reduce unnecessary troubleshooting.

## Overall Reflection

AI significantly accelerated the development of PayPlan by helping me structure the project, generate code, understand errors, and implement testing.

Although AI generated substantial portions of the source code, reviewing the code and understanding its functionality remained an important part of my development process.

The development process demonstrated that AI-generated code is not automatically correct or complete. Manual testing, code review, automated testing, and continuous integration were necessary to verify that the application worked as intended.

The most valuable lesson was that AI can serve as a useful development assistant, but the developer remains responsible for understanding, testing, and maintaining the final application.
