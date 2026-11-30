# Less yak shaving. More things that work.

An agent can write a thousand lines before lunch. Cool. Did anyone need them?

That's the question I keep coming back to: coding tools, automation, and robots that eventually have to deal with the real world.

## A few hills I'll die on

**Context is a budget. Spend it like it's yours.**  
Dumping the whole repo into a model isn't a strategy. It's a very expensive way to say "good luck, bestie."

**The best feature might be a deleted feature.**  
If a tool quietly fixes the annoying part and gets out of the way, that's a W. Every background job does not need its own dashboard cinematic universe.

**Autonomy needs boundaries.**  
Give an agent a clear goal, a way to check its work, and a stopping point. "Keep improving" is how you wake up to six abstractions and a settings page nobody asked for.

**Ship small. Bring receipts.**  
A demo gets attention. A reproducible result earns trust. If it only works on my machine, the plot is still developing.

**Reality gets the final code review.**  
A robot doesn't care how convincing the explanation sounds. Neither does a broken install. Measure what happened, learn from the failure, try again.

## Featured projects

### [ai-context-doctor](https://github.com/WJDdidi-1/ai-context-doctor)

Finds the files your coding agent should not read: build output, logs, lockfiles, oversized data dumps. It only reads names, sizes, and your ignore/policy files. Nothing is uploaded.

```sh
npx ai-context-doctor
npx ai-context-doctor --json
```

[npm](https://www.npmjs.com/package/ai-context-doctor)

### [dsh-plugin-toolkit](https://github.com/WJDdidi-1/dsh-plugin-toolkit)

Everything a DeepSeek Harness plugin needs between `init` and a version the market index accepts: scaffolding, a test harness, a dev mount, a doctor, and a release path that does not depend on remembering fourteen steps.

```sh
npx dsh-plugin-toolkit@latest init ./my-panel --name my-panel
npx dsh-plugin-toolkit@latest verify .
```

[npm](https://www.npmjs.com/package/dsh-plugin-toolkit)

### [flake-ledger](https://github.com/WJDdidi-1/flake-ledger)

Reads JUnit XML across CI runs, keeps passed-on-retry evidence, and ranks flaky tests with trend labels (`new`, `chronic`) instead of letting a retry hide the problem.

```sh
npm run example   # from a checkout, against the checked-in runs
```

[npm](https://www.npmjs.com/package/flake-ledger)

### [lockfile-provenance-gate](https://github.com/WJDdidi-1/lockfile-provenance-gate)

Checks that a dependency's Sigstore provenance is bound to the repository and workflow you trust, and that the signed subject digest matches the lockfile integrity. It reads metadata only; it never installs the package it audits.

```sh
npx lockfile-provenance-gate --help
```

[npm](https://www.npmjs.com/package/lockfile-provenance-gate)

## Robotics & experiments

### [Smart-Robotic-Car-with-LLM-Interaction](https://github.com/WJDdidi-1/Smart-Robotic-Car-with-LLM-Interaction)

Spoken command to intent to unicycle motion, with ray-marched sensing, obstacle avoidance, and go-to control. Standard-library Python, 31 tests, CI. The hardware bridge, microphone, and camera are not built yet; the repo only claims what the simulation and tests prove.

### [HRI_NaoHospital](https://github.com/WJDdidi-1/HRI_NaoHospital)

A NAO/Pepper-sized hospital greeter: expression recognition, speech dialogue, Dijkstra route planning over a weighted floorplan, and walk commands. The planner is covered by tests. The motion and interaction modules need NAOqi 2.5 and the robot, so they do not run on a laptop.

## More tools

- [dsh-plugin-example](https://github.com/WJDdidi-1/dsh-plugin-example) — a 70-line plugin with one sidebar tab and one behavior test; the shortest path into the toolkit.
- [cli-path-doctor](https://github.com/WJDdidi-1/cli-path-doctor) — explains why a CLI command is missing across shells, npm installs, and daemons.
- [cache-verdict](https://github.com/WJDdidi-1/cache-verdict) — times cold vs warm build-cache runs and says whether the cache is actually paying for itself.
- [GML-Machine-Learning-On-Graphs](https://github.com/WJDdidi-1/GML-Machine-Learning-On-Graphs) — ASL sign recognition from MediaPipe skeleton graphs; a 24-class feasibility study.

## Engineering notes

A few things I keep running into:

- Most agent failures I see are context failures, not model failures. The fix is usually a smaller input and a clearer stopping condition.
- A tool that only adds a dashboard is not automation. It is a second job.
- Reproducible output beats a polished demo. If the result changes when I rerun it, I do not trust it yet.
- Robots are a good reality check for software: the floor is uneven, the sensor is noisy, and the demo has to end.

If you find a reproducible bug or a simpler approach, open an issue.
