# Chapter 9: Regularity, Coordination, and the Place of Mathematics

Pump up a bicycle tyre and feel it grow firm. The pressure you feel is the combined effect of a vast number of air molecules striking the inner wall. Each moves erratically, its path impossible to follow. Yet the pressure is steady, and it obeys a simple law: squeeze the air into half the volume at the same temperature and the pressure doubles. Out of the tumult of individual molecules comes a regularity you can write in a single line.

The previous chapters proposed that what happens at the deepest level of created order is constrained chance, and that distinctions reach us through chains of transmission, each made of many chancy events. This chapter asks how such a world can be so reliably regular. Light bends through a lens by exactly the amount the optician calculates. The stone is the same weight tomorrow. And the chapter asks what mathematics, which describes this regularity so well, is in relation to the world it describes.

Several different problems are hidden inside the question of regularity, and it helps to separate them at the start.

1. **Aggregation.** Events described by chance can combine into stable totals, like the tyre's pressure. This happens whether or not the underlying events are truly chancy.
2. **Relation among events.** The way events are tied to one another can change the behaviour of the whole, even when the chance of each event stays exactly the same.
3. **Effective laws.** A simple mathematical law can describe the whole accurately at one scale without describing what happens beneath it.
4. **Hidden structure.** Such a law may leave out lower-level differences that do not matter for the question it answers, but do matter for others.

These are different problems. The chapter takes them in turn, and the examples that follow (coins, rings, fluids and hidden structure) each belong to one of them.

## Regularity from many chances

Part of the answer has long been understood, and it belongs to mainstream science rather than to the Relational Substrate project. When very many events are described statistically, their aggregate can be highly predictable even when individual outcomes are uncertain to us. Flip a coin ten times and you might get seven heads. Flip it ten million times and the proportion of heads will almost certainly lie within a tenth of a per cent of a half. This is the **law of large numbers**. In its simplest familiar form it concerns independent events. Mathematicians have proved versions of it for events that are dependent on one another, provided the dependence fades enough over time or distance.

Physics uses statistical regularities in many places: the gas laws; the jittering of small particles in water, which Albert Einstein traced in 1905 to the irregular impacts of molecules; and the precise half-lives of Chapter 5. These observations establish reliable aggregate behaviour, not by themselves a fundamentally stochastic microscopic ontology. Classical statistical mechanics can use deterministic underlying dynamics; quantum decay is predicted probabilistically, while its ontological interpretation remains contested.

Physicists call such laws **effective**: they hold to great precision at the scale where they apply, without describing what happens underneath. The book uses the phrase **effective determinism** for behaviour that is regular, reliable and predictable to the precision we can observe, whatever the underlying process. It is a fact about regularity, not a metaphysical claim that nothing could have happened otherwise.

Two neighbouring ideas need to be kept apart from it. **Mathematical determinism** is a property of equations: given the state at one moment, the equations fix the state at every later moment. Many of the equations of physics are deterministic in this sense, including the fluid equations discussed below, even when they describe aggregates through effective variables. A deterministic large-scale description does not decide whether the underlying processes are themselves deterministic or ontologically stochastic. And an **attractor** is a precisely defined idea in the mathematics of changing systems. It is a state, or set of states, toward which a system tends from a wide range of starting points and to which it returns when slightly disturbed. The word is easily used loosely for any outcome that turns up often. But a reliable outcome is not by itself evidence of an attractor: the illustration in Chapter 5 reached the right answer every time because of conservation, not because anything drew it there.

## Same odds, different behaviour

Averaging answers the first problem: many microscopic events can produce nearly steady tyre pressure, whether their underlying dynamics are deterministic or stochastic. But an average is only one feature of a whole. The second problem begins with a simple puzzle.

Imagine two rooms, each with a hundred people tossing fair coins at the same moment, again and again. In the first room everyone tosses independently. In the second, people are paired, and each pair agrees in advance that whatever one gets, the partner will report the opposite. For any single person, in either room, the chance of heads is exactly one half. Nothing about the individual odds differs. Yet the rooms behave completely differently as wholes. In the first room the number of heads wanders from toss to toss, sometimes 44, sometimes 57. In the second room it is exactly fifty, every time.

The individual chances, what statisticians call the **marginal** probabilities, are identical. What differs is how the events are related to one another: the **joint process**. Two systems can assign exactly the same probability to every individual event and still behave quite differently as wholes, because in one the events are tied together and in the other they are not. In short:

