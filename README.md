# Game-Day Transit Readiness Plan

**Practice simulation | Portfolio case study**

An independent planning exercise for a stadium game day. It was not performed for or deployed by Metro Transit, the venue, or a sports team. This repository includes the case study, Python model, synthetic scenarios, and five unit tests.

## Planning decision

Stage rider information, signage, and partner handoffs before game day. Give each checkpoint an owner and require verification before releasing any schedule change or disruption message. The plan does not order service, dispatch trains, forecast ridership, or prescribe crowd-safety measures.

## Readiness timeline

| When | Checkpoint |
| --- | --- |
| T−14 days | Verify kickoff and monitor possible schedule changes. |
| T−10 days | Draft rail and bus guidance and verify venue exit information. |
| T−7 days | Stage draft notices for a time change or a service disruption. |
| T−3 days | Seek proposed operations and accessibility sign-off. |
| T−48 hours | Release the verified rider advisory, or hold it if facts are unresolved. |
| T+1 day | Log decisions, exceptions, and follow-up items. |

Proposed owners: an event readiness lead tracks dates and risks; a rider communications lead drafts messages; an authorized operations lead owns service and disruption-release decisions; venue and accessibility contacts verify exits and accessible routes. If kickoff changes, hold scheduled posts until the time and service guidance are confirmed. If rail service is disrupted, use a verified holding notice and omit any unconfirmed restoration times or shuttle promises.

## Demand sensitivity

Average clearance rate = synthetic passengers ÷ clearance minutes. All inputs are invented for comparison, not forecasts or safety thresholds.

| Scenario | Passengers | Minutes | Passengers/minute |
| --- | ---: | ---: | ---: |
| Low | 600 | 60 | 10 |
| Central | 1,200 | 60 | 20 |
| Stress | 1,800 | 60 | 30 |
| Short window | 1,800 | 30 | 60 |
| 15-minute surge | 1,200 | 15 | 80 |

The added 15-minute case held passenger volume constant and tested the 80-per-minute result. It showed how a 60-minute average can hide a fourfold change in the required average rate over a shorter window.

## Limits and next step

The model does not simulate queues, train headways or capacity, platform limits, or accessible boarding time. Before using any plan in operations, confirm actual service, staffing, venue conditions, and accessibility contingencies with the responsible teams.

## Run locally

Run `python3 event_model.py` to calculate the scenario averages and write `outputs/event_results.csv`. Run `python3 -m unittest -v` for the five transit tests. Python 3 standard library only.
