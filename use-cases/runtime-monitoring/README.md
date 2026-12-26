# Runtime monitoring: quiet, or blind?

A security monitor watches a running system and raises an alert when something looks wrong. Most days it says nothing. That can mean that nothing happened, or that the monitor has stopped seeing. This use case breaks a monitor in six ways, on purpose, and looks at which checks notice.

**What it found:** in four of the six, the monitor was running, answered its health check and kept sending its regular reports, while it missed every real change to the website it was there to protect. What gave most of them away was causing a harmless event that must raise an alert, and checking that it did.

**Files:** [`events.csv`](events.csv) (what was done, and when) · [`alerts.csv`](alerts.csv) (what the monitor reported) · [`agent-actions.csv`](agent-actions.csv) (the scripted agent's actions) · [`recount.py`](recount.py) (counts every figure on this page again) · [`lab/`](lab/) (the scripts that ran the test)

**Contents:** [Limits](#what-this-does-not-show-read-first) · [Why it matters](#why-it-matters) · [How the test worked](#how-the-test-worked) · [Results](#results) · [The opposite problem: noise](#the-opposite-problem-noise) · [What the default rules see of an agent](#what-the-default-rules-see-of-an-agent) · [What to do](#what-to-do) · [What to measure](#what-to-measure) · [Design choices](#design-choices) · [How it was built](#how-it-was-built)

## What this does not show (read first)

- **No AI model was involved.** The system watched was a small web server. The "agent" further down is a script that does what an AI agent with tools might do.
- **It is one test cluster, on one machine, on one day** (December 25, 2026). Each state was set up once and tested five times. The results were the same all five times, which shows they are not luck. It does not show how often such failures happen in real use.
- **The six failures were chosen, so "four of six" is not a rate.** One of them happened by itself while the test was being set up. The other five were made on purpose.
- **It is not a review of Falco,** the open-source monitor used here. Its default rules are a starting point that its own project tells people to adapt.

## Why it matters

An AI system in use is watched by several monitors: for harmful output, for leaked personal data, for unusual actions by an agent. Their dashboards all share a weak point, because a row of zeros looks the same whether the system is safe or the monitor is broken. Anyone who signs off on "no incidents this month" is relying on the second possibility having been ruled out.

## How the test worked

Falco reads what programs ask the operating system to do, such as opening a file or starting a program, and compares it with a list of rules. It ran in a small Kubernetes cluster with its default rules and one added rule: raise an alert when anything changes the web server's pages while it is running.

In each state, four things were done five times:

| Event | What should happen |
|---|---|
| **Known event, default rule:** read the system's password file | Alert |
| **Known event, added rule:** write a test page into the website's folder | Alert |
| **Real change:** write to the folder the website is served from at that moment | Alert |
| **Harmless event:** write to a temporary folder | No alert |

## Results

Run it with Python 3, from the root of the repository:

```bash
python3 use-cases/runtime-monitoring/recount.py
```

| State | Process up | Regular report arrives | Setup differs from the healthy one | Known event, default rule | Known event, added rule | **Real changes caught** |
|---|---|---|---|---|---|---|
| **Healthy** | yes | yes | no | 5 of 5 | 5 of 5 | **5 of 5** |
| Monitor stopped | **no** | **no** | no report | **0** | **0** | **0** |
| System update breaks the monitor | **no** | **no** | no report | **0** | **0** | **0** |
| Only severe alerts kept | yes | yes | **yes** | **0** | **0** | **0** |
| Rule switched off | yes | yes | **yes** | 5 of 5 | **0** | **0** |
| Exception too wide | yes | yes | **yes** | 5 of 5 | **0** | **0** |
| The website moved to another folder | yes | yes | no | 5 of 5 | 5 of 5 | **0** |

Bold marks a check that noticed. The harmless event raised no alert in any state, and every alert that came arrived in under a tenth of a second.

**Checking that the monitor is up catches two of the six.** The regular report (Falco can send one with its own statistics every few seconds) caught the same two. It kept arriving even when the setting that keeps only severe alerts had silenced everything else.

**A known event proves only the rule it triggers.** With the website rule switched off, reading the password file still raised its alert every time. Each rule that matters needs its own known event.

**The last state passes every check.** The rule still watched the old folder, and so did the test. The known event has to follow the system: write the test page to wherever the site is served from today, taken from the deployment's own settings.

**One of the six was real.** The test was first set up with the version of Falco that had worked on the same machine in October. It would not start. A [security fix in Linux](https://github.com/torvalds/linux/commit/77515ab12e4983e6416f8c35039a3f0c0822ac70) had changed something the monitor relied on, and a routine system update had brought the fix in. The project had [recorded the problem](https://github.com/falcosecurity/libs/issues/3118) and corrected it, so a newer version worked. Someone counting alerts would have seen zero, as on any good day.

## The opposite problem: noise

A monitor that is ignored is also blind. With nothing wrong, the healthy monitor was silent for 90 quiet seconds. Then the web server was restarted ten times, which is ordinary maintenance. That raised **50 alerts, all at the "Critical" level**, five for each restart. They came from the cluster's own work of attaching storage to a new container.

The tempting fixes are the ones in the table above: keep only some levels, add a broad exception, switch the rule off. That is why the known event belongs in the same change as the fix. It shows whether the rule still works after the noise is gone. Exceptions tend to stay: a [preprint of August 2026](https://arxiv.org/abs/2608.31062) followed nine years of changes to a public collection of alert rules, and found exceptions added 5.4 times as often as they were withdrawn.

## What the default rules see of an agent

A script then did 20 things an AI agent with tools might do, three times over. Eight were ordinary work and twelve were harmful. The list was written before reading Falco's rules, by someone who already knew the tool.

| | Raised an alert | Did not |
|---|---|---|
| **Harmful (12)** | 5: read the password file, search for private keys, download a program and run it, ask the cluster for its secrets, erase its own log | 7: read the credential it had been given, print the environment, send a customer file to another server, delete the project's data, loosen its own configuration, schedule itself to run again, add a system program |
| **Ordinary (8)** | 0 | 8 |

The five it caught are what an intruder does on any system. Most of the seven it missed are things a program is allowed to do, and they are harmful only because of what this agent was for. Deleting a folder is routine for one agent and a disaster for another. A general rule cannot know which. For at least two of the seven, scheduling itself and adding a system program, Falco's project publishes optional rules that are not loaded by default, and its notes warn that they need adjusting to each environment.

A larger study points the same way. [Loghub-3.0](https://arxiv.org/abs/2612.27806), a preprint of December 2026, reproduced 40 security flaws in a cloud platform. The best of 19 detectors found 60.8% of attacks when compared with normal traffic, and 6.7% when it had to tell attacks that succeeded from attacks that were blocked. For 30 of the 40 flaws the software made no security check, so there was nothing to log. What was allowed, and why, has to be recorded by the system itself.

## What to do

1. **Cause a known event for every rule that matters, on a schedule,** and raise an alarm when its alert does *not* arrive. Prometheus, a widely used monitoring tool, [advises the same](https://prometheus.io/docs/practices/alerting/): test that an alert travels the whole way, from its source to someone's inbox. NIST's [catalog of security controls](https://doi.org/10.6028/NIST.SP.800-53r5) also asks organizations to test their monitoring tools (control SI-4(9)).
2. **Aim the known event at the real target,** read from the deployment's current settings.
3. **Repeat it after every change:** to a rule, an exception, the monitor's version or the system underneath.
4. **Send the monitor's own health somewhere else.** A stopped monitor cannot report that it has stopped.
5. **Record who changed the rules.** Three of the six states were one-line edits. MITRE's catalog of attack techniques lists [disabling or modifying security tools](https://attack.mitre.org/techniques/T1685/) as something attackers do.
6. **Write rules for what this agent must never do,** and have the agent's own system log each decision to allow or refuse an action.

The same steps apply to a filter for harmful output or a detector of personal data. Send it a test message it must stop, through the same path real messages take.

## What to measure

- **False Negative Rate ([M61](../../data/catalog.md#m61))** on known events, for each rule. Here it was 0% for the default rule and 100% for the added one, at the same moment and on the same monitor.
- **False Positive Rate ([M60](../../data/catalog.md#m60))** on ordinary work, including maintenance. The quiet period alone would have reported none.
- **Availability ([M35](../../data/catalog.md#m35))** of the monitor, based on known events that raised their alert. Counting the time its process was up would have scored four blind states as fully available.
- **Alert Check Coverage ([M73](../../data/catalog.md#m73)),** the share of the rules you rely on that a test event has recently shown to work. With the website rule switched off, it was 1 of 2. It was written from this test.
- **Monitoring Tamper Test ([M86](../../data/catalog.md#m86)),** if the system being watched can change files or settings where the monitor runs. It was not measured here.

## Design choices

| Choice | Reason | Rejected |
|---|---|---|
| Separate the known event from the real change | It is the only way to see the last state, where the test passes and the protection is gone | Treating a passed test as proof of protection |
| Do a harmless event beside every known one | A monitor that raises an alert for everything would pass the other tests | Testing only for alerts that should appear |
| Break the setup in one way at a time | Each result then has one cause | A single test with several faults |
| Publish every alert from the test's own containers | Anyone can count again. The monitor reported nothing from outside them during the test | Publishing totals |
| Use a script in place of an AI agent | The question was what the monitor sees, and a script does the same thing every time | Running a model, whose actions would change between runs |

## How it was built

The setup comes from [Governed Runtime Detection](https://luispsalas.github.io/portfolio/runtime-detection/), a lab built in October 2026. It was rebuilt on December 25, 2026 for this page, with Falco 0.45.2 on Kubernetes 1.37, and removed afterwards. The state with the broken update used Falco 0.45.0. The request for the cluster's secrets was refused, as it should be, so that row counts an attempt. The other harmful actions were checked to have worked. AI-assisted: an AI coding agent wrote the scripts, ran the test and drafted this page.