```text
the same individual odds
  are not the same joint process,
  which is not the same pattern of co-variation,
  which is not the same behaviour of the whole
```

## Coordination that matters

The book calls such relations among chance events **coordination**, and the word needs care in two directions.

First, coordination does not mean a controller standing over the events and arranging them. In the second room nobody directs the tosses. The coordination lies in the fact that each pair acts as one. Coordination is a relation among events, not an agent above them.

Second, and more important, coordination is not what makes an average stable. Ordinary aggregation already does that, as the tyre showed. Coordination matters for the other features of a whole, the ones that individual chances do not fix:

- how large the fluctuations are, and what shape they take;
- whether a quantity is held *exactly*, not merely on average;
- how the whole moves from moment to moment along its path;
- how it responds when disturbed;
- which future states remain open to it.

The two rooms of coin-tossers had the same average. They differed in everything else.

Exploratory work on rings of locally coupled chance events, not yet a formal record, sharpens the point. Picture a circle of units, each making its own chancy changes, with each unit linked to its neighbours. Units with exactly the same local chances produced very different behaviour around the whole ring, depending on how their fluctuations were coupled.

Three lessons came out of this work. First, how *much* the units depended on one another was not what mattered most. A strong dependence can be irrelevant to a particular property of the whole, and a modest one can be decisive, if it is aligned with what matters. A team analogy helps: two players who always move together achieve nothing if they move together in the wrong direction. Second, coordination that tightens where a fluctuation would do harm behaves differently from coordination applied evenly everywhere. Third, stability comes in layers. A whole can be stable in its average while its fluctuations are not, and some quantities can be exactly conserved while others still vary.

None of this mathematics belongs to a relation-first ontology. Probability theory, statistical mechanics and network science describe dependence and coupling with great sophistication, and object-based models represent them routinely. What the relational proposal changes is the reading. On an object-first reading, the dependence structure is an extra fact about how already-complete things happen to be related. On the relational reading, it belongs to *what the physical whole is*: the coordination of its parts is part of their constitution, not a statistic laid over them. That is the book's ontological proposal about the mathematics, not a discovery within it. Nor does the book claim that local relations alone account for the regularity of created order as a whole. Its claim is that the regularity is real, and that local relation, coordination and constraint are part of how it holds.

## What mathematics is doing

The regularities of the physical world are described by mathematics, often with astonishing success. In 1960 the physicist Eugene Wigner wrote of "the unreasonable effectiveness of mathematics in the natural sciences": structures worked out by mathematicians for their own sake turn out, again and again, to describe nature with precision nobody expected. What is the mathematics doing?

Consider the equations that describe moving fluids, such as air over a wing or water in a pipe. They are called the Navier–Stokes equations, after two nineteenth-century scientists, and they are used every day to design aircraft and forecast weather. They treat a fluid as a smooth, continuous substance. Yet a fluid is made of molecules in constant chaotic motion. The equations work because, at the scale where engineers use them, the molecules' combined behaviour is regular enough to be described *as if* the fluid were smooth, and physicists can derive the equations approximately from that statistical behaviour. In very thin gases the smooth description fails and the molecular picture takes over. Whether the equations always have smooth solutions is still one of the great unsolved problems of mathematics.

This shows two things. First, deterministic mathematics at one scale does not imply that reality is deterministic at every scale. Second, a smooth field description need not be the ontology of what it describes. Water is not made of the continuous field the equations describe, and the equations are still true at their scale.

The Relational Substrate project takes from this a research question rather than a result. The question it asks is this: *what kinds of relational constraint and coordination preserve the right invariants, correlations and continuity for stable effective laws to emerge at all?* That is a real question, because, as the coin rooms showed, not every arrangement of chance produces stable laws. It is also an open one.

## Hidden structure beneath a description

There is a further caution, connected to Chapter 6. A description can map many different underlying states onto one visible picture, and the hidden differences can still shape what happens next.

The project's simplest relational models give a striking, exact instance. Add a genuinely three-way relation among three points, a link joining all three at once that can exist independently of the ordinary two-way links, and ask what an observer who sees only the two-way links would find. Wherever the three-way relation could influence the two-way ones, the next visible change depended not only on how the visible links were now but on how they had just been. The visible process *appeared to have memory*, although nothing in the rules recorded the past. The memory was produced by hiding a present relation. A coarse description can turn hidden present structure into what looks like history.

