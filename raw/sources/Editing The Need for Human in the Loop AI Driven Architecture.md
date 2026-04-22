---
title: "Editing The Need for Human in the Loop AI Driven Architecture"
source: "https://medium.com/p/d7978217cb00/edit"
author:
  - "[[Martin Rodek]]"
published: 2026-03-10
created: 2026-04-12
description: "You are currently editing The Need for Human in the Loop AI Driven Architecture."
tags:
  - "clippings"
---
### The Need for Human in the Loop AI Driven Architecture

### Introduction

In the current landscape of software development, the adoption of agentic AI tools like Copilot is accelerating the pace of development at an exponential rate. While this rapid development is made possible by AI, it also presents new challenges for the enterprise. The risk of losing track of software assets, lack of governance, duplication of effort, and increased technical debt are some of the issues that organizations may face when attempting to move too fast without an architecture-first approach. For instance, a large financial institution may find itself with hundreds of microservices, each with its own unique architecture, making it difficult to ensure consistency, security, and scalability. Similarly, a healthcare organization may struggle to maintain compliance with regulations like HIPAA as the pace of development accelerates.

Historically, ivory tower software architects were often perceived as highly skilled but disconnected from the realities of software development, creating rigid, theoretical designs without direct involvement in implementation. Working in isolation, they prioritized extensive documentation and strict architectural frameworks, favoring long-term stability over immediate adaptability. While this approach ensured robust system design and scalability, it frequently resulted in over-engineering, bureaucratic bottlenecks, and resistance to change, impeding organizations that needed to move fast in an increasingly dynamic tech landscape. The rise of Agile and DevOps was, in part, a reaction to these rigid structures, promoting iterative development, real-world testing, and decentralized decision-making over top-down mandates. However, in the rush to embrace speed and flexibility, many organizations swung too far in the opposite direction, sidelining architectural discipline entirely. This often led to technical debt, poorly integrated systems, and short-term fixes that failed to scale. Striking the right balance between architectural rigor and agile adaptability remains a key challenge — without thoughtful design and as the speed of development accelerates, organizations risk building fragile systems that may crumble under the pressure of growth and change.

In an effort to address these challenges, I intend to write a series of blogs to explore the concept of using AI to automate the software architecture process while maintaining human oversight and governance. By generating necessary artifacts and ensuring that humans are in the loop, AI can help organizations maintain proper long-term governance over their AI-built software assets. This approach combines the speed and efficiency of AI with the expertise and oversight of human architects, resulting in software that is not only developed quickly but is also maintainable, scalable, and secure.

Throughout this blog series, we will provide real-world examples and best practices for enterprise architects looking to leverage AI in their software development process. We will emphasize the importance of human oversight and governance, highlighting the need for a balanced approach that leverages the strengths of both AI and human expertise.

---

### Standards

The importance of standards in the development and widespread adoption of technology cannot be overstated. Standards provide a common language, framework, and set of practices that enable different organizations, systems, and technologies to work together seamlessly. A classic example of the power of standards is the rail industry, where standardized track gauges and coupling systems allowed trains from different companies to operate on the same tracks, leading to the rapid expansion of rail networks and facilitating economic growth. Similarly, the wide adoption of electricity was made possible by standardizing electrical components, voltages, and frequencies, enabling the interoperability of electrical devices and appliances from different manufacturers.

In the context of software and business architecture, ArchiMate has emerged as a widely adopted industry standard for modeling and visualizing complex systems and processes. Developed and maintained by The Open Group, ArchiMate provides a common language and notation for describing, analyzing, and communicating architectural concepts and relationships. By using ArchiMate as a blueprint for AI-driven architecture, organizations can leverage the power of AI to generate consistent, high-quality architecture artifacts, while ensuring that they align with industry best practices, regulations, and standards. This approach not only accelerates the software development process but also ensures that the resulting systems are maintainable, scalable, and secure, ultimately leading to greater business value and agility.

---

### Archimate

As the AI driven software development cycle accelerates at an exponential rate, the role of enterprise architecture standards becomes increasingly critical. With the risk of losing track of software assets, duplication of effort, and increased technical debt, it is essential for organizations to adopt an architecture-first approach. This is where ArchiMate, a modeling language for enterprise architectures, comes into play. ArchiMate provides a standardized blueprint for visualizing and documenting different layers of an organization’s architecture, making it easier to ensure consistency, security, and scalability.

