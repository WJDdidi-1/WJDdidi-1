# Hi, I’m Felix Wang

I studied electrical engineering at the University of Virginia. I work on small tools for AI coding agents, and I use robotics projects to explore how software behaves when it has to move something.

[Developer tools](#developer-tools) · [Robotics and research](#robotics-and-research) · [What I want to try next](#what-i-want-to-try-next) · [Personal site](https://wjddidi-1.github.io/)

## Developer tools

- **[AI Context Doctor](https://github.com/WJDdidi-1/ai-context-doctor)** scans a repository for logs, build output and other files that can crowd out useful context for a coding agent. [Package on npm](https://www.npmjs.com/package/ai-context-doctor)
- **[DSH Plugin Toolkit](https://github.com/WJDdidi-1/dsh-plugin-toolkit)** helps build and test DeepSeek Harness plugins. I’m interested in the last mile here: whether the package someone installs behaves like the one that worked in development. [Package on npm](https://www.npmjs.com/package/dsh-plugin-toolkit)
- **[Flake Ledger](https://github.com/WJDdidi-1/flake-ledger)** reads JUnit reports across CI runs and keeps evidence of failures that passed on retry. [Example runs](https://github.com/WJDdidi-1/flake-ledger#readme)

I use AI coding agents in this work. My focus is deciding what a change should achieve, setting review gates and asking for evidence before calling it done.

## Robotics and research

[![Path recorded in simulation. The car steers around a circular obstacle and stops near its target.](https://raw.githubusercontent.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction/9b443b675c7f2ed9e337f265979d49cfc813b289/docs/demo-path.svg)](https://github.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction)

The plot shows a run from the [Python car simulation](https://github.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction). The demo starts with a command, turns it into motion and steers around an obstacle. Hardware integration is a next step.

<details>
<summary>Replay the car demo</summary>

From a checkout of that repository, run:

```sh
python3 -m apps.demo
```

The demo reports whether the car arrived and the closest clearance recorded on the way.

</details>

- **[NAO hospital navigation](https://github.com/WJDdidi-1/HRI_NaoHospital)** was a team project at UVA. I helped integrate and test dialogue and navigation. Comparing API-based and keyword-based dialogue made response time a design decision for the demo. [See the system diagram](https://github.com/WJDdidi-1/HRI_NaoHospital/blob/35c0a500b0e94ce13a22ee58fd24d1b70a539eeb/docs/architecture.svg)
- **[GraphTALK](https://github.com/WJDdidi-1/GML-Machine-Learning-On-Graphs)** was a team study on recognising ASL signs from skeleton keypoints.
- **[Calcium imaging paper](https://doi.org/10.1145/3644116.3644160)** is my sole-author work on fluorescence data analysis.

## What I want to try next

I’d like to see what happens when a robot has a limited sensing budget. Which measurements should it spend that budget on, and does the answer change in a crowded space? I’d start in simulation and compare simple selection rules using the same budget.
