# Data Storage

Now that we understand data representation and basic computation with logic gates.

However, we have an open question:

> How is data stored in a computer system?

## Sequential Logic

Now, we must consider how can we "remember" or store information in our circuitry. Computation is great! But to truly make a computer, we must also have **stateful circuits** or circuits with "memory"!

In order to represent stateful circuits, we will create circuits with feedback loops.

Inspect the circuit below. 

Consider the labeled signal 0. What is the value on all other wires in the circuit?

![problem](../outputs/lec3/q1.pdf)
<img src="../outputs/lec3/q1.svg"/>

Building off such "feedback" loops we can create stable storage.

```
    venv/bin/python3 -m lec3.q1
```

## D-Latch Truth Table

Create a feedback loop, draw a wire connecting Q to Q' in the schematic below. This is a D-Latch.

Note, that we have labeled the "select bit" of the mux "WE". "WE" stands for write-enable. Does this make sense?

Now, fill out the truth table accordingly.

![problem](../outputs/lec3/q2.pdf)
<img src="../outputs/lec3/q2.svg"/>

```
    venv/bin/python3 -m lec3.q2
```

We will represent the mux with feedback loop as the module "D-Latch" with inputs D and WE, and output Q.

1. Which signal is the input data to write to the storage?
2. Which signal is the stored data value?

## Flip Flops - Draw the Waveform

The next question is a bit tricky. You may have noticed from the previous sections that circuits are timing dependent! We must carefully consider, how long does some particular output take to calculate.

In turn, enabling data to be stored, and then knowing when to read said data is also a question of timing. When is a d-latch taking in new inputs? Anytime WE is enabled! When is a d-latch emitting a new stable, output? After WE is flipped, the duration of the tpd of a mux.

Building circuits around this timing consideration can be troublesome. Instead, we find in practice, it is better to have **clocked storage**. Modern circuits have access to an oscillating clock signal. What if we could take in new inputs on the rising edge of a clock instead? Then, we can read stable values from our storage at any clock high?

Investigate the implementation of the flip flop below and complete the missing waveforms given the CLK and input data.

![problem](../outputs/lec3/q3.pdf)
<img src="../outputs/lec3/q3.svg"/>

```
	venv/bin/python3 -m lec3.q3
```

## Finite State Machines -- Binary Combination Lock

Now we have the tools to describe more complicated logic in terms of inputs and some saved state.

Let us implement a simple binary combination lock.

Consider the diagram below. Notice, there are five possible states represented as circles: no correct digits previously inputted (SX), 1 correct digit, 2, 3, 4 (unlock!).

- First, draw any **state transition arrows** from one state to another. Label each arrow with a zero/one based on what INPUT signal caused the transition.
- Second, fill in the truth table. For every possible state, for every possible input, fill out the output state and the unlock signal.

Notice, since we can describe this logic as a truth table, this means that we could encode this logic with a circuit as we've done in the previous sections.

![problem](../outputs/lec3/q4.pdf)
<img src="../outputs/lec3/q4.svg"/>

```
	venv/bin/python3 -m lec3.q4
```
