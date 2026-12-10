# Hi, I’m Felix Wang

I studied electrical engineering at the University of Virginia. I’m interested in two practical questions: what should a coding agent read before it starts work, and what should a robot measure before it moves?

[Selected work](#selected-work) · [Try a demo](#try-a-demo) · [What I want to explore](#what-i-want-to-explore) · [Personal site](https://wjddidi-1.github.io/)

## Selected work

**[DualSense](projects/dualsense/)** · Sensor fusion test case<br>
A hardware-free check of how a Wi-Fi CSI and radar fusion rule responds to disagreement, dropout and zero confidence. The case documents a UVA team project and uses synthetic inputs for the published checks.

**[AI Context Doctor](https://github.com/WJDdidi-1/ai-context-doctor)** · Developer tools  
A local scanner that points out logs, build output and large exports before they fill an agent’s context. My focus in this AI-assisted work is setting requirements and review criteria. [Run the example](https://github.com/WJDdidi-1/ai-context-doctor#what-it-looks-like) · [npm package](https://www.npmjs.com/package/ai-context-doctor)

**[NAO hospital navigation](https://github.com/WJDdidi-1/HRI_NaoHospital)** · Robotics team project  
I helped integrate and test dialogue and navigation for a UVA demo. Comparing API-based dialogue with a keyword approach made response time a design decision. [System diagram](https://github.com/WJDdidi-1/HRI_NaoHospital/blob/main/docs/architecture.svg) · [Draft A* comparison](https://github.com/WJDdidi-1/HRI_NaoHospital/pull/2)

**[GraphTALK](https://github.com/WJDdidi-1/GML-Machine-Learning-On-Graphs)** · Machine learning team project  
Our team studied ASL recognition with skeleton keypoints extracted from video. I worked on preprocessing, graph representation and evaluation. [Draft update to video-level validation](https://github.com/WJDdidi-1/GML-Machine-Learning-On-Graphs/pull/2)

I also wrote a [conference paper on calcium-imaging data](https://doi.org/10.1145/3644116.3644160), using deconvolution and statistical analysis to examine fluorescence signals.

<details>
<summary>More developer tools</summary>

- [DSH Plugin Toolkit](https://github.com/WJDdidi-1/dsh-plugin-toolkit) checks whether a packaged DeepSeek Harness plugin can be loaded and tested.
- [Flake Ledger](https://github.com/WJDdidi-1/flake-ledger) reads JUnit reports and keeps evidence of tests that only passed after a retry.

</details>

## Try a demo

### DualSense fusion demo

[![Three synthetic cases: confidence-weighted fusion, radar dropout, and both estimates unavailable.](projects/dualsense/media/fusion-demo.gif)](projects/dualsense/)

The animation shows 14 and 18 BPM combining to 15 BPM, a fallback to 14 BPM when radar drops out, and no estimate when both inputs are missing. [Static preview](projects/dualsense/media/fusion-preview.png).

### AI Context Doctor

[![Scan a sample repository, apply context rules and report candidate noise.](media/context-doctor.png)](https://github.com/WJDdidi-1/ai-context-doctor#what-it-looks-like)

The local fixture run scanned 8 files and reported a context health score of 43/100. [Run the same CLI example](https://github.com/WJDdidi-1/ai-context-doctor#what-it-looks-like).

### NAO hospital navigation

[![Visitor dialogue feeds the weighted floorplan planner, which supplies a route to motion control.](media/nao.png)](https://github.com/WJDdidi-1/HRI_NaoHospital/blob/main/docs/architecture.svg)

The seven planner tests ran locally. The physical demonstration uses the NAOqi runtime. [Read the planner setup](https://github.com/WJDdidi-1/HRI_NaoHospital#running-the-parts-that-do-not-need-the-robot).

### Robot navigation simulation

[![A command becomes an intent, the simulated controller navigates around an obstacle and the car stops at its target.](media/robot-car.png)](https://github.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction)


[![Path recorded in simulation. The car steers around a circular obstacle and stops near its target.](https://raw.githubusercontent.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction/9b443b675c7f2ed9e337f265979d49cfc813b289/docs/demo-path.svg)](https://github.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction)

The plot comes from a [Python car simulation](https://github.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction) that turns a command into motion. Hardware integration is a next step.

<details>
<summary>Replay the car demo</summary>

From a checkout of the simulation repository, run:

```sh
python3 -m apps.demo
```

The demo reports whether the car arrived and the closest clearance recorded on the way.

</details>

## What I want to explore

If a robot can only take a few measurements before it moves, which ones should it take? I’d start with two simple selection rules on the same simulated map, then see whether they still work when the space gets crowded.
