# Docs as Code or How to Write Documentation Your Team Will Understand

*How to adopt a docs-as-code system and why it'll change the way you work. A **very** comprehensive guide.*

## Introduction

Docs-as-code is a concept where you treat your documentation the same way you'd treat software code.

In practice, it means the following:

- Documentation is stored in a Git repository, either in the same repository as the project or in a separate repository.
- It's written in Markdown.
- Documentation is written and updated collaboratively.
- Static site generators are used to build and publish it (such as MkDocs).
- Documentation has versions and is updated in parallel with the software.

Long story short, if you're thinking about how to adopt this system, just approach your documentation the same way you'd approach a code project.

You can stop here if you're only interested in what docs-as-code is, but if you want to gain a deeper understanding of how it works and get some hands-on experience, keep reading.

Naturally, you may ask, "But what's all this hassle for?" Well, I have some serious reasons:

- Developers are more likely to get involved in the documentation process because they understand the tools. Most of them don't like writing docs, but there's a higher chance they'll actually document the changes they've made if they can use something familiar, such as Markdown and Git.

- Using Git lets us keep track of versions, making it easier to navigate changes and see who did what. It's also handy if you ever need to undo changes.

- It's free and perfect if your team (or budget) is small.

- You can make documentation as deep or as shallow as you like. Since it's a repository, it's very easy to customize it to your needs.

- Static site generators make it effortless to publish updated documentation online. Once you push your changes, the documentation can be automatically rebuilt, making those changes visible on your website. You can even fully automate the process.

Now we know what docs-as-code is and why it's useful. By the end of this guide, you'll have gained a deeper understanding of it, learned some of the best approaches to writing technical documentation, and gained hands-on experience working with a real (almost) Git repository.

## Understanding the Fundamentals

We can break down the docs-as-code workflow as follows:

### 1. Writing

A pretty obvious one. I'm not going to get into the details of how to write good documentation, choose a tone, and blah blah. But I've got a [quick, handy cheatsheet](notes/style-cheatsheet.md) if you're interested.

### 2. Review

Every change a team member makes to the documentation should be reviewed by a maintainer. It can be you or anyone who has a good understanding of both the technical concepts and documentation.

During the review, the maintainer basically decides whether the updates are appropriate, accurate, and clear enough to be published.

### 3. Build

Depending on how your documentation is configured, it will be built into a website (HTML) or another format, such as PDF.

This is where static site generators come into play. They take your source files, process them, and generate the final output that readers will see.

### 4. Publish

Once the documentation is built, it's published on the official website and is ready to be read.

This process can be done manually or automated using CI/CD tools. In the latter case, every approved change pushed to the repository can trigger a new build and deployment, keeping the published documentation up-to-date.

### 5. Maintain

It's important for documentation to always stay up-to-date. This means the repository is constantly evolving alongside the software code.

In an ideal world, documentation should roll out together with each software release. Any new or updated features should always be documented, so readers aren't left with outdated information.

## Version Control

To keep track of changes, access older versions, and roll back if necessary, version control comes in handy.

