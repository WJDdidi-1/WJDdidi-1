# Felix Wang

I build developer tools and study how robots make decisions from imperfect sensor data. I studied electrical engineering at the University of Virginia.

[Open source](#open-source) · [Tools I maintain](#tools-i-maintain) · [Robotics and coursework](#robotics-and-coursework)

## Open source

**Where did three hours go?** I reproduced a SQL Server timestamp bug in both ConnectorX backends (`mssql-tds` and `tiberius`). A value of `12:34:56 +03:00` came back as `06:34:56Z` instead of `09:34:56Z`. The server had already converted the time to UTC. [My fix in ConnectorX #1185](https://github.com/sfu-db/connector-x/pull/1185) removed the second subtraction.

**How did a packet count end up in an address field?** On macOS, `netstat -ib` sometimes leaves the address blank. The `jc` parser shifted every counter that followed one column to the left. I reproduced the bug on 11 of 40 rows, [reported it in jc #935](https://github.com/kellyjonbrazil/jc/issues/935) and [fixed the parser in #936](https://github.com/kellyjonbrazil/jc/pull/936).

<details>
<summary>More merged fixes in Marked, goja, ojg, LiquidJS and other projects</summary>

| More merged fixes | What changed |
| --- | --- |
| [Marked #4386](https://github.com/markedjs/marked/pull/4386) · JavaScript | Kept dotless `ı` distinct from `i` when matching Markdown reference links. |
| [ojg #353](https://github.com/ohler55/ojg/pull/353) · Go | Fixed nested JSONPath filters so the root identifier refers to the original document. The regression case now returns `[[1,2]]` instead of `[]`. |
| [goja #926](https://github.com/dop251/goja/pull/926) · Go | Fixed how the JavaScript compiler handles `super` in class field initializers. |
| [LiquidJS #1040](https://github.com/harttle/liquidjs/pull/1040) · TypeScript | Made array searches respect Liquid’s rules for values like `0` and `""`. |
| [lopdf #705](https://github.com/J-F-Liu/lopdf/pull/705) · Rust | Resolved indirect PDF references when reading font encodings. |
| [ozzo-validation #244](https://github.com/go-ozzo/ozzo-validation/pull/244) · Go | Kept validation errors for different integer map keys from overwriting each other. |

</details>

I also write bug reports with steps to reproduce them, including [a silently dropped Send in LangGraph](https://github.com/langchain-ai/langgraph/issues/9967), [a failed sandbox that exits successfully in Qwen Code](https://github.com/QwenLM/qwen-code/issues/19272) and [temporary files left behind by Gemini CLI](https://github.com/google-gemini/gemini-cli/issues/30652).

[All merged PRs in other public repositories](https://github.com/search?type=pullrequests&q=is%3Apr+is%3Amerged+author%3AWJDdidi-1+-user%3AWJDdidi-1+is%3Apublic+sort%3Aupdated-desc) · [Public issue reports](https://github.com/search?type=issues&q=is%3Aissue+author%3AWJDdidi-1+-user%3AWJDdidi-1+is%3Apublic+sort%3Aupdated-desc)

## Tools I maintain

**[AI Context Doctor](https://github.com/WJDdidi-1/ai-context-doctor)** scans a repository locally for logs, build output and large exports that crowd out useful code in a coding agent’s context. I set requirements and review criteria for this AI-assisted project.

[On Vue’s core repository](https://github.com/WJDdidi-1/ai-context-doctor#on-real-repositories), the scanner checked 705 files (6.58 MB) and flagged binary files as the largest source of noise. It estimates what might enter context from file metadata and rules. It cannot see what an agent actually reads.

Run `npx ai-context-doctor` from your project root to see which files take up the most space. [See sample output](https://github.com/WJDdidi-1/ai-context-doctor#what-it-looks-like) · [npm](https://www.npmjs.com/package/ai-context-doctor)

[![Scan a sample repository, apply context rules and report candidate noise.](media/context-doctor.png)](https://github.com/WJDdidi-1/ai-context-doctor#what-it-looks-like)

**[Flake Ledger](https://github.com/WJDdidi-1/flake-ledger) · Five green runs, seven attempts.** The sample checkout test passed every run, but twice it needed a retry. Flake Ledger reads JUnit XML across runs to show which tests hide failures behind a green build.

From the [example checkout](https://github.com/WJDdidi-1/flake-ledger#a-real-session), run `flake-ledger explain examples/runs 'com.example.CheckoutTest::appliesCoupon'` to trace the retries.

| When you need to… | Try |
| --- | --- |
| Measure whether a build cache saves time | [cache-verdict](https://github.com/WJDdidi-1/cache-verdict) |
| Diagnose a missing command across shells | [cli-path-doctor](https://github.com/WJDdidi-1/cli-path-doctor) |
| Spot missed or hung cron jobs | [loud-cron](https://github.com/WJDdidi-1/loud-cron) |
| Check npm provenance against a trusted repository and workflow | [lockfile-provenance-gate](https://github.com/WJDdidi-1/lockfile-provenance-gate) |
| Test a packaged DeepSeek Harness plugin | [dsh-plugin-toolkit](https://github.com/WJDdidi-1/dsh-plugin-toolkit) |

## Robotics and coursework

**[DualSense](projects/dualsense/) · What happens when two sensors disagree?** Our UVA team explored Wi-Fi CSI and radar for respiration sensing. In this synthetic demo, Wi-Fi reports 14 breaths per minute and radar reports 18. With a 3∶1 confidence ratio, the estimate is **15**. When radar drops out, it falls back to **14**.

[![Three synthetic cases: confidence-weighted fusion, radar dropout, and both estimates unavailable.](projects/dualsense/media/fusion-demo.gif)](projects/dualsense/)

**What if both sensors report zero confidence?** The rule gives two available readings equal weight because it floors both confidence scores. With no readings at all, it returns no estimate. These checks cover the decision logic only. They don’t measure sensor accuracy.

Run all seven [regression tests](projects/dualsense/verify.py) from the root of [this repository](https://github.com/WJDdidi-1/WJDdidi-1) with `python3 projects/dualsense/verify.py`.

[Static preview](projects/dualsense/media/fusion-preview.png) · [Explore the fusion cases](projects/dualsense/)

**[NAO hospital navigation](https://github.com/WJDdidi-1/HRI_NaoHospital)** · Robotics team project  
I helped integrate and test dialogue and navigation for a UVA demo. Comparing API-based dialogue with a keyword approach made response time a design decision. [System diagram](https://github.com/WJDdidi-1/HRI_NaoHospital/blob/main/docs/architecture.svg) · [Draft A* comparison](https://github.com/WJDdidi-1/HRI_NaoHospital/pull/2)

**[GraphTALK](https://github.com/WJDdidi-1/GML-Machine-Learning-On-Graphs)** · Machine learning team project  
Our team studied ASL recognition with skeleton keypoints extracted from video. I worked on preprocessing, graph representation and evaluation. [Draft update to video-level validation](https://github.com/WJDdidi-1/GML-Machine-Learning-On-Graphs/pull/2)

**[Raspberry Pi inference](https://github.com/WJDdidi-1/Group-4-AI-Hardware-Raspberry-Pi)** · AI hardware  
Our group compared four CNNs on handwritten digits, tracking accuracy, inference latency, CPU use and memory.

**[Network traffic classification](https://github.com/WJDdidi-1/NetworkFinal)** · Privacy and machine learning  
How much does adding noise to network flow features change port-scan detection? The experiment compares precision and recall across privacy settings with a noise-free baseline.

**Study notes in Chinese** · [Temporal logic for cyber-physical systems](https://github.com/WJDdidi-1/CPS) · [TensorFlow examples](https://github.com/WJDdidi-1/TensorflowBasic)

I also wrote a [conference paper on calcium-imaging data](https://doi.org/10.1145/3644116.3644160), using deconvolution and statistical analysis to examine fluorescence signals.

<details>
<summary>Explore the NAO planner and replay the robot car simulation</summary>

### NAO hospital navigation

[![Visitor dialogue feeds the weighted floorplan planner, which supplies a route to motion control.](media/nao.png)](https://github.com/WJDdidi-1/HRI_NaoHospital/blob/main/docs/architecture.svg)

The seven planner tests ran locally. The physical demonstration uses the NAOqi runtime. [Read the planner setup](https://github.com/WJDdidi-1/HRI_NaoHospital#running-the-parts-that-do-not-need-the-robot).

### Robot navigation simulation

[![A command becomes an intent, the simulated controller navigates around an obstacle and the car stops at its target.](media/robot-car.png)](https://github.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction)

[![Path recorded in simulation. The car steers around a circular obstacle and stops near its target.](https://raw.githubusercontent.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction/9b443b675c7f2ed9e337f265979d49cfc813b289/docs/demo-path.svg)](https://github.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction)

The plot comes from a [Python car simulation](https://github.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction) that turns a command into motion. Hardware integration is a next step.

From a checkout of the simulation repository, run:

```sh
python3 -m apps.demo
```

The demo reports whether the car arrived and the closest clearance recorded on the way.

</details>

## What I want to explore

If a robot can only take a few measurements before it moves, which ones should it take? I’d start with two simple selection rules on the same simulated map, then see whether they still work when the space gets crowded.

Follow me for small debugging tools, upstream fixes and robotics experiments you can run without hardware. If one of my tools misses a case, a minimal example in the repository’s issue tracker is especially helpful.
