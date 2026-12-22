# Digital Counter Simulator

A clock-step software model of an enabled modulo-N counter with synchronous reset.

## Objective
Practice sequential state transitions and counter wraparound.

## Technologies Used
Python 3.10+ standard library.

## Requirements
Python 3.10+.

## Working Principle
At each call to `tick`, reset sets zero; otherwise enabled state increments modulo N. No electrical timing or hardware is modeled.

## Implementation
`src/counter.py` defines `ModuloCounter`; unit tests cover wrap, enable, reset, and invalid modulus.

## Execution Instructions
`python src/counter.py`; tests: `python -m unittest discover -s tests -v`.

## Circuit Diagram
Not applicable: state model only; no physical circuit is claimed.

## Results and Output
The demo prints model states for modulus 4.

## Applications
Learning digital counter behavior before HDL implementation.

## Future Improvements
Add up/down and load modes, then compare with a Verilog testbench.