![](https://cdn-images-1.medium.com/max/800/1*lr9PJnPhGsa2JRmClYkcHg.png)

Type caption for image (optional)

ArchiMate consists of five main layers:

Each of these layers has passive structures, behaviors, and active structure aspects, which are cross-cutting concepts that help to create a matrix of combinations. These are inspired by natural language where a sentence has a subject (active structure), a verb (behavior), and an object (passive structure).

ArchiMate can serve as a standardized blueprint for an agent-driven human-in-the-loop AI-assisted architecture design process. By generating necessary artifacts and ensuring that humans are in the loop, AI can help organizations maintain proper long-term governance over their AI-built software assets. This approach combines the speed and efficiency of AI with the expertise and oversight of human architects, resulting in software that is not only developed quickly but also maintainable, scalable, and secure.

In this context, ArchiMate can provide a standardized and consistent way of modeling and visualizing the different layers of an organization’s architecture, making it easier for AI tools to understand and generate the necessary artifacts for each layer. This can help to ensure that the resulting software assets are consistent, secure, and scalable, and that they comply with industry standards and regulations.

---

### Agentic Architects

Agentic AI development is an approach that involves the use of intelligent software agents to automate and support various stages of the software development process, while keeping humans in the loop to provide expertise, oversight, and decision-making capabilities. In this approach, AI agents can be assigned to specific tasks, such as generating code, creating design artifacts, or analyzing system performance. These agents can then work in tandem with human architects and developers and CoPilot, allowing for a more efficient and effective development process.

In the context of the ArchiMate modeling process, an agentic approach can be leveraged to help guide the architect through the construction of each layer and the definitions of interactions within a layer. This can be achieved by assigning a separate AI agent to each layer and aspect in the ArchiMate model.

For instance, an agent can be assigned to the Strategy layer to help identify and define resources, capabilities, and courses of action. This agent can then generate a preliminary model based on available data and information, which can be reviewed and adjusted by a human architect. Once the human architect is satisfied with the model, it can be submitted to the next agent, which is responsible for the Business layer.

The Business layer agent can then analyze the Strategy layer model and use it to inform the creation of business processes, services, functions, and events. This agent can also incorporate feedback and adjustments from the human architect to ensure that the model accurately reflects the organization’s business needs.

This iterative process can continue through the Application, Technology, and Implementation and Migration layers, with each agent generating a preliminary model based on the output of the previous layer. At each stage, the human architect can review and adjust the model as needed, ensuring that the final ArchiMate model accurately reflects the organization’s architecture and strategic goals.

---

### Greater Insights

Standardized metadata about our enterprise can serve as a comprehensive system of record for an enterprise’s software assets, providing valuable insights into the overall health, cost, and maturity of the capabilities defined by the model.

Here are some ways this metadata can be used:

By using the metadata created by the ArchiMate model as a system of record for an enterprise’s software assets, organizations can gain a deeper understanding of their capabilities, improve their decision-making, and ensure that their software assets are maintainable, scalable, and secure.

---

### The Future

Leveraging an agentic AI development approach in conjunction with the ArchiMate standard can bring significant benefits to enterprise architecture and software development. This approach can accelerate the overall development process by using AI agents to automate and support various stages of the software development lifecycle, while keeping humans in the loop for context, expertise, oversight, and decision-making.

By assigning separate AI agents to each layer and aspect in the ArchiMate model, enterprise architects can benefit from the speed and efficiency of AI-powered automation while still maintaining proper governance and control over the development process.

Using ArchiMate as a standard language and blueprint for AI-driven architecture can help ensure that the resulting systems are maintainable, scalable, and secure, ultimately leading to greater business value and agility. This approach also helps organizations remain compliant with regulations and industry standards, and reduces the risk of technical debt, duplication of effort, and other common challenges associated with rapid software development.

A standard language can drive efficiency by lowering the cognitive load introduced by the bad practices of inconsistent architectural documentation scattered across the enterprise while also forming the core elements which can drive reporting and transparency into the enterprises technical capabilities.

It is important to note that an agentic approach also presents some challenges, such as ensuring that the AI agents are properly trained and calibrated, guardrails are in place to protect against hallucinations and prompt hijacking. Additionally, human architects need to be able to effectively communicate and collaborate with the AI agents, a quickly developing art form in and of itself.

To address these challenges, organizations should establish clear guidelines and best practices for using AI in the software development process, and provide training and support to help human architects and developers adapt to this new way of working.

We are at a point, perhaps like none other in our lifetimes, where AI coupled with standards can greatly accelerate the efficiency of an enterprise. Embrace the power of AI in your enterprise architecture, but do so thoughtfully and with structure to maximize efficiency and minimize risk. Adopt standardized blueprints and processes to ensure the consistency, security, and scalability of your AI-built software assets.

Title

Subtitle