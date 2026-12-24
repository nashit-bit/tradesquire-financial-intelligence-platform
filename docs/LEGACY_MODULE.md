# Public legacy trade-geometry module

## Provenance

The original uploaded historical file, named trade_engine.py in its source header, was reviewed in the archived copy. It contains 9,363 lines and 137 top-level functions/classes. Importing it directly would invoke dependencies on private technical, fundamental and presentation modules. Publishing the entire engine would expose proprietary qualification and scoring rules without providing a standalone runnable product.

The public file [legacy_geometry.py](../legacy_geometry.py) is a deliberately limited, independently runnable extraction and adaptation. It retains genuine generic functions and concepts from that historical engine; the orchestration, input fixtures, validation and test suite are new public demonstration work.

| Historical routine | Public adaptation |
|---|---|
| _safe_float | Reject invalid, non-finite and boolean price inputs |
| _directional_distance | Require a known side and positive finite directional distance |
| compute_rr | Require stop and target on correct sides rather than taking absolute stop distance blindly |
| _fill_aware_entry | entry_reference: quote or near zone edge as a hypothetical reference, not a guaranteed fill; reject wrong-side and missing quotes |
| _first_path_obstacle | first_path_obstacle: validated supplied levels, directional nearest reference |
| pick_spaced_tp_targets | pick_spaced_targets: sorted/deduplicated generic supplied targets; caller-supplied illustrative spacing; no invented fallback |
| No direct equivalent | evaluate_setup: public adapter for geometry evaluation and explicit status |

The original historical functions were not executed against live data. The public changes were tested separately. No exact private strategy threshold, market qualification, scoring weights, prompts, API client or broker functionality is shipped.

## Example contract

The example accepts a side, entry zone, quote, invalidation reference, supplied target candidates, supplied obstacles and a synthetic spacing parameter. It validates directional geometry and reports reference prices, reward-to-risk ratios and whether a supplied obstacle is strictly before the first target.

A valid geometry result only means the supplied values satisfy the implemented illustrative constraints. It does not assert that a setup exists, that a trade is suitable, that any reference will fill, or that transaction costs or liquidity are acceptable. The nearest obstacle can be unknown; no supplied obstacle is not evidence of an unobstructed market.

The output is deterministic for the fictional [fixtures](../examples/synthetic_cases.json). Execute from the repository root:

```bash
python demo.py
python -m unittest discover -s tests -v
```

All 33 tests passed locally before publication. Tests cover input validation, side-aware geometry, no fallback invention, target ordering and spacing, obstacle evaluation and expected JSON output. They do not test the private system, market data, broker fills, AI performance or trading results.