One of the most widely used version control systems (VCS) is Git. To set it up, follow the [Setting up Git guide](https://docs.github.com/en/get-started/git-basics/set-up-git).

Git is a *distributed* version control system (DVCS). It means that every contributor can have a complete copy of the repository, including its history on their local machine such as laptop. Unlike *centralized* version control systems, where contributors rely on a central server to access the project history, Git allows you to work locally and synchronize your changes with others when needed.

With version control, it's easy to keep track of commits, revisit earlier versions, and collaborate asynchronously.

One thing worth clarifying is the difference between *Git* and *GitHub*. Git is the actual version control system that tracks changes to your files. GitHub is a hosting platform that stores Git repositories online and provides additional collaboration tools, such as pull requests, issue tracking, and code reviews. We will look at them in details later.

In short, Git helps you manage your project's history, while GitHub makes it easier to share and collaborate on it.

## Git Practice

Now this is the practical part! Here are a few things you'll need to follow along:

- **Git setup**
- **GitHub account**

  If you don't have the latter, follow this [Creating a GitHub account guide](https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github).

- **Code editor**

  There are a lot of code editors out there, but we'll be using one of the most popular ones: Visual Studio Code. You can download it from [their official website](https://code.visualstudio.com/download).

Now that you have all the prerequisites, you're good to go!

Throughout this exercise, you'll be using a [repository for a fictional API](https://github.com/mdinaya/fictional-api) created and maintained by me.

### Installing the Repository Locally

First, you need your own copy of the repository you'll be working on. A repository is essentially a project folder that contains all its files, along with their version history.

See the **Fork** button on the right? By forking a repository, you create your own copy of it under your GitHub account. This allows you to experiment with the project and make changes without affecting the original repository.

Once you've forked the repository, you need to get your copy onto your local machine.

In VS Code, use the shortcut **Ctrl + \`** to open the integrated terminal. You'll see something similar to this:

![Terminal in VS Code Screenshot](imgs/terminal-screenshot.png)

What you see is called a **terminal**. It's a text-based interface that allows you to interact with and control your computer using commands.

To clone your fork locally, use the following command:

```
git clone https://github.com/YOUR_USERNAME/fictional-api.git
```

Replace `YOUR_USERNAME` in the URL with your own GitHub username.

Now you have a local copy of your repository! Let's navigate to it. For this, you can use the following command in your terminal:

```
cd fictional-api
```

Now that you're inside your repository, it's time to open it in VS Code.

You can do this directly from the terminal using the following command:

```
code .
```

The `.` tells VS Code to open the current directory (in our case, `fictional-api`).

Once you run the command, VS Code will open your repository. You'll see its files and folders in the **Explorer** panel on the left.

![Fictional API repository opened in VS Code](imgs/repo-opened-in-vscode.png)

And that's it! You're ready to start working on your first documentation contribution.

### Making Your First Contribution

Before making any changes, it's usually better to create a separate branch. A branch is an independent line of development within your repository. It allows you to work on changes without affecting the main branch and makes it easier to track your work and review it later.

Remember that you've already forked the original repository. Now we're going to create a branch inside your fork.

To do this directly in VS Code, open **Source Control** by clicking its icon on the left sidebar.

![Source Control in VS Code](imgs/source-control.png)

You should see your current repository listed there. To create a new branch, click on the current branch name in the bottom-left corner of VS Code. Select **Create new branch** from the menu.

Alternatively, you can open the Command Palette and search for `Git: Create Branch`.

Name your branch something like `extended-docs`. You can now see the name of your new branch in the bottom-left corner. This means you're ready to make changes without affecting the main branch.

![New branch in VS Code](imgs/new-branch.png)

Now let's get to the actual documentation!

The `fictional-api` repository has the following structure:

```text
fictional-api/
├── docs/
│   └── main-docs.md
├── main.py
└── README.md
```

- `docs/` contains the API documentation.
- `main.py` contains the API itself.
- `README.md` provides an overview of the project.

The `main.py` file contains the API we'll be documenting.

Navigate to `docs/` and open `main-docs.md`. You'll see that some documentation is already in place, but it's missing an example response for the `GET /` endpoint.

Now it's your turn to write it! There's a [GitHub Issue](https://github.com/mdinaya/fictional-api/issues/2) describing what needs to be added. Follow the requirements and update the existing documentation.

Once you're happy with your changes, we'll move on to preparing your first commit.

### Committing Changes

Now that you've made your changes, it's time to save them in Git history. This is done by creating a **commit**.

Open **Source Control** again. You'll see a list of files that have been modified. You can click on each file to review the changes you've made.

In the **Message** field, enter a short and descriptive commit message explaining what you've changed. It's generally a good practice to use the imperative mood and keep messages concise.

For our `fictional-api` example, something like this would work:

```text
Document GET / response
```

Once you're happy with the message, click **Commit** (the checkmark icon).

Your changes are now saved in your local Git history!

To upload your branch and its commits to GitHub, click **Publish Branch**. This will push your branch to your fork on GitHub.

And that's it! You're now ready to open your first Pull Request.