# Technical writing guide

This is my personal cheatsheet for writing technical documentation. I crafted it based on [Google Developer Documentation Style Guide](https://developers.google.com/style) and [Diátaxis](https://diataxis.fr/).


## Language and tone

Language in technical documentation should be simple, easy to translate and understand. Avoid tech jargon and pop or cultural references. They can make localization into other languages challenging.

It's best to keep the tone conversational, but not frivolous. Remember, people almost always come to read technical pieces for work or study and may be short on time. It's important to keep your voice authentic and let your personality shine, but don't let it distract the reader.

Politeness is crucial, but should not be overused. For example, avoid the word please when giving instructions.

Use active voice, and make it clear who's doing what.

Most of the time, it's better to address the reader as "you" and not "we". The only exception may be tutorials.

## Headings

The following rules apply to headings:
- One main heading per page
- Keep headings hierarchical
- Do not use heading tags for styling; use CSS

Avoid the following in headings:
- Punctuation
  - Reduce punctuation to a minimum. If your heading requires punctuation, read it again. It may be too long.
- Links
  - Keep links in the content that follows the heading.
- Gerunds
  - Use them only if there's no better alternative. For example, billing and pricing.
- Numbers to indicate the order
  - Use the tags in the correct order to navigate the content.

Follow these good practices for headings:
- Use bare infinitive verbs
- Use a unique h1 tag
- Use sentence case
- Always follow a heading with content
  - Don't jump immediately to another heading. Add content between them.

## Procedures

At some point in your path as a technical writer, you will have to describe procedures: sets of steps for users to follow to achieve their desired outcome.

The first sentence should be introductory and include an imperative verb.

Always use complete sentences. The introductory sentence should be completed by each item of the bulleted list.

The verb form should remain consistent throughout the doc.

If a step is optional, mention it before the step itself. For example:
```
Optional: Use CSS for styling
```

Avoid space-related terms such as above, below or right-hand side. A better practice is to use words such as <i>preceding</i> or <i>following</i>.

When describing a piece of code, avoid giving a command to run the code. Focus on what the code itself actually does.

If the user must press a key (such as <i>Enter</i>), specify it. But don't include keyboard shortcuts. For example, write Copy, not <i>Ctrl+C</i>.

If there is more than one way to complete a step, choose the best and most efficient one.

Ensure the user has all the information that's needed <b>before</b> they start. For example:
```
The following software and hardware are required:
...
```

Include as few steps as possible.

You can use ">" to describe a flow. For example:
```
Edit > Copy
```
But if the sequence is too long, consider breaking down the step.

Focus on only one reader decision at a time. Keep it concise and on point. Don't overwhelm the reader.

## Kinds of technical documentation

There are four main kinds of technical documentation: tutorial, how-to guide, reference and explanation.

### Tutorial

A tutorial is a lesson where a reader learns something by doing. The main goal is for the reader to understand what they're doing.

You're a teacher in the context of a tutorial, but you're not there with a student to correct them on the go. So you need to find a way to be present through text alone.

Your reader is usually a learner. So you need to ensure they follow the tutorial exactly.

#### Write a good tutorial

- Keep the tone informative, but not too pushy
- It's possible to use "we" to avoid superiority
- Give the precise result a reader should achieve after every step
- Make readers confident and excited about learning

### How-to guide

A how-to guide is usually a practical solution to an existing problem. Expect more competent readers. They are concerned with work to be done, not with studying.

#### Write a good how-to guide

- Remember: people come for a solution, so avoid overexplanation
- Do not teach. If there's anything extra they need to know, just refer to separate study material
- Choose the best way to achieve the result
- Do not give your personal opinion on the result they try to achieve

### Reference

Reference contains the technical descriptions. They are plain facts. Reference should be neutral and precise.

#### Write a good reference

- Do not focus on the reader's goal
- Provide propositional and theoretical knowledge, not a guide to action
- Serve readers who are working, not studying
- Keep it serious, with no place for figurative statements

### Explanation

Explanation provides more context and background about one particular topic.

#### Write a good explanation

- Look at one topic from different perspectives
- Feel free to include opinions
- Keep in mind that the main goal for the user is to gain a broader theoretical understanding of the topic, not necessarily a practical one right away
- Treat it as study material, not work

Use this compass to understand exactly what you need to write:

<img src="imgs/diataxis-compass.png" alt="Diátaxis compass: a chart that helps you choose between tutorial, how-to guide, reference and explanation">

You can learn more about the [Diátaxis compass](https://diataxis.fr/compass/).