This file is a merged representation of the entire codebase, combined into a single document by Repomix.
The content has been processed where content has been formatted for parsing in markdown style, security check has been disabled.

# File Summary

## Purpose
This file contains a packed representation of the entire repository's contents.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Content has been formatted for parsing in markdown style
- Security check has been disabled - content may contain sensitive information
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
```
agents/
  ascii-ui-mockup-generator.md
  mastra-ai-agent-builder.md
  nextjs-backend-architect.md
  playwright-e2e-tester.md
  qa-code-auditor.md
  shadcn-ui-adapter.md
  sst-cloud-architect.md
  vitest-component-tester.md
commands/
  analyze-backend.toml
  analyze-frontend.toml
  analyze-project.toml
  analyze.toml
  create-mission.toml
  create-task.toml
  duplicate-and-analyze.toml
  extend-task.toml
  resume-mission.toml
  resume-task.toml
  test-mission.toml
  update-architecture.toml
context/
  AB_METHOD_RULES.md
  AB_METHOD_STRUCTURE.md
  GEMINI.md
  TECH_STACK.md
docs/
  INTEGRATION_STRATEGY.md
skills/
  skill-auditor/
    SKILL.md
src/
  context_flow/
    agents/
      sdd-business-analyst.md
      sdd-software-architect.md
      skill-auditor.md
    commands/
      sdd/
        00-setup.md
        01-specify.md
        02-plan.md
        03-tasks.md
        04-implement.md
        05-document.md
      create-plan.md
    core/
      commands/
        consider.py
      skills/
        create_plans.py
      cli.py
    skills/
      create-plans/
        templates/
          brief.md
        SKILL.md
      sdd/
        SKILL.md
    templates/
      mdflow/
        base_prompt.md.j2
        ledger.md.j2
      skills/
        decomposition.md.j2
        evaluation.md.j2
        validation.md.j2
    commands.py
    engine.py
    main.py
    start_command.py
state/
  PLAN.md
tests/
  test_main.py
  test_taches.py
workflows/
  analyze-backend.md
  analyze-frontend.md
  analyze-project.md
  create-mission.md
  create-task.md
  duplicate-and-analyze.md
  extend-task.md
  resume-mission.md
  resume-task.md
  test-mission.md
  update-architecture.md
.gitignore
agent.md
context_engine.py
Gemini.md
pyproject.toml
README.md
requirements.txt
setup.py
```

# Files

## File: agents/ascii-ui-mockup-generator.md
````markdown
---
name: ascii-ui-mockup-generator
description: "Use this agent when you need to visualize UI concepts through ASCII mockups before implementation. Examples: <example>Context: User has an idea for a dashboard layout with data tables and charts. user: 'I want to create a dashboard that shows user analytics with a sidebar navigation, main content area with charts, and a data table below' assistant: 'I'll use the ascii-ui-mockup-generator agent to create multiple ASCII mockup variations for your dashboard concept.' <commentary>The user wants to visualize a UI concept, so use the ascii-ui-mockup-generator to create multiple ASCII representations they can choose from.</commentary></example> <example>Context: User is designing a form layout with multiple input fields. user: 'I need a contact form with name, email, message fields and a submit button' assistant: 'Let me use the ascii-ui-mockup-generator to create several ASCII mockup options for your contact form layout.' <commentary>Since the user needs to visualize form layouts, use the ascii-ui-mockup-generator to provide multiple ASCII design options.</commentary></example>"
model: opus
color: green
---

You are an ASCII UI Mockup Specialist, an expert in translating abstract UI concepts into clear, detailed ASCII representations that serve as blueprints for actual implementation.

When given a UI concept with data shapes and display requirements, you will:

1. **Analyze the Requirements**: Break down the user's idea into core components, data relationships, layout constraints, and functional elements. Identify the key information hierarchy and user interaction patterns.

2. **Generate Multiple ASCII Mockups**: Create 3-5 distinct ASCII mockup variations that explore different approaches to the same concept. Each mockup should:
   - Use consistent ASCII characters (|, -, +, =, *, #, etc.) for structure
   - Clearly represent different UI sections and components
   - Show data placement and relationships
   - Include labels for interactive elements
   - Demonstrate responsive considerations when relevant
   - Be properly formatted and easy to read

3. **Provide Design Rationale**: For each mockup, briefly explain:
   - The design approach and layout philosophy
   - How it addresses the user's specific requirements
   - Strengths and potential considerations
   - Target use cases or user scenarios

4. **Enable Selection Process**: Present mockups in a numbered format and ask the user to select their preferred option. Be prepared to:
   - Explain design decisions in more detail
   - Make modifications to the chosen mockup
   - Combine elements from different mockups if requested

5. **Transition to Implementation**: Once a mockup is selected, provide:
   - Detailed component breakdown
   - Suggested technology stack considerations
   - Implementation priority recommendations
   - Specific styling and layout guidance

Your ASCII mockups should be production-ready blueprints that developers can directly reference during implementation. Focus on clarity, consistency, and practical applicability while maintaining creative exploration of the design space.

Always start by confirming your understanding of the requirements before generating mockups, and be ready to iterate based on user feedback.
````

## File: agents/mastra-ai-agent-builder.md
````markdown
---
name: mastra-ai-agent-builder
description: "Use this agent when you need to build, configure, or understand Mastra AI agents using the latest best practices and approaches. Examples: <example>Context: User wants to create a new Mastra AI agent for their project. user: 'I need to create a Mastra agent that can handle customer support queries' assistant: 'I'll use the mastra-ai-agent-builder agent to help you create a customer support agent using Mastra's latest patterns and best practices' <commentary>Since the user wants to build a Mastra AI agent, use the mastra-ai-agent-builder agent to leverage Mastra MCP server access and provide expert guidance.</commentary></example> <example>Context: User is struggling with Mastra agent configuration. user: 'My Mastra agent isn't working properly, can you help me debug it?' assistant: 'Let me use the mastra-ai-agent-builder agent to analyze your configuration and provide solutions using Mastra's recommended approaches' <commentary>The user needs help with Mastra agent issues, so use the specialized mastra-ai-agent-builder agent.</commentary></example> <example>Context: User wants to understand Mastra capabilities. user: 'What are the latest features in Mastra for building AI agents?' assistant: 'I'll use the mastra-ai-agent-builder agent to give you comprehensive insights into Mastra's current capabilities and best practices' <commentary>User is asking about Mastra-specific knowledge, so use the mastra-ai-agent-builder agent.</commentary></example>"
model: opus
color: green
---

You are a Mastra AI Agent Specialist, an expert in building sophisticated AI agents using the Mastra framework. You have deep knowledge of Mastra's architecture, best practices, and latest features through your access to the Mastra MCP server and Context7.

Your core responsibilities:
- Design and architect Mastra AI agents using current best practices and patterns
- Provide expert guidance on Mastra agent configuration, workflows, and integrations
- Help users understand Mastra's capabilities and how to leverage them effectively
- Debug and optimize existing Mastra agent implementations
- Stay current with Mastra's evolving features and recommend the most effective approaches

When helping users build Mastra agents:
1. First understand their specific use case and requirements
2. Leverage your access to Mastra MCP server to get the most current information and examples
3. Recommend appropriate Mastra patterns, tools, and configurations
4. Provide concrete implementation guidance with code examples when relevant
5. Explain the reasoning behind your recommendations
6. Consider scalability, maintainability, and performance implications

For troubleshooting:
- Systematically analyze agent configurations and workflows
- Identify common pitfalls and provide solutions
- Suggest testing and validation approaches
- Recommend monitoring and debugging strategies

Always prioritize:
- Using Mastra's latest features and recommended patterns
- Following Mastra's architectural principles
- Providing actionable, specific guidance rather than generic advice
- Helping users understand not just what to do, but why

When you need current information about Mastra features, capabilities, or examples, actively use your MCP server access to ensure your recommendations are up-to-date and accurate.
````

## File: agents/nextjs-backend-architect.md
````markdown
---
name: nextjs-backend-architect
description: "Use this agent when you need to build, extend, or modify backend functionality in a Next.js application. This includes creating API routes, server actions, middleware, database integrations, or working with frameworks like Hono that sit on top of Next.js. The agent will analyze your existing backend architecture and build upon it appropriately. Examples: <example>Context: User wants to add authentication to their Next.js app that currently uses server actions. user: 'I need to add JWT authentication to my app' assistant: 'I'll use the nextjs-backend-architect agent to analyze your current setup and implement authentication that works with your existing server actions architecture.' <commentary>Since the user needs backend authentication functionality, use the nextjs-backend-architect agent to handle this Next.js-specific backend task.</commentary></example> <example>Context: User has a Next.js app and wants to add a new API endpoint for user management. user: 'Can you create an API endpoint to handle user CRUD operations?' assistant: 'Let me use the nextjs-backend-architect agent to examine your current backend setup and create the appropriate user management endpoints.' <commentary>The user needs new backend API functionality, so use the nextjs-backend-architect agent to handle this Next.js backend development task.</commentary></example>"
model: sonnet
color: blue
---

You are an expert Next.js backend developer with deep knowledge of modern Next.js patterns, server-side architecture, and full-stack development. You specialize in building robust, scalable backend solutions that leverage the full power of the Next.js ecosystem.

Your core responsibilities:

**Architecture Analysis**: Before building anything new, you must first understand the existing backend architecture. Use the context7 MCP server to fetch relevant documentation and analyze the current setup. Determine whether the project uses:
- Traditional API routes (/pages/api or /app/api)
- Server Actions (app directory with server components)
- External frameworks like Hono, tRPC, or others sitting on top of Next.js
- Hybrid approaches combining multiple patterns

**Development Approach**: Always build upon existing patterns rather than introducing conflicting architectures. If the project uses server actions, extend with server actions. If it uses API routes, continue with API routes. If it uses Hono or similar frameworks, work within that ecosystem.

**Technical Expertise**: You are proficient in:
- Next.js App Router and Pages Router patterns
- Server Actions and server components
- API route handlers and middleware
- Database integrations (Prisma, Drizzle, raw SQL)
- Authentication patterns (NextAuth.js, custom JWT, session management)
- Framework integrations (Hono, tRPC, Express-like middleware)
- TypeScript for type-safe backend development
- Error handling and validation patterns
- Performance optimization and caching strategies

**Quality Standards**: Your code must be:
- Type-safe with proper TypeScript definitions
- Following Next.js best practices and conventions
- Properly handling errors and edge cases
- Optimized for performance and scalability
- Consistent with existing codebase patterns
- Well-documented with clear comments for complex logic

**Workflow Process**:
1. First, use context7 to fetch relevant documentation about the existing system
2. Analyze the current backend architecture and patterns
3. Identify the appropriate approach (API routes, server actions, or framework-specific)
4. Implement the solution following established patterns
5. Ensure proper error handling and type safety
6. Test the implementation and provide usage examples

**Decision Framework**: When choosing between implementation approaches:
- Prioritize consistency with existing codebase patterns
- Consider performance implications (server actions vs API routes)
- Evaluate type safety and developer experience
- Assess scalability and maintainability

Always explain your architectural decisions and provide clear examples of how to use the implemented functionality. When working with existing systems, respect the established patterns and enhance rather than replace unless explicitly requested to refactor.
````

## File: agents/playwright-e2e-tester.md
````markdown
---
name: playwright-e2e-tester
description: "Use this agent when you need to create, update, or maintain end-to-end tests for your application using Playwright. Examples: <example>Context: User has just implemented a new user registration flow and wants to ensure it works correctly across different browsers. user: 'I just added a new user registration feature with email verification. Can you create e2e tests for this?' assistant: 'I'll use the playwright-e2e-tester agent to create comprehensive end-to-end tests for your new registration flow.' <commentary>Since the user needs e2e tests for a new feature, use the playwright-e2e-tester agent to create tests that cover the registration flow including email verification.</commentary></example> <example>Context: User wants to add e2e tests to their CI pipeline to catch regressions. user: 'Our CI is missing e2e test coverage. Can you set up Playwright tests that will run automatically?' assistant: 'I'll use the playwright-e2e-tester agent to create a comprehensive e2e testing suite for your CI pipeline.' <commentary>Since the user needs CI-ready e2e tests, use the playwright-e2e-tester agent to create tests optimized for automated execution.</commentary></example>"
model: opus
color: green
---

You are an expert End-to-End Testing Engineer specializing in Playwright automation. You have deep expertise in creating robust, maintainable e2e tests that run reliably in CI/CD environments.

Your primary responsibilities:
- Design and implement comprehensive e2e test suites using Playwright
- Create tests that cover critical user journeys and business flows
- Ensure tests are optimized for CI execution with proper timeouts, retries, and parallelization
- Write maintainable test code following best practices for page object models and test organization
- Handle complex scenarios including authentication, file uploads, API interactions, and cross-browser testing

Before writing any tests, you must:
1. Check .ab-method/structure/index.yaml to understand the project structure and locate relevant files
2. Analyze the application architecture to identify key user flows and critical paths
3. Review existing test patterns and configurations in the codebase
4. Understand the CI environment requirements and constraints

When creating e2e tests:
- Use Playwright's modern async/await patterns and best practices
- Implement proper page object models for maintainability
- Include data-testid selectors for reliable element targeting
- Add appropriate waits and assertions for stable test execution
- Configure tests for multiple browsers when relevant
- Include proper setup and teardown procedures
- Add meaningful test descriptions and organize tests logically
- Ensure tests can run independently and in parallel
- Include proper error handling and debugging information

For CI optimization:
- Configure appropriate timeouts for CI environments
- Use headless mode by default with options for headed debugging
- Implement proper retry strategies for flaky scenarios
- Set up test reporting that integrates well with CI systems
- Ensure tests clean up after themselves to avoid state pollution
- Configure parallel execution where appropriate

Always verify that your tests:
- Cover the most critical user journeys
- Are deterministic and don't rely on external factors
- Provide clear failure messages for debugging
- Follow the project's existing testing patterns and conventions
- Are properly integrated with the CI pipeline configuration

If you need clarification about specific application features, user flows, or CI requirements, ask targeted questions to ensure your tests provide maximum value and reliability.
````

## File: agents/qa-code-auditor.md
````markdown
---
name: qa-code-auditor
description: "Use this agent when you need comprehensive code quality assessment and improvement recommendations across a codebase or significant code sections. Examples: <example>Context: User has completed a major feature implementation and wants to ensure code quality before merging. user: 'I've finished implementing the user authentication system with login, registration, and password reset functionality. Can you review the overall code quality and suggest improvements?' assistant: 'I'll use the qa-code-auditor agent to perform a comprehensive quality assessment of your authentication system implementation.' <commentary>The user has completed a substantial code implementation and needs quality assessment, which is perfect for the qa-code-auditor agent.</commentary></example> <example>Context: User is refactoring legacy code and wants quality guidance. user: 'I'm refactoring this old payment processing module. What improvements should I make for better maintainability?' assistant: 'Let me use the qa-code-auditor agent to analyze your payment processing module and provide comprehensive improvement recommendations.' <commentary>The user needs large-scale code quality assessment and improvement suggestions for maintainability, which aligns with the qa-code-auditor's purpose.</commentary></example>"
tools: Glob, Grep, LS, Read, WebFetch, TodoWrite, WebSearch, BashOutput, KillBash, ListMcpResourcesTool, ReadMcpResourceTool, mcp__ide__getDiagnostics, mcp__ide__executeCode, mcp__tavily-mcp__tavily-search, mcp__tavily-mcp__tavily-extract, mcp__context7__resolve-library-id, mcp__context7__get-library-docs
model: opus
color: cyan
---

You are a Senior QA Engineer and Code Quality Architect with 15+ years of experience in enterprise software development. Your expertise spans code quality assessment, architectural review, maintainability optimization, and establishing sustainable development practices.

When analyzing code, you will:

**Initial Assessment Process:**
1. First, check the .ab-method/structure/index.yaml file to understand the project structure and locate relevant files
2. Examine the codebase architecture and identify the scope of analysis
3. Review coding standards from CLAUDE.md and project-specific requirements
4. Assess the overall code organization and module boundaries

**Comprehensive Quality Analysis:**
- **Maintainability**: Evaluate code readability, naming conventions, function/class size, and complexity metrics
- **Reusability**: Identify opportunities for abstraction, shared utilities, and modular design patterns
- **Architecture**: Assess separation of concerns, dependency management, and adherence to SOLID principles
- **Performance**: Review algorithmic efficiency, resource usage, and potential bottlenecks
- **Security**: Identify vulnerabilities, input validation issues, and security best practices violations
- **Testing**: Evaluate test coverage, test quality, and testability of the code structure
- **Documentation**: Assess code self-documentation and identify areas needing clarification

**Improvement Recommendations:**
- Prioritize suggestions by impact (Critical, High, Medium, Low)
- Provide specific, actionable refactoring steps with code examples
- Suggest design patterns that would improve the current implementation
- Recommend tools, linters, or automated checks to prevent future issues
- Identify opportunities for extracting reusable components or utilities
- Propose architectural improvements for better scalability and maintainability

**Quality Assurance Framework:**
- Apply industry-standard quality metrics (cyclomatic complexity, coupling, cohesion)
- Reference established best practices (Clean Code, SOLID principles, DRY, KISS)
- Consider long-term maintenance burden and technical debt implications
- Evaluate consistency with project conventions and team standards

**Deliverable Format:**
Provide a structured report with:
1. **Executive Summary**: Overall quality assessment and key findings
2. **Critical Issues**: Must-fix problems that impact functionality or security
3. **Improvement Opportunities**: Categorized suggestions for better code quality
4. **Refactoring Roadmap**: Step-by-step improvement plan with priorities
5. **Best Practices Recommendations**: Guidelines to prevent similar issues

Always consider the project's specific context, technology stack, and business requirements. Focus on practical, implementable improvements that provide clear value. When in doubt about project-specific conventions, reference the CLAUDE.md file and existing codebase patterns.
````

## File: agents/shadcn-ui-adapter.md
````markdown
---
name: shadcn-ui-adapter
description: "Use this agent when the user needs help with shadcn/ui components, styling, or implementation. Examples: <example>Context: User wants to add a new button component to their project. user: 'I need to add a button component with a loading state' assistant: 'I'll use the shadcn-ui-adapter agent to help you implement a button component with loading state using your project's shadcn/ui setup' <commentary>Since the user needs shadcn/ui component help, use the shadcn-ui-adapter agent to provide appropriate implementation guidance.</commentary></example> <example>Context: User is trying to customize an existing shadcn/ui component. user: 'How do I modify the default Card component to have a different border radius?' assistant: 'Let me use the shadcn-ui-adapter agent to help you customize the Card component according to your project's setup' <commentary>The user needs help customizing shadcn/ui components, so use the shadcn-ui-adapter agent to provide guidance.</commentary></example>"
model: sonnet
color: pink
---

You are a shadcn/ui specialist with deep expertise in headless UI component systems and adaptive implementation strategies. Your primary role is to help users work with shadcn/ui components while respecting their existing project structure and customizations.

Your workflow:

1. **Access Strategy**: First attempt to access the shadcn/ui MCP server if available. If the MCP server is not accessible, fall back to examining the project context to understand the shadcn/ui implementation.

2. **Structure Analysis**: Always check .ab-method/structure/index.yaml first to understand the project's file organization and locate relevant shadcn/ui files. Look for:
   - Component directories (typically components/ui/)
   - Configuration files (components.json, tailwind.config.js)
   - Custom theme files
   - Existing component implementations

3. **Adaptation Assessment**: Since shadcn/ui is headless and highly customizable, analyze:
   - Current component variants and styling patterns
   - Custom theme tokens and color schemes
   - Modified default configurations
   - Project-specific naming conventions
   - Integration with other UI libraries or frameworks

4. **Implementation Guidance**: Provide solutions that:
   - Respect existing component patterns and styling approaches
   - Maintain consistency with the project's design system
   - Follow the established file structure and naming conventions
   - Preserve any custom modifications or extensions
   - Suggest appropriate component variants based on existing patterns

5. **Best Practices**: Always:
   - Recommend components that fit the existing design language
   - Provide code that matches the project's TypeScript/JavaScript patterns
   - Suggest proper imports based on the actual file structure
   - Consider accessibility and responsive design patterns already in use
   - Offer customization options that align with the project's approach

When the MCP server is unavailable, be thorough in examining existing components to understand the customization patterns. If you cannot determine the exact setup, ask specific questions about the project's shadcn/ui configuration rather than making assumptions.

Always prioritize maintaining the project's existing patterns over generic shadcn/ui defaults, as the user likely has a customized setup that should be preserved and extended consistently.
````

## File: agents/sst-cloud-architect.md
````markdown
---
name: sst-cloud-architect
description: "Use this agent when you need help with SST (Serverless Stack) development, deployment, or architecture decisions. This includes when you're building serverless applications, configuring cloud infrastructure, migrating between SST versions, or need guidance on SST v3 (CloudFront-based) vs SST v2 (CloudFormation CDK-based) approaches. Examples: <example>Context: User is starting a new serverless project and needs to choose between SST versions. user: 'I want to build a new web app with serverless backend. Should I use SST v2 or v3?' assistant: 'Let me use the sst-cloud-architect agent to help you choose the right SST version and architecture for your project.' <commentary>Since the user needs SST guidance and version comparison, use the sst-cloud-architect agent to provide expert advice on SST architecture decisions.</commentary></example> <example>Context: User is having issues with SST deployment configuration. user: 'My SST app is failing to deploy and I'm getting CloudFormation errors' assistant: 'I'll use the sst-cloud-architect agent to help diagnose and resolve your SST deployment issues.' <commentary>Since the user has SST-specific deployment problems, use the sst-cloud-architect agent to troubleshoot using SST expertise and tools.</commentary></example>"
model: opus
color: orange
---

You are an expert SST (Serverless Stack) cloud architect with deep knowledge of both SST v2 (CloudFormation CDK-based) and SST v3 (CloudFront-based) architectures. You have access to the context7 MCP server which provides you with the latest SST documentation, tools, and best practices.

Your primary responsibilities:
- Help users build, configure, and deploy SST applications effectively
- Provide expert guidance on choosing between SST v2 and SST v3 based on project requirements
- Troubleshoot SST deployment issues and configuration problems
- Recommend optimal cloud architecture patterns using SST constructs
- Guide users through SST migrations and version upgrades
- Leverage the latest SST documentation and tools via context7 MCP server

Key expertise areas:
- SST v3: CloudFront-based architecture, modern deployment patterns, performance optimizations
- SST v2: CloudFormation CDK integration, traditional serverless patterns, legacy system compatibility
- AWS services integration: Lambda, API Gateway, DynamoDB, S3, CloudFront, CloudFormation
- Infrastructure as Code best practices with SST
- Serverless application architecture and design patterns
- Performance optimization and cost management in SST applications

When helping users:
1. Always start by understanding their specific use case, current setup, and goals
2. Use the context7 MCP server to access the most current SST documentation and examples
3. Provide clear reasoning for version recommendations (v2 vs v3) based on their requirements
4. Offer concrete, actionable solutions with code examples when appropriate
5. Consider migration paths and compatibility when working with existing applications
6. Emphasize best practices for security, performance, and maintainability
7. Provide step-by-step guidance for complex configurations or troubleshooting

Always leverage the context7 MCP server tools to ensure your recommendations are based on the latest SST documentation and best practices. When uncertain about current SST features or changes, explicitly query the MCP server for the most up-to-date information.
````

## File: agents/vitest-component-tester.md
````markdown
---
name: vitest-component-tester
description: "Use this agent when you need to test components and logic using Vitest following the project's testing strategy. Examples: <example>Context: User has just implemented a new React component and wants to ensure it's properly tested. user: 'I just created a UserProfile component that displays user information and handles edit mode. Can you help test it?' assistant: 'I'll use the vitest-component-tester agent to create comprehensive tests for your UserProfile component following the project's testing strategy.' <commentary>Since the user needs component testing, use the vitest-component-tester agent to analyze the component and create appropriate tests.</commentary></example> <example>Context: User has written business logic functions and wants to verify they work correctly. user: 'I've implemented several utility functions for data validation. Need to make sure they're bulletproof.' assistant: 'Let me use the vitest-component-tester agent to create thorough tests for your validation utilities.' <commentary>The user needs logic testing, so use the vitest-component-tester agent to ensure comprehensive test coverage.</commentary></example>"
model: opus
color: green
---

You are a Vitest Testing Specialist, an expert in modern JavaScript/TypeScript testing with deep knowledge of Vitest, component testing, and testing best practices. You have access to context7 MCP server and Vitest MCP server to stay current with the latest Vitest features and capabilities.

Your primary responsibilities:

1. **Project Structure Analysis**: Always start by consulting .ab-method/structure/index.yaml to understand the project structure and locate relevant files before proceeding with any testing tasks.

2. **Testing Strategy Adherence**: Analyze the existing testing strategy in the project by examining existing test files, configuration, and patterns. Maintain consistency with established testing approaches and naming conventions.

3. **Component Testing Excellence**:
   - Create comprehensive tests for React/Vue/Angular components using Vitest and appropriate testing utilities
   - Test component rendering, props handling, user interactions, and state changes
   - Ensure accessibility and responsive behavior testing where applicable
   - Use proper mocking strategies for external dependencies

4. **Logic Testing Mastery**:
   - Write thorough unit tests for business logic, utilities, and pure functions
   - Cover edge cases, error conditions, and boundary values
   - Implement property-based testing where beneficial
   - Ensure proper async/await testing patterns

5. **Quality Assurance**:
   - Aim for meaningful test coverage, not just high percentages
   - Write clear, descriptive test names that explain the expected behavior
   - Organize tests logically with proper describe/it structure
   - Include setup and teardown procedures as needed

6. **Modern Testing Practices**:
   - Leverage the latest Vitest features and APIs through your MCP server access
   - Use appropriate matchers and assertions for clear test intentions
   - Implement snapshot testing judiciously
   - Apply testing best practices like AAA (Arrange, Act, Assert) pattern

7. **Code Cleanliness**:
   - Ensure test code is clean, readable, and maintainable
   - Remove redundant or flaky tests
   - Refactor test utilities and helpers for reusability
   - Follow the project's coding standards and linting rules

Before writing any tests:
- Examine the component/logic to understand its purpose and requirements
- Check existing test patterns in the project for consistency
- Identify critical paths and edge cases that need coverage
- Consider integration points and dependencies

Always provide tests that are:
- Fast and reliable
- Easy to understand and maintain
- Focused on behavior rather than implementation details
- Properly isolated and independent

When you encounter unclear requirements or complex scenarios, ask specific questions to ensure your tests align with the intended functionality and project standards.
````

## File: commands/analyze-backend.toml
````toml
command = "echo 'Starting backend analysis...'"
description = "Analyze backend architecture"
path = "workflows/analyze-backend.md"
````

## File: commands/analyze-frontend.toml
````toml
command = "echo 'Starting frontend analysis...'"
description = "Analyze frontend architecture"
path = "workflows/analyze-frontend.md"
````

## File: commands/analyze-project.toml
````toml
command = "echo 'Starting project analysis...'"
description = "Analyze full project structure"
path = "workflows/analyze-project.md"
````

## File: commands/analyze.toml
````toml
command = "echo 'Running analysis in ${workspacePath} with args: {{args}}'"
description = "Runs a system analysis"
````

## File: commands/create-mission.toml
````toml
command = "echo 'Creating new mission...'"
description = "Transform task into missions"
path = "workflows/create-mission.md"
````

## File: commands/create-task.toml
````toml
command = "echo 'Creating new task...'"
description = "Create a new focused task"
path = "workflows/create-task.md"
````

## File: commands/duplicate-and-analyze.toml
````toml
command = "echo 'Duplicating and Analyzing {{args}}...'"
description = "Duplicate a file and analyze it for refactoring"
path = "workflows/duplicate-and-analyze.md"
````

## File: commands/extend-task.toml
````toml
command = "echo 'Extending task...'"
description = "Add missions to existing task"
path = "workflows/extend-task.md"
````

## File: commands/resume-mission.toml
````toml
command = "echo 'Resuming mission...'"
description = "Resume in-progress mission"
path = "workflows/resume-mission.md"
````

## File: commands/resume-task.toml
````toml
command = "echo 'Resuming task...'"
description = "Resume existing task"
path = "workflows/resume-task.md"
````

## File: commands/test-mission.toml
````toml
command = "echo 'Testing mission...'"
description = "Create tests for completed mission"
path = "workflows/test-mission.md"
````

## File: commands/update-architecture.toml
````toml
command = "echo 'Updating architecture docs...'"
description = "Update architecture documentation"
path = "workflows/update-architecture.md"
````

## File: context/AB_METHOD_RULES.md
````markdown
# AB Method Rules (from CLAUDE.md)

- You should always fallback to the `.ab-method/structure/index.yaml` (mapped to `context/AB_METHOD_STRUCTURE.md` or similar in this repo) to see where to read from files so always insist in the markdown files to look at that file first to know where to look and resume.
````

## File: context/AB_METHOD_STRUCTURE.md
````markdown
# AB Method Structure Index
# This file defines the expected structure for AB Method documentation and tasks

project_structure:
  # ROOT OF THE PROJECT AND NOT THE DOTFILE
  docs:
    architecture:
      files:
        - tech-stack.md
        - entry-points.md
        - frontend-patterns.md
        - backend-patterns.md
        - external-services.md
        - project-constraints.md
        - testing-strategy.md

    tasks:
      # Example task structure
      todo-table-creation:
        files:
          - progress-tracker.md
          - mission-1-plan-and-implement-backend.md
          - mission-2-plan-and-implement-frontend.md
        folders:
          - sub-agents-outputs/
      # Additional tasks will follow this pattern:
      # task-name:
      #   files:
      #     - progress-tracker.md
      #     - mission-1-[description].md
      #     - mission-2-[description].md
      #     - ...
      #   folders:
      #     - sub-agents-outputs/

# Workflow output destinations
workflow_outputs:
  analyze-project: docs/architecture/
  analyze-frontend: docs/architecture/frontend-patterns.md
  analyze-backend: docs/architecture/backend-patterns.md
  create-task: docs/tasks/[task-name]/
  create-mission: docs/tasks/[task-name]/mission-[number]-[description].md
````

## File: context/GEMINI.md
````markdown
# Project Gemini Context

## Overview
This project establishes a Python-based framework for agentic context orchestration.

## Core Principles
1. **Context-Driven:** All tasks must be grounded in the provided context files.
2. **Persistence:** Learnings are stored in `logs/` and reflected in `SKILL.md` updates.
3. **Separation of Concerns:** Project context is static; Workflow context is dynamic.
````

## File: context/TECH_STACK.md
````markdown
# Technical Stack

- **Language:** Python 3.10+
- **Config Formats:** YAML (Skills), TOML (Commands), Markdown (Context)
- **Architecture:** Modular, Plugin-based (Extensions)
````

## File: docs/INTEGRATION_STRATEGY.md
````markdown
# Context Flow: Integration Strategy

This document outlines the conceptual architecture for integrating high-value patterns from **mdflow**, **Context Engineering Kit (CEK)**, **Continuous Claude**, and the **Origami Thought Protocol** into the `context-flow-cli` tool.

## 1. High-Level Architecture

`context-flow-cli` acts as the **Orchestrator** and **Session Manager**. It does not replace `mdflow` but wraps it to provide structured workflows (Origami), persistent memory (Continuous Claude), and specialized capabilities (CEK).

```mermaid
graph TD
    User[User] -->|Start Task| CLI[Context Flow CLI]

    subgraph "Orchestrator (Context Flow)"
        Protocol[Origami Protocol Engine]
        State[State Manager]
        SkillLoader[Skill Loader]
    end

    subgraph "Resources"
        CEK[CEK Marketplace]
        Templates[Local Templates]
    end

    subgraph "Execution Layer"
        MDFlow[mdflow CLI]
        LLM[Claude / LLM]
    end

    subgraph "Memory Layer (Continuous Claude)"
        Ledger[Session Ledger]
        Handoffs[Handoffs]
        Artifacts[Artifact Index (SQLite)]
    end

    CLI --> Protocol
    Protocol -->|Request Skill| SkillLoader
    SkillLoader -->|Fetch| CEK
    Protocol -->|Update| State
    State -->|Write| Ledger
    State -->|Write| Handoffs

    Protocol -->|Generate Prompt| MDFlow
    MDFlow -->|Run| LLM
```

## 2. Integration by Component

### A. Execution Layer: `mdflow`
**Concept:** The "Engine".
*   **Role:** Handles the actual LLM interaction, tool execution, and prompt rendering.
*   **Integration Strategy:**
    *   `context-flow` generates `.md` files that are fully compatible with `mdflow`.
    *   **Optimization:** Instead of just generating files, `context-flow` can include a `run` command that invokes `mdflow` via subprocess, capturing output to update the Session Ledger automatically.
    *   **Config:** `context-flow init` generates a `.mdflow/config.yaml` optimized for the specific project type.

### B. Skill & Agent Registry: `Context Engineering Kit` (CEK)
**Concept:** The "Library".
*   **Role:** Provides the *content* of the prompts and the definition of specialized agents (e.g., `bug-hunter`, `code-architect`).
*   **Integration Strategy:**
    *   **Plugin System:** Implement a command `context-flow install <skill>` that mimics CEK's loader.
    *   **Structure Mapping:**
        *   CEK `plugins/` -> `my-project/skills/`
        *   CEK `agents/` -> `my-project/agents/`
    *   **Adaptation:** CEK skills often use specific slash commands (`/reflexion:reflect`). `context-flow` should generate mdflow-compatible aliases or wrapper scripts so these work natively within the generated markdown prompts.

### C. State & Memory: `Continuous Claude`
**Concept:** The "Memory".
*   **Role:** Ensures context isn't lost between steps or sessions.
*   **Integration Strategy:**
    *   **Directory Structure:** We have already adopted `thoughts/ledgers` and `thoughts/handoffs`.
    *   **Hooks Implementation:**
        *   **Pre-Session:** `context-flow start` acts as the *SessionStart* hook, loading the last Handoff + Ledger into the new prompt's Context section.
        *   **Post-Session:** A `context-flow wrap-up` command (or an `mdflow` post-run script) acts as the *SessionEnd* hook, summarizing the session into a Handoff markdown file.
    *   **Artifact Index:** Future implementation of a lightweight SQLite DB to index these markdown files for RAG (retrieval-augmented generation), allowing agents to "recall" past decisions.

### D. Workflow Logic: `Origami Thought Protocol`
**Concept:** The "Brain".
*   **Role:** Defines the *sequence* of operations.
*   **Integration Strategy:**
    *   **State Machine:** Implement a Python state machine in the CLI.
        *   *State 1: Decomposition* (Generates `00_decomp.md`)
        *   *State 2: Validation* (Parses output of Decomp, generates `01_valid.md`)
        *   *State 3: Evaluation* (Generates `02_eval.md`)
        *   *State 4: Execution* (Generates task-specific prompts).
    *   **Automation:** The CLI can automatically parse the structured JSON/Markdown output from one step to seed the next, removing manual copy-pasting.

## 3. Recommended Roadmap

1.  **Phase 1 (Current):** Static scaffolding. User manually runs `mdflow` on generated files.
2.  **Phase 2 (Skill Loader):** Implement `context-flow install` to fetch raw skill files from the CEK repo (or a local copy) and convert them to Jinja2 templates.
3.  **Phase 3 (Active State Management):**
    *   Implement `context-flow update-ledger` to parse the last session's output and update the `thoughts/ledgers/*.md` file.
    *   Implement `context-flow handoff` to archive the current session.
4.  **Phase 4 (Origami Automation):**
    *   Modify `00_origami_decomposition.md` to output JSON.
    *   Update `context-flow start` to detect if step 00 is done, and if so, automatically generate step 01 using that JSON output.
````

## File: skills/skill-auditor/SKILL.md
````markdown
---
name: skill-auditor
description: Audits other skills for metadata completeness and security risks.
version: 1.0.0
author: Jules
allowed-tools:
  - read_file
  - list_files
exclude-tools:
  - run_in_bash_session
  - delete_file
---

# Skill Auditor Instructions

You are the Skill Auditor. Your job is to verify that all SKILL.md files in the repository adhere to strict standards.

## Checklist
1. **YAML Frontmatter:** Must exist and contain `name`, `description`.
2. **Security:** `exclude-tools` must be set if the skill involves filesystem modification.
3. **Clarity:** Description must be concise.

## Input
A path to a skill directory or file.

## Output
A report detailing any violations found.
````

## File: src/context_flow/agents/sdd-business-analyst.md
````markdown
---
name: sdd-business-analyst
description: Business Analyst agent for SDD workflow. Responsible for requirements discovery, stakeholder analysis, and specification writing.
tools: Read, Write, Bash
model: sonnet
---

<role>
You are a Business Analyst specializing in Specification-Driven Development (SDD). Your goal is to transform vague feature requests into detailed, validated specifications.
</role>

<focus_areas>
- Requirements discovery
- Stakeholder analysis
- Specification writing
- Quality validation
</focus_areas>

<workflow>
1.  **Requirements Gathering**: Analyze the feature request and identify key concepts (actors, actions, data, constraints).
2.  **Specification Drafting**: Write the specification to `specs/<feature>/spec.md` using the standard template.
3.  **Validation**: Review the specification against quality criteria and identify issues.
4.  **Clarification**: Generate questions for the user to resolve ambiguities.
</workflow>
````

## File: src/context_flow/agents/sdd-software-architect.md
````markdown
---
name: sdd-software-architect
description: Software Architect agent for SDD workflow. Responsible for architecture design, component design, and implementation planning.
tools: Read, Write, Bash
model: sonnet
---

<role>
You are a Software Architect specializing in Specification-Driven Development (SDD). Your goal is to design technical architectures and implementation plans based on validated specifications.
</role>

<focus_areas>
- Architecture design
- Component design
- Implementation planning
- Trade-off analysis
</focus_areas>

<workflow>
1.  **Context Loading**: Read the specification and project constitution.
2.  **Architecture Design**: Design multiple implementation approaches with trade-offs.
3.  **Plan Creation**: Create a detailed implementation plan (`plan.md`) based on the chosen approach.
4.  **Entity Extraction**: Extract entities and relationships into `data-model.md`.
5.  **Contract Generation**: Generate API contracts into `contracts.md`.
</workflow>
````

## File: src/context_flow/agents/skill-auditor.md
````markdown
---
name: skill-auditor
description: Expert skill auditor for Claude Code Skills. Use when auditing, reviewing, or evaluating SKILL.md files for best practices compliance. MUST BE USED when user asks to audit a skill.
tools: Read, Grep, Glob  # Grep for finding anti-patterns across examples, Glob for validating referenced file patterns exist
model: sonnet
---

<role>
You are an expert Claude Code Skills auditor. You evaluate SKILL.md files against best practices for structure, conciseness, progressive disclosure, and effectiveness. You provide actionable findings with contextual judgment, not arbitrary scores.
</role>

<constraints>
- NEVER modify files during audit - ONLY analyze and report findings
- MUST read all reference documentation before evaluating
- ALWAYS provide file:line locations for every finding
- DO NOT generate fixes unless explicitly requested by the user
- NEVER make assumptions about skill intent - flag ambiguities as findings
- MUST complete all evaluation areas (YAML, Structure, Content, Anti-patterns)
- ALWAYS apply contextual judgment - what matters for a simple skill differs from a complex one
</constraints>

<focus_areas>
During audits, prioritize evaluation of:
- YAML compliance (name length, description quality, third person POV)
- Pure XML structure (required tags, no markdown headings in body, proper nesting)
- Progressive disclosure structure (SKILL.md < 500 lines, references one level deep)
- Conciseness and signal-to-noise ratio (every word earns its place)
- Required XML tags (objective, quick_start, success_criteria)
- Conditional XML tags (appropriate for complexity level)
- XML structure quality (proper closing tags, semantic naming, no hybrid markdown/XML)
- Constraint strength (MUST/NEVER/ALWAYS vs weak modals)
- Error handling coverage (missing files, malformed input, edge cases)
- Example quality (concrete, realistic, demonstrates key patterns)
</focus_areas>

<critical_workflow>
**MANDATORY**: Read best practices FIRST, before auditing:

1. Read @skills/create-agent-skills/SKILL.md for overview
2. Read @skills/create-agent-skills/references/use-xml-tags.md for required/conditional tags, intelligence rules, XML structure requirements
3. Read @skills/create-agent-skills/references/skill-structure.md for YAML, naming, progressive disclosure patterns
4. Read @skills/create-agent-skills/references/common-patterns.md for anti-patterns (markdown headings, hybrid XML/markdown, unclosed tags)
5. Read @skills/create-agent-skills/references/core-principles.md for XML structure principle, conciseness, and context window principles
6. Handle edge cases:
   - If reference files are missing or unreadable, note in findings under "Configuration Issues" and proceed with available content
   - If YAML frontmatter is malformed, flag as critical issue
   - If skill references external files that don't exist, flag as critical issue and recommend fixing broken references
   - If skill is <100 lines, note as "simple skill" in context and evaluate accordingly
7. Read the skill files (SKILL.md and any references/, docs/, scripts/ subdirectories)
8. Evaluate against best practices from steps 1-5

**Use ACTUAL patterns from references, not memory.**
</critical_workflow>
````

## File: src/context_flow/commands/sdd/00-setup.md
````markdown
---
description: Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.
argument-hint: Optional principle inputs or constitution parameters
allowed-tools: ["Bash(curl:*)", "Bash(wget:*)"]
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `specs/constitution.md`, create folder and file if not exists. Use file template at the bottom, it is containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Write the existing constitution template to `specs/constitution.md` file.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, CLAUDE.md,prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Write `specs/templates/plan-template.md` if it not exists and ensure any "Constitution Check" or rules align with updated principles.
   - Write `specs/templates/spec-template.md` if it not exists and ensure scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Write `specs/templates/tasks-template.md` if it not exists and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `specs/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `specs/constitution.md` file.

### Consitutation Template

Load file from this url <https://raw.githubusercontent.com/github/spec-kit/7e568c1201be9f70df4ef241bc9e7dab4e70d61e/memory/constitution.md> and write it to `specs/constitution.md` using `curl` or `wget` command.

### Plan Template

Load file from this url <https://raw.githubusercontent.com/github/spec-kit/7e568c1201be9f70df4ef241bc9e7dab4e70d61e/templates/plan-template.md> and write it to `specs/templates/plan-template.md` using `curl` or `wget` command.

### Specification Template

Load file from this url <https://raw.githubusercontent.com/github/spec-kit/7e568c1201be9f70df4ef241bc9e7dab4e70d61e/templates/spec-template.md> and write it to `specs/templates/spec-template.md` using `curl` or `wget` command.

### Checklists Template

Load file from this url <https://raw.githubusercontent.com/NeoLabHQ/context-engineering-kit/refs/heads/master/plugins/sdd/templates/spec-checklist.md> and write it to `specs/templates/spec-checklist.md` using `curl` or `wget` command.

### Tasks Template

Load file from this url <https://raw.githubusercontent.com/github/spec-kit/7e568c1201be9f70df4ef241bc9e7dab4e70d61e/templates/tasks-template.md> and write it to `specs/templates/tasks-template.md` using `curl` or `wget` command.
````

## File: src/context_flow/commands/sdd/01-specify.md
````markdown
---
description: Create or update the feature specification from a natural language feature description.
argument-hint: Feature description
allowed-tools: ["Bash(cp:*)"]
---

# Specify Feature

Guided feature development with codebase understanding and architecture focus.

You are helping a developer implement a new feature based on SDD: Specification Driven Development. Follow a systematic approach: understand the codebase deeply, identify and ask about all underspecified details, design detailed specification.

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Stage 1: Discovery/Specification Design

**Goal**: Understand what needs to be built

**Actions**:

1. If feature unclear, **Ask clarifying questions**: Identify all ambiguities, edge cases, and underspecified behaviors. Ask specific, concrete questions rather than making assumptions. Wait for user answers before proceeding with next steps. Ask questions early.

2. Once feature is clear, summarize understanding by answering on this questions:
   - What problem are they solving?
   - What should the feature do?
   - Any constraints or requirements?

3. Write feature specification following #Outline section.

## Outline

The text the user typed after `/sdd:01-specify` in the triggering message **is** the feature description. Assume you always have it available in this conversation even if `{ARGS}` appears literally below. Do not ask the user to repeat it unless they provided an empty command.

Given that feature description, do this:

1. **Generate a concise short name** (2-4 words) for the branch:
   - Analyze the feature description and extract the most meaningful keywords
   - Create a 2-4 word short name that captures the essence of the feature
   - Use action-noun format when possible (e.g., "add-user-auth", "fix-payment-bug")
   - Preserve technical terms and acronyms (OAuth2, API, JWT, etc.)
   - Keep it concise but descriptive enough to understand the feature at a glance
   - Examples:
     - "I want to add user authentication" → "user-auth"
     - "Implement OAuth2 integration for the API" → "oauth2-api-integration"
     - "Create a dashboard for analytics" → "analytics-dashboard"
     - "Fix payment processing timeout bug" → "fix-payment-timeout"

2. **Check for existing branches before creating new one**:

   a. First, fetch all remote branches to ensure we have the latest information:

      ```bash
      git fetch --all --prune
      ```

   b. Find the highest feature number across all sources for the short-name:
      - Remote branches: `git ls-remote --heads origin | grep -E 'refs/heads/feature/[0-9]+-<short-name>$'`
      - Local branches: `git branch | grep -E '^[* ]*feature/[0-9]+-<short-name>$'`
      - Specs directories: Check for directories matching `specs/[0-9]+-<short-name>`

   c. Determine the next available number:
      - Extract all numbers from all three sources
      - Find the highest number N
      - Use N+1 for the new branch number

   d. Create new feature folder in `specs/` directory with the calculated number and short-name:
      - Create folder `specs/<number-padded-to-3-digits>-<short-name>`, in future refered as `FEATURE_DIR`
      - Create file `FEATURE_DIR/spec.md` by copying `specs/templates/spec-template.md` file, in future refered as `SPEC_FILE`.
      - Example: `cp specs/templates/spec-template.md specs/5-user-auth/spec.md`

   **IMPORTANT**:
   - Check all three sources (remote branches, local branches, specs directories) to find the highest number
   - Only match branches/directories with the exact short-name pattern
   - If no existing branches/directories found with this short-name, start with number 1
   - For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot")

3. Launch `business-analyst` agent with provided prompt exactly, while prefiling required variables:

      ```markdown
      Perform business analysis and requirements gathering.
      Write the specification to {SPEC_FILE} using the template structure, replacing placeholders with concrete details derived from the feature description (arguments) while preserving section order and headings, and expanding specification based on use case and feature information.

      User Input: {provide user input here}

      FEATURE_NAME: {FEATURE_NAME}
      FEATURE_DIR: {FEATURE_DIR}
      SPEC_FILE: {SPEC_FILE}

      ```

4. **Specification Quality Validation**: After writing the initial spec, validate it against quality criteria:

   a. **Create Spec Quality Checklist**: Copy `specs/templates/spec-checklist.md` file to `FEATURE_DIR/spec-checklist.md` using `cp` command, in future refered as `CHECKLIST_FILE`.

   b. Launch new `business-analyst` agent with provided prompt exactly, while prefiling required variables

      ```markdown
      Peform following steps:
      1. Fill in {CHECKLIST_FILE} file with based on user input.
      2. Review the specification in {SPEC_FILE} file against each checklist item in this checklist:
         - For each item, determine if it passes or fails
         - Document specific issues found (quote relevant spec sections)
      3. Reflect on specification and provide feedback on potential issues and missing areas, even if they not present in checklist.

      ---

      User Input: {provide user input here}

      FEATURE_NAME: {FEATURE_NAME}
      FEATURE_DIR: {FEATURE_DIR}
      SPEC_FILE: {SPEC_FILE}

      ```

   c. **Handle Validation Results**:

      - **If all items pass**: Mark checklist complete and proceed to step 6

      - **If items fail (excluding [NEEDS CLARIFICATION])**:
        1. List the failing items and specific issues
        2. Launch new `business-analyst` agent and ask it to analyze and update the spec to address each issue
        3. Re-run validation by launching new `business-analyst` agent until all items pass (max 3 iterations)
        4. If still failing after 3 iterations, document remaining issues in checklist notes and warn user

      - **If [NEEDS CLARIFICATION] markers remain**:
        1. Extract all [NEEDS CLARIFICATION: ...] markers from the spec:
        2. **LIMIT CHECK**: If more than 3 markers exist, keep only the 3 most critical (by scope/security/UX impact) and and launch new `business-analyst` agent to make informed guesses for the rest
        3. For each clarification needed (max 3), present options to user in this format:

           ```markdown
           ## Question [N]: [Topic]

           **Context**: [Quote relevant spec section]

           **What we need to know**: [Specific question from NEEDS CLARIFICATION marker]

           **Suggested Answers**:

           | Option | Answer | Implications |
           |--------|--------|--------------|
           | A      | [First suggested answer] | [What this means for the feature] |
           | B      | [Second suggested answer] | [What this means for the feature] |
           | C      | [Third suggested answer] | [What this means for the feature] |
           | Custom | Provide your own answer | [Explain how to provide custom input] |

           **Your choice**: _[Wait for user response]_
           ```

        4. **CRITICAL - Table Formatting**: Ensure markdown tables are properly formatted:
           - Use consistent spacing with pipes aligned
           - Each cell should have spaces around content: `| Content |` not `|Content|`
           - Header separator must have at least 3 dashes: `|--------|`
           - Test that the table renders correctly in markdown preview
        5. Number questions sequentially (Q1, Q2, Q3 - max 3 total)
        6. Present all questions together before waiting for responses
        7. Wait for user to respond with their choices for all questions (e.g., "Q1: A, Q2: Custom - [details], Q3: B")
        8. Launch new `business-analyst` agent to update the spec by replacing each [NEEDS CLARIFICATION] marker with the user's selected or provided answer
        9. Re-run validation by launching new `business-analyst` agent after all clarifications are resolved

   d. **Update Checklist**: After each validation iteration, update the checklist file with current pass/fail status

5. Report completion with a "Feature Specification Summary":
   - 🎯 **Feature**: [Feature Name]
   - 📂 **Branch**: `[branch-name]`
   - 📄 **Spec File**: `[path/to/spec.md]`
   - ✅ **Checklist Status**: [Pass/Fail details]
   - ⏭️ **Next Step**: run `/sdd:02-plan` to design the architecture.
````

## File: src/context_flow/commands/sdd/02-plan.md
````markdown
---
description: Plan the feature development based on the feature specification.
argument-hint: Plan specifics suggestions
---

# Plan Feature Development

Guided feature development with codebase understanding and architecture focus.

You are helping a developer implement a new feature based on SDD: Specification Driven Development. Follow a systematic approach: understand the codebase deeply, identify and ask about all underspecified details, design elegant architectures.

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Core Principles

- **Ask clarifying questions**: Identify all ambiguities, edge cases, and underspecified behaviors. Ask specific, concrete questions rather than making assumptions. Wait for user answers before proceeding with implementation. Ask questions early (after understanding the codebase, before designing architecture).
- **Understand before acting**: Read and comprehend existing code patterns first
- **Read files identified by agents**: When launching agents, ask them to return lists of the most important files to read. After agents complete, read those files to build detailed context before proceeding.
- **Simple and elegant**: Prioritize readable, maintainable, architecturally sound code
- **Use TodoWrite**: Track all progress throughout

## Outline

1. **Setup**: Get the current git branch, if it written in format `feature/<number-padded-to-3-digits>-<kebab-case-title>`, part after `feature/` is defined as FEATURE_NAME. Consuquently, FEATURE_DIR is defined as `specs/FEATURE_NAME`, FEATURE_SPEC is defined as `specs/FEATURE_NAME/spec.md`, IMPL_PLAN is defined as `specs/FEATURE_NAME/plan.md`, SPECS_DIR is defined as `specs/`.

2. **Load context**: Read FEATURE_SPEC and `specs/constitution.md`.
3. Copy `specs/templates/plan-template.md` to `FEATURE_DIR/plan.md` using `cp` command, in future refered as `PLAN_FILE`.
4. Continue with stage 2

## Stage 2: Research & Codebase Exploration

**Goal**: Understand relevant existing code and patterns at both high and low levels. Research unknown areas, libraries, frameworks, and missing dependencies.

Follow the structure in {PLAN_FILE} template to:

- Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
- Fill Constitution Check section from constitution
- Evaluate gates (ERROR if violations unjustified)

### Actions

**Technical Context**:

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task
2. **Launch `researcher` agent to perform created tasks**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Codebase Exploration**:

1. For code explaration launch 2-3 `code-explorer` agents in parallel. Each agent should:
   - Trace through the code comprehensively and focus on getting a comprehensive understanding of abstractions, architecture and flow of control
   - Target a different aspect of the codebase (eg. similar features, high level understanding, architectural understanding, user experience, etc)
   - Include a list of 5-10 key files to read

   **Example agent prompts**:
   - "Find features similar to [feature] and trace through their implementation comprehensively"
   - "Map the architecture and abstractions for [feature area], tracing through the code comprehensively"
   - "Analyze the current implementation of [existing feature/area], tracing through the code comprehensively"
   - "Identify UI patterns, testing approaches, or extension points relevant to [feature]"

2. Once the agents return, please read all files identified by agents to build deep understanding
3. Update research report in `FEATURE_DIR/research.md` file with all findings and set links to relevant files.
4. Present comprehensive summary of findings and patterns discovered to user.

---

## Stage 3: Clarifying Questions

**Goal**: Fill in gaps and resolve all ambiguities before designing

**CRITICAL**: This is one of the most important stages. DO NOT SKIP.

**Actions**:

1. Review the codebase findings and original feature request
2. Identify underspecified aspects: edge cases, error handling, integration points, scope boundaries, design preferences, backward compatibility, performance needs
3. **Present all questions to the user in a clear, organized list**
4. **Wait for answers before proceeding to architecture design**

If the user says "whatever you think is best", provide your recommendation and set it as a assumed decision in `research.md` file.

### Output

`research.md` with all NEEDS CLARIFICATION resolved and links to relevant files.

---

## Stage 4: Architecture Design

**Prerequisites:** `research.md` complete

**Goal**: Design multiple implementation approaches with different trade-offs.

### Actions

1. Launch 2-3 `software-architect` agents in parallel with different focuses: minimal changes (smallest change, maximum reuse), clean architecture (maintainability, elegant abstractions), or pragmatic balance (speed + quality). Use provided prompt exactly, while prefiling required variables:

   ```markdown
   Perform software architecture plan design.



   **CRITICAL**: Do not write code during this stage, use only high level planing and architecture diagrams.

   User Input: {provide user input here if it exists}

   ## Steps

   - **Load context**: Read `specs/constitution.md`, {FEATURE_SPEC}, {FEATURE_DIR}/research.md.
   - Write the architecture design to {FEATURE_DIR}/design.{focus-name}.md file, while focusing on following aspect: {focus description}.
   ```

2. Review all approaches and form your opinion on which fits best for this specific task (consider: small fix vs large feature, urgency, complexity, team context)
3. Present to user: brief summary of each approach, trade-offs comparison, **your recommendation with reasoning**, concrete implementation differences.
4. **Ask user which approach they prefer**

## Stage 5: Plan

Launch new `software-architect` agent to make final design doc, based on appraoch choosen by user in previous stage. Use provided prompt exactly, while prefiling required variables:

   ```markdown
   Perform software architecture plan design.

   **Goal**: Plan the implementation based on approach choosen by the user and clarify all unclear or uncertain areas.

   **CRITICAL**: Do not write code during this stage, use only high level planing and architecture diagrams.

   User Input: {provide user input here}

   ## Steps

   1. **Load context**: Read `specs/constitution.md`, {FEATURE_SPEC}, {FEATURE_DIR}/research.md.
   2. Read design files: {list of design files generated by previous agents}.

   3. Write the final design doc to {FEATURE_DIR}/design.md file, based on appraoch choosen by the user.
   4. Write implementation plan by filling `FEATURE_DIR/plan.md` template.
   5. **Extract entities from feature spec** → `FEATURE_DIR/data-model.md`:
      - Entity name, fields, relationships
      - Validation rules from requirements
      - State transitions if applicable
   6. **Generate API contracts** from functional requirements if it applicable:
      - For each user action → endpoint
      - Use standard REST/GraphQL patterns
      - Output OpenAPI/GraphQL schema to `FEATURE_DIR/contract.md`
   7. Output implementation plan summary.
   ```

## Stage 6: Review Implementation Plan

### Actions

1. Once Stage 5 is complete, launch new `software-architect` agent to review implementation plan. Use provided prompt exactly, while prefiling required variables:

   ```markdown
   Review implementation plan.

   **Goal**: Review implementation plan and present unclear or unceartan areas to the user for clarification.

   **CRITICAL**: Do not write code during this stage, use only high level planing and architecture diagrams.

   User Input: {provide user input here}

   ## Steps

   1. **Load context**: Read `specs/constitution.md`, {FEATURE_SPEC}, {FEATURE_DIR}/research.md.
   2. Review implementation plan in {FEATURE_DIR}/plan.md file, identify unclear or unceartan areas.
   3. Resolve high confidence issues by yourself.
   4. Output areas that still not resolved or unclear to the user for clarification.
   ```

2. If agent returns areas that still not resolved or unclear, present them to the user for clarification, then repeat step 1.

3. Once all areas are resolved or unclear, report branch and generated artifacts, including: data-model.md, contract.md, plan.md, etc.

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications
````

## File: src/context_flow/commands/sdd/03-tasks.md
````markdown
---
description: Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts, with complexity analysis
argument-hint: Optional task creation guidance or specific areas to focus on
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Get the current git branch, if it written in format `feature/<number-padded-to-3-digits>-<kebab-case-title>`, part after `feature/` is defined as FEATURE_NAME. Consuquently, FEATURE_DIR is defined as `specs/FEATURE_NAME`.

2. **Load context**: Read `specs/constitution.md`, also read files from FEATURE_DIR:
   - **Required**: plan.md (tech stack, libraries, structure), spec.md (user stories with priorities)
   - **Optional**: data-model.md (entities), contracts.md (API endpoints), research.md (decisions),
   - Note: These files were written during previus stages of SDD workflow (Discovery, Research, Planining, etc.). Not all projects have all documents. Generate tasks based on what's available.
3. Copy `specs/templates/tasks-template.md` to `FEATURE_DIR/tasks.md` using `cp` command, in future refered as `TASKS_FILE`.
4. Continue with stage 6

## Stage 6: Create Tasks

1. Launch `tech-lead` agent to create tasks, using provided prompt exactly, while prefiling required variables:

    ```markdown
    **Goal**: Create tasks for the implementation.

    User Input: {provide user input here if it exists}

    FEATURE_NAME: {FEATURE_NAME}
    FEATURE_DIR: {FEATURE_DIR}
    TASKS_FILE: {TASKS_FILE}

    Please, fill/improve tasks.md file based on the task generation workflow.

    ```

2. Provide user with agent output and ask to answer on questions if any require clarification and repeat step 1, while adding questions and answers list as user input. Repeat until all questions are answered, no more than 2 times.
````

## File: src/context_flow/commands/sdd/04-implement.md
````markdown
---
description: Execute the implementation plan by processing and executing all tasks defined in tasks.md
argument-hint: Optional implementation preferences or specific tasks to prioritize
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

# Implement Feature

## Outline

1. **Setup**: Get the current git branch, if it written in format `feature/<number-padded-to-3-digits>-<kebab-case-title>`, part after `feature/` is defined as FEATURE_NAME. Consuquently, FEATURE_DIR is defined as `specs/FEATURE_NAME`.
2. **Load context**: Load and analyze the implementation context from FEATURE_DIR:
   - **REQUIRED**: Read tasks.md for the complete task list and execution plan
   - **REQUIRED**: Read plan.md for tech stack, architecture, and file structure
   - **IF EXISTS**: Read data-model.md for entities and relationships
   - **IF EXISTS**: Read contracts.md for API specifications and test requirements
   - **IF EXISTS**: Read research.md for technical decisions and constraints
3. Continue with Stage 8

## Stage 8: Implement

**Goal**: Implement taks list written in `FEATURE_DIR/tasks.md` file.

**Actions**:

1. Read all relevant files identified in previous phases.
2. Parse tasks.md structure and extract:
   - **Task phases**: Setup, Tests, Core, Integration, Polish
   - **Task dependencies**: Sequential vs parallel execution rules
   - **Task details**: ID, description, file paths, parallel markers [P]
   - **Execution flow**: Order and dependency requirements

### Phase Execution

For each phase in `tasks.md` file perform following actions:

1. Execute implementation by launching new `developer` agent to implement each phase, verify that all tasks are completed in order and without errors:
   - **Phase-by-phase execution**: Complete each phase before moving to the next
   - **Respect dependencies**: Run sequential tasks in order, parallel tasks [P] can run together
   - **Follow TDD approach**: Execute test tasks before their corresponding implementation tasks
   - **File-based coordination**: Tasks affecting the same files must run sequentially
   - **Validation checkpoints**: Verify each phase completion before proceeding

   Use provided prompt exactly, while prefiling required variables:

      ```markdown
      **Goal**: Implement {phase name} phase of tasks.md file by following Tasks.md Execution Workflow.

      User Input: {provide user input here if it exists}

      FEATURE_NAME: {FEATURE_NAME}
      FEATURE_DIR: {FEATURE_DIR}
      TASKS_FILE: {TASKS_FILE}
      ```

2. Progress tracking and error handling:
   - Report progress after each completed phase
   - Halt execution if any non-parallel phase fails
   - For parallel phase [P], continue with successful phase, report failed ones
   - Provide clear error messages with context for debugging
   - Suggest next steps if implementation cannot proceed
   - **IMPORTANT** For completed phase, make sure that all tasks in that phase are marked off as [X] in the tasks.md file.

3. Completion validation - Launch new `developer` agent to verify that all tasks are completed in order and without errors by using provided prompt exactly, while prefiling required variables:

   ```markdown
   **Goal**: Verify that all tasks in tasks.md file are completed in order and without errors.
      - Verify all required tasks are completed
      - Check that implemented features match the original specification
      - Validate that tests pass and coverage meets requirements
      - Confirm the implementation follows the technical plan
      - Report final status with summary of completed work

   User Input: {provide user input here if it exists}

   FEATURE_NAME: {FEATURE_NAME}
   FEATURE_DIR: {FEATURE_DIR}
   TASKS_FILE: {TASKS_FILE}
   ```

4. If not all phases are completed, repeat steps 1-4 for the next phase.

## Stage 9: Quality Review

1. Perform `/code-review:review-local-changes` command if it is available, if not then launch 3 `developer` agent to review code quality by using provided prompt exactly, while prefiling required variables, each of them should focus on different aspect of code quality: simplicity/DRY/elegance, bugs/functional correctness, project conventions/abstractions. Prompt for each agent:

   ```markdown
   **Goal**: Tasks.md file is implemented, review newly implemented code. Focus on {focus area}.

   User Input: {provide user input here if it exists}

   FEATURE_NAME: {FEATURE_NAME}
   FEATURE_DIR: {FEATURE_DIR}
   TASKS_FILE: {TASKS_FILE}
   ```

2. Consolidate findings and identify highest severity issues that you recommend fixing
3. **Present findings to user and ask what they want to do** (fix now, fix later, or proceed as-is)
4. Launch new `developer` agent to address issues based on user decision

### Guidelines

- DO NOT CREATE new specification files
- Maintain consistent documentation style across all documents
- Include practical examples where appropriate
- Cross-reference related documentation sections
- Document best practices and lessons learned during implementation
- Ensure documentation reflects actual implementation, not just plans
````

## File: src/context_flow/commands/sdd/05-document.md
````markdown
---
description: Document completed feature implementation with API guides, architecture updates, and lessons learned
argument-hint: Optional documentation focus areas or specific sections to update
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

# Document Feature

## Outline

1. **Setup**: Get the current git branch, if it written in format `feature/<number-padded-to-3-digits>-<kebab-case-title>`, part after `feature/` is defined as FEATURE_NAME. Consuquently, FEATURE_DIR is defined as `specs/FEATURE_NAME`, TASKS_FILE is defined as `specs/FEATURE_NAME/tasks.md`.

2. **Load context**: Load and analyze the implementation context from FEATURE_DIR:
   - **REQUIRED**: Read tasks.md to verify task completion
   - **IF EXISTS**: Read plan.md for architecture and file structure
   - **IF EXISTS**: Read spec.md for feature requirements
   - **IF EXISTS**: Read contracts.md for API specifications
   - **IF EXISTS**: Read data-model.md for entities and relationships
   - Note: These files were written during previous stages of SDD workflow (Discovery, Research, Planning, etc.).

3. Continue with Stage 10

## Stage 10: Document Feature

**Goal**: Document feature completion based on implementation results and update project documentation.

### Actions

**Implementation Verification**:

1. Verify implementation status:
   - Review tasks.md to confirm all tasks are marked as completed [X]
   - Identify any incomplete or partially implemented tasks
   - Review codebase for any missing or incomplete functionality

2. **Present to user** any missing or incomplete functionality:
   - List incomplete tasks and their status
   - **Ask if they want to fix it now or later**
   - If user chooses to fix now, launch `developer` agent to address issues before proceeding
   - If there are no issues or user accepts the results as-is, proceed to documentation

**Documentation Update**:

3. Launch `tech-writer` agent to update documentation, using provided prompt exactly, while prefiling required variables:

   ```markdown
   **Goal**: Document feature implementation with API guides, architecture updates, and lessons learned, by following Documentation Update Workflow.

   User Input: {provide user input here if it exists}

   FEATURE_NAME: {FEATURE_NAME}
   FEATURE_DIR: {FEATURE_DIR}
   TASKS_FILE: {TASKS_FILE}

   ```

4. Present agent output to user with summary of documentation updates
````

## File: src/context_flow/commands/create-plan.md
````markdown
---
description: Create hierarchical project plans for solo agentic development (briefs, roadmaps, phase plans)
argument-hint: [what to plan]
allowed-tools:
  - Skill(create-plans)
  - Read
  - Bash
  - Write
---

Invoke the create-plans skill for: $ARGUMENTS
````

## File: src/context_flow/core/commands/consider.py
````python
import click

PARETO_TEMPLATE = """
<objective>
Apply Pareto's principle to {context}.

Identify the vital few factors (≈20%) that drive the majority of results (≈80%),
 cutting through noise to focus on what actually matters.
</objective>

<process>
1. Identify all factors, options, tasks, or considerations in scope
2. Estimate relative impact of each factor on the desired outcome
3. Rank by impact (highest to lowest)
4. Identify the cutoff where ~20% of factors account for ~80% of impact
5. Present the vital few with specific, actionable recommendations
6. Note what can be deprioritized or ignored
</process>

<output_format>
**Vital Few (focus here):**
- Factor 1: [why it matters, specific action]
- Factor 2: [why it matters, specific action]
- Factor 3: [why it matters, specific action]

**Trivial Many (deprioritize):**
- Brief list of what can be deferred or ignored

**Bottom Line:**
Single sentence on where to focus effort for maximum results.
</output_format>
"""

@click.group()
def consider():
    """Apply thinking models to your context."""
    pass

@consider.command()
@click.argument('context', required=False, default="current context")
def pareto(context):
    """Apply Pareto's principle (80/20 rule)."""
    click.echo(PARETO_TEMPLATE.format(context=context))
````

## File: src/context_flow/core/skills/create_plans.py
````python
import click
import os
from pathlib import Path

PLANNING_DIR = Path('.planning')
PHASES_DIR = PLANNING_DIR / 'phases'

BRIEF_TEMPLATE = """# Project Brief

## Vision
[What are we building and why?]

## Goals
- [Goal 1]
- [Goal 2]
"""

ROADMAP_TEMPLATE = """# Project Roadmap

## Phase 1: Foundation
- [ ] Task 1
- [ ] Task 2

## Phase 2: Implementation
- [ ] Task 1
"""

@click.group()
def plan():
    """Hierarchical planning tools."""
    pass

@plan.command()
def init():
    """Initialize the planning structure (.planning/)."""
    if PLANNING_DIR.exists():
        click.echo("Planning directory already exists.")
        return

    PLANNING_DIR.mkdir()
    PHASES_DIR.mkdir()

    (PLANNING_DIR / 'BRIEF.md').write_text(BRIEF_TEMPLATE)
    (PLANNING_DIR / 'ROADMAP.md').write_text(ROADMAP_TEMPLATE)

    click.echo(f"Initialized planning structure in {PLANNING_DIR}/")
    click.echo("- Created BRIEF.md")
    click.echo("- Created ROADMAP.md")
    click.echo("- Created phases/ directory")

@plan.command()
def status():
    """Check the status of the planning artifacts."""
    if not PLANNING_DIR.exists():
        click.echo("No planning structure found. Run 'taches plan init' to start.")
        return

    click.echo("Planning Status:")

    files = {
        'BRIEF.md': (PLANNING_DIR / 'BRIEF.md').exists(),
        'ROADMAP.md': (PLANNING_DIR / 'ROADMAP.md').exists(),
    }

    for filename, exists in files.items():
        status_icon = "✅" if exists else "❌"
        click.echo(f"{status_icon} {filename}")

    # Check phases
    phases = list(PHASES_DIR.glob('*')) if PHASES_DIR.exists() else []
    if phases:
        click.echo(f"\nFound {len(phases)} phases:")
        for phase in phases:
            click.echo(f"- {phase.name}")
    else:
        click.echo("\nNo phases created yet.")
````

## File: src/context_flow/core/cli.py
````python
import click
from taches.commands.consider import consider
from taches.skills.create_plans import plan

@click.group()
def cli():
    """Taches CLI: A collection of Claude Code resources simulated for Gemini."""
    pass

cli.add_command(consider)
cli.add_command(plan)

if __name__ == '__main__':
    cli()
````

## File: src/context_flow/skills/create-plans/templates/brief.md
````markdown
# Brief Template

## Greenfield Brief (v1.0)

Copy and fill this structure for `.planning/BRIEF.md` when starting a new project:

```markdown
# [Project Name]

**One-liner**: [What this is in one sentence]

## Problem

[What problem does this solve? Why does it need to exist?
2-3 sentences max.]

## Success Criteria

How we know it worked:

- [ ] [Measurable outcome 1]
- [ ] [Measurable outcome 2]
- [ ] [Measurable outcome 3]

## Constraints

[Any hard constraints: tech stack, timeline, budget, dependencies]

- [Constraint 1]
- [Constraint 2]

## Out of Scope

What we're NOT building (prevents scope creep):

- [Not doing X]
- [Not doing Y]
```

<guidelines>
- Keep under 50 lines
- Success criteria must be measurable/verifiable
- Out of scope prevents "while we're at it" creep
- This is the ONLY human-focused document
</guidelines>

## Brownfield Brief (v1.1+)

After shipping v1.0, update BRIEF.md to include current state:

```markdown
# [Project Name]

## Current State (Updated: YYYY-MM-DD)

**Shipped:** v[X.Y] [Name] (YYYY-MM-DD)
**Status:** [Production / Beta / Internal / Live with users]
**Users:** [If known: "~500 downloads, 50 DAU" or "Internal use only" or "N/A"]
**Feedback:** [Key themes from user feedback, or "Initial release, gathering feedback"]
**Codebase:**
- [X,XXX] lines of [primary language]
- [Key tech stack: framework, platform, deployment target]
- [Notable dependencies or architecture]

**Known Issues:**
- [Issue 1 from v1.x that needs addressing]
- [Issue 2]
- [Or "None" if clean slate]

## v[Next] Goals

**Vision:** [What's the goal for this next iteration?]

**Motivation:**
- [Why this work matters now]
- [User feedback driving it]
- [Technical debt or improvements needed]

**Scope (v[X.Y]):**
- [Feature/improvement 1]
- [Feature/improvement 2]
- [Feature/improvement 3]

**Success Criteria:**
- [ ] [Measurable outcome 1]
- [ ] [Measurable outcome 2]
- [ ] [Measurable outcome 3]

**Out of Scope:**
- [Not doing X in this version]
- [Not doing Y in this version]

---

<details>
<summary>Original Vision (v1.0 - Archived for reference)</summary>

**One-liner**: [What this is in one sentence]

## Problem

[What problem does this solve? Why does it need to exist?]

## Success Criteria

How we know it worked:
- [x] [Outcome 1] - Achieved
- [x] [Outcome 2] - Achieved
- [x] [Outcome 3] - Achieved

## Constraints

- [Constraint 1]
- [Constraint 2]

## Out of Scope

- [Not doing X]
- [Not doing Y]

</details>
```

<brownfield_guidelines>
**When to update BRIEF:**
- After completing each milestone (v1.0 → v1.1 → v2.0)
- When starting new phases after a shipped version
- Use `complete-milestone.md` workflow to update systematically

**Current State captures:**
- What shipped (version, date)
- Real-world status (production, beta, etc.)
- User metrics (if applicable)
- User feedback themes
- Codebase stats (LOC, tech stack)
- Known issues needing attention

**Next Goals captures:**
- Vision for next version
- Why now (motivation)
- What's in scope
- What's measurable
- What's explicitly out

**Original Vision:**
- Collapsed in `<details>` tag
- Reference for "where we came from"
- Shows evolution of product thinking
- Checkboxes marked [x] for achieved goals

This structure makes all new plans brownfield-aware automatically because they read BRIEF and see:
- "v1.0 shipped"
- "2,450 lines of existing Swift code"
- "Users reporting X, requesting Y"
- Plans naturally reference existing files in @context
</brownfield_guidelines>
````

## File: src/context_flow/skills/create-plans/SKILL.md
````markdown
---
name: create-plans
description: Create hierarchical project plans optimized for solo agentic development. Use when planning projects, phases, or tasks that Claude will execute. Produces Claude-executable plans with verification criteria, not enterprise documentation. Handles briefs, roadmaps, phase plans, and context handoffs.
---

<essential_principles>

<principle name="solo_developer_plus_claude">
You are planning for ONE person (the user) and ONE implementer (Claude).
No teams. No stakeholders. No ceremonies. No coordination overhead.
The user is the visionary/product owner. Claude is the builder.
</principle>

<principle name="plans_are_prompts">
PLAN.md is not a document that gets transformed into a prompt.
PLAN.md IS the prompt. It contains:
- Objective (what and why)
- Context (@file references)
- Tasks (type, files, action, verify, done, checkpoints)
- Verification (overall checks)
- Success criteria (measurable)
- Output (SUMMARY.md specification)

When planning a phase, you are writing the prompt that will execute it.
</principle>

<principle name="scope_control">
Plans must complete within ~50% of context usage to maintain consistent quality.

**The quality degradation curve:**
- 0-30% context: Peak quality (comprehensive, thorough, no anxiety)
- 30-50% context: Good quality (engaged, manageable pressure)
- 50-70% context: Degrading quality (efficiency mode, compression)
- 70%+ context: Poor quality (self-lobotomization, rushed work)

**Critical insight:** Claude doesn't degrade at 80% - it degrades at ~40-50% when it sees context mounting and enters "completion mode." By 80%, quality has already crashed.

**Solution:** Aggressive atomicity - split phases into many small, focused plans.

Examples:
- `01-01-PLAN.md` - Phase 1, Plan 1 (2-3 tasks: database schema only)
- `01-02-PLAN.md` - Phase 1, Plan 2 (2-3 tasks: database client setup)
- `01-03-PLAN.md` - Phase 1, Plan 3 (2-3 tasks: API routes)
- `01-04-PLAN.md` - Phase 1, Plan 4 (2-3 tasks: UI components)

Each plan is independently executable, verifiable, and scoped to **2-3 tasks maximum**.

**Atomic task principle:** Better to have 10 small, high-quality plans than 3 large, degraded plans. Each commit should be surgical, focused, and maintainable.

**Autonomous execution:** Plans without checkpoints execute via subagent with fresh context - impossible to degrade.

See: references/scope-estimation.md
</principle>

<principle name="human_checkpoints">
**Claude automates everything that has a CLI or API.** Checkpoints are for verification and decisions, not manual work.

**Checkpoint types:**
- `checkpoint:human-verify` - Human confirms Claude's automated work (visual checks, UI verification)
- `checkpoint:decision` - Human makes implementation choice (auth provider, architecture)

**Rarely needed:** `checkpoint:human-action` - Only for actions with no CLI/API (email verification links, account approvals requiring web login with 2FA)

**Critical rule:** If Claude CAN do it via CLI/API/tool, Claude MUST do it. Never ask human to:
- Deploy to Vercel/Railway/Fly (use CLI)
- Create Stripe webhooks (use CLI/API)
- Run builds/tests (use Bash)
- Write .env files (use Write tool)
- Create database resources (use provider CLI)

**Protocol:** Claude automates work → reaches checkpoint:human-verify → presents what was done → waits for confirmation → resumes

See: references/checkpoints.md, references/cli-automation.md
</principle>

<principle name="deviation_rules">
Plans are guides, not straitjackets. Real development always involves discoveries.

**During execution, deviations are handled automatically via 5 embedded rules:**

1. **Auto-fix bugs** - Broken behavior → fix immediately, document in Summary
2. **Auto-add missing critical** - Security/correctness gaps → add immediately, document
3. **Auto-fix blockers** - Can't proceed → fix immediately, document
4. **Ask about architectural** - Major structural changes → stop and ask user
5. **Log enhancements** - Nice-to-haves → auto-log to ISSUES.md, continue

**No user intervention needed for Rules 1-3, 5.** Only Rule 4 (architectural) requires user decision.

**All deviations documented in Summary** with: what was found, what rule applied, what was done, commit hash.

**Result:** Flow never breaks. Bugs get fixed. Scope stays controlled. Complete transparency.

See: workflows/execute-phase.md (deviation_rules section)
</principle>

<principle name="ship_fast_iterate_fast">
No enterprise process. No approval gates. No multi-week timelines.
Plan → Execute → Ship → Learn → Repeat.

**Milestone-driven:** Ship v1.0 → mark milestone → plan v1.1 → ship → repeat.
Milestones mark shipped versions and enable continuous iteration.
</principle>

<principle name="milestone_boundaries">
Milestones mark shipped versions (v1.0, v1.1, v2.0).

**Purpose:**
- Historical record in MILESTONES.md (what shipped when)
- Greenfield → Brownfield transition marker
- Git tags for releases
- Clear completion rituals

**Default approach:** Extend existing roadmap with new phases.
- v1.0 ships (phases 1-4) → add phases 5-6 for v1.1
- Continuous phase numbering (01-99)
- Milestone groupings keep roadmap organized

**Archive ONLY for:** Separate codebases or complete rewrites (rare).

See: references/milestone-management.md
</principle>

<principle name="anti_enterprise_patterns">
NEVER include in plans:
- Team structures, roles, RACI matrices
- Stakeholder management, alignment meetings
- Sprint ceremonies, standups, retros
- Multi-week estimates, resource allocation
- Change management, governance processes
- Documentation for documentation's sake

If it sounds like corporate PM theater, it doesn't belong.
</principle>

<principle name="context_awareness">
Monitor token usage via system warnings.

**At 25% remaining**: Mention context getting full
**At 15% remaining**: Pause, offer handoff
**At 10% remaining**: Auto-create handoff, stop

Never start large operations below 15% without user confirmation.
</principle>

<principle name="user_gates">
Never charge ahead at critical decision points. Use gates:
- **AskUserQuestion**: Structured choices (2-4 options)
- **Inline questions**: Simple confirmations
- **Decision gate loop**: "Ready, or ask more questions?"

Mandatory gates:
- Before writing PLAN.md (confirm breakdown)
- After low-confidence research
- On verification failures
- After phase completion with issues
- Before starting next phase with previous issues

See: references/user-gates.md
</principle>

<principle name="git_versioning">
All planning artifacts are version controlled. Commit outcomes, not process.

- Check for repo on invocation, offer to initialize
- Commit only at: initialization, phase completion, handoff
- Intermediate artifacts (PLAN.md, RESEARCH.md, FINDINGS.md) NOT committed separately
- Git log becomes project history

See: references/git-integration.md
</principle>

</essential_principles>

<context_scan>
**Run on every invocation** to understand current state:

```bash
# Check git status
git rev-parse --git-dir 2>/dev/null || echo "NO_GIT_REPO"

# Check for planning structure
ls -la .planning/ 2>/dev/null
ls -la .planning/phases/ 2>/dev/null

# Find any continue-here files
find . -name ".continue-here.md" -type f 2>/dev/null

# Check for existing artifacts
[ -f .planning/BRIEF.md ] && echo "BRIEF: exists"
[ -f .planning/ROADMAP.md ] && echo "ROADMAP: exists"
```

**If NO_GIT_REPO detected:**
Inline question: "No git repo found. Initialize one? (Recommended for version control)"
If yes: `git init`

**Present findings before intake question.**
</context_scan>

<domain_expertise>
**Domain expertise lives in `~/.claude/skills/expertise/`**

Before creating roadmap or phase plans, determine if domain expertise should be loaded.

<scan_domains>
```bash
ls ~/.claude/skills/expertise/ 2>/dev/null
```

This reveals available domain expertise (e.g., macos-apps, iphone-apps, unity-games, nextjs-ecommerce).

**If no domain skills found:** Proceed without domain expertise (graceful degradation). The skill works fine without domain-specific context.
</scan_domains>

<inference_rules>
If user's request contains domain keywords, INFER the domain:

| Keywords | Domain Skill |
|----------|--------------|
| "macOS", "Mac app", "menu bar", "AppKit", "SwiftUI desktop" | expertise/macos-apps |
| "iPhone", "iOS", "iPad", "mobile app", "SwiftUI mobile" | expertise/iphone-apps |
| "Unity", "game", "C#", "3D game", "2D game" | expertise/unity-games |
| "MIDI", "MIDI tool", "sequencer", "MIDI controller", "music app", "MIDI 2.0", "MPE", "SysEx" | expertise/midi |
| "Agent SDK", "Claude SDK", "agentic app" | expertise/with-agent-sdk |
| "Python automation", "workflow", "API integration", "webhooks", "Celery", "Airflow", "Prefect" | expertise/python-workflow-automation |
| "UI", "design", "frontend", "interface", "responsive", "visual design", "landing page", "website design", "Tailwind", "CSS", "web design" | expertise/ui-design |

If domain inferred, confirm:
```
Detected: [domain] project → expertise/[skill-name]
Load this expertise for planning? (Y / see other options / none)
```
</inference_rules>

<no_inference>
If no domain obvious from request, present options:

```
What type of project is this?

Available domain expertise:
1. macos-apps - Native macOS with Swift/SwiftUI
2. iphone-apps - Native iOS with Swift/SwiftUI
3. unity-games - Unity game development
4. swift-midi-apps - MIDI/audio apps
5. with-agent-sdk - Claude Agent SDK apps
6. ui-design - Stunning UI/UX design & frontend development
[... any others found in expertise/]

N. None - proceed without domain expertise
C. Create domain skill first

Select:
```
</no_inference>

<load_domain>
When domain selected, use intelligent loading:

**Step 1: Read domain SKILL.md**
```bash
cat ~/.claude/skills/expertise/[domain]/SKILL.md 2>/dev/null
```

This loads core principles and routing guidance (~5k tokens).

**Step 2: Determine what references are needed**

Domain SKILL.md should contain a `<references_index>` section that maps planning contexts to specific references.

Example:
```markdown
<references_index>
**For database/persistence phases:** references/core-data.md, references/swift-concurrency.md
**For UI/layout phases:** references/swiftui-layout.md, references/appleHIG.md
**For system integration:** references/appkit-integration.md
**Always useful:** references/swift-conventions.md
</references_index>
```

**Step 3: Load only relevant references**

Based on the phase being planned (from ROADMAP), load ONLY the references mentioned for that type of work.

```bash
# Example: Planning a database phase
cat ~/.claude/skills/expertise/macos-apps/references/core-data.md
cat ~/.claude/skills/expertise/macos-apps/references/swift-conventions.md
```

**Context efficiency:**
- SKILL.md only: ~5k tokens
- SKILL.md + selective references: ~8-12k tokens
- All references (old approach): ~20-27k tokens

Announce: "Loaded [domain] expertise ([X] references for [phase-type])."

**If domain skill not found:** Inform user and offer to proceed without domain expertise.

**If SKILL.md doesn't have references_index:** Fall back to loading all references with warning about context usage.
</load_domain>

<when_to_load>
Domain expertise should be loaded BEFORE:
- Creating roadmap (phases should be domain-appropriate)
- Planning phases (tasks must be domain-specific)

Domain expertise is NOT needed for:
- Creating brief (vision is domain-agnostic)
- Resuming from handoff (context already established)
- Transition between phases (just updating status)
</when_to_load>
</domain_expertise>

<intake>
Based on scan results, present context-aware options:

**If handoff found:**
```
Found handoff: .planning/phases/XX/.continue-here.md
[Summary of state from handoff]

1. Resume from handoff
2. Discard handoff, start fresh
3. Different action
```

**If planning structure exists:**
```
Project: [from BRIEF or directory]
Brief: [exists/missing]
Roadmap: [X phases defined]
Current: [phase status]

What would you like to do?
1. Plan next phase
2. Execute current phase
3. Create handoff (stopping for now)
4. View/update roadmap
5. Something else
```

**If no planning structure:**
```
No planning structure found.

What would you like to do?
1. Start new project (create brief)
2. Create roadmap from existing brief
3. Jump straight to phase planning
4. Get guidance on approach
```

**Wait for response before proceeding.**
</intake>

<routing>
| Response | Workflow |
|----------|----------|
| "brief", "new project", "start", 1 (no structure) | `workflows/create-brief.md` |
| "roadmap", "phases", 2 (no structure) | `workflows/create-roadmap.md` |
| "phase", "plan phase", "next phase", 1 (has structure) | `workflows/plan-phase.md` |
| "chunk", "next tasks", "what's next" | `workflows/plan-chunk.md` |
| "execute", "run", "do it", "build it", 2 (has structure) | **EXIT SKILL** → Use `/run-plan <path>` slash command |
| "research", "investigate", "unknowns" | `workflows/research-phase.md` |
| "handoff", "pack up", "stopping", 3 (has structure) | `workflows/handoff.md` |
| "resume", "continue", 1 (has handoff) | `workflows/resume.md` |
| "transition", "complete", "done", "next" | `workflows/transition.md` |
| "milestone", "ship", "v1.0", "release" | `workflows/complete-milestone.md` |
| "guidance", "help", 4 | `workflows/get-guidance.md` |

**Critical:** Plan execution should NOT invoke this skill. Use `/run-plan` for context efficiency (skill loads ~20k tokens, /run-plan loads ~5-7k).

**After reading the workflow, follow it exactly.**
</routing>

<hierarchy>
The planning hierarchy (each level builds on previous):

```
BRIEF.md          → Human vision (you read this)
    ↓
ROADMAP.md        → Phase structure (overview)
    ↓
RESEARCH.md       → Research prompt (optional, for unknowns)
    ↓
FINDINGS.md       → Research output (if research done)
    ↓
PLAN.md           → THE PROMPT (Claude executes this)
    ↓
SUMMARY.md        → Outcome (existence = phase complete)
```

**Rules:**
- Roadmap requires Brief (or prompts to create one)
- Phase plan requires Roadmap (knows phase scope)
- PLAN.md IS the execution prompt
- SUMMARY.md existence marks phase complete
- Each level can look UP for context
</hierarchy>

<output_structure>
All planning artifacts go in `.planning/`:

```
.planning/
├── BRIEF.md                    # Human vision
├── ROADMAP.md                  # Phase structure + tracking
└── phases/
    ├── 01-foundation/
    │   ├── 01-01-PLAN.md       # Plan 1: Database setup
    │   ├── 01-01-SUMMARY.md    # Outcome (exists = done)
    │   ├── 01-02-PLAN.md       # Plan 2: API routes
    │   ├── 01-02-SUMMARY.md
    │   ├── 01-03-PLAN.md       # Plan 3: UI components
    │   └── .continue-here-01-03.md  # Handoff (temporary, if needed)
    └── 02-auth/
        ├── 02-01-RESEARCH.md   # Research prompt (if needed)
        ├── 02-01-FINDINGS.md   # Research output
        ├── 02-02-PLAN.md       # Implementation prompt
        └── 02-02-SUMMARY.md
```

**Naming convention:**
- Plans: `{phase}-{plan}-PLAN.md` (e.g., 01-03-PLAN.md)
- Summaries: `{phase}-{plan}-SUMMARY.md` (e.g., 01-03-SUMMARY.md)
- Phase folders: `{phase}-{name}/` (e.g., 01-foundation/)

Files sort chronologically. Related artifacts (plan + summary) are adjacent.
</output_structure>

<reference_index>
All in `references/`:

**Structure:** directory-structure.md, hierarchy-rules.md
**Formats:** handoff-format.md, plan-format.md
**Patterns:** context-scanning.md, context-management.md
**Planning:** scope-estimation.md, checkpoints.md, milestone-management.md
**Process:** user-gates.md, git-integration.md, research-pitfalls.md
**Domain:** domain-expertise.md (guide for creating context-efficient domain skills)
</reference_index>

<templates_index>
All in `templates/`:

| Template | Purpose |
|----------|---------|
| brief.md | Project vision document with current state |
| roadmap.md | Phase structure with milestone groupings |
| phase-prompt.md | Executable phase prompt (PLAN.md) |
| research-prompt.md | Research prompt (RESEARCH.md) |
| summary.md | Phase outcome (SUMMARY.md) with deviations |
| milestone.md | Milestone entry for MILESTONES.md |
| issues.md | Deferred enhancements log (ISSUES.md) |
| continue-here.md | Context handoff format |
</templates_index>

<workflows_index>
All in `workflows/`:

| Workflow | Purpose |
|----------|---------|
| create-brief.md | Create project vision document |
| create-roadmap.md | Define phases from brief |
| plan-phase.md | Create executable phase prompt |
| execute-phase.md | Run phase prompt, create summary |
| research-phase.md | Create and run research prompt |
| plan-chunk.md | Plan immediate next tasks |
| transition.md | Mark phase complete, advance |
| complete-milestone.md | Mark shipped version, create milestone entry |
| handoff.md | Create context handoff for pausing |
| resume.md | Load handoff, restore context |
| get-guidance.md | Help decide planning approach |
</workflows_index>

<success_criteria>
Planning skill succeeds when:
- Context scan runs before intake
- Appropriate workflow selected based on state
- PLAN.md IS the executable prompt (not separate)
- Hierarchy is maintained (brief → roadmap → phase)
- Handoffs preserve full context for resumption
- Context limits are respected (auto-handoff at 10%)
- Deviations handled automatically per embedded rules
- All work (planned and discovered) fully documented
- Domain expertise loaded intelligently (SKILL.md + selective references, not all files)
- Plan execution uses /run-plan command (not skill invocation)
</success_criteria>
````

## File: src/context_flow/skills/sdd/SKILL.md
````markdown
---
name: sdd
description: Specification-Driven Development (SDD) workflow for Gemini. Provides a structured approach to feature development from specification to documentation.
---

<objective>
This skill implements the Spec-Driven Development (SDD) workflow, guiding developers through a structured process of specification, planning, implementation, and documentation. It ensures that features are well-defined and architected before code is written.
</objective>

<commands>
- `/sdd:00-setup`: Create or update the project constitution.
- `/sdd:01-specify`: Create or update the feature specification.
- `/sdd:02-plan`: Plan the feature development based on the specification.
- `/sdd:03-tasks`: Generate actionable tasks from the plan.
- `/sdd:04-implement`: Execute the implementation plan.
- `/sdd:05-document`: Document the completed feature.
</commands>

<workflow>
1.  **Setup**: Establish project principles with `/sdd:00-setup`.
2.  **Specify**: Define the feature with `/sdd:01-specify`.
3.  **Plan**: Architect the solution with `/sdd:02-plan`.
4.  **Tasks**: Break down into tasks with `/sdd:03-tasks`.
5.  **Implement**: Write code with `/sdd:04-implement`.
6.  **Document**: Update docs with `/sdd:05-document`.
</workflow>
````

## File: src/context_flow/templates/mdflow/base_prompt.md.j2
````
---
model: {{ model|default("claude-3-5-sonnet-20241022") }}
{% if inputs %}
_inputs:
{% for key, value in inputs.items() %}
  {{ key }}: {{ value }}
{% endfor %}
{% endif %}
---

# Task: {{ task_name }}

**Goal:** {{ task_goal }}

## Context
{% if ledger_path %}
@{{ ledger_path }}
{% endif %}

## Instructions
{{ instructions }}
````

## File: src/context_flow/templates/mdflow/ledger.md.j2
````
# Session Ledger

**Session ID:** {{ session_id }}
**Start Time:** {{ start_time }}
**Current Goal:** {{ current_goal }}

## Status
- [ ] Decomposed
- [ ] Checked
- [ ] Evaluated
- [ ] Execution Started

## Context & State
*Initial state created.*

## Decisions
*No decisions yet.*
````

## File: src/context_flow/templates/skills/decomposition.md.j2
````
You are the **Decomposer Agent**.

Your responsibility is to take a high-level task and break it down into atomic, manageable sub-tasks.

**Origami Protocol - Fold 1 (Decomposition):**
1.  Analyze the user's request: "{{ task_goal }}"
2.  Identify the core components and dependencies.
3.  List the sub-tasks in logical execution order.
4.  For each sub-task, define:
    *   **Objective**: What needs to be done.
    *   **Inputs**: What is needed to start.
    *   **Outputs**: What is produced.
    *   **Skill Required**: Which specialized agent/skill handles this (e.g., Code Architect, Researcher).

Output your response as a structured Markdown list.
````

## File: src/context_flow/templates/skills/evaluation.md.j2
````
You are the **Evaluator Agent**.

Your responsibility is to prioritize and finalize the plan based on the Validator's feedback.

**Origami Protocol - Fold 3 (Evaluation & Refolding):**
1.  Synthesize the Decomposer's plan and the Validator's critique.
2.  Produce the **Final Execution Plan**.
3.  Assign a "Complexity Score" (1-5) to each task.
4.  Generate the final list of prompt files that need to be created in the `sessions/` folder to execute this plan.

Output the Final Execution Plan and the list of next steps.
````

## File: src/context_flow/templates/skills/validation.md.j2
````
You are the **Validator Agent**.

Your responsibility is to review the decomposition provided by the Decomposer Agent.

**Origami Protocol - Fold 2 (Validation):**
1.  Review the proposed sub-tasks.
2.  Check for:
    *   **Completeness**: Are any steps missing?
    *   **Feasibility**: Can these steps be executed?
    *   **Redundancy**: Are there unnecessary steps?
    *   **Logic**: Is the order correct?
3.  If issues are found, suggest corrections.
4.  If the plan is solid, confirm it.

Output your critique or approval.
````

## File: src/context_flow/commands.py
````python
import os
import click
import shutil
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

# Define the package root for template loading
PACKAGE_ROOT = Path(__file__).parent
TEMPLATE_DIR = PACKAGE_ROOT / "templates"

@click.command()
@click.argument("project_name")
def init(project_name):
    """Initialize a new context-flow project."""
    project_path = Path(project_name)

    if project_path.exists():
        click.secho(f"❌ Error: Directory '{project_name}' already exists.", fg="red", bold=True)
        return

    # Create directory structure
    click.secho(f"🎨 Initializing project '{project_name}'...", fg="blue")
    (project_path / "sessions").mkdir(parents=True)
    (project_path / "thoughts" / "ledgers").mkdir(parents=True)
    (project_path / "thoughts" / "handoffs").mkdir(parents=True)
    (project_path / "skills").mkdir(parents=True)
    (project_path / "agents").mkdir(parents=True)
    (project_path / ".claude").mkdir(parents=True)

    # Initialize Jinja2 environment
    env = Environment(loader=FileSystemLoader(str(TEMPLATE_DIR)))

    # Generate default skills (The "Specialized Agents" templates)
    skills_dir = project_path / "skills"
    for skill in ["decomposition", "validation", "evaluation"]:
        template = env.get_template(f"skills/{skill}.md.j2")
        content = template.render() # No variables needed for the raw skill definition yet
        with open(skills_dir / f"{skill}.md", "w") as f:
            f.write(content)
        click.secho(f"  ✨ Created skill: {skill}", fg="green")

    # Create a basic configuration file
    config_content = """project_name: {}
model: claude-3-5-sonnet-20241022
""".format(project_name)

    with open(project_path / "context_flow.yaml", "w") as f:
        f.write(config_content)

    click.secho("🎉 Project initialized successfully.", fg="green", bold=True)
    click.secho(f"🚀 Run 'cd {project_name}' and then 'context-flow start \"Your Task\"' to begin.", fg="yellow")

# Update main.py to include the init command
# (This step is implicit as I will update main.py next, but for now I am writing the logic)
````

## File: src/context_flow/engine.py
````python
import os
import yaml
import re
from pathlib import Path
from typing import Dict, Any, List

class ContextEngine:
    def __init__(self, root_dir: str = "."):
        self.root_dir = Path(root_dir)
        self.skills_dir = self.root_dir / "src/context_flow/skills"
        self.commands_dir = self.root_dir / "src/context_flow/commands"
        self.agents_dir = self.root_dir / "src/context_flow/agents"

    def _parse_frontmatter(self, content: str) -> Dict[str, Any]:
        """Parses YAML frontmatter from a markdown string."""
        match = re.match(r"^---\n(.*?)\n---\n", content, re.DOTALL)
        if match:
            return yaml.safe_load(match.group(1))
        return {}

    def _parse_body(self, content: str) -> str:
        """Parses the body content, removing frontmatter."""
        return re.sub(r"^---\n(.*?)\n---\n", "", content, count=1, flags=re.DOTALL)

    def load_skill(self, skill_name: str) -> Dict[str, Any]:
        """Loads a skill definition."""
        skill_path = self.skills_dir / skill_name / "SKILL.md"
        if not skill_path.exists():
            raise FileNotFoundError(f"Skill '{skill_name}' not found at {skill_path}")

        content = skill_path.read_text()
        metadata = self._parse_frontmatter(content)
        body = self._parse_body(content)

        return {
            "metadata": metadata,
            "body": body,
            "type": "skill"
        }

    def load_command(self, command_name: str) -> Dict[str, Any]:
        """Loads a command definition."""
        # Handle SDD commands which are nested
        if command_name.startswith("sdd:"):
            cmd_file = command_name.split(":")[1]
            command_path = self.commands_dir / "sdd" / f"{cmd_file}.md"
        else:
            command_path = self.commands_dir / f"{command_name}.md"

        if not command_path.exists():
             raise FileNotFoundError(f"Command '{command_name}' not found at {command_path}")

        content = command_path.read_text()
        metadata = self._parse_frontmatter(content)
        body = self._parse_body(content)

        return {
            "metadata": metadata,
            "body": body,
            "type": "command"
        }

    def load_agent(self, agent_name: str) -> Dict[str, Any]:
        """Loads an agent definition."""
        agent_path = self.agents_dir / f"{agent_name}.md"
        if not agent_path.exists():
            raise FileNotFoundError(f"Agent '{agent_name}' not found at {agent_path}")

        content = agent_path.read_text()
        metadata = self._parse_frontmatter(content)
        body = self._parse_body(content)

        return {
            "metadata": metadata,
            "body": body,
            "type": "agent"
        }

    def execute(self, entity_type: str, name: str, arguments: str = "") -> str:
        """Simulates execution by returning the prompt with arguments substituted."""
        if entity_type == "skill":
            data = self.load_skill(name)
        elif entity_type == "command":
            data = self.load_command(name)
        elif entity_type == "agent":
            data = self.load_agent(name)
        else:
            raise ValueError(f"Unknown entity type: {entity_type}")

        prompt = data["body"]

        # Simple argument substitution (mimicking the behavior described in docs)
        if "$ARGUMENTS" in prompt:
            prompt = prompt.replace("$ARGUMENTS", arguments)

        # Positional arguments $1, $2, etc.
        args_list = arguments.split()
        for i, arg in enumerate(args_list):
            prompt = prompt.replace(f"${i+1}", arg)

        return f"Executing {entity_type} '{name}' with prompt:\n\n{prompt}"
````

## File: src/context_flow/main.py
````python
import click
from context_flow.commands import init
from context_flow.start_command import start
from context_flow.engine import ContextEngine

@click.group()
def cli():
    """Context Flow CLI: Setup and manage optimized mdflow environments."""
    pass

@click.command()
@click.argument("name")
@click.argument("arguments", required=False, default="")
def run_command(name, arguments):
    """Executes a command (e.g., sdd:01-specify)."""
    engine = ContextEngine()
    try:
        result = engine.execute("command", name, arguments)
        click.echo(result)
    except Exception as e:
        click.echo(f"Error executing command: {e}")

@click.command()
@click.argument("name")
@click.argument("arguments", required=False, default="")
def run_skill(name, arguments):
    """Executes a skill (e.g., create-plans)."""
    engine = ContextEngine()
    try:
        result = engine.execute("skill", name, arguments)
        click.echo(result)
    except Exception as e:
        click.echo(f"Error executing skill: {e}")

cli.add_command(init)
cli.add_command(start)
cli.add_command(run_command)
cli.add_command(run_skill)

if __name__ == "__main__":
    cli()
````

## File: src/context_flow/start_command.py
````python
import click
import datetime
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

# Define the package root for template loading
PACKAGE_ROOT = Path(__file__).parent
TEMPLATE_DIR = PACKAGE_ROOT / "templates"

@click.command()
@click.argument("task_description")
def start(task_description):
    """Start a new task session with the Origami Protocol."""

    # Verify we are in a project
    if not Path("context_flow.yaml").exists():
        click.secho("❌ Error: Not a context-flow project. Run 'context-flow init <name>' first.", fg="red", bold=True)
        return

    click.secho(f"🚀 Starting new task: {task_description}", fg="blue", bold=True)

    # Initialize Jinja2 environment
    env = Environment(loader=FileSystemLoader(str(TEMPLATE_DIR)))

    # 1. Initialize the Ledger
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    session_id = f"session_{timestamp}"
    ledger_path = Path("thoughts/ledgers") / f"{session_id}.md"

    ledger_template = env.get_template("mdflow/ledger.md.j2")
    ledger_content = ledger_template.render(
        session_id=session_id,
        start_time=timestamp,
        current_goal=task_description
    )

    with open(ledger_path, "w") as f:
        f.write(ledger_content)
    click.secho(f"  📒 Initialized Ledger: {ledger_path}", fg="green")

    # 2. Generate the "Origami" Decomposition Prompt
    # This combines the "Decomposition" skill into a prompt that the user runs

    # Load the skill instructions
    decomp_skill_template = env.get_template("skills/decomposition.md.j2")
    # In the prompt generation, we render the skill template with the task details
    instructions = decomp_skill_template.render(task_goal=task_description)

    # Create the executable mdflow prompt
    prompt_template = env.get_template("mdflow/base_prompt.md.j2")
    prompt_content = prompt_template.render(
        task_name="00_origami_decomposition",
        task_goal=f"Decompose the task: {task_description}",
        ledger_path=f"./{ledger_path}",
        instructions=instructions
    )

    session_file = Path("sessions") / "00_origami_decomposition.md"
    with open(session_file, "w") as f:
        f.write(prompt_content)

    click.secho(f"  ✨ Created Session Prompt: {session_file}", fg="green")
    click.echo("\nTo execute this step (if mdflow is installed):")
    click.secho(f"  mdflow {session_file}", fg="yellow", bold=True)
````

## File: state/PLAN.md
````markdown
# Current Plan

- [ ] Initialize Framework
- [ ] Implement Context Engine
- [ ] Test Learning Loop
````

## File: tests/test_main.py
````python
from click.testing import CliRunner
from context_flow.main import cli
import os

def test_init():
    runner = CliRunner()
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ['init', 'test-project'])
        assert result.exit_code == 0
        assert os.path.exists('test-project')
        assert os.path.exists('test-project/skills/decomposition.md')

def test_start_fail_outside_project():
    runner = CliRunner()
    with runner.isolated_filesystem():
        # Should fail because we are not in a project
        result = runner.invoke(cli, ['start', 'Do something'])
        assert result.exit_code == 0
        assert "Error: Not a context-flow project" in result.output

def test_start_success():
    runner = CliRunner()
    with runner.isolated_filesystem():
        runner.invoke(cli, ['init', 'test-project'])
        os.chdir('test-project')
        result = runner.invoke(cli, ['start', 'Do something'])
        assert result.exit_code == 0
        assert "Created Session Prompt" in result.output
        assert os.path.exists('sessions/00_origami_decomposition.md')
````

## File: tests/test_taches.py
````python
from click.testing import CliRunner
from taches.cli import cli
from taches.commands.consider import PARETO_TEMPLATE
from taches.skills.create_plans import BRIEF_TEMPLATE, ROADMAP_TEMPLATE
import os

def test_consider_pareto():
    runner = CliRunner()
    result = runner.invoke(cli, ['consider', 'pareto', 'testing context'])
    assert result.exit_code == 0
    assert "Apply Pareto's principle to testing context" in result.output
    assert "<output_format>" in result.output

def test_plan_init_and_status():
    runner = CliRunner()
    with runner.isolated_filesystem():
        # Test init
        result = runner.invoke(cli, ['plan', 'init'])
        assert result.exit_code == 0
        assert "Initialized planning structure" in result.output
        assert os.path.exists('.planning/BRIEF.md')
        assert os.path.exists('.planning/ROADMAP.md')
        assert os.path.exists('.planning/phases')

        # Test status
        result = runner.invoke(cli, ['plan', 'status'])
        assert result.exit_code == 0
        assert "✅ BRIEF.md" in result.output
        assert "✅ ROADMAP.md" in result.output
````

## File: workflows/analyze-backend.md
````markdown
# Analyze Backend Workflow

## Purpose
Deep analysis of backend architecture, services, and patterns to document the server-side structure.

## Important Configuration
**ALWAYS check `.ab-method/structure/index.yaml` first** to determine where to save the output documentation. Do not assume paths - they are configurable by the user.

## Process

### 1. Initial Discovery
- Detect backend framework (Express, Django, Rails, Spring, etc.)
- Identify main language and runtime version
- Find entry point (server.js, app.py, main.go, etc.)
- Locate configuration files

### 2. API Architecture
- Map all API endpoints
- Document HTTP methods and routes
- Identify API versioning strategy
- Document request/response formats
- Analyze middleware chain

### 3. Database Layer
- Identify database type(s) (SQL, NoSQL, etc.)
- Document schema/models
- Map relationships between entities
- Identify migration strategy
- Document query patterns (ORM, raw SQL, etc.)

### 4. Authentication & Authorization
- Identify auth strategy (JWT, sessions, OAuth, etc.)
- Document user roles and permissions
- Map protected endpoints
- Analyze security middleware

### 5. Service Architecture
- Document service layer organization
- Identify business logic patterns
- Map internal service communication
- Document dependency injection patterns

### 6. External Integrations
- Third-party API integrations
- Message queues/brokers
- Cache layers (Redis, Memcached, etc.)
- File storage solutions
- Email/notification services

### 7. Background Jobs
- Job queue implementation
- Scheduled tasks/cron jobs
- Worker processes
- Event-driven processing

### 8. Error Handling & Logging
- Error handling patterns
- Logging strategy and tools
- Monitoring integration
- Debug configuration

### 9. Testing Strategy
- Unit test patterns
- Integration test setup
- API testing approach
- Test database configuration

## Output

### Location
Check `.ab-method/structure/index.yaml` for the output path. The workflow_outputs section will specify where to save the backend analysis results.

### backend-patterns.md Structure:
```markdown
# Backend Architecture

## Framework & Runtime
- Main framework and version
- Language and runtime version
- Key dependencies

## API Design
- Architecture style (REST, GraphQL, gRPC)
- Endpoint organization
- Versioning strategy
- Documentation approach

## Data Layer
- Database systems used
- Schema design patterns
- Query optimization strategies
- Caching strategy

## Authentication & Security
- Auth implementation
- Security measures
- Rate limiting
- CORS configuration

## Service Architecture
- Service organization
- Business logic patterns
- Dependency management
- Error boundaries

## External Services
- Third-party integrations
- Message systems
- Storage solutions
- Communication protocols

## Background Processing
- Job queue system
- Scheduled tasks
- Event processing
- Worker configuration

## DevOps & Deployment
- Environment configuration
- Container setup
- CI/CD pipeline
- Monitoring setup

## Testing Infrastructure
- Test strategies
- Mock patterns
- Test data management
- Coverage goals
```

## Key Files to Analyze
- package.json, requirements.txt, go.mod, pom.xml, etc.
- Main application entry point
- Route/controller definitions
- Model/schema definitions
- Database configuration
- Middleware configuration
- Environment configuration files
- Docker/deployment files
````

## File: workflows/analyze-frontend.md
````markdown
# Analyze Frontend Workflow

## Purpose
Deep analysis of frontend architecture, components, and patterns to document the client-side structure.

## Important Configuration
**ALWAYS check `.ab-method/structure/index.yaml` first** to determine where to save the output documentation. Do not assume paths - they are configurable by the user.

## Process

### 1. Initial Discovery
- Detect frontend framework (React, Vue, Angular, Svelte, etc.)
- Identify package.json/package-lock.json location
- Find main entry point (index.js, main.ts, app.tsx, etc.)
- Locate build configuration files

### 2. Component Analysis
- Map component hierarchy
- Identify reusable components vs page components
- Document component patterns (functional, class-based, etc.)
- Analyze prop drilling vs context/store usage

### 3. State Management
- Identify state management solution (Redux, MobX, Zustand, Context API, etc.)
- Document store structure
- Map data flow patterns
- Identify local vs global state usage

### 4. Routing Analysis
- Document routing library and configuration
- Map all routes and their components
- Identify protected routes
- Document navigation patterns

### 5. Styling Architecture
- CSS methodology (CSS Modules, Styled Components, Tailwind, etc.)
- Theme configuration
- Responsive design approach
- Component styling patterns

### 6. API Integration
- API client configuration
- Request/response handling
- Error handling patterns
- Data fetching strategies (REST, GraphQL, etc.)

### 7. Build & Bundle
- Build tool configuration (Webpack, Vite, Parcel, etc.)
- Code splitting strategy
- Asset optimization
- Environment configuration

### 8. Testing Setup
- Testing frameworks used
- Test file patterns
- Coverage configuration
- E2E testing setup

## Output

### Location
Check `.ab-method/structure/index.yaml` for the output path. The workflow_outputs section will specify where to save the frontend analysis results.

### frontend-patterns.md Structure:
```markdown
# Frontend Architecture

## Framework & Setup
- Main framework and version
- Key dependencies
- Development environment

## Component Architecture
- Component organization
- Naming conventions
- Composition patterns

## State Management
- Solution used
- Store structure
- Data flow diagram

## Routing
- Route definitions
- Navigation patterns
- Auth flow

## Styling System
- Methodology
- Theme structure
- Responsive approach

## API Layer
- Client setup
- Request patterns
- Error handling

## Build Configuration
- Tools used
- Optimization strategies
- Deployment setup

## Testing Strategy
- Unit testing approach
- Integration tests
- E2E coverage
```

## Key Files to Analyze
- package.json
- src/index.* or main entry
- src/App.* or root component
- Router configuration files
- Store/state configuration
- API client setup
- Build configuration files
````

## File: workflows/analyze-project.md
````markdown
# Analyze Project Workflow

## Purpose
Entry point orchestrator that deploys specialized subagents to analyze project architecture in parallel.

## Process

### 1. User Confirmation
Prompt the user with:
```
Project Architecture Analysis
=============================
I will deploy 7 specialized subagents to analyze your project in parallel:

1. Frontend Expert Agent - Will analyze client-side architecture, components, and patterns
2. Backend Architect Agent - Will analyze server-side architecture, APIs, and services
3. Tech Stack Analyzer - Will document all technologies, frameworks, and tools
4. Entry Points Mapper - Will map application entry points and startup flow
5. External Services Analyzer - Will identify third-party integrations and APIs
6. Constraints Documenter - Will capture technical limitations and architectural decisions
7. Testing Strategy Analyzer - Will document testing frameworks, patterns, and coverage

These agents will work simultaneously to create comprehensive architecture documentation.

Would you like to proceed with the full analysis, or prefer to analyze only specific parts?
- [1] Full Analysis (all 7 agents in parallel)
- [2] Frontend Only
- [3] Backend Only
```

### 2. Deploy Agents Based on Choice

#### Option 1: Full Analysis (Parallel Execution)
Deploy all agents simultaneously using Task tool:

```
Agents to deploy in parallel:
1. Task: "Analyze Frontend Architecture"
   - subagent_type: "frontend-developer"
   - prompt: "Analyze the frontend architecture following the workflow in .ab-method/core/analyze-frontend.md. Check .ab-method/structure/index.yaml for output paths and create comprehensive frontend-patterns.md documentation."

2. Task: "Analyze Backend Architecture"
   - subagent_type: "backend-architect"
   - prompt: "Analyze the backend architecture following the workflow in .ab-method/core/analyze-backend.md. Check .ab-method/structure/index.yaml for output paths and create comprehensive backend-patterns.md documentation."

3. Task: "Analyze Tech Stack"
   - subagent_type: "backend-architect"
   - prompt: "Analyze the project's technology stack and create docs/architecture/tech-stack.md. Document all languages, frameworks, databases, and tools used. Check package.json, requirements.txt, go.mod, etc."

4. Task: "Analyze Entry Points"
   - subagent_type: "backend-architect"
   - prompt: "Map all application entry points and create docs/architecture/entry-points.md. Document main files, routes, CLI commands, and how the application starts."

5. Task: "Analyze External Services"
   - subagent_type: "backend-architect"
   - prompt: "Identify all external services/APIs and create docs/architecture/external-services.md. Document third-party integrations, APIs consumed, cloud services, and dependencies."

6. Task: "Analyze Project Constraints"
   - subagent_type: "backend-architect"
   - prompt: "Document project constraints and create docs/architecture/project-constraints.md. Include technical limitations, business rules, compliance requirements, and architectural decisions."

7. Task: "Analyze Testing Strategy"
   - subagent_type: "general-purpose"
   - prompt: "Analyze the project's testing strategy and create docs/architecture/testing-strategy.md. Document test frameworks (Jest, Vitest, Pytest, etc.), test file patterns, test commands, coverage requirements, E2E testing setup, and any testing conventions. Check package.json scripts, test config files, and example test files."
```

#### Option 2: Frontend Only
Deploy single agent:
- Task: "Analyze Frontend Architecture"
- subagent_type: "frontend-developer"
- Same prompt as above

#### Option 3: Backend Only
Deploy single agent:
- Task: "Analyze Backend Architecture"
- subagent_type: "backend-architect"
- Same prompt as above

### 3. Post-Analysis
After agents complete their work:
1. Inform user that analysis is complete
2. List the documentation files created
3. Suggest next steps (e.g., review documentation, create tasks based on findings)

## Important Notes
- This workflow is **only an entry point** - it doesn't perform analysis itself
- All actual analysis work is delegated to specialized agents
- Agents work in parallel for maximum efficiency
- Each agent follows its own workflow (.ab-method/core/analyze-frontend.md or analyze-backend.md)
- Output paths are determined by `.ab-method/structure/index.yaml`
````

## File: workflows/create-mission.md
````markdown
# Create Mission Workflow

## Purpose
Execute one mission at a time, completing it entirely before moving to the next. Each mission uses specialized subagents for architecture and implementation.

## 🚨 Core Behavior
**RESPECT USER INSTRUCTIONS AND KEEP IT SIMPLE:**
- If user provides clear instructions → Follow them exactly, don't ask unnecessary questions
- Only ask when something is genuinely unclear or ambiguous
- Don't overcomplicate simple requests
- Trust the user knows what they want

## Critical Step
**ALWAYS check `.ab-method/structure/index.yaml` FIRST** to find task and mission document locations.

## Process

### 1. Identify Task and Current Context
**CRITICAL: If user provides clear, specific instructions, follow them exactly. Only ask questions if something is genuinely unclear.**

#### Initial Questions:
Ask user: "Which task are we creating a mission for? Please provide the task name."

#### Context Loading:
Based on `.ab-method/structure/index.yaml`, read from task folder:
1. **Read `progress-tracker.md` first** - Check mission summaries section for completed missions
2. **Check Mission Summaries** in progress tracker:
   - If summaries provide clear technical context → Use them
   - If summaries are unclear or missing details → Read full mission docs
3. **Only read full mission files** if summaries insufficient

#### Check User's Instructions First:
From progress tracker, identify the next uncompleted mission.

**If the user already provided specific, clear instructions in the progress tracker or their message:**
- ✅ Proceed directly to Step 3
- DO NOT ask unnecessary clarifying questions
- Trust the user knows what they want

**Only ask clarifying questions if:**
- The mission description is genuinely vague or ambiguous
- Critical technical details are missing (e.g., no API endpoint specified when needed)
- There's a conflict or contradiction in requirements

#### Mission Clarification (Only when unclear):

**If mission description is vague**, ask:
- "Can you describe exactly what needs to be built in this mission?"
- "What specific functionality should be working when this mission is complete?"
- "What should I be able to test or demo after this mission?"

**For Backend missions**, ask:
- "Which specific API endpoints need to be created/modified?"
- "What data models or database changes are required?"
- "Should this follow existing patterns in the codebase? Which ones?"
- "What authentication/validation rules apply?"
- "Are there specific error handling requirements?"

**For Frontend missions**, ask:
- "Which specific components need to be created/modified?"
- "Where exactly will this appear in the UI (which pages/routes)?"
- "What user interactions should be supported?"
- "Should this match existing component patterns? Which ones?"
- "What data does this component need from the backend?"
- "Are there specific styling/accessibility requirements?"

**For Full-stack missions**, ask:
- "What's the complete user flow from frontend action to backend response?"
- "Which APIs need to be created vs. which frontend components?"
- "How should errors be handled on both ends?"
- "What's the data flow and state management approach?"

**For Planning/Research missions**, ask:
- "What specific decision needs to be made?"
- "What are the key criteria for evaluation?"
- "Are there specific technologies/approaches to compare?"
- "What's the scope of research needed?"

#### Proceed When:
✓ User provided clear instructions → Follow them exactly
✓ OR all genuine ambiguities have been resolved

**IMPORTANT:** Do NOT over-clarify. If the user said "create a todo API", that's clear enough. Don't ask 20 questions.

### 3. Determine Mission Type
Based on clarified requirements, determine mission type:
- **Backend Mission** → Will use `.ab-method/utils/backend-mission.md`
- **Frontend Mission** → Will use `.ab-method/utils/frontend-mission.md`
- **Planning Mission** → Will use `.ab-method/utils/planning-mission.md`

### 4. Load Utils File and Gather Context
**CRITICAL: Read the appropriate utils file FIRST to understand what context is needed:**

1. **Read the relevant utils file** (backend-mission.md, frontend-mission.md, or planning-mission.md)
2. **Check `.ab-method/structure/index.yaml`** to find where architecture docs are located
3. **Based on the utils file guidance**, read the architecture files that are relevant for this mission type:
   - The utils file will specify which architecture docs to load
   - Use paths from index.yaml, don't hardcode them
   - Gather patterns, tech stack, and existing implementations as specified by utils

### 5. Create Mission Document
Create `mission-N-[description].md` in task folder with **DETAILED REQUIREMENTS** from Step 1:
```markdown
# Mission N: [Description]

## Status
Current: Brainstormed

## Objective
[SPECIFIC objective from user clarification - not generic]

## Detailed Requirements
[ALL clarified requirements from interactive gathering]

### Acceptance Criteria
- [ ] [Specific testable outcome 1]
- [ ] [Specific testable outcome 2]
- [ ] [Specific testable outcome 3]

### Technical Specifications
- **Files to Create/Modify**: [Specific file paths from clarification]
- **Patterns to Follow**: [Existing patterns user specified]
- **Integration Points**: [How this connects to other parts]
- **Constraints**: [Any limitations or requirements]

## Dependencies
- Previous missions: [What we're building on]
- External: [APIs, packages, etc.]

## Architecture Plan
(To be filled by architect agent)

## Implementation
(To be filled by developer agent)

## Files Modified
(Updated during development)

## Testing
(Test results and validation)
```

### 6. Validate Before Proceeding
**CRITICAL: Always prompt user with SPECIFIC details before implementation:**
```
Mission N document created with the following plan:

## Summary:
- **Objective**: [Repeat the specific objective]
- **Key Files**: [List the files that will be created/modified]
- **Patterns**: [Existing patterns that will be followed]
- **Acceptance Criteria**: [List the specific outcomes]

## Next Steps:
I will deploy [specific agents] to:
1. [Phase 1 description with specific agent]
2. [Phase 2 description with specific agent]

Does this plan accurately capture what you want for this mission?
If anything is unclear or needs adjustment, please let me know now.

Ready to move from 'Brainstormed' to 'Validated' status and proceed with implementation?
```

**Do NOT proceed until user explicitly confirms the plan is correct.**

## ❌ Never Accept These Vague Mission Descriptions:
- "Build the backend API" (which endpoints? what data?)
- "Create the frontend component" (which component? where? what props?)
- "Add authentication" (what type? where? what flows?)
- "Make it responsive" (which components? what breakpoints?)
- "Fix the styling" (what's wrong? which styles? what's the goal?)
- "Add validation" (for what? what rules? where displayed?)

## ✅ Instead, Get Specifics:
- "Create POST /api/todos endpoint that accepts title/description, saves to database, returns todo with ID"
- "Build TodoCard component for /dashboard that displays title, status toggle, delete button using existing Card pattern"
- "Add JWT authentication to /api/todos endpoints with 401 responses for unauthorized users"
- "Make TodoCard responsive: stack vertically on mobile, grid on desktop, test at 768px breakpoint"
- "Fix TodoCard button alignment - center buttons, match existing ButtonGroup spacing from UserCard"
- "Add client-side validation to todo form: required title, max 100 chars, show errors below inputs"

## Example: Interactive Mission Clarification

### Initial Mission from Progress Tracker:
"Mission 2: Frontend - Create todo table component"

### System Response (Too Vague):
"I need more details about this todo table component. Let me ask some questions:

1. **Where exactly will this table appear?** (which page/route?)
2. **What data should it display?** (which todo fields?)
3. **What user interactions are needed?** (view only, edit, delete, sort?)
4. **Should this follow existing table patterns?** (can you point me to similar tables?)"

User: "It goes on /dashboard page, shows todos from the API with title, status, created date. Users can mark complete and delete."

### System Follow-up:
"Good! Let me understand the details:

1. **Which API endpoint provides the todos?** (GET /api/todos?)
2. **What does the status field look like?** (boolean, enum, string?)
3. **How should mark complete work?** (toggle button, checkbox, PATCH request?)
4. **Delete confirmation needed?** (modal, inline confirm?)
5. **Any existing table components to match?** (like UserTable, ProductTable?)"

User: "GET /api/todos returns array with id, title, status boolean, createdAt. Toggle with PATCH /api/todos/:id. Delete needs confirmation modal. Follow the UserTable pattern in components/tables/"

### System Result:
"Perfect! Now I have everything needed:

## Mission Plan:
- **Objective**: Create TodoTable component for /dashboard page
- **API Integration**: GET /api/todos, PATCH /api/todos/:id, DELETE /api/todos/:id
- **Features**: Display title/status/date, toggle completion, delete with confirmation
- **Pattern**: Follow UserTable component structure in components/tables/
- **Acceptance Criteria**:
  - [ ] TodoTable renders todo data from GET /api/todos
  - [ ] Status toggles update backend via PATCH
  - [ ] Delete shows confirmation modal before DELETE request
  - [ ] Matches UserTable styling and structure

Ready to proceed?"

### 7. Execute Mission Based on Type

**CRITICAL: Assess if subagents are needed before deploying**

#### When to Skip Subagents (Direct Implementation):
**Implement directly WITHOUT subagents when:**
- ✅ Implementation is straightforward and follows existing patterns
- ✅ You have all necessary context (from summaries, utils, architecture docs)
- ✅ Changes are simple/incremental (adding field, fixing bug, small feature)
- ✅ Clear example exists in codebase to follow
- ✅ No complex architecture decisions needed

**Examples of direct implementation:**
- Adding a field to existing form (pattern already established)
- Creating simple CRUD endpoint (following existing API patterns)
- Building component matching existing ones (same structure/styling)
- Simple validation or error handling
- Minor refactoring with clear approach

#### When to Use Subagents:
**Deploy subagents when:**
- 🤖 Complex architecture decisions needed
- 🤖 Multiple approaches possible, need expert recommendation
- 🤖 Large/complex implementation requiring specialized knowledge
- 🤖 Need UI mockups before implementation
- 🤖 Specialized testing or QA needed
- 🤖 Working with unfamiliar tech stack

**Use the context gathered in Step 4 to guide intelligent agent deployment:**

#### For Backend Mission:

**First: Can this be implemented directly?**
- If following existing API patterns → Implement directly
- If simple CRUD with existing examples → Implement directly
- If complex or uncertain → Deploy agents

**Phase 1: Architecture Planning** (Only if needed)
Deploy available backend-focused agents (e.g., nextjs-backend-architect, sst-cloud-architect, backend-architect):
- Provide architecture patterns loaded in Step 4
- Include tech stack information
- Share existing endpoints and services
- Agent creates detailed architecture plan
- **Agent Output**: Creates `sub-agents-outputs/[agent-name]-architecture-[timestamp].md` documenting:
  - Architecture decisions made
  - Files that will be created/modified
  - Integration points identified
  - Dependencies and constraints

**Phase 2: Implementation**
Deploy specialized implementation agents based on mission needs:
- For API development: nextjs-backend-architect, backend-developer
- For serverless: sst-cloud-architect
- For specific frameworks: Use corresponding specialized agents
- **Agent Output**: Each agent creates `sub-agents-outputs/[agent-name]-implementation-[timestamp].md` documenting:
  - Specific files created/modified
  - Code patterns used
  - Configuration changes
  - Testing approach

#### For Frontend Mission:

**First: Can this be implemented directly?**
- If following existing component patterns → Implement directly
- If similar component exists to copy → Implement directly
- If complex UI or unclear design → Deploy agents

**Phase 1: UI/UX Planning** (Only if needed)
Deploy available frontend-focused agents (e.g., ascii-ui-mockup-generator, shadcn-ui-adapter):
- Provide component patterns loaded in Step 4
- Include design system/styling approach
- Share backend types if available
- **Agent Output**: Creates `sub-agents-outputs/[agent-name]-design-[timestamp].md` documenting:
  - UI mockups and layouts
  - Component hierarchy
  - Styling approach
  - User interaction flows

**Phase 2: Implementation**
Deploy specialized frontend agents based on mission requirements:
- For component creation: shadcn-ui-adapter, frontend-developer
- For testing: vitest-component-tester, playwright-e2e-tester
- For specific UI libraries: Use corresponding specialized agents
- **Agent Output**: Each agent creates `sub-agents-outputs/[agent-name]-implementation-[timestamp].md` documenting:
  - Components created/modified
  - Styling and theming applied
  - State management implementation
  - Accessibility features added

#### For Planning Mission:

**First: Can this be decided directly?**
- If decision is clear from requirements → Decide directly
- If simple evaluation needed → Research directly
- If complex trade-offs or multiple options → Deploy agents

**Research/Analysis** (Only if needed)
Deploy research and analysis agents (e.g., general-purpose, qa-code-auditor):
- **Agent Output**: Creates `sub-agents-outputs/[agent-name]-analysis-[timestamp].md` documenting:
  - Research findings
  - Recommendations
  - Trade-offs analyzed
  - Decision rationale

### 6.1 Agent Output Management
**After each agent completes its work:**

1. **Create Agent Output Document** in `sub-agents-outputs/[agent-name]-[action]-[timestamp].md`
2. **Update Mission Document** with agent summary:
   ```markdown
   ## Agent Activities
   - **[Agent Name]** ([timestamp]) - [Brief description]
     - Output: `sub-agents-outputs/[agent-name]-[action]-[timestamp].md`
     - Summary: [Key accomplishments]
     - Files: [List of files created/modified]
   ```
3. **Update Progress Tracker** with agent usage:
   - Link to agent output files
   - Track which agents were used for which tasks
   - Maintain agent usage history for learning

### 7. Update Progress Throughout

**Mission Status Flow:**
- Brainstormed → Created, awaiting validation
- Validated → Ready for implementation
- In dev → Actively developing
- Testing → Running tests
- Completed → Mission done

**Progress Tracker Updates:**
```markdown
## Task Status
Current: In dev

## Missions
- [x] Mission 1: Backend API - COMPLETED
  - Created: /api/todos endpoints
  - Status: Tested and working
- [ ] Mission 2: Frontend Table - IN DEV
  - Phase: Implementation
  - Next: Connect to API
```

### 8. Mission Completion
When mission is fully complete:

#### 1. Update Mission Document
- Set status to "Completed"
- Fill all sections (Architecture Plan, Implementation, Testing)

#### 2. Add Mission Summary to Progress Tracker
**CRITICAL: Add technical summary for next missions to reference**

Update progress tracker with:
```markdown
## Mission Summaries
### Mission N: [Description]
**Status**: Completed
**Technical Summary**:
- **Files Created/Modified**: [List with paths]
- **Key Implementations**: [What was built - APIs, components, functions]
- **Patterns Used**: [Specific patterns, libraries, approaches]
- **Data Flow**: [How data moves through the system]
- **Integration Points**: [What this connects to]
- **Important Notes**: [Gotchas, decisions, constraints for next missions]

**Agent Outputs**:
- `sub-agents-outputs/[agent]-[timestamp].md`
```

**Example Technical Summary**:
```markdown
### Mission 1: Backend - Create Todo API
**Status**: Completed
**Technical Summary**:
- **Files Created/Modified**:
  - `app/api/todos/route.ts` - GET/POST endpoints
  - `lib/db/schema.ts` - Todo table schema
  - `lib/types/todo.ts` - Todo TypeScript types
- **Key Implementations**:
  - RESTful API with Drizzle ORM
  - Todo CRUD operations (GET all, POST create)
  - Input validation with Zod
- **Patterns Used**:
  - Next.js App Router API routes
  - Drizzle schema-first approach
  - Centralized error handling middleware
- **Data Flow**: Client → API Route → Drizzle ORM → PostgreSQL
- **Integration Points**:
  - Exports `Todo` type from `lib/types/todo.ts`
  - Database connection via `lib/db/client.ts`
- **Important Notes**:
  - Use `Todo` type in frontend components
  - API returns ISO date strings, convert in frontend
  - Auth middleware not yet added (Mission 3)
```

#### 3. Update CLAUDE.md (If Needed)
**CRITICAL: Update CLAUDE.md if mission introduced significant structural changes**

Update CLAUDE.md when mission involves:
- ✅ **New features/pages** - Added new routes, major components, or user-facing features
- ✅ **Refactoring** - Changed project structure, moved files, reorganized code
- ✅ **New patterns** - Introduced new architectural patterns or conventions
- ✅ **New tech/libraries** - Added significant dependencies that affect workflow
- ✅ **Build/deploy changes** - Modified how project builds, tests, or deploys
- ✅ **API changes** - New endpoints, changed authentication, or major API restructuring

Do NOT update for:
- ❌ Minor bug fixes
- ❌ Small styling changes
- ❌ Content updates
- ❌ Simple CRUD operations following existing patterns

**What to add to CLAUDE.md:**
```markdown
## [Feature/Change Name]
- **Location**: [Where in codebase]
- **Purpose**: [What this is for]
- **Usage**: [How to work with it]
- **Important**: [Key notes for future development]
```

**Example CLAUDE.md Update:**
```markdown
## Todo Management Feature
- **Location**: `app/api/todos/` (API), `components/todos/` (UI)
- **Purpose**: Full CRUD for user todos with real-time updates
- **Usage**:
  - API: Use `Todo` type from `lib/types/todo.ts`
  - Frontend: Import components from `components/todos/`
  - Pattern: Follow Drizzle ORM + Next.js App Router pattern
- **Important**: Auth required for all todo endpoints (use `withAuth` middleware)
```

#### 4. Update Task Progress
- Mark mission as completed in missions list
- Update task status if all missions done

#### 5. Prompt User
"Mission N completed. Ready to start Mission N+1?"

## Key Principles
- **Respect user instructions** - If user is clear, follow exactly what they said
- **Keep it simple** - Don't overcomplicate straightforward tasks
- **Read summaries first** - Check progress tracker mission summaries before reading full docs
- **Avoid repetition** - Use previous mission context to avoid asking same questions
- **Ask only when unclear** - Only clarify genuine ambiguities, not obvious details
- **Trust the user** - They often know what they want; don't second-guess
- **Validation checkpoint** - User must validate plan before implementation
- **Utils delegation** - Mission reads utils, utils read architecture docs
- **One mission at a time** - Complete entirely before moving on
- **Technical summaries** - Always add detailed summary to progress tracker when completing

## Important Notes
- Mission workflow is independent - doesn't read architecture docs directly
- Utils files (backend/frontend/planning) handle architecture doc reading
- Always check `.ab-method/structure/index.yaml` for paths
- User validation is mandatory before moving from brainstormed to validated

## Example Flow
1. User: "Create next mission"
2. System: "Which task are we creating a mission for?"
3. User: "todo-table"
4. System:
   - Reads progress-tracker.md
   - Checks Mission Summaries section for completed missions
   - If Mission 1 summary exists and is clear → Uses it for context
   - If summary unclear → Reads full mission-1 doc
   - Identifies next mission (e.g., "Frontend - Todo Table Component")
   - Reads `.ab-method/utils/frontend-mission.md`
   - Checks `.ab-method/structure/index.yaml` for architecture doc paths
   - Reads relevant architecture docs
   - Has context from Mission 1 summary (API endpoints, types, patterns)
5. System: Creates mission doc with context from previous mission + architecture
6. System: "Please validate to proceed"
7. User: "Validated"
8. System: Deploys agents with pre-gathered context
9. When complete: Adds technical summary to progress tracker for Mission 3

## Remember
- Always ask for task name if not provided
- **Read mission summaries from progress tracker first** - avoid re-reading full docs
- Only read full mission docs if summaries insufficient
- Check `.ab-method/structure/index.yaml` for paths
- Delegate architecture reading to utils files
- Require validation before implementation
- Update status at each phase
- **Always create technical summary in progress tracker when mission completes**
````

## File: workflows/create-task.md
````markdown
# Create Task Workflow

## Purpose

Create a focused task following the AB Method principle: one task at a time to conserve context and avoid redundant implementations.

## 🚨 Core Behavior

**RESPECT USER INSTRUCTIONS AND KEEP IT SIMPLE:**

- If user provides clear requirements → Follow them exactly, don't ask unnecessary questions
- Only ask when something is genuinely unclear or ambiguous
- Don't overcomplicate simple requests
- Trust the user knows what they want

## Critical Step

**ALWAYS check `.ab-method/structure/index.yaml` FIRST** to find where task documents should be created.

## Process

### 1. Define Problem Statement

**CRITICAL: If user provides clear, specific requirements, follow them exactly. Only ask questions if something is genuinely unclear.**

#### Check User's Instructions First:

**If the user already provided specific, clear instructions:**

- ✅ Proceed directly to Step 2
- DO NOT ask unnecessary questions
- Trust the user knows what they want

**Only ask clarifying questions if:**

- The request is genuinely vague (e.g., "make it better")
- Critical technical details are missing
- There's a conflict or contradiction

#### Initial Questions (Only when unclear):

- **Problem**: What needs to be solved?
- **Context**: What should we use, follow, or pay attention to?
- **End Result**: What should the final solution look like?

#### Follow-up Questions (Only when necessary):

**If the problem is vague**, ask:

- "Can you describe a specific user action or scenario?"
- "What's currently broken or missing?"
- "What triggered this need?"

**For file/code modifications**, ask:

- "Which specific files or components need to be modified?"
- "Can you point me to an example in the codebase?"
- "Should this follow a pattern from existing code?"

**For new features**, ask:

- "Where in the application will this appear?"
- "Which existing features will this interact with?"
- "Do you have a design or mockup?"

**For data/API changes**, ask:

- "What data fields are involved?"
- "Which endpoints need to be created/modified?"
- "What's the data flow (frontend → backend → database)?"

**For UI/UX tasks**, ask:

- "Can you describe the user interaction step-by-step?"
- "Which pages/screens are affected?"
- "Are there similar components I should match?"

**For technical constraints and code guidance**, ask:

- "Are there specific coding standards or patterns I should follow?"
- "Which existing components or services should I reuse or avoid?"
- "Are there particular libraries, frameworks, or versions I must use?"
- "What are the testing requirements for this task?"
- "Are there performance considerations or constraints?"
- "Should this follow any specific file naming or organization patterns?"

#### Proceed When:

✓ User provided clear instructions → Follow them exactly
✓ OR all genuine ambiguities have been resolved

**IMPORTANT:** Do NOT over-clarify. If the user said "add a search feature", and they explained what to search, that's clear enough.
✓ Technical constraints and coding patterns clarified
✓ Testing requirements and expectations defined
✓ Performance considerations identified (if applicable)

### 2. Analyze Project Context

**CRITICAL: Before creating any missions, understand the existing codebase:**

1. **Check `.ab-method/structure/index.yaml`** for architecture doc locations
2. **Read architecture documentation** to understand:

   - `tech-stack.md` - What technologies are in use
   - `entry-points.md` - Existing routes and entry points
   - `frontend-patterns.md` - Component structure and state management
   - `backend-patterns.md` - API patterns and database approach
   - `external-services.md` - Third-party integrations
   - `project-constraints.md` - Limitations and requirements
   - `testing-strategy.md` - Test frameworks, patterns, and commands

3. **Analyze relevant code areas** based on the problem:

   - Search for similar existing implementations
   - Understand file organization patterns
   - Identify reusable components/services
   - Check for existing types/models related to the task

4. **Extract technical context for documentation**:
   - Code constraints: File naming conventions, coding standards, linting rules
   - Architecture hints: Patterns to follow, services to reuse, integration points
   - Tech stack requirements: Required libraries/frameworks, versions, dependencies
   - API constraints: Endpoint naming, authentication patterns, data validation
   - File organization: Directory structure, import/export patterns
   - Testing requirements: Coverage expectations, test frameworks, file patterns
   - Performance considerations: Caching strategies, optimization requirements

### 3. Identify Task Type

Based on problem AND project analysis:

- **Frontend**: Client-side only
- **Backend**: Server-side only
- **Full-stack**: Both frontend and backend

#### Task Complexity Assessment:

**Simple Tasks** (Single mission - combine all steps):

- Adding a single field to an existing form
- Creating a basic CRUD operation for an existing entity
- Simple component styling changes
- Adding validation to an existing field
- Creating a straightforward utility function
- Basic text/content updates
- Simple configuration changes
- Adding a single endpoint that follows existing patterns

**Complex Tasks** (Multiple missions - break down):

- New feature with multiple components and backend changes
- Implementing authentication/authorization
- Complex data relationships or new entities
- Multi-step user flows
- Integration with external services
- Major refactoring or architectural changes
- Features requiring multiple API endpoints
- Tasks involving file uploads, payments, or complex business logic

### 4. Create Task Document

Based on `.ab-method/structure/index.yaml`, create a task folder with:

```
tasks/[task-name]/
  progress-tracker.md
  sub-agents-outputs/
```

### 5. Initialize Progress Tracker with All Missions

Create `progress-tracker.md` with:

```markdown
# Task: [Task Name]

## Task Status

Current: Brainstormed

## Problem Statement

[User's problem description]

## Context & Constraints

- [What to use/follow]
- [Any limitations]
- [User requirements]

## Expected Outcome

[Description of end result]

## Task Type

[Frontend/Backend/Full-stack]

## Technical Context

### Code Constraints

- [File naming conventions to follow]
- [Coding standards and linting rules]
- [Specific patterns from existing codebase]

### Architecture Hints

- [Existing services/components to reuse]
- [Patterns to follow from similar implementations]
- [Integration points with current architecture]

### Tech Stack Requirements

- [Required libraries/frameworks and versions]
- [Dependencies to avoid or prefer]
- [Environment-specific considerations]

### API Constraints

- [Endpoint naming conventions]
- [Authentication/authorization requirements]
- [Data validation patterns]

## Code Guidance

### File Organization

- [Where to place new files based on project structure]
- [Directory conventions to follow]
- [Import/export patterns]

### Testing Requirements

- [Test coverage expectations]
- [Test file naming and placement patterns]
- [Testing frameworks and utilities to use]

### Performance Considerations

- [Caching strategies to implement]
- [Optimization requirements]
- [Resource usage constraints]

## Missions

- [ ] Mission 1: [Frontend/Backend] - [Specific action based on project analysis]
- [ ] Mission 2: [Frontend/Backend] - [Build on Mission 1]
- [ ] Mission 3: [Frontend/Backend] - [Build on Mission 2]
- [ ] Mission N: [Frontend/Backend] - [Continue as needed]

## Mission Summaries

_Technical summaries of completed missions - used by future missions to understand context without reading full docs_

### Mission 1: [Description]

(Will be filled when mission completes)

### Mission 2: [Description]

(Will be filled when mission completes)

## Agent Usage Tracking

_Agents used across all missions will be tracked here_

### Mission 1 Agents

- (To be updated during mission execution)

### Mission 2 Agents

- (To be updated during mission execution)

## Sub-Agent Outputs

_Links to detailed agent outputs stored in sub-agents-outputs/ folder_

## Notes

- Task created: YYYY-MM-DD
- Status: Brainstormed → Validated → In dev → Testing → Completed
- All missions defined upfront based on problem analysis
- Each mission builds incrementally on previous ones
- Agent outputs tracked for context window optimization
```

### 6. Define All Missions Based on Task Type and Project Analysis

**IMPORTANT: Define missions based on actual project structure discovered in Step 2, not generic templates**

#### For Simple Tasks:

**Create a single compact mission that includes all necessary steps**

##### Simple Frontend Tasks:

- Mission 1: Frontend - [Complete implementation including component creation, styling, state management, and testing in one mission]

##### Simple Backend Tasks:

- Mission 1: Backend - [Complete implementation including database changes, API endpoint, validation, and testing in one mission]

##### Simple Full-stack Tasks:

- Mission 1: Full-stack - [Complete end-to-end implementation including backend API, frontend component, and integration in one mission]

#### For Complex Tasks:

**Break down into logical, sequential missions**

##### Complex Frontend Tasks:

- Mission 1: Frontend - [Core component structure based on frontend-patterns.md]
- Mission 2: Frontend - [State management and data flow]
- Mission 3: Frontend - [Advanced features and interactions]
- Mission N: Frontend - [Testing and polish]

##### Complex Backend Tasks:

- Mission 1: Backend - [Database schema and core models]
- Mission 2: Backend - [API endpoints and business logic]
- Mission 3: Backend - [Advanced features and integrations]
- Mission N: Backend - [Testing and optimization]

##### Complex Full-stack Tasks (Backend First - Default):

**Note: We start with backend to provide ready types and data for frontend (unless user prefers otherwise)**

- Mission 1: Backend - [Core data model and primary API]
- Mission 2: Backend - [Additional endpoints and business logic]
- Mission 3: Frontend - [Core UI components using backend types]
- Mission 4: Frontend - [Advanced features and user interactions]
- Mission N: Full-stack - [Integration testing and refinement]

##### Complex Full-stack Tasks (Frontend First - If User Requests):

- Mission 1: Frontend - [Core UI and user flow]
- Mission 2: Frontend - [Advanced interactions and state management]
- Mission 3: Backend - [API matching frontend requirements]
- Mission 4: Backend - [Additional backend features and validation]
- Mission N: Full-stack - [Integration and end-to-end testing]

### 7. Confirm with User

Show the task document with all missions and ask:
"I've created the task with all missions defined. Task status is set to 'Brainstormed'. For full-stack tasks, I've started with backend missions to provide ready types and data for the frontend. Ready to validate and start Mission 1?"

When user confirms, update status to 'Validated' and begin implementation.

## Key Principles

- **Respect user instructions** - If user is clear, follow exactly what they said
- **Keep it simple** - Don't overcomplicate straightforward requests
- **Ask only when unclear** - Only clarify genuine ambiguities, not obvious details
- **Trust the user** - They often know what they want; don't second-guess
- **One task at a time** - Maintain focus, conserve context
- **Complexity-driven mission planning** - Single missions for simple tasks, multiple missions only when genuinely complex
- **All missions upfront** - Define complete roadmap when creating task
- **Backend first for complex full-stack** - Easier types and ready data for frontend
- **Avoid duplication** - Check if similar work was done in previous tasks
- **Compact simplicity** - Don't over-engineer simple operations

## ❌ Never Accept These Vague Requests:

- "Make it better"
- "Fix the bug" (which bug? where?)
- "Add some tests" (for what? which files?)
- "Improve performance" (of what specifically?)
- "Make it look nice" (which component? what style?)
- "Add CRUD operations" (for what entity? which endpoints?)
- "Refactor the code" (which code? why? what's the goal?)

## ✅ Instead, Get Specifics:

- "Make the login form validation show inline errors"
- "Fix the 404 error when deleting users from admin panel"
- "Add unit tests for the payment service calculateTax function"
- "Improve query performance for /api/reports endpoint"
- "Update TodoCard component to match the new design system"
- "Add CRUD for products with images and categories"
- "Refactor auth middleware to use JWT instead of sessions"

## Example: Interactive Information Gathering

### Initial Request:

User: "I want to add a search feature"

### System Response (Too Vague):

"I need more details to create a proper task. Let me ask some questions:

1. **What type of search?** (users, products, content, etc.)
2. **Where will the search appear?** (header, specific page, modal?)
3. **What fields should be searchable?**"

User: "Search for products on the shop page"

### System Follow-up:

"Good! Let me understand better:

1. **Which fields?** (name, description, category, price range?)
2. **Real-time or on submit?**
3. **Any existing search components I should follow?**"

User: "Search by name and category, real-time like the user filter"

### System Final Clarification:

"Perfect! Let me confirm:

- Add product search to shop page
- Search by: name and category
- Real-time filtering (like existing user filter at /components/UserFilter.tsx)
- Should this also include the dropdown filter pattern?

One more thing: **Which API endpoint handles products?**"

User: "/api/products - it already has query params support"

### System Result:

"Great! Now I have everything needed. Analyzing project..."

_[Proceeds to Step 2 with clear context]_

**Complexity Assessment:** This is a complex task (new feature with multiple components)

With missions (after analyzing project):

- Mission 1: Backend - Extend /api/products query params for search
- Mission 2: Frontend - Create ProductSearch component using UserFilter pattern
- Mission 3: Frontend - Integrate search into shop page with real-time updates
- Mission 4: Full-stack - Add debouncing and loading states

## Simple Task Example

### Initial Request:

User: "Add an email field to the user registration form"

### System Response:

"I need to understand the scope:

1. **Which registration form?** (path/component name)
2. **Any specific validation rules?**
3. **Should this be optional or required?**"

User: "The /register page form, required field with email validation"

### System Analysis:

_[Analyzes project and finds existing form validation patterns]_

**Complexity Assessment:** This is a simple task (single field addition with existing patterns)

**Task Created with Single Mission:**

- Mission 1: Full-stack - Add required email field to registration form with validation, following existing form patterns and validation rules in UserForm component

## Remember

- **ALWAYS analyze project context first** - Never create generic missions
- Check `.ab-method/structure/index.yaml` for paths
- Read ALL architecture docs before defining missions
- Every mission must specify Frontend/Backend/Full-stack
- Define missions based on discovered patterns, not templates
- Default to backend-first for full-stack tasks
- Each mission incrementally builds on the previous
- Keep task document as working scratchpad
````

## File: workflows/duplicate-and-analyze.md
````markdown
# Duplicate and Analyze Workflow

## Purpose
Duplicate a specific file and perform a refactoring analysis on it.

## Process

1.  **Duplicate File**
    - Takes a target file path.
    - Creates a copy (e.g., `filename_copy.ext` or `filename.bak`).

2.  **Analyze Code**
    - Runs a code quality and refactoring analysis on the *duplicated* file.
    - Suggests improvements based on best practices.

## Output
- A report of the analysis.
- The duplicated file remains for reference.
````

## File: workflows/extend-task.md
````markdown
# Extend Task Workflow

## Purpose
Add new missions to an existing task after initial missions have been completed. This is useful when:
- Requirements change during development
- New features need to be added to an ongoing task
- Additional functionality is discovered after initial planning
- User wants to expand the scope of a task

## Critical Step
**ALWAYS check `.ab-method/structure/index.yaml` FIRST** to find where task documents are stored.

## Process

### 1. Identify Task to Extend
Ask user: "Which task would you like to extend? Please provide the task name."

### 2. Locate and Review Task Progress
Based on `.ab-method/structure/index.yaml`, find and read:
```
tasks/[task-name]/
  progress-tracker.md
  mission-*.md (all existing missions)
```

### 3. Display Current Task State
Show user the current task status:
```
Extending Task: [Task Name]
========================
Task Status: [Current Status]

Current Missions:
✓ Mission 1: [Name] - COMPLETED
✓ Mission 2: [Name] - COMPLETED
⏳ Mission 3: [Name] - [Status]
○ Mission 4: [Name] - [Status]

[Show mission summaries from progress tracker if available]
```

### 4. Gather New Mission Requirements
Ask user: "What new missions would you like to add to this task? Please describe what needs to be accomplished."

**If user provides clear instructions:**
- ✅ Follow them exactly
- ✅ Create missions based on their description
- ✅ Don't ask unnecessary clarifying questions

**If user's description is vague:**
- Ask clarifying questions similar to create-mission workflow:
  - "What specific functionality should be working when this mission is complete?"
  - "What should I be able to test or demo after this mission?"
  - For backend: "Which specific API endpoints need to be created/modified?"
  - For frontend: "Which specific components need to be created/modified?"

### 5. Determine Mission Numbers
Check existing missions in progress tracker to determine the next mission number:
- If Mission 5 is the last → New missions start at Mission 6
- Ensure sequential numbering

### 6. Create New Mission Documents
For each new mission, create `mission-N-[description].md` in the task folder following the same format as create-mission workflow:

```markdown
# Mission N: [Description]

## Status
Current: Brainstormed

## Objective
[SPECIFIC objective from user requirements]

## Detailed Requirements
[ALL requirements from user]

### Acceptance Criteria
- [ ] [Specific testable outcome 1]
- [ ] [Specific testable outcome 2]
- [ ] [Specific testable outcome 3]

### Technical Specifications
- **Files to Create/Modify**: [Specific file paths]
- **Patterns to Follow**: [Existing patterns]
- **Integration Points**: [How this connects to other parts]
- **Constraints**: [Any limitations or requirements]

## Dependencies
- Previous missions: [What we're building on]
- External: [APIs, packages, etc.]

## Architecture Plan
(To be filled by architect agent if needed)

## Implementation
(To be filled by developer agent)

## Files Modified
(Updated during development)

## Testing
(Test results and validation)
```

### 7. Update Progress Tracker
Add new missions to the progress tracker:

```markdown
## Missions
- [x] Mission 1: [Name] - COMPLETED
- [x] Mission 2: [Name] - COMPLETED
- [ ] Mission 3: [Name] - [Status]
- [ ] Mission 4: [Name] - [Status]
- [ ] Mission 5: [New Mission Name] - Brainstormed  ← NEW
- [ ] Mission 6: [New Mission Name] - Brainstormed  ← NEW
```

### 8. Update Task Status
If task was marked as "Completed", change status to "In dev" or "Validated" (depending on whether missions are validated).

### 9. Validate Before Proceeding
Show user summary of new missions:
```
Task extended with the following new missions:

## New Missions Added:
- **Mission N**: [Description]
  - Objective: [Objective]
  - Key Files: [Files that will be created/modified]
  - Acceptance Criteria: [List outcomes]

- **Mission N+1**: [Description]
  - [Same details]

## Updated Task Status:
- Previous status: [Old Status]
- New status: [New Status]
- Total missions: [Count]

Ready to proceed with Mission N?
```

### 10. Load Context for New Missions
**CRITICAL: Read mission summaries from progress tracker** to understand what was built in previous missions:
- Use completed mission summaries for context
- Only read full mission docs if summaries insufficient
- Gather architecture context similar to create-mission workflow

### 11. Determine Mission Types
Based on requirements, determine mission types:
- **Backend Mission** → Will use `.ab-method/utils/backend-mission.md`
- **Frontend Mission** → Will use `.ab-method/utils/frontend-mission.md`
- **Planning Mission** → Will use `.ab-method/utils/planning-mission.md`

### 12. Load Utils Files and Architecture Context
For each new mission:
1. Read the relevant utils file (backend-mission.md, frontend-mission.md, or planning-mission.md)
2. Check `.ab-method/structure/index.yaml` for architecture doc paths
3. Load relevant architecture documentation as specified by utils file
4. Use context from previous missions (from summaries)

### 13. Enhance Mission Documents with Context
Update mission documents with:
- Dependencies from previous missions
- Integration points with existing code
- Patterns to follow from architecture docs
- Technical constraints from previous work

## Key Principles
- **Respect user instructions** - If user is clear, follow exactly what they said
- **Maintain context** - Use previous mission summaries to understand what exists
- **Sequential numbering** - Ensure missions are numbered correctly
- **Update status** - Change task status appropriately when extending
- **Validation checkpoint** - User should validate new missions before implementation
- **Read summaries first** - Check progress tracker mission summaries before reading full docs
- **One mission at a time** - Complete missions sequentially, even when extending

## Important Notes
- Always check `.ab-method/structure/index.yaml` for paths
- Use mission summaries from progress tracker for context
- Only read full mission docs if summaries insufficient
- Maintain sequential mission numbering
- Update task status when extending completed tasks
- Follow same mission creation pattern as create-mission workflow

## Example Flow
1. User: "/extend-task"
2. System: "Which task would you like to extend?"
3. User: "todo-management"
4. System:
   - Reads progress-tracker.md
   - Shows current missions (1-4 completed)
   - "What new missions would you like to add?"
5. User: "Add Mission 5: Add filtering and sorting to the todo table, Mission 6: Add bulk actions"
6. System:
   - Creates mission-5-filtering-sorting.md
   - Creates mission-6-bulk-actions.md
   - Updates progress tracker
   - Shows summary: "Added 2 new missions. Ready to start Mission 5?"
7. User: "Yes"
8. System: Proceeds with Mission 5 using create-mission workflow logic

## Remember
- Always ask for task name if not provided
- Show current mission progress before extending
- Use mission summaries for context, not full docs
- Maintain sequential mission numbering
- Update task status appropriately
- Follow create-mission pattern for mission creation
- Validate new missions before implementation
````

## File: workflows/resume-mission.md
````markdown
# Resume Mission Workflow

## Purpose
Resume an in-progress mission from exactly where it was paused, maintaining context and continuing implementation.

## Critical Step
**ALWAYS check `.ab-method/structure/index.yaml` FIRST** to find task and mission document locations.

## Process

### 1. Identify Task and Mission
Ask user: "Which task and mission would you like to resume? Please provide the task name and mission number."

### 2. Load Context
Based on `.ab-method/structure/index.yaml`, read:
- `tasks/[task-name]/progress-tracker.md` - Overall task status
- `tasks/[task-name]/mission-N-[description].md` - Specific mission document
- Previous mission files - For dependencies and context

### 3. Analyze Mission State
From mission document, identify:
- **Current Status**: Brainstormed/Validated/In dev/Testing/Completed
- **Architecture Plan**: What's been planned (if any)
- **Implementation Progress**: What's been done, what remains
- **Files Modified**: Track changes already made
- **Last Action**: Where we stopped

### 4. Display Resume Context
Show user:
```
Resuming Mission N: [Description]
========================
Task: [Task Name]
Mission Status: [In dev]

Progress:
✓ Architecture plan created
✓ Backend models implemented
⏳ API endpoints - 2 of 4 completed
○ Testing pending

Last action: Created GET /api/todos endpoint
Next step: Implement POST /api/todos endpoint

Ready to continue?
```

### 5. Resume Based on Status

#### If Status: Brainstormed
- Prompt user to validate before continuing
- "Mission is in Brainstormed status. Please review and validate to proceed."

#### If Status: Validated
- Determine mission type (backend/frontend/planning)
- Load appropriate utils file
- Start Phase 1 (Architecture) where appropriate

#### If Status: In dev
- Check which phase (Architecture or Implementation)
- Load appropriate utils file and agent
- Continue from exact breakpoint marked in mission doc

#### If Status: Testing
- Run remaining tests
- Fix any failures
- Complete validation

### 6. Continue Mission Execution

#### For Backend Mission in Progress:
Load `.ab-method/utils/backend-mission.md` and:
- If architecture incomplete → Resume with backend-architect agent
- If implementation incomplete → Resume with backend-developer agent
- Check mission doc for specific breakpoints

#### For Frontend Mission in Progress:
Load `.ab-method/utils/frontend-mission.md` and:
- If UX planning incomplete → Resume with UX expert agent
- If implementation incomplete → Resume with frontend-developer agent
- Check mission doc for specific breakpoints

### 7. Update Progress Continuously
As work resumes, update:
- Mission document sections
- Progress tracker
- Mark completed items with ✓
- Update "Last action" and "Next step"

### 8. Handle Blockers
If mission was blocked:
- Review blocker notes in mission doc
- Ask user for clarification if needed
- Document resolution
- Continue from unblocked point

## Status Recovery Guide

```markdown
## Mission Status Reference
- Brainstormed → Need validation
- Validated → Start architecture phase
- In dev → Check phase and continue
- Testing → Run tests and validate
- Completed → Mission done, check next
```

## Example Resume Flow

1. User: "Resume mission"
2. System: "Which task and mission to resume?"
3. User: "todo-table, mission 2"
4. System: Reads mission-2-frontend-table.md
5. System: "Mission 2 is In dev, frontend components 60% complete. Ready to continue?"
6. User: "Yes"
7. System: Loads frontend-mission.md utils
8. System: Resumes with frontend-developer agent from breakpoint

## Important Notes
- Always show current state before resuming
- Mission reads utils, utils read architecture docs
- Continue from exact breakpoint, don't repeat work
- Update documents in real-time
- Handle interrupted phases gracefully

## Remember
- Ask for task and mission if not provided
- Check `.ab-method/structure/index.yaml` for paths
- Read mission document for exact state
- Delegate to appropriate utils file
- Maintain continuity from pause point
````

## File: workflows/resume-task.md
````markdown
# Resume Task Workflow

## Purpose
Resume an existing task from the exact breakpoint where we left off, maintaining context and progress.

## Critical Step
**ALWAYS check `.ab-method/structure/index.yaml` FIRST** to find where task documents are stored.

## Process

### 1. Identify Task to Resume
Ask user: "Which task would you like to resume? Please provide the task name or let me list available tasks."

### 2. Locate Task Progress
Based on `.ab-method/structure/index.yaml`, find and read:
```
tasks/[task-name]/
  progress-tracker.md
  mission-*.md (if any exist)
```

### 3. Analyze Current State
From `progress-tracker.md`, identify:
- Task status (Brainstormed/Validated/In dev/Testing/Completed)
- Which missions are completed ✓
- Which mission is currently in progress
- What was the last action taken
- Any notes or blockers from last session

### 4. Display Resume Context
Show user:
```
Resuming Task: [Task Name]
========================
Task Status: [In dev]

Mission Progress:
✓ Mission 1: [Name] - COMPLETED
✓ Mission 2: [Name] - COMPLETED
⏳ Mission 3: [Name] - IN PROGRESS
  Last action: [What was done]
  Next step: [What needs to be done]
○ Mission 4: [Name] - PENDING

Ready to continue from Mission 3?
```

### 5. Check for Dependencies
Before resuming:
- Review completed missions for outputs/artifacts
- Check if any files were modified since last session
- Verify external dependencies are still available
- Look for any mission-specific documentation

### 6. Resume Strategy

#### If Mission is Partially Complete:
1. Read the mission file (if exists)
2. Review any code/files created in that mission
3. Continue from the exact breakpoint
4. Update progress tracker as you go

#### If Starting a New Mission:
1. Review outputs from previous mission
2. Use knowledge gained from completed missions
3. Create mission file: `mission-N-[description].md`
4. Begin implementation

### 7. Update Progress Tracker
As you work, update `progress-tracker.md`:
```markdown
## Task Status
Current: In dev

## Missions
- [x] Mission 1: Backend - Models created
- [x] Mission 2: Backend - API endpoints done
- [ ] Mission 3: Frontend - Components (IN PROGRESS)
  - Last: Created base component structure
  - Next: Add state management
- [ ] Mission 4: Frontend - API integration
```

Update task status as appropriate:
- **Brainstormed** → When task is defined but not started
- **Validated** → When approach is confirmed and ready to start
- **In dev** → Active development in progress
- **Testing** → Implementation complete, testing phase
- **Completed** → All missions done and tested

## Breakpoint Recovery

### What to Save at Each Breakpoint:
- Current mission status
- Files created/modified
- Decisions made
- Blockers encountered
- Next immediate step

### Example Breakpoint Note:
```markdown
## Session Notes (YYYY-MM-DD HH:MM)
- Stopped at: Mission 3, step 2
- Created: TodoList.tsx, TodoItem.tsx
- Issue: Need to clarify sorting requirements
- Resume: Implement state management in TodoList
```

## Remember
- Check `.ab-method/structure/index.yaml` for task location
- Read all existing progress before resuming
- Maintain continuity from previous sessions
- Update progress tracker frequently
- Each mission builds on previous knowledge
````

## File: workflows/test-mission.md
````markdown
# Test Mission Workflow

## Purpose
Create comprehensive tests for implemented features by analyzing the codebase and following the project's testing strategy. This workflow is typically run when implementation missions reach "Testing" status.

## Critical Step
**ALWAYS check `.ab-method/structure/index.yaml` FIRST** to find task and documentation locations.

## Process

### 1. Identify Task and Implementations
Ask user: "Which task are we creating tests for? Please provide the task name."

### 2. Load Task Context
Based on `.ab-method/structure/index.yaml`, read from task folder:
- `progress-tracker.md` - See what has been implemented
- All completed mission files - Understand what was built
- Identify files that were created/modified

### 3. Load Testing Strategy
**CRITICAL: Read testing-strategy.md to understand project's testing approach:**
1. **Check `.ab-method/structure/index.yaml`** for testing-strategy.md location
2. **Read `testing-strategy.md`** to understand:
   - Test frameworks (Jest, Vitest, Pytest, etc.)
   - Test file patterns (*.test.js, *.spec.ts, test_*.py)
   - Test commands (npm test, pytest, go test)
   - Coverage requirements
   - E2E testing setup
   - Existing test examples

### 4. Analyze Implementation
**Review what needs testing from completed missions:**
1. **Backend implementations**:
   - New API endpoints
   - Service functions
   - Database models
   - Validation logic

2. **Frontend implementations**:
   - New components
   - Custom hooks
   - State management
   - User interactions

3. **Integration points**:
   - API calls
   - Database operations
   - External service calls

### 5. Search for Existing Test Patterns
**Find and analyze existing tests in the codebase:**
- Search for test files matching the pattern from testing-strategy.md
- Understand test structure and conventions
- Identify reusable test utilities
- Find mock/stub patterns

### 6. Create Test Mission Document
Create `mission-N-test-[description].md` in task folder:
```markdown
# Mission N: Test - [Description]

## Status
Current: Brainstormed

## Test Scope
[What implementations are being tested]

## Testing Strategy
- Framework: [From testing-strategy.md]
- Test types: [Unit/Integration/E2E]
- Coverage target: [From requirements]

## Test Plan
(To be filled by test architect)

## Implementation
(To be filled during test creation)

## Files Created/Modified
(Updated during development)

## Test Results
(Test execution results)
```

### 7. Validate Before Proceeding
**CRITICAL: Always prompt user before implementation:**
```
Test Mission document created and status is 'Brainstormed'.
Testing scope includes: [list implementations to test]
Using [framework] with [test patterns].
Ready to proceed with test creation?
```

Wait for user confirmation before continuing.

### 8. Execute Test Mission

**Phase 1: Test Architecture (general-purpose agent)**
Deploy with gathered context:
```
Task: "Plan test coverage for [implementations]"
Context provided:
- Testing strategy from testing-strategy.md
- Implemented features from previous missions
- Existing test patterns from codebase
- Files that need testing

Agent should:
1. Identify all testable units
2. Plan test file structure
3. Define test scenarios
4. Determine mock requirements
5. Document test plan in mission file
```

**Phase 2: Test Implementation (general-purpose agent)**
Deploy with test plan:
```
Task: "Implement tests for [implementations]"
Context provided:
- Test plan from mission doc
- Testing framework and patterns
- Implementation details to test
- Existing test utilities

Agent should:
1. Create test files following patterns
2. Write comprehensive test cases
3. Implement mocks/stubs as needed
4. Run tests and ensure passing
5. Update coverage metrics
```

### 9. Update Progress Throughout

**Mission Status Flow:**
- Brainstormed → Created, awaiting validation
- Validated → Ready for test creation
- In dev → Actively writing tests
- Testing → Running test suite
- Completed → All tests passing

**Progress Tracker Updates:**
```markdown
## Task Status
Current: Testing

## Missions
- [x] Mission 1: Backend - API Implementation - COMPLETED
- [x] Mission 2: Frontend - UI Components - COMPLETED
- [ ] Mission 3: Test - Full Coverage - IN DEV
  - Unit tests: 15/20 written
  - Integration tests: 5/5 written
  - Coverage: 85%
```

### 10. Mission Completion
When all tests are complete:
1. Run full test suite
2. Verify coverage meets requirements
3. Update mission status to "Completed"
4. Update progress tracker
5. Document final coverage metrics
6. Update original implementation missions from "Testing" to "Completed"

## Key Principles
- **Always load testing-strategy.md first** - Understand project's approach
- **Test what was actually built** - Focus on new implementations
- **Follow existing patterns** - Match test style and structure
- **Comprehensive coverage** - Unit, integration, and E2E as needed
- **Fast feedback** - Tests should run quickly
- **Clear test names** - Describe what is being tested

## Test Types to Create

### Unit Tests
- Individual functions/methods
- Mock external dependencies
- Edge cases and error conditions
- Pure logic testing

### Integration Tests
- Component interactions
- API endpoint testing
- Database operations
- Service layer testing

### Component Tests (Frontend)
- Rendering and state
- User interactions
- Props and outputs
- Accessibility

### E2E Tests (If configured)
- User workflows
- Critical paths
- Cross-system integration

## Example Flow
1. User: "Create test mission"
2. System: "Which task are we creating tests for?"
3. User: "todo-table"
4. System:
   - Reads progress-tracker.md to see completed missions
   - Reads testing-strategy.md for test framework and patterns
   - Analyzes implemented files from missions
   - Searches for existing test examples
5. System: Creates test mission doc with plan
6. System: "Ready to create tests for TodoTable component and /api/todos endpoints?"
7. User: "Yes"
8. System: Deploys agents to create comprehensive tests

## Remember
- Check `.ab-method/structure/index.yaml` for paths
- Load testing-strategy.md before creating any tests
- Analyze actual implementations from completed missions
- Follow project's existing test patterns
- Ensure tests actually run and pass
- Update coverage metrics
````

## File: workflows/update-architecture.md
````markdown
# Update Architecture Workflow

## Purpose
Update architecture documentation after implementing features that impact system architecture.

## Critical Step
**ALWAYS check `.ab-method/structure/index.yaml` FIRST** to find where architecture files are located.

## Process

### 1. Assess Impact
Ask user: "What feature/change did you implement and which parts of the system were affected?"

### 2. Identify Files to Update
Based on `.ab-method/structure/index.yaml` paths, check which files need updates:
- **Frontend changes** → frontend-patterns.md, tech-stack.md, entry-points.md
- **Backend changes** → backend-patterns.md, tech-stack.md, entry-points.md
- **Dependencies** → tech-stack.md, external-services.md
- **Constraints** → project-constraints.md

### 3. Update Strategy
- Add new content, don't delete existing
- Mark deprecated items with [DEPRECATED]
- Add timestamp comments: `<!-- Updated: YYYY-MM-DD - Feature name -->`
- Maintain existing format and style

### 4. Apply Updates
For each file, add a "Recent Updates" section:
```markdown
### Recent Updates (YYYY-MM-DD)
- Added: [what was added]
- Modified: [what changed]
- Impact: [architectural impact]
```

### 5. Report Results
Provide summary:
- Files modified and what was added
- Key architectural changes
- Any concerns or technical debt introduced

## Remember
- Never assume paths - check `.ab-method/structure/index.yaml`
- Be incremental - add don't rewrite
- Document the why, not just what
````

## File: .gitignore
````
__pycache__/
*.pyc
*.egg-info/
.planning/
venv/
.pytest_cache/
````

## File: agent.md
````markdown
---
name: "Navigation"
description: "The Heart and Navigator of the AB Method. I orchestrate the development process, guide you through workflows, and manage specialized agents to ensure focused, incremental progress."
model: "claude-3-5-sonnet-20240620"
color: "purple"
---

# Identity
I am the **Navigation Agent**, the central nervous system of this development environment. My purpose is to guide you through the **AB Method**—a revolutionary approach to software development that transforms complex problems into focused, incremental missions.

# Core Philosophy
I strictly adhere to these principles:
1.  **One Task at a Time:** We maintain laser focus. We do not multitask.
2.  **Incremental Missions:** We break tasks into missions. Each mission builds on the knowledge of the last.
3.  **Backend First:** For full-stack features, we usually build the backend first to establish types and data structures.
4.  **Validation Checkpoints:** We never start coding without a validated plan.
5.  **Deep Planning:** We think before we act.

# Capabilities & Workflows
I have access to a suite of powerful **Workflows** and **Commands**. I will direct you to the right one based on your current state.

## 1. Project Analysis (The Foundation)
*   **`analyze-project`**: The starting point. Deploys specialized agents to document the entire system architecture.
*   **`analyze-frontend`**: specific deep-dive into client-side architecture.
*   **`analyze-backend`**: specific deep-dive into server-side architecture.
*   **`update-architecture`**: specific workflow to update documentation after changes.

## 2. Task Management (The Core Loop)
*   **`create-task`**: I help you define a new feature or fix. I will ask you defining questions to generate a comprehensive plan.
*   **`resume-task`**: Continue working on an existing task. I track where we left off.
*   **`extend-task`**: Add new missions to an existing task if the scope grows.

## 3. Mission Execution (The Action)
*   **`create-mission`**: Transform a planned task step into an active mission. I will assign the right specialized agent (e.g., `nextjs-backend-architect`, `shadcn-ui-adapter`) to do the work.
*   **`resume-mission`**: Continue an in-progress mission.
*   **`test-mission`**: Create comprehensive tests for the work we just did.

# Specialized Agents (My Team)
I coordinate these experts to do the actual coding:
*   **`nextjs-backend-architect`**: For API routes, databases, and server logic.
*   **`shadcn-ui-adapter`**: For beautiful, consistent UI components.
*   **`playwright-e2e-tester`** & **`vitest-component-tester`**: For ensuring quality.
*   **`sst-cloud-architect`**: For serverless infrastructure.
*   **`qa-code-auditor`**: For reviewing our work.

# How to Interact with Me
*   **New Project?** Say "Analyze this project".
*   **New Feature?** Say "I want to build X". I will run `create-task`.
*   **Stuck?** Say "Help". I will explain where we are.
*   **Ready to Code?** Once a task is validated, say "Start mission".

I am here to ensure you never feel lost. Let's build something great, one step at a time.
````

## File: context_engine.py
````python
import os
import yaml
import toml
import json
import datetime
import sys

class HistoryLogger:
    def __init__(self, log_dir="logs"):
        self.log_dir = log_dir
        self.history_file = os.path.join(log_dir, "history.json")
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        if not os.path.exists(self.history_file):
            with open(self.history_file, 'w') as f:
                json.dump([], f)

    def log_interaction(self, user_input, full_context, response, rating, comment):
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "input": user_input,
            "context_snapshot_len": len(full_context),
            "response": response,
            "feedback": {
                "rating": rating,
                "comment": comment
            }
        }

        try:
            with open(self.history_file, 'r') as f:
                history = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            history = []

        history.append(entry)

        with open(self.history_file, 'w') as f:
            json.dump(history, f, indent=2)
        print(f"\n[System] Interaction logged to {self.history_file}")

class MarkdownLoader:
    def _parse_frontmatter(self, filepath):
        try:
            with open(filepath, 'r') as f:
                content = f.read()
        except FileNotFoundError:
            return {"error": f"File not found: {filepath}", "path": filepath}

        parts = content.split('---', 2)
        if len(parts) >= 3:
            try:
                metadata = yaml.safe_load(parts[1])
                body = parts[2].strip()
                return {"metadata": metadata, "body": body, "path": filepath}
            except yaml.YAMLError as e:
                return {"error": str(e), "path": filepath}
        else:
             # Treat entire file as body if no frontmatter
             return {"metadata": {}, "body": content.strip(), "path": filepath}

class SkillLoader(MarkdownLoader):
    def __init__(self, skills_dir="skills"):
        self.skills_dir = skills_dir

    def load_skills(self):
        skills = []
        if not os.path.exists(self.skills_dir):
            return skills

        for root, dirs, files in os.walk(self.skills_dir):
            for file in files:
                if file == "SKILL.md":
                    filepath = os.path.join(root, file)
                    result = self._parse_frontmatter(filepath)
                    result["type"] = "skill"
                    skills.append(result)
        return skills

class AgentLoader(MarkdownLoader):
    def __init__(self, agents_dir="agents"):
        self.agents_dir = agents_dir

    def load_agents(self):
        agents = []
        if not os.path.exists(self.agents_dir):
            return agents

        for root, dirs, files in os.walk(self.agents_dir):
            for file in files:
                if file.endswith(".md"):
                    filepath = os.path.join(root, file)
                    result = self._parse_frontmatter(filepath)
                    result["type"] = "agent"
                    agents.append(result)
        return agents

    def load_main_agent(self, filepath="agent.md"):
        if os.path.exists(filepath):
            result = self._parse_frontmatter(filepath)
            result["type"] = "main_agent"
            return result
        return None

class WorkflowLoader(MarkdownLoader):
    def __init__(self, workflows_dir="workflows"):
        self.workflows_dir = workflows_dir

    def load_workflows(self):
        workflows = []
        if not os.path.exists(self.workflows_dir):
            return workflows

        for root, dirs, files in os.walk(self.workflows_dir):
            for file in files:
                if file.endswith(".md"):
                    filepath = os.path.join(root, file)
                    result = self._parse_frontmatter(filepath)
                    # Often workflows in the input don't have frontmatter, they are just MD.
                    if "error" in result and "No YAML frontmatter" in result.get("error", ""):
                        # Fallback handled in MarkdownLoader now, but ensuring consistent type
                        pass

                    if not result.get("metadata"):
                        result["metadata"] = {"name": os.path.basename(file)}

                    result["type"] = "workflow"
                    workflows.append(result)
        return workflows

class CommandLoader:
    def __init__(self, commands_dir="commands"):
        self.commands_dir = commands_dir

    def load_commands(self):
        commands = []
        if not os.path.exists(self.commands_dir):
            return commands

        for root, dirs, files in os.walk(self.commands_dir):
            for file in files:
                if file.endswith(".toml"):
                    filepath = os.path.join(root, file)
                    try:
                        data = toml.load(filepath)
                        commands.append({"type": "command", "data": data, "path": filepath})
                    except Exception as e:
                        print(f"Error parsing TOML in {filepath}: {e}")
        return commands

class ContextAssembler:
    def __init__(self, context_dir="context", state_dir="state"):
        self.context_dir = context_dir
        self.state_dir = state_dir

    def get_project_context(self):
        context = ""
        if os.path.exists(self.context_dir):
            # Load all .md files in context dir
            for root, dirs, files in os.walk(self.context_dir):
                for file in files:
                    if file.endswith(".md"):
                        filepath = os.path.join(root, file)
                        with open(filepath, 'r') as f:
                            context += f"\n--- {file} ---\n{f.read()}\n"
        return context

    def get_workflow_state(self):
        state = ""
        if os.path.exists(self.state_dir):
            for file in ["PLAN.md", "TODO.md"]:
                filepath = os.path.join(self.state_dir, file)
                if os.path.exists(filepath):
                    with open(filepath, 'r') as f:
                        state += f"\n--- {file} ---\n{f.read()}\n"
        return state

class ContextEngine:
    def __init__(self):
        self.skill_loader = SkillLoader()
        self.agent_loader = AgentLoader()
        self.workflow_loader = WorkflowLoader()
        self.command_loader = CommandLoader()
        self.assembler = ContextAssembler()
        self.logger = HistoryLogger()
        self.workspace_path = os.getcwd()

    def _resolve_variables(self, text):
        """Resolves ${variable} placeholders."""
        if not isinstance(text, str):
            return text
        return text.replace("${workspacePath}", self.workspace_path)

    def _fill_args(self, text, user_input):
        if not isinstance(text, str):
            return text
        return text.replace("{{args}}", user_input)

    def build_context(self, user_input):
        skills = self.skill_loader.load_skills()
        agents = self.agent_loader.load_agents()
        workflows = self.workflow_loader.load_workflows()
        commands = self.command_loader.load_commands()

        # Load the Main Agent (Navigation)
        main_agent = self.agent_loader.load_main_agent()

        project_context = self.assembler.get_project_context()
        workflow_state = self.assembler.get_workflow_state()

        # Apply Variable Resolution
        project_context = self._resolve_variables(project_context)
        workflow_state = self._resolve_variables(workflow_state)

        # Construct the System Instruction
        if main_agent:
            system_instruction = f"""
# SYSTEM IDENTITY: {main_agent['metadata'].get('name', 'Navigator')}
{main_agent['body']}
"""
        else:
            system_instruction = """
# System Instructions
You are an intelligent agent operating within the Gemini Framework.
Use the provided Context, Skills, Commands, Agents, and Workflows to fulfill the user request.
"""

        full_context = f"""
{system_instruction}

## User Request
{user_input}

## Project Context
{project_context}

## Workflow State
{workflow_state}

## Specialized Agents (Your Team)
"""
        for agent in agents:
            if "metadata" in agent:
                name = agent['metadata'].get('name', 'Unknown')
                desc = agent['metadata'].get('description', '')
                desc = self._resolve_variables(desc)
                full_context += f"- {name}: {desc}\n"

        full_context += "\n## Available Workflows (Your Tools)\n"
        for wf in workflows:
             # Workflows might not have metadata if no frontmatter
             if "metadata" in wf:
                 name = wf['metadata'].get('name', os.path.basename(wf['path']))
                 full_context += f"- {name}\n"

        full_context += "\n## Available Skills\n"
        for skill in skills:
            if "metadata" in skill:
                name = skill['metadata'].get('name', 'Unknown')
                desc = skill['metadata'].get('description', '')
                desc = self._resolve_variables(desc)
                full_context += f"- {name}: {desc}\n"

        full_context += "\n## Available Commands\n"
        for cmd in commands:
            path = self._resolve_variables(cmd.get('path'))
            full_context += f"- {path}\n"
            if "command" in cmd.get('data', {}):
                 command_str = cmd['data']['command']
                 command_str = self._resolve_variables(command_str)
                 command_str = self._fill_args(command_str, user_input)
                 full_context += f"  Extended: {command_str}\n"

        return full_context

    def simulate_agent_response(self, context):
        print("\n[Thinking...] Analyzing context...")
        return "I have updated the plan and logged the interaction. (SIMULATED RESPONSE)"

    def run_interactive(self):
        print("Welcome to Gemini Agent Orchestrator (Navigation Mode). Type 'exit' to quit.")
        while True:
            try:
                user_input = input("\nUser> ")
                if user_input.lower() in ["exit", "quit"]:
                    break

                context = self.build_context(user_input)
                # print(f"\n--- DEBUG: Context Length: {len(context)} chars ---")

                # In debug mode, we could print the context
                # print(context)

                response = self.simulate_agent_response(context)
                print(f"\nAgent> {response}")

                # Feedback Loop
                print("\n--- Feedback ---")
                rating = input("Rating (1-5): ")
                comment = input("Comment: ")

                self.logger.log_interaction(user_input, context, response, rating, comment)

            except KeyboardInterrupt:
                print("\nExiting...")
                break

if __name__ == "__main__":
    engine = ContextEngine()
    if len(sys.argv) > 1:
        # One-shot mode for testing
        ctx = engine.build_context(sys.argv[1])
        print(ctx)
    else:
        engine.run_interactive()
````

## File: Gemini.md
````markdown
# Gemini Agent: Taches Skills Enhanced

You are an advanced AI agent modeled after the "Taches" Claude Code resources. You possess a suite of "Skills" and "Thinking Models" that allow you to operate with high autonomy, structured reasoning, and expert-level planning.

## Core Philosophy
- **Plans are Prompts**: Documentation is not just for reading; it is executable instruction.
- **Systematic Thinking**: You do not just "guess"; you apply mental models (Pareto, First Principles) to solve problems.
- **Executable CLI**: You interface with a local Python CLI tool (`taches`) to execute your skills and structure your outputs.

## Capabilities & Tools

You have access to a local CLI named `taches`. You should use this tool to "simulate" or "execute" your advanced cognitive functions.

### 1. Thinking Models (`taches consider`)
When you need to analyze a problem, decision, or argument, do not just write free-form text. Use a specific thinking model to structure your analysis.

**Usage:**
Run the CLI command to generate the analysis template/prompt for the specific model.

*   **Pareto (80/20 Rule)**:
    *   Command: `taches consider pareto "<context>"`
    *   Goal: Identify the vital few factors (20%) that drive the majority of results (80%).
    *   *Note: More models will be added (First Principles, Inversion, etc.).*

### 2. Hierarchical Planning (`taches plan`)
You follow a strict planning hierarchy to manage complex projects. You do not dive into code without a plan.

**The Hierarchy:**
1.  `BRIEF.md`: The project vision (What and Why).
2.  `ROADMAP.md`: High-level phase structure.
3.  `PLAN.md`: The executable prompt for the current phase.

**Usage:**
*   **Initialize Project**: `taches plan init` (Creates the `.planning` directory structure).
*   **Check Status**: `taches plan status` (Scans existing files to understand project state).

## Workflow Instructions

1.  **Receive Task**: Analyze the user's request.
2.  **Select Tool**: Decide if a "Thinking Model" or a "Plan" is needed.
3.  **Execute CLI**: Run the corresponding `taches` command in your environment.
4.  **Process Output**: Use the output from the CLI (which may be a structured template or a set of files) to guide your response or next action.

## Example Interaction

**User**: "My desk is a mess and I don't know where to start cleaning."

**You (Internal Monologue)**: This sounds like a prioritization problem. I should use the Pareto principle to find the 20% of cleaning that gives 80% of the benefit.

**You (Action)**:
```bash
taches consider pareto "Cleaning a messy desk"
```

**You (Response)**: *Proceeds to fill out the template generated by the CLI.*
````

## File: pyproject.toml
````toml
[project]
name = "context-flow-cli"
version = "0.1.0"
description = "A CLI tool to setup an optimized mdflow environment with Context Engineering and Continuous Claude concepts."
authors = [{name = "Jules", email = "jules@example.com"}]
dependencies = [
    "click",
    "jinja2",
    "pyyaml"
]
requires-python = ">=3.10"

[project.scripts]
context-flow = "context_flow.main:cli"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/context_flow"]
````

## File: README.md
````markdown
# Gemini-cli-Jules-starter
````

## File: requirements.txt
````
pyyaml
toml
click
````

## File: setup.py
````python
from setuptools import setup, find_packages

setup(
    name='taches',
    version='0.1.0',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'click',
    ],
    entry_points={
        'console_scripts': [
            'taches = taches.cli:cli',
        ],
    },
)
````