So **mathematical equivalence under one description does not settle whether two things are the same.** A coarse description is often exactly right for its purpose. But whether what it leaves out is truly irrelevant depends on whether any reachable future process draws on it. That is the same principle Chapter 6 applied to identity, now applied to the mathematics of regularity.

The general lesson is the one Chapter 2 drew, now sharpened. **A mathematical structure that successfully describes behaviour is not, by that fact, the thing that reality fundamentally is.** Mathematics describes regularities, stable relations, invariants and the aggregate behaviour of coordinated processes, and it describes them so well because they are genuinely there. That is a reason for great respect toward mathematics, owed to what it captures, without confusing the description with the described.

On the relational proposal, mathematics works because created order is structured by constraint, preserved by equivalence and invariance, and regular in aggregate through coordination. Those are precisely the things mathematics is best at describing. Scripture speaks of the heavens in exactly this register of ordered disclosure:

> `The heavens declare the glory of God; and the firmament sheweth his handywork. Day unto day uttereth speech, and night unto night sheweth knowledge. There is no speech nor language, where their voice is not heard.`
> *Psalm 19:1-3*

> `Knowest thou the ordinances of heaven? canst thou set the dominion thereof in the earth?`
> *Job 38:33*

> `For the invisible things of him from the creation of the world are clearly seen, being understood by the things that are made, even his eternal power and Godhead; so that they are without excuse:`
> *Romans 1:20*

Creation is intelligible: it can be "understood by the things that are made". Its ordinances can be known, though not commanded. This is the ground of science, and it is why science can be trusted within its domain. Scripture does not tell us the Navier–Stokes equations. It tells us why a world in which such equations hold, and in which human minds can find them, is exactly what one should expect of a creation made through the Word.

## Measurement, model and interpretation

The layers of Chapter 2 apply here with full force. What physics measures about gravity, light and magnetism, and what its mathematics predicts, constrain every ontology, this one included. Electromagnetism, from Maxwell's equations to quantum electrodynamics, predicts with precision unmatched in any other field of knowledge. Where established measurement and prediction stand, they stand, and the relational reading must agree with them.

What a field is, whether spacetime is a thing or an ordering of relations, whether quantum chance is fundamental, and what a particle is between measurements are questions of interpretation, and they remain open. The equations do not dictate the answers. When an answer is presented as though they did, a metaphysical assumption has borrowed the authority of a measurement. The remedy is not to distrust measurement. It is to notice the assumption, and to test it for coherence like any other proposal.

Quantum field theory, the framework in which the particles of physics are described, needs particular care, because it is where the slide from description to ontology is easiest. Five different things are easily run together here, and it helps to set them out one by one.

1. The **mathematical formalism** itself, which assigns mathematical objects to the points of spacetime.
2. The **measurable phenomena** it predicts so superbly, such as the rates at which particles scatter and the lines in a spectrum.
3. **Interpretations** of what its states and operators represent.
4. The claim that **fields are the fundamental realities**.
5. The claim that **whatever is fundamental is material**.

The success of the mathematics bears directly on the second. It does not by itself establish the third, fourth or fifth. Chapter 6 noted that the same mathematics of quantised excitations describes vibrations in a crystal, where nobody concludes that a new material entity exists. That does not show that electrons are like crystal vibrations. It shows that the formalism alone does not decide. Equally, nothing in the formalism proves the relational substrate. What the book asks is compatibility: whatever the substrate is, it must yield what the formalism predicts.

## Gravity and time in the simplest models

Chapter 2 opened with a question the book has not answered: what *is* gravity? The project does not know. Its Gravity/Time programme asked something narrower, and its answers are exact results on systems of at most seven points, adopted at that scope (Appendix E.8).

The first result concerns attraction. Suppose a model's rule favours some particular pattern of links among its points. Then the rule defines what the project calls a *relational potential*: a count of how much of that pattern is present, weighted by how strongly the rule favours it. The system spends more of its time in arrangements where the count is high. Seen from outside, it looks as though parts of the system are drawn toward a structure. But nothing is pulling. There is no centre that attracts and no force reaching across a gap. "Attraction", in these models, is simply participation in the favoured pattern. **Status:** mechanism candidate, in models only.

The second result keeps two ideas apart. **Gathering** is a lasting preference for being related to some reference structure. **Succession**, from Chapter 6, is the directed order of change, in which one link forms as another dissolves. They are easy to confuse, and the models separate them. As the models grew from six points to seven, the directed handover kept its direction in every case. The only gathering seen alongside it, by contrast, shrank until it was no larger than the comparison case.

