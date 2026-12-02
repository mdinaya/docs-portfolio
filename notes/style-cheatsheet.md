# Technical Writing Guide

This is my personal cheatsheet to writing technical documentation. I crafted it based on [Google Developer Documentation Style Guide](https://developers.google.com/style) and [Diátaxis](https://diataxis.fr/).


## Language and Tone

Language in technical documentation should be simple, easy to translate and understand. Avoid using tech jargon, pop and cultural references. It may make the localization to other languages challenging.

It's best to keep the tone conversational, but not frivolous. Remember almost always people come to read technical pieces for work and study purposes and may be short time. It's important to keep your voice authentic and personality shine but don't let it distract the reader.

Politeness is crucial, but should not be overused. For example, when giving instructions avoid word please.

Tone should remain active, and it should be clear who's doing what. 

Most of the time it's better to address a reader as "you" and not "we". The only exception may be tutorials.

## Headings
The following rules are applied to headings:
- One main heading per page
- Keep headings hierarchical
- Do not use heading tags for styling, use CSS

The following to avoid in headings:
- Punctuation <br />
Try to reduce punctuation to minimum. If your heading requires punctuation - read it again, it may be too long
- Links <br />
- Gerund <br />
Only use it if there's no better alternative. For example, billing and pricing.
- Numbers to indicate the order <br />
Use the tags in correct order to navigate the content

The following are good practices for headings:
- Bare infinitive verbs
- Unique h1 tag
- Sentence case
- Always followed by content <br />
Don't jump immediately to another heading. Add content between them.

## Procedures
At some point of your path as a technical writer you will have to describe procedures - set of steps for users to follow to achieve their desired outcome.

The first sentence should be introductory and include imperative verb.

Always use complete sentences. Sentence should be completed by the bulleted list.

Verb form should remain consistent throughout the doc.

If step is optional, it should be mentioned before the step itself. For example:
```
Optional: Using CSS for styling
```
Avoid using space-related terms such as above, below or right-hand side. Better practice is to use words such as <i>preceding</i> or <i>following</i>.

When describing a piece of code avoid giving a command to run a code but rather focus on what code itself actually does.

If the user must press any keyboards (such as <i>Enter</i>) specify it. But don't include keyboard shortcuts. For example, don't say <i>Ctrl+C</i> instead of Copy.

If there are more than one way to complete a step choose the best and most efficient one.

Ensure the user has all the information what's needed <b>before</b> they start. For example:
```
The following sortware and hardware are required:
...
```

Include as few steps as possible.

You can use ">" to describe a flow. For example:
```
Edit > Copy
```
But if the sequence is too long consider breaking down the step.

Focus on only one reader decision at a time. Keep it concise and on point. Don't overwhelm the reader.

## Kinds of technical documentation
4 main kinds of technical documentation are following:

### Tutorial

Tutorial is a lesson when a reader learns something by doing. The main goal is for a reader to understand what they're doing.

You're a teacher in the context of a tutorial, but you're not there with a student to correct them on the go. So you need to find a way to be present through text alone.

Your reader is usually a learner. So you need to ensure they follow the tutorial exactly.

#### How to write a good tutorial?
- Keep the tone informative, but not too pushy
- It's possible to use "we" to avoid the superiority
- Give the precise result a reader should achieve after every step
- Make them confident and excited about learning

### How-to Guide

How-to is usually a practical solution to an existing problem. Except more competent readers. They are concerned with work to be done, and not studying.

#### How to write a good How-to?
- Remember - people came for solution, so avoid over explanation
- Do not teach. If there's anything extra they need to know just refer to the separate study material
- Choose the best way to achieve result
- Do not give your personal opinion if the result they try to achieve is a good practice

### Reference

Reference contains the technical descriptions. They are plain facts. Reference should be neutral and precise.

#### How to write a good reference?
- Should not be concerned with reader's goal
- Propositional and theoretical knowledge and is not a guide to action
- Concerned about work
- Should be taken seriously without a place for figurative statements

### Explanation

Explanation provides more context and background about one particular topic.

#### How to write a good explanation?
- Look at one topic from different perspectives
- Feel free to include opinions
- The main goal for user is to gain broader theory of the topic, not necessarily practical right away
- Should be treated as a study material, and not work

A compass to understand what exactly you need to write:

<img src="imgs/diataxis-compass.png">

You can learn more about [Diátaxis compass](https://diataxis.fr/compass/).