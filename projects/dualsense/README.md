# DualSense | Testing a two-sensor fusion rule

DualSense was a 2025 University of Virginia team project that explored respiration-rate estimation from Wi-Fi channel state information (CSI) and 60 GHz FMCW radar. The team pipeline estimates a rate from each input and combines the estimates using confidence weights. This case study isolates one integration question: what should the software return when the sensors disagree or one can no longer supply an estimate?

## DualSense fusion demo

[![Three synthetic cases: confidence-weighted fusion, radar dropout, and both estimates unavailable.](media/fusion-demo.gif)](media/fusion-preview.png)

The animation shows 14 and 18 BPM combining to 15 BPM, a fallback to 14 BPM when radar drops out, and no estimate when both inputs are missing. [Static preview](media/fusion-preview.png).

## Signal path

```mermaid
flowchart LR
    WIFI["ESP32 Wi-Fi CSI"] --> ALIGN["Align overlapping timestamps"]
    RADAR["Infineon 60 GHz radar I/Q"] --> ALIGN
    ALIGN --> WINDOW["Estimate BPM and confidence per window"]
    WINDOW --> FUSE["Combine estimates by confidence"]
    FUSE --> TRACE["Respiration-rate trace"]
    TEST["Synthetic Python test inputs"] -.-> FUSE
```

The public test enters at the fusion step. For example, inputs of 14 and 18 BPM with confidence scores of 3 and 1 produce 15 BPM. If either estimate is missing, the remaining estimate is returned.

## My role

I led the course project and carried out hands-on data collection, including a measurement with foil. I designed the experiment and set up the radar with a teammate, who also completed part of the analysis.

## Course setup and data provenance

The final course presentation identifies an ESP32 for Wi-Fi CSI and an [Infineon BGT60TR13C](https://www.infineon.com/part/BGT60TR13C) for 60 GHz FMCW radar. It describes timestamped CSI and radar I/Q inputs, alignment over their shared time interval, and windowed respiration estimates. The stated protocol was 120 seconds per session at 0.5 m.

The course archive includes a separate synthetic scenario workflow. Its radar generator defaults to 77 GHz, a simulation parameter. The archive also contains an experiment pair with timestamps and signal arrays. I confirmed that the experiment pair came from physical measurements. The saved arrays contain no device or session metadata, and the source of the 11 BPM reference shown in the presentation remains unverified. The public tests below verify the fusion logic with synthetic inputs.

## Run the checks

From the profile repository root, run:

```sh
python3 projects/dualsense/verify.py
```

The seven tests use hand-built input pairs and Python's standard library. The verification script is a standalone, AI-assisted portfolio reconstruction of the fusion rule. It uses synthetic estimates and requires no hardware, recordings, or original team code.

| Case | Wi-Fi / radar inputs | Expected behavior |
| --- | --- | --- |
| Agreement in confidence | 14 / 16 BPM at equal confidence | 15 BPM |
| Unequal confidence | 14 / 18 BPM at 3:1 confidence | 15 BPM, Wi-Fi weight 0.75 |
| Extreme confidence | 14 / 18 BPM at 100:1 or 1:100 | Wi-Fi weight clamped to 0.95 or 0.05 |
| One estimate missing | Either estimate absent | Return the remaining estimate |
| Both estimates missing | Both absent | Return no estimate |
| Both confidences zero | 14 / 16 BPM, zero confidence | Finite 15 BPM estimate under the confidence floor |

## What the result covers

These tests verify the recombination and fallback logic on fixed inputs. They do not measure radio capture, timestamp alignment, ground-truth accuracy, or performance across people and environments. A useful field follow-up would capture a synchronized reference trace, inject a sensor dropout, and report both estimation error and the fraction of windows with a valid estimate.