Two cautions follow for anyone who studies such models. Much of what looks like gathering is just density: more links near a structure because there are more links overall. So a claim of gathering must survive adjustment for density. And a reference structure made of relations is not a neutral frame against which motion is measured. Its own links take part in the same rules as everything else.

There is also a negative result. The rules do *not* tie the rate of activity to the potential: the same preferred states admit very different rates near a structure and far from it. Measured clocks really do run slower deeper in a gravitational field, so a relational reading of that fact would need a principle these rules do not contain. Every model claim about attraction or time must also name its clock, because counting steps and measuring continuous time can give opposite answers. None of this is gravity, and none of it is a theory of time.

## What would count against these proposals

A proposal that cannot be wrong in any identifiable way tells us little. So it is worth stating what would count against the specific claims of Chapters 3 to 8, and where they are currently hard to test.

- **Contradicting precise measurement.** Any specific Relational Substrate mechanism that contradicted a precise measurement would fail, however coherent it looked. This has already happened. A model the project built in 2026 predicted the direction of an effect in metal fatigue but its size many times too small, and the project recorded it as a failure of magnitude rather than adjusting the model to fit.
- **Intrinsic properties at the base.** The relation-first proposal (Chapter 3) would be seriously weakened if physics came to show that its most fundamental entities have fully intrinsic properties, fixed independently of every interaction. The trend of the last century runs the other way, but the question is open.
- **Entanglement and mediation.** The proposal that influence is always mediated (Chapters 3 and 7) faces real pressure from quantum entanglement. Measurements on two distant entangled particles show correlations that, by Bell's theorem, no theory satisfying certain locality assumptions can reproduce, and experiments have confirmed those correlations. They cannot be used to send a signal, which is why relativity is not violated, and several interpretations, including relational ones, give accounts of them. Bell's theorem rules out a specific class of local explanations, not every conceivable notion of mediation. But entanglement remains the hardest test case for an account of mediated relation, and it is not a solved problem for this one.
- **Gravity's clocks.** The project has no relational account of gravitational time dilation, and its simplest models show that one would need a principle they do not contain (above). That is an open gap, not yet a refutation, and it marks where a relational account of gravity is most exposed.
- **The stochastic hypothesis is currently hard to test.** The standard interpretations of quantum theory agree on every measurement made so far, so present evidence cannot decide between a fundamentally chancy world and a deterministic one at that level. (Theories that modify quantum dynamics with spontaneous collapse do make slightly different predictions, which experiments are now testing.) That protects the hypothesis from easy refutation, and it is also a reason to hold it no more firmly than a coherent hypothesis.
- **Matter's emergence stays unexplained.** Proposition B (Chapter 3) owes an account of how stable material individuals arise within an order that is not itself material. Its mechanism would be weakened if investigation of adjacent transitions (Chapter 8) kept failing to produce persistent, individuated organisation from simpler relations. The book's independent, comparative argument for B would be weakened if Proposition A or C came to explain universal interoperability with equal economy; the author's theological premise of a non-material origin rests on other grounds. At present the debt is unpaid, not defaulted.
- **The models do not single out RS.** The project's models demonstrate possibilities. Ordinary computer science and probability account for every result they produced. The laboratory's most recent generation also recorded a negative result: a pattern of "dissolution leading to new organisation" that the project hoped to find in its simplest systems did not appear (Appendix B). Results of this kind narrow what the ideas can claim. They show that the ideas are coherent and workable, not that nature uses them.

These limits do not empty the proposals of value. They locate it. The value lies in coherence: in whether a relation-first account of physical order, with constrained chance, relational identity and consequential transmission, helps the whole of what we know hang together better than its alternatives. That is the test to which the next chapter turns.

## From the stone to everything else

The physical arc of the book is now complete, and the stone can be described in its terms. It is a stable configuration within a created order of relation, and it carries its history in its present form. We see it through a chain of preserved dependency. And it is regular enough to be described in exact mathematics, because many constrained and coordinated chance events add up to a reliable whole.

The problem underneath this whole chapter, then, is not merely how randomness averages out. Mainstream science already understands that well. It is what relational organisation makes stable identity, stable consequence and stable effective law possible across scales, while preserving the distinctions that still matter. Averaging, coordination, effective equations and hidden structure are four different parts of that one question. The Relational Substrate project has learned to ask it more precisely.

So far this is an account of stones and light. The book's claim, however, is that it matters for far more than stones and light, and that a relation-first physical world changes how the rest of reality, including you, can be understood. Chapter 10 makes that case.
