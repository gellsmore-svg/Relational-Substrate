#!/usr/bin/env python3
"""Concept graph for Coherent Biblical Ontology, second edition.

Single source of truth for the concepts the reader must acquire and how they
depend on one another. Generates:

  books/v2/analysis/concept-graph.json   machine-readable nodes, edges, metrics
  books/v2/analysis/concept-graph.md     human-readable inventory and analysis
  books/v2/analysis/concept-graph.mmd    Mermaid source (REQUIRES backbone)
  books/v2/analysis/terms-edition2.json  term list for the readability script

Edge types (A -[TYPE]-> B):
  REQUIRES                A cannot be understood before B (prerequisite)
  SUPPORTS                A gives reason to accept B
  EXPLAINS                A accounts for B
  CONSTRAINS              A limits admissible readings of B
  DISTINGUISHES           A is defined partly by contrast with B
  ANALOGOUS_TO            A and B share relational form
  NOT_IDENTICAL_TO        a guardrail: A must not be collapsed into B
  GENERALISES/SPECIALISES taxonomy
  EVIDENCED_BY            A is supported by evidence node B
  SCRIPTURALLY_BOUNDED_BY A is bounded by Scripture node B
  USED_BY                 B uses A at a later point in the book

Run: python3 books/v2/tools/build_concept_graph.py [--check]
--check writes nothing and exits non-zero if a generated file is out of date.
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis"

# id: (term, definition, epistemic category, maturity, difficulty 1-5,
#      abstraction 1-5, decomposable, load-bearing, misunderstanding, example)
N = {
 # ---- method and epistemology
 "scripture": ("Scripture as governing frame", "Scripture is received as truthful revelation and bounds what the ontology may claim; interpretation remains corrigible.", "scriptural commitment", "settled", 2, 2, False, True, "that Scripture supplies technical physics", "Genesis 1 read as ontology, not a journal article"),
 "creator-creature": ("Creator/creature distinction", "God is uncreated and self-existent; everything else is created, dependent and not divine.", "theological claim", "settled", 2, 3, False, True, "that the substrate is part of God", "Psalm 100:3; Romans 1:25"),
 "creation-real": ("Creation is real from the beginning", "Genesis 1:1 is real instantiation; what follows is formation within created reality.", "scriptural commitment", "settled", 1, 2, False, False, "that darkness means non-being", "earth, waters and darkness present before light"),
 "darkness": ("Darkness as created condition", "Genesis 1 darkness is a real, unmanifested condition of creation, not nothing and not evil.", "theological inference", "settled", 2, 3, False, False, "moral darkness read back into Genesis 1", "a silent string under tension"),
 "description": ("Description", "Observation, measurement, mathematical representation and prediction of how things behave.", "philosophical claim", "settled", 1, 2, False, False, "that description is trivial", "an equation predicting an orbit"),
 "ontology": ("Ontology", "The account of what must be there for described behaviour to be possible.", "philosophical claim", "settled", 2, 4, False, True, "ontology as mere speculation", "asking what a field is, not only how it behaves"),
 "desc-not-ont": ("Description is not ontology", "Predictive and mathematical success does not by itself settle what kind of reality is described.", "philosophical claim", "settled", 3, 4, True, True, "that this dismisses science", "two interpretations of one quantum formalism"),
 "assumptions": ("Metaphysical assumptions are always present", "Every ontology, scientific or theological, starts from assumptions that should be made visible.", "philosophical claim", "settled", 2, 3, False, True, "that naming assumptions is relativism", "methodological naturalism as a choice"),
 "epistemic-levels": ("Levels of claim", "Observation, mathematical description, inference, model, interpretation, theology, Scripture and RS hypothesis are different kinds of claim.", "methodological", "settled", 2, 3, True, True, "that labelling claims weakens them", "a measured half-life versus its interpretation"),
 "coherence": ("Coherence", "Claims fitting together: non-contradiction is necessary, but coherence also requires real connection, faithful translation across boundaries and preserved distinctions.", "philosophical claim", "settled", 2, 3, False, True, "coherence as mere consistency", "a story whose parts do not contradict"),
 "local-coherence": ("Local coherence", "A model explains a bounded phenomenon internally.", "philosophical claim", "settled", 2, 3, False, False, "local success as truth", "an equation fitting one regime"),
 "regional-coherence": ("Regional coherence", "Several adjacent domains integrate (chemistry with physics).", "philosophical claim", "settled", 2, 3, False, False, "", "molecular biology joining chemistry"),
 "global-coherence": ("Global coherence", "The whole account of reality — physics, life, persons, morality, history, Scripture — is connected, has valid interfaces, keeps its meaning through layers and cycles, stays stable under repair, keeps kinds of knowing accountable, and preserves its distinctions. It runs both ways (see bidirectional coherence).", "methodological thesis", "working", 4, 5, True, True, "that it overrides evidence", "a worldview that explains physics but makes responsibility unintelligible fails globally"),
 "knowing-coherence": ("Human knowing is coherence-based", "Ordinary knowledge assembles the most coherent account from incomplete evidence under uncertainty.", "philosophical claim (supported by cognitive science)", "settled", 3, 3, False, True, "that the brain runs an RS algorithm", "a doctor's diagnosis; a jury's verdict"),
 "coherence-not-fidelity": ("Coherence is not fidelity", "A coherent account can still be false; agreement can harden an early error (false attractor).", "philosophical claim", "settled", 3, 4, False, True, "that coherence guarantees truth", "a confident consensus built on one mistaken premise"),
 "empirical-constraint": ("Observation constrains ontology", "Robust observation and logic rule out incompatible ontologies even when they cannot display the right one.", "methodological", "settled", 2, 3, False, True, "that coherence ignores evidence", "a model contradicting measured light speed is ruled out"),
 "connectivity": ("Connectivity", "Domains genuinely connected by intelligible transitions, not merely placed side by side.", "methodological (author-supplied)", "working", 3, 4, False, False, "connection as mere juxtaposition", "physics to chemistry to life"),
 "boundary-validity": ("Boundary validity", "A concept crossing a domain boundary keeps what is relevant without collapsing categories.", "methodological (author-supplied)", "working", 4, 4, False, True, "translation as relabelling", "physical consequence to moral responsibility"),
 "propagation-cycle": ("Propagation stability and cycle consistency", "A claim keeps its meaning through explanatory layers, and returns materially the same when translated round a cycle of domains.", "methodological (author-supplied)", "working", 4, 5, False, True, "that plausible paragraphs add up to coherence", "identity: physical → organism → person → body"),
 "not-proof": ("Proof as bounded warrant", "From revision 2.7, proof is sufficient warrant under declared premises for an inferred relation to serve as a coherence factor; formal proof is conclusive relative to its axioms; RS is supported by a global coherence argument, not by experiment.", "methodological (author-defined)", "working", 3, 4, False, True, "that proof means possessing the whole truth; that unproven means unconstrained", "a mathematical theorem versus an experimental result versus a coherence factor"),
 "analogy-vs-identity": ("Structural analogy is not ontological identity", "Shared relational form across domains does not make the domains the same kind of thing.", "philosophical claim", "settled", 3, 4, False, True, "that a shared grammar means a shared substance", "a letter and a nerve impulse both transmit; neither is the other"),
 "category": ("Ontological categories", "Material, biological, personal, spiritual and divine realities are genuinely distinct kinds.", "philosophical/theological claim", "settled", 3, 4, True, True, "that relation erases category", "a body and a person"),
 # ---- physical ontology
 "bidirectional": ("Bidirectional coherence", "RS must not contradict observation, measurement or successful mathematics; equally, the metaphysics that commonly travels with physics (container space, independent objects, fields as furniture) is a proposal tested for coherence, with no exemption from familiarity or consensus.", "methodological thesis", "working", 4, 4, False, True, "that this rejects physics", "measurement versus a picture of what was measured"),
 "relation": ("Relation", "A real standing-between of things in which each conditions the other; interactional relation holds between complete things, constitutive relation partly makes things what they are — RS proposes the latter at the base.", "ontological interpretation", "working", 3, 4, True, True, "relation as a mental association", "a knot exists only as the crossing of strands"),
 "interoperability": ("Universal interoperability", "Independently located things share one interaction grammar: they affect one another, have compatible receptivity and commensurable quantities, and compose into stable structures. Every ontology must account for the common interface.", "empirical observation + ontological inference", "working", 3, 4, False, True, "a probability argument; a caricature of alternatives", "granite from Hampshire and Western Australia"),
 "object-first": ("Object-first picture", "The assumption that reality is basically isolated objects in empty space with relations added afterwards.", "philosophical claim", "settled", 2, 3, False, False, "that rejecting it denies objects", "billiard balls in a void"),
 "substrate": ("Relational substrate", "The proposed created relational order within which physical things are constituted and act; not matter, not a field, not God. Its spatiality (intrinsic, emergent or proto-spatial) is open.", "RS working hypothesis", "working", 4, 5, True, True, "a hidden jelly or ether; a second world; a deity", "the order of a language within which words have their sense"),
 "runtime": ("Created runtime order", "Creation as operating, distinguished from its origin; the domain of ordinary physical process.", "ontological interpretation", "working", 3, 4, False, True, "that creation is software", "the difference between composing and performing"),
 "mediation": ("Mediated influence", "Nothing affects anything across a gap of non-relation; every consequence depends on a relation connecting it to its source. Not a claim about travel or distance.", "RS working hypothesis", "working", 3, 4, False, False, "that this denies fields or long-range effects", "a wave across a pond"),
 "possibility": ("T0: conditions of actualisation", "Minimal commitment: whatever is logically prior to, and conditions, actualisation. Working reading: constrained possibility, the admissible configurations and transitions and their weighting.", "ontological inference (minimal) + RS working reading", "working", 4, 5, True, True, "that T0 is a realm, store or second world", "the legal moves of chess, not a game"),
 "t0-open": ("The ontology of T0 (open)", "What kind of thing T0 is: an admissibility structure, a created potential order, a generative constraint architecture, the substrate itself prior to a particular actualisation, or something not yet formulated.", "open question", "open", 4, 5, False, False, "that possibility space is settled ontology", "three usages of the label across the project"),
 "reachable": ("Currently reachable versus total admissibility", "What can happen next depends on present state and provenance; total admissibility is everything created order could bear. History changes the former without changing T0.", "RS working hypothesis (model support)", "working", 4, 4, False, True, "a one-way pipeline from hidden store to output", "a cracked stone can now split along its crack"),
 "admissibility": ("Admissibility", "Whether a transition is possible at all — a hard boundary of the possible.", "RS experimental result (formal) + interpretation", "working", 3, 4, False, True, "admissible as morally permitted", "a door that exists versus one that does not"),
 "tendency": ("Tendency", "How likely an admissible transition is relative to others; a weighting, not a permission.", "RS experimental result (formal)", "working", 3, 4, False, True, "tendency as necessity", "a well-worn path"),
 "actualisation": ("Actualisation (T1)", "The coming-to-be of one admissible configuration among the possible.", "RS working hypothesis", "working", 4, 5, False, True, "actualisation as creation from nothing", "one game actually played"),
 "stochasticity": ("Stochasticity", "Description by probabilities over defined possibilities; neutral between epistemic probability and ontic indeterminacy; not lawlessness.", "mathematical / scientific consensus", "settled", 3, 4, True, True, "stochastic = random = chaotic", "dice: each roll open, the distribution fixed"),
 "constrained-stochasticity": ("Constrained stochastic actualisation", "RS hypothesis that actualisation is ontically stochastic: genuinely open among admissible options until it occurs, shaped by constraint.", "RS working hypothesis", "frontier", 4, 5, True, True, "that RS proves indeterminism", "radioactive decay: open timing, exact half-life"),
 "identity-invariant": ("Invariant", "What a class of admissible changes leaves unchanged; one carrier or certificate of identity, not necessarily all of it.", "mathematical + RS model result", "settled", 3, 4, False, True, "identity = a conserved number", "a conserved total; a knot's type"),
 "equivalence": ("Sameness as relational equivalence", "Sameness of kind or state is preservation of the relevant relational equivalence class across admissible change, relative to what reachable future consequences can discriminate.", "ontological interpretation (author-supplied research) + RS model support", "working", 4, 5, True, True, "that 'same' is purely observer-relative", "two coins that look alike but one is counterfeit"),
 "recovery-kinds": ("Kinds of recovery", "Functional, structural, equivalence-class and lineage-specific recovery are distinct; reconstruction is not automatically restoration of identity.", "ontological distinction (author-supplied research, negative results)", "working", 3, 4, False, True, "that working again means the same again", "a rebuilt organisation without its lineage"),
 "individual-continuity": ("Individual continuity", "Being the same continuing individual, not merely an equivalent replacement; requires lineage and history beyond equivalence; open in RS research.", "ontological distinction", "open", 4, 4, False, True, "that equivalence settles individuality", "two coins from the same die"),
 "provenance": ("Provenance", "Past distinctions that survive in present relational structure; part of identity where consequential, safely ignored only where no reachable future can consume them.", "ontological interpretation (author-supplied research)", "working", 4, 4, False, True, "provenance as a separate record or memory substance", "a bent paper clip; a forged signature's history"),
 "discriminability": ("Future discriminability", "Whether any admissible future interaction could tell two states apart; the criterion for 'same' in the relevant domain.", "ontological interpretation (author-supplied research)", "working", 4, 5, False, True, "that it means what a human happens to measure", "two keys alike until one is tried in the lock"),
 "projection": ("Projection and coarse-graining", "A description that maps several distinct underlying states to one visible state; it can hide distinctions that later matter.", "mathematical + RS model result (constraint lab G1b)", "working", 3, 4, False, True, "that equal descriptions mean equal things", "one coarse family label hiding many distinct exact laws"),
 "persistence": ("Persistence", "Continued re-actualisation within the same relevant equivalence class.", "ontological interpretation", "working", 3, 4, False, True, "persistence as inertness", "a flame maintaining itself"),
 "information-loss": ("Preservation is not reconstruction", "Admissible change preserves an equivalence class, but destroyed distinctions are not recovered by conservation; recovery needs surviving information.", "RS experimental result (model)", "working", 3, 3, False, False, "that identity is indestructible", "an erased relation never repaired"),
 "memory-configuration": ("Memory as persisting configuration", "Past distinctions embodied in present relations so that they alter what is currently reachable, tendency, correlation or response; no separate memory substance required.", "RS working hypothesis", "frontier", 3, 4, False, False, "memory as stored pictures", "metal fatigue depending on loading order"),
 "difference": ("Source distinction", "A distinguishable state or relation that could make a difference to something other than itself.", "ontological interpretation", "working", 2, 3, False, True, "difference as subjective contrast", "a dark mark on white paper"),
 "transmit": ("Transmit", "A distinction in one relational condition is capable of constraining something other than itself; depletion of the source is one subcase, not the definition.", "RS interpretive grammar", "working", 3, 4, False, True, "that the source must lose what it transmits", "a lighthouse; an atom emitting light; a spoken name"),
 "carry": ("Carry (preserved dependency)", "The dependency between source distinction and consequence preserves enough of the distinction for the consequence to depend on it; the carrier need not be a separate object, and at the most primitive level may be the relation itself.", "RS interpretive grammar", "working", 4, 5, True, True, "the carrier as a travelling thing", "signal fires; a telephone call; a constitutive relation"),
 "substitutability": ("Carrier substitutability", "The vehicle may change while the carried correlation is preserved.", "RS experimental result (model) + interpretation", "working", 3, 4, False, False, "nothing persists", "a wave moving through water whose molecules stay"),
 "receive": ("Receive (consequential reception)", "Another state becomes actual, or its admissible actualisation is constrained, because of the source distinction; arrival is not reception, and once-only is a property of transactional receivers.", "RS interpretive grammar", "working", 3, 4, False, True, "reception as mere arrival; reception as necessarily once-only", "a letter read and acted on"),
 "endogenous-carrier": ("Endogenous carriers (open)", "Whether created order generates carrier and lineage architecture from minimal relations; not demonstrated — models used designed protocols.", "open question", "open", 4, 5, False, False, "that RS has shown carriers emerge by themselves", "designed carrier protocols in every model so far"),
 "compatibility": ("Receiver compatibility", "What a receiver can register and how it responds (once, repeatedly, cumulatively, idempotently) is set by its own admissibility.", "ontological interpretation + RS model example", "working", 3, 4, False, False, "that every receiver must count arrivals once", "the eye and radio waves; a thermostat; a ledger"),
 "tcr": ("Transmit–Carry–Receive", "The grammar of consequential manifestation: distinction → preserved dependency → consequence. Presupposes no travel, metric space, intermediate object, encoding, layer stack, exactly-once reception or source consumption. Hypothesis: the operational form of consequential relation itself.", "RS working hypothesis", "working", 4, 5, True, True, "packet transport; that soul or revelation is a physical signal", "seeing a stone in daylight"),
 "tcr-recursive": ("Recursive T-C-R", "Every receiver can transmit, so consequence forms a network: present actuality is received history and a source of what can happen next.", "RS working hypothesis", "frontier", 4, 5, False, True, "a linear pipeline", "molecule to cell to nerve to speech"),
 "causation": ("Cause as consequential relation", "A distinction in one relational condition modifies the admissible actualisation or consequential state of another through a distinction-preserving dependency: by excluding, admitting or weighting states, constraining correlations, preserving an invariant or changing accessibility.", "RS working hypothesis (checked against constraint lab)", "frontier", 4, 5, False, True, "cause as deterministic production only", "a current gate weighting the next event; its initial value forgotten"),
 "nested-tcr": ("Nested and composed T-C-R", "Transmissions compose in sequence and in parallel, and nest across scales.", "RS working hypothesis", "frontier", 4, 5, True, False, "that everything is one signal", "nerve impulse within perception within conversation"),
 "joint-process": ("Marginals versus joint process", "Equal chances for each event do not fix how events are related; the joint process, covariance and global dynamics can differ.", "mathematical + author-supplied research", "settled", 3, 4, False, True, "same odds, same behaviour", "two crowds of coin-tossers, one independent, one in pairs"),
 "aggregation": ("Aggregation", "Many independent or weakly dependent chance events average into a stable mean (laws of large numbers).", "scientific consensus / mathematical", "settled", 2, 3, False, True, "that averaging needs coordination", "steady tyre pressure"),
 "layered-stability": ("Layered stability", "A whole may be stable in mean, concentrated, exactly conserved or still stochastic in different respects; mean closure is not fluctuation closure, which is not full relational closure.", "mathematical + author-supplied research", "working", 4, 4, False, True, "that 'stable' means one thing", "same average, different fluctuations"),
 "coordination": ("Coordination of fluctuations", "Consequence-aligned, state-dependent relations between stochastic events that stabilise aggregates; mean closure can hold while fluctuation closure stays open.", "RS experimental result (model)", "working", 4, 5, True, False, "coordination as a hidden controller", "two errors that cancel because they are tied"),
 "local-global": ("Local and global constraint", "What a local rule permits differs from what whole-system orchestration achieves; both must be stated.", "RS experimental result (model)", "working", 3, 4, False, False, "local rules always suffice", "local cancellation exact but slower"),
 "regularity": ("Emergent regularity / effective determinism", "Stable, law-like aggregate behaviour arising from constrained stochastic processes.", "scientific consensus + RS interpretation", "working", 3, 4, True, True, "that regularity proves determinism", "gas laws from molecular chaos"),
 "mathematics": ("Mathematics describes regularity", "Mathematics captures stable relations and invariants with great success without thereby being the reality.", "philosophical claim", "settled", 3, 4, False, True, "that this demotes mathematics", "Navier–Stokes as an effective description of fluids"),
 "time": ("Time as ordering of actualisation", "Time is the ordering of change, directed by consequence (succession, revision 2.7), measured by comparing cadences; not an independent container.", "ontological interpretation", "working", 3, 4, False, True, "that clocks create time; that time is a container", "a pendulum compared with the turning Earth"),
 "matter": ("Matter as stable form", "Matter is real, stable relational form, not primitive substance.", "ontological interpretation", "working", 3, 4, False, True, "that matter is unreal", "a whirlpool or a knot"),
 "manifestation": ("Manifestation", "Created order presenting itself to other things — detectable, encounterable; distinct from conscious awareness of it.", "ontological interpretation", "working", 3, 3, False, False, "manifestation as an explanation of consciousness", "the stone visible in daylight"),
 "purpose-upstream": ("Purpose shapes possibility", "Divine purpose constrains what is possible; possibility constrains actualisation; the substrate itself intends nothing.", "theological inference", "working", 4, 5, False, True, "that the substrate is a mind", "a composer's intention fixing the instrument's range"),
 "non-agentic": ("Non-agentic runtime", "Created runtime order is ordered without being intelligent, purposive or divine in itself.", "theological/ontological claim", "settled", 3, 4, False, True, "that lawful runtime means God is absent", "seedtime and harvest"),
 "constraint-generative": ("Constraint is generative", "Boundaries make stable form possible rather than merely limiting.", "ontological interpretation + scriptural theme", "settled", 2, 3, False, False, "constraint as oppression", "riverbanks making a river"),
 # ---- bridge and theology
 "bridge": ("No metaphysical gulf", "Because material order is relational at base, relational realities of life and persons are not bolted onto an alien, disconnected world.", "philosophical inference", "working", 5, 5, True, True, "that morality is physics", "a world of sealed objects cannot ground promise-keeping"),
 "life": ("Life as sustained organisation", "Living things maintain, repair and reproduce organised form under hierarchical constraint; life is given and sustained by God.", "theological inference + scientific consensus", "working", 3, 3, False, True, "life as a vital fluid; life as nothing but chemistry", "a cell repairing itself"),
 "higher-order": ("Higher-order wholes", "A whole becomes real when its parts are coupled so that disturbance spreads and the whole retains properties no part has; from revision 2.6, tested by persistence beyond constituents, consequence as a unit, and multiple realisability (Chapter 8).", "ontological interpretation", "working", 3, 4, False, False, "every heap is a whole", "an organism versus a crowd"),
 "consciousness": ("Consciousness", "Real awareness, embodied and participating in shared reality, not reducible to physical configuration.", "philosophical/theological claim", "open", 4, 5, False, True, "that RS explains consciousness", "seeing as an act, not only a signal"),
 "personhood": ("Personhood", "A centre of awareness, relation, agency, address and responsibility; deeper than embodiment.", "theological claim", "settled", 4, 4, False, True, "person = body", "Father and Spirit are persons without bodies"),
 "soul-spirit": ("Soul and spirit", "Scripture's vocabulary for the inner person, given by God and not reducible to runtime configuration.", "scriptural commitment", "settled", 4, 4, False, True, "soul as a physical signal or field", "Ecclesiastes 12:7"),
 "embodiment": ("Embodiment", "The mode by which creaturely persons exist and act in created order; good and meaningful.", "theological claim", "settled", 3, 3, False, True, "body as prison", "Genesis 2:7"),
 "image": ("Image of God", "Humanity's relational, representative, image-bearing calling before God.", "scriptural commitment", "settled", 3, 4, False, True, "image as a material feature", "Genesis 1:27"),
 "three-admissibility": ("Three kinds of 'allowed'", "Physical possibility, operational capability and moral rightness are different questions.", "philosophical claim", "settled", 3, 4, True, True, "if it is possible it is permitted", "lying is possible, within ability, and wrong"),
 "alignment": ("Alignment", "Fitting the order a thing or person is made for; in persons, a moral and relational reality, not only structural.", "theological inference", "working", 4, 4, False, True, "alignment as a physics measure of goodness", "an instrument in tune"),
 "corruption": ("Corruption as distortion", "Real, parasitic disorder of what is good: wrongdoing (wrong in itself) and its entrenchment as misalignment persists and spreads — not a rival substance.", "theological inference", "working", 4, 4, True, True, "evil as a thing; or evil as unreal", "a lie: transmission that misdirects"),
 "limitation": ("Limitation is not corruption", "Finitude is good creaturehood; corruption is distortion.", "theological claim", "settled", 2, 3, False, False, "that being finite is sin", "needing sleep"),
 "restoration": ("Restoration and redemption", "God's work in Christ restoring and consummating creation and persons; not substrate repair.", "scriptural commitment + theological inference", "settled", 4, 4, False, True, "redemption as mechanism", "resurrection of the same person"),
 "resurrection": ("Resurrection", "Embodied identity raised and transformed, continuous with the person who died.", "scriptural commitment", "settled", 4, 4, False, True, "a new copy", "Luke 24:39"),
 "divine-action": ("Divine action is not substrate process", "God acts as Creator and Lord, not as one more cause inside created admissibility.", "theological claim", "settled", 4, 5, False, True, "miracles as hidden physics", "the resurrection of Christ"),
 # ---- revision 2.6
 "material": ("Material (working definition)", "Persistent, spatially individuated identity that can in principle be mechanically manipulated or relocated while preserving continuity as an identifiable entity. Narrower than physical; not widened to rescue a proposition.", "working definition", "working", 2, 3, False, True, "that whatever physics finds is thereby material", "picking up the stone and carrying it"),
 "material-organisation": ("Material organisation", "A real pattern or process of material carriers whose organisational identity is not an additional material entity; carrier, activity, identity and mathematical description kept apart. Some acquire entity-like individuality.", "ontological inference", "working", 3, 4, True, True, "that a sound wave is an extra object, or that its equation is the sound", "a clap crossing a room"),
 "handling-perturbation": ("Handling and perturbation", "Handling relocates an identified entity preserving its identity; perturbation changes a condition without relocating a separate entity. Useful, not a universal classification.", "ontological inference", "working", 2, 3, False, False, "that the difference is whether stuff travels", "carrying the stone versus clapping"),
 "two-emergences": ("Emergence within matter vs emergence of matter", "Higher-order identities arise within matter (observed); material individuality arises within a non-material created order (RS hypothesis). The first does not demonstrate the second.", "ontological inference", "working", 3, 4, False, True, "using emergence within matter as proof of B", "a skyrmion in a magnet"),
 "propositions-abc": ("Propositions A, B and C", "A: material fundamentality; B: non-material relational foundation with emergent matter; C: co-fundamental material and relational orders. Compared by explanatory burden with definitions fixed.", "ontological inference", "working", 4, 4, True, True, "that design decides between them; that B is uniquely RS", "the matched charges of proton and electron"),
 "qualitative-plausibility": ("Qualitative plausibility", "Comparative judgments of likelihood that are robust, conditional or unavailable, distinct from logical possibility and numerical probability, and valid without the latter.", "ontological inference", "working", 3, 3, False, True, "that no number means no comparison; that possibility carries a number", "a hand one centimetre or one metre from an electric fence"),
 "elasticity": ("Metaphysical elasticity", "Assigning unpriced properties to an explanatory entity whenever an interpretation needs them (the Harry Potter problem). Binds RS as strictly as its rivals.", "methodological", "working", 2, 3, False, True, "that it only afflicts rival views", "an invisible resident who explains every noise"),
 "epistemic-boundary": ("Behaviour versus intrinsic ontology", "Knowledge of consequential behaviour does not fix intrinsic ontology, as a function's outputs do not fix its code; four classes of the unobserved kept apart.", "ontological inference", "settled", 3, 4, False, True, "that unobserved means unreal, or that all will be observed", "two drums that sound the same"),
 "identity-organiser": ("Identity organiser", "A relational organisation that establishes, structures or constrains distinctions so they can take part in one coherent, consequential identity; transmit side.", "RS working hypothesis", "frontier", 4, 4, False, False, "that it is a substance or a field", "a radio modulator; a cello's body"),
 "identity-coherer": ("Identity coherer", "A relational organisation able to preserve or reconstruct consequentially relevant identity from variations received through a compatible interface; receive side.", "RS working hypothesis", "frontier", 4, 4, False, False, "that cohering happens only in receivers", "the ear recovering a missing fundamental"),
 "receiver-constitution": ("Receiver takes part in manifested identity", "A compatible receiver may help make an identity possible as consequentially manifested, without the source depending on reception.", "RS working hypothesis", "frontier", 4, 5, False, False, "that things exist only when perceived", "each observer's own rainbow"),
 "relational-identity-compat": ("Relational identity compatibility", "An identity stays coherent across changes of instantiation when the relations needed for its recognition or operation are preserved through compatible T-C-R.", "RS working hypothesis", "working", 4, 4, False, True, "that a soul is a melody played on a body", "a phrase on cello, guitar and disc"),
 "emergence-grammar": ("Grammar of emergence", "Distinction → relationship → organisation → higher-order identity, recursively; a higher-order identity is a distinction at the next order and a constraint on what sustains it.", "RS working hypothesis", "frontier", 4, 5, True, True, "that stages are layers of reality; that every pattern is a new order", "notes, chords, phrase, suite"),
 "order-parameter": ("Downward constraint (order parameter)", "A higher-order organisation produced by its components that then governs them (circular causality), as in the laser.", "scientific consensus", "settled", 3, 4, False, False, "that it establishes RS", "a laser above threshold; a musical key"),
 # ---- revision 2.7
 "true-logic": ("True logic", "Ultimate global coherence, perfectly comprehended and applicable, inseparable in the personal nature of God; no creature possesses it exhaustively.", "theological premise", "settled", 3, 5, False, True, "that it is an impersonal order of reality; that a human model is it", "God's knowledge versus a doctor's diagnosis"),
 "inferential-logic": ("Inferential logic", "The author's definition: the recursive refinement of partial understanding towards true logic through relational coherence within created runtime order.", "working definition (author)", "working", 3, 4, False, True, "that revising a model revises reality", "a diagnosis revised by a new test"),
 "coherence-factor": ("Coherence factor", "A relation admitted for reuse with its scope, provenance, uncertainties and revision triggers visible.", "methodological (author-defined)", "working", 3, 4, False, True, "that admission makes it infallible", "a law used within its tested regime"),
 "convergence": ("Independent relational convergence", "Agreement among genuinely independent lines of inquiry strengthens warrant only as far as the independence is real; separate AI systems are not independent by default.", "methodological", "working", 3, 4, False, True, "that many agreeing voices are many sources", "the dodo known from accounts, bones, a head and a genome"),
 "relational-error": ("Relational error", "Intelligible error depends on genuine coherence; an error is a misassigned relation within a structure whose other parts may be sound.", "philosophical claim", "working", 2, 3, False, False, "that every falsehood hides a truth; that error is moral evil", "2 + 2 = 5"),
 "bridge-relations": ("Four relations across categories", "Structural analogy, designed representation, causal connection within embodied personhood, and ontological identity (rejected).", "ontological inference", "working", 3, 4, True, True, "that representation is identity; that analogy is all there is", "light and Christ; Romans 1:20; a spoken lie"),
 "grounding": ("Foundational grounding", "An indefinitely deferred chain of dependent grounds cannot constitute ultimate grounding; the primitive created order is the foundation, fixed for creatures, not for the Creator.", "philosophical claim", "working", 3, 4, False, False, "that every mathematical infinity is inconsistent", "an explanation always postponed is never given"),
 "constraint-levels": ("Explicitly and implicitly intrinsic constraints", "Constraints of the primitive order, and constraints following necessarily from an actual configuration even when it arose by chance.", "working definition", "working", 3, 3, False, True, "that implicit means weak; that necessity means determination", "a cracked stone splits along the crack"),
 "opportunity": ("Opportunity", "A distinguishable occasion at which admissible actualisations are available; it can pass with nothing happening.", "working definition", "working", 2, 3, False, True, "that it is the same as possibility or admissibility", "the seed that could have germinated this spring"),
 "succession": ("Succession", "The directed relational order of actual consequence, fundamental and prior to its measurement.", "theological and philosophical premise", "working", 3, 4, False, True, "that a model's one-way rule creates it; that clocks create it", "the bell sounds because it was struck"),
 "cadence": ("Cadence", "The ordered pattern of opportunities (opportunity cadence) or of what occurs (actualisation cadence), not necessarily periodic; rhythm is recurrence with a cadence.", "working definition", "working", 3, 3, False, False, "that cadence means periodicity", "a ferry calling twelve times, boarded four times"),
 "moral-opportunity": ("Time as moral opportunity", "Time's significance for persons, relative to capacity, conditions and history.", "theological interpretation", "working", 2, 3, False, False, "that it is a clock unit; that it measures worth", "an athlete's two minutes resting on months of preparation"),
 "embodied-act": ("Embodied act and moral reality", "An embodied human act and its moral reality are causally connected, not identical; created order is the theatre and language of moral consequence.", "theological interpretation", "working", 3, 4, False, True, "that the moral is physical; that the body is a mere sign", "a lie spoken with a tongue is also a wrong"),
 "history-record": ("History as its own record", "Consequential history is carried in present relations with no separate ledger; consequence can persist where provenance is lost; God knows the whole.", "RS working hypothesis (with theological premise)", "working", 3, 4, False, False, "that persistence means recoverability", "a deception's effects untraceable to the lie"),
 "subjection": ("The subjection of creation", "God subjected creation after the Fall; the author reads it as a deliberate realignment of primitive conditions so creation remains a truthful instructor; the mechanism is open.", "theological interpretation", "frontier", 4, 4, True, True, "that Genesis describes microphysics; that every suffering is personal sin", "Genesis 3:17-19; Romans 8:20"),
 "wonder": ("Wonder and beauty", "Wonder responds to coherence intelligible yet exceeding comprehension; beauty is the apprehensible expression of the patterns of goodness.", "working definitions", "working", 2, 3, False, False, "that beauty is symmetry or preference", "John 14:6 read as way, truth and life"),
 # ---- revision 2.8
 "creaturely-access": ("Creaturely accessibility", "Created observers investigate reality from within it: empirical access is mediated by consequential relations compatible with creaturely reception (T-C-R). Instruments extend reception without giving access to intrinsic constitution; inference and revelation are distinct routes.", "RS working hypothesis (epistemic) + ontological inference", "working", 3, 4, True, True, "that what is unobserved is unreal or unknowable; that instruments give access to constitution", "a gravitational-wave detector is a better receiver, not a view from outside"),
 "proof-senses": ("Four senses of proof; the ontological proof fallacy", "Formal proof, empirical demonstration, ontological inference, exhaustive ontological proof; no account possesses the fourth and it is no threshold. The fallacy: from accurate description of behaviour to established ultimate ontology.", "philosophical", "working", 3, 4, False, True, "that rejecting exhaustive proof means nothing can be established; that scientists generally commit the fallacy", "Newton to Einstein: predictive success, explanatory scope and ontology are different questions"),
 "equal-standards": ("One epistemic standard for every ontology", "Every account is asked the same questions (observed, described, inferred, assumed, unexplained, accessible, integrated); no proof threshold for one account alone; no immunity for theological premises; reproducibility for empirical claims only.", "methodological principle", "settled", 3, 4, True, True, "that RS must meet a standard rivals are excused; that theological premises exempt RS from criticism", "the seven questions of Chapter 2"),
 "central-question": ("The central question", "What account most coherently explains why this entire arrangement exists as the particular, mutually enabling whole that it is? More fundamental than whether a system could operate.", "methodological principle", "settled", 3, 4, False, True, "that the question is only whether the system works", "light suited to eyes, bodies suited to agency"),
 "anticipatory-coherence": ("Anticipatory coherence", "The author's definition: the intentional constitution of present capabilities, constraints and relationships in view of an intended future whole. Applied to creation (the author's premise): earlier domains constituted from inception in view of later ones; coherence belongs to creative intention, not only to created reality.", "theological premise (author) + working definition", "working", 4, 5, True, True, "retrocausality; that later domains are adaptations of, or emergences from, earlier ones", "light fitted to eyes before there was any eye"),
 "two-orders": ("Orders of intention and realisation", "In intention the culmination informs earlier requirements (B3 → B2 → B1); in realisation creation comes to be from its foundation (B0 → B1 → B2 → B3). Not opposed causal flows; not retrocausal.", "ontological inference", "working", 3, 4, False, True, "that the future acts on the past", "an architect's drawing decides the depth of the foundations"),
 "bara-acts": ("Three creative acts (B1, B2, B3)", "The author's reading of the three places Genesis 1 uses bara (1:1; 1:21; 1:27; five occurrences): physical existence; macroscale integrated agency; human persons. Cumulative domains. Consistent with the Hebrew, not entailed by it.", "theological interpretation (author)", "working", 3, 4, True, True, "that bara, asah and yatsar are three dictionary boxes; that the lexicon proves the reading", "Genesis 1:1, 1:21, 1:27"),
 "b0": ("B0", "The absence of the created material and perceptual order; not the absence of God, spiritual reality or divine intention; not a state, realm or time; not T0.", "working definition", "working", 2, 4, False, False, "that B0 is T0; that B0 is a 'nothing' with properties", "before Genesis 1:1"),
 "creation-formation": ("Creation, formation and ontology", "Three questions: what God brings into being as new capability; how what exists is shaped and brought forth within a domain; what kind of reality results.", "ontological inference", "working", 2, 3, False, False, "that every 'let the earth bring forth' is a new creation", "land animals brought forth and made within the life created at 1:21"),
 "capability-domain": ("Capability and capability domain", "A capability is a kind of consequential operation (what configurations can be, receive, integrate and make consequential); a capability domain is what a creative act introduces, cumulatively. Distinct from an order of organisation within the grammar of emergence.", "working definition", "working", 3, 4, False, True, "that a capability is a substance; that climbing orders reaches a new domain", "a melody is a new identity in air, not a new power of air"),
 "non-emergence": ("Non-emergence principle", "Emergence is permitted within each domain; the defining capabilities of a later creative domain do not emerge from the earlier ones; a distinct creative act introduces what was not already generable. Concerns origin, not operation or formation.", "author's theological/metaphysical premise", "working", 4, 5, True, True, "that it denies biology's mechanisms; that it awaits proof that every alternative is impossible; that it needs a vital fluid", "how a woodlouse moves versus where its repertoire comes from"),
 "closure": ("Configuration and capability closure", "Conf(C): configurations reachable with capabilities C under admissible rules; Cap(C): capabilities those configurations realise; a repertoire R is introduced when its integration ⟨R⟩ ∉ Cap(C). Constituents may be shared. Clarifies the premise; proves nothing; sets no research requirement.", "working definition (formal)", "working", 4, 5, False, False, "one closure mixing capabilities and configurations; a demand to compute closures or disprove every mechanism", "Appendix E.11"),
 "discontinuity-unity": ("Ontological discontinuity within teleological unity", "Domains differ in what they are fundamentally able to do and belong to one intention; distinct in origin, irreducible in capability, inseparable in intended function.", "ontological inference (from author's premises)", "working", 4, 5, False, True, "that discontinuity means disconnection; that unity means one kind", "a person acts through an animal body in a physical world"),
 "suitability": ("Sufficient to support, not to originate", "B1 is anticipatorily suitable for B2 and B3: sufficient to support them (they operate within its possibilities), not sufficient to originate their defining capabilities.", "ontological inference", "working", 3, 4, False, True, "that 'made for' means 'able to produce'", "a concert hall built before its orchestra"),
 "macro-agency": ("Macroscale integrated agency (B2 repertoire)", "An integrated, holistically coherent repertoire of animate capabilities (structures, joints and musculature, locomotion, perception and navigation, coordinated sensing and movement, adaptive behaviour, reproduction and continuity, ecological consequence), expressed in different selections by different creatures.", "theological interpretation (author)", "working", 3, 4, True, True, "a checklist every animal must meet; one mechanism or substance; motion, sensing or size", "a kangaroo's jump; an eagle, a dolphin and a woodlouse expressing different selections"),
 "tcr-domains": ("T-C-R across the three domains", "One grammar through registration (B1), organismic perception and environmental interpretation (B2) and reflective interpretation (B3); novelty shows as what a receiver can receive, integrate and make consequential. The acts are not T, C and R. Gives interoperability between domains its common form; receiver compatibility is explained by anticipatory coherence; explains no novel capability.", "RS working hypothesis (interpretive)", "frontier", 3, 4, False, True, "B1 = transmit, B2 = carry, B3 = receive; shared grammar = shared nature", "light on the stone, a blackbird's perception, a person's recognition"),
 "theatre": ("Theatre of stochasticity", "The author's phrase: creation is 'a deterministically created theatre of stochasticity'. Creative acts determine capabilities and constraints; outcomes are not all fixed; persons act. Stochasticity is not freedom.", "theological interpretation (author)", "working", 3, 4, False, True, "that 'determined' means Ch5 determinism; that chance explains choice", "the stage is built as intended; the performances are not recordings"),
 "human-ac": ("Human anticipatory coherence (image)", "Reflective, accountable, communicable, coherence-seeking anticipation (conceive, understand, reason back, establish, realise, evaluate): the author's proposed finite expression of the image of God. Not creation from nothing; animal planning acknowledged.", "theological interpretation (author)", "working", 3, 4, True, True, "that animals do not plan; that human making is ex nihilo", "the tower builder who counts the cost (Luke 14:28-30)"),
 "three-coherences": ("Ontological, epistemological and moral coherence", "The coherence of reality, of understanding, and of responsible agency: connected, not identical; consistency is not goodness.", "ontological inference", "working", 3, 4, False, True, "that a consistent plan is thereby good", "Babel: coherent and wrong"),
 "intention-fulfilled": ("Redemption fulfils the intention", "The original comprehensive intention included redemption; the culmination is reached through it without erasing history; resurrection as firstfruits; the image renewed in knowledge and righteousness.", "theological inference", "working", 3, 4, False, True, "that redemption is a second plan; that the Fall was necessary", "1 Corinthians 15:20-23"),
 "dependency-types": ("Six relations among domains", "Ontological origin, capability dependency, operational enablement, relational interoperability, teleological orientation, consequential interaction: a relational system, neither stack nor tree; no new primitive.", "ontological inference", "working", 3, 4, False, False, "that the domains form a simple stack", "Appendix E.11 diagram"),
 # ---- revision 2.8.2: evidential symmetry, comparative audit, functional modes
 "warrant-proof": ("Empirical warrant and deductive proof", "Deductive proof establishes a conclusion within axioms and rules; empirical warrant is observationally constrained knowledge that can be very strong without being proof or exhaustive ontology.", "methodological principle", "working", 3, 3, False, True, "that strong warrant is proof; that a successful equation proves ontology", "a bridge engineer's confidence versus a theorem"),
 "evidential-symmetry": ("Evidential symmetry", "Neither emergence nor non-emergence is privileged by the familiarity of its framework; both answer the same questions; seven propositions (organisation, development, history, expression, mechanism, origination, sufficiency) are kept apart. Equal scrutiny is not equal weight.", "methodological principle", "working", 3, 4, True, True, "that symmetry means a draw; that operation through B1 shows origination by B1", "two parties in a courtroom with the same burden"),
 "cap-expr-orig": ("Capability, conditions of expression, origination", "What a capability is; the configurations and mechanisms through which it becomes consequential (operation and formation); how it first became available. Explaining expression is not explaining origination; development within a domain is not a new domain.", "working definition", "working", 3, 4, True, True, "that a full mechanism explains origin; that learning to fly founds a domain", "an orchestra, its hall and instruments, and how it came to exist"),
 "descriptive-tiers": ("Three descriptive tiers", "Component mechanisms; higher-order organisation; whole-agent capability. Levels of investigation, not domains or creative acts; evidence at one tier does not answer another.", "methodological principle", "working", 3, 3, False, True, "that tiers are new domains; that Tier 1 observations are worthless", "players, team play and a whole match"),
 "evidential-audit": ("Comparative evidential audit", "For each account and tier: observed, inferred, assumed; the observed column identical for every account; historical evidence in its own row; exposes explanatory debts.", "methodological principle", "working", 3, 4, True, True, "that it manufactures proof; that favourable evidence can be kept by one side", "chemical droplets in a maze appear in every account's table"),
 "absence-kinds": ("Four kinds of absence", "Not yet made; sought but not obtained; reasonably expected; inaccessible to present methods. Absence counts only when expectation, opportunity and sensitivity are warranted; never by itself proof of impossibility.", "methodological principle", "working", 3, 3, True, False, "that absence of evidence proves impossibility; that technology must already have reproduced every transition", "searching the drawer versus glancing across the garden"),
 "fully-costed": ("Fully costed ontology", "Every account declares commitments, support, dependencies, achievements, unresolved questions, added assumptions, and what would weaken it.", "methodological principle", "working", 2, 3, False, True, "that listing debts concedes defeat", "a business plan that declares both revenues and debts"),
 "tcr-modes": ("Propagation, retention, transduction", "Three functional modes of carriage: preservation across space, across time without travel, and across changes of physical embodiment. Complementary and composable; not stages; no new substrate operation.", "working definition (within RS hypothesis)", "working", 3, 3, True, True, "a compulsory multi-stage pipeline; new fundamental operations; information without embodiment", "ripples, a footprint, a telephone call; stopped light in atoms"),
 # ---- revision 2.9: divine ontological intent, representation across the orders, living model
 "maturity-label": ("Status and maturity", "Each claim keeps its status (what kind of claim) and, from 2.9, a maturity (author-adopted, author candidate, proposed, open, rejected, superseded). Inclusion in the living book is not adoption.", "methodological principle", "working", 2, 3, False, True, "that printing a proposal endorses it; that maturity is truth", "a proposal printed with its label"),
 "truth-reality": ("Truth, reality, understanding, coherence", "Truth is the totality of what is true; reality (in this inquiry) the domain of truth creatures can encounter; understanding our incomplete grasp; coherence the governing discipline. Truth governs purpose; coherence governs pursuit.", "working definitions (author's, contextual)", "working", 3, 4, False, True, "that coherence guarantees truth; that inaccessible means non-existent", "Deuteronomy 29:29"),
 "commitment-entrenchment": ("Commitment without entrenchment", "Inhabit adopted coherence constraints wholeheartedly and develop them; expose and trace dissonance; revise when grounds require; no numerical confidence scores.", "methodological principle", "working", 2, 3, False, True, "that commitment means defending at all costs; that openness means withholding commitment", "the darkness reading refined in Chapter 17"),
 "inquiry-limits": ("Limits of creaturely inquiry", "Limits exist (author's premise); where they lie is open; identifying a limit is a legitimate result; B1 is a candidate region, not a cut-off.", "theological premise + open question", "frontier", 3, 4, False, True, "that present ignorance shows intrinsic inaccessibility; that everything is knowable", "the atom, long thought indivisible"),
 "conformity": ("Conformity to the image of the Son", "God's stated purpose (Romans 8:29): those he foreknew conformed to the image of his Son, the firstborn among many brethren; transformation by God, not imitation only; the mechanism of predestination is not settled by the purpose.", "scriptural commitment + theological inference", "working", 3, 4, False, True, "that conformity is identity with Christ; that the purpose settles predestination mechanics", "a family resemblance with Christ at its head"),
 "embodied-revelation": ("Christ as embodied revelation", "The Incarnation reveals God and sinless humanity in one truly human, fully divine life; exemplar and, by God's work, means; his whole life significant, undocumented years included.", "theological inference", "working", 3, 4, False, True, "speculative physiology; that he is only a teacher", "Luke 2:52"),
 "ontological-healing": ("Ontological healing", "Working definition: progressive transformation of the person by God toward conformity to Christ; whole embodied person; no promise of physical healing; no physical mechanism.", "working definition", "frontier", 3, 3, False, False, "that it promises cure; that it names a neural mechanism", "Paul's thorn in the flesh kept"),
 "witness-being": ("Witness from transformed being (six principles)", "Influence from being; recognition of truth and beauty through conscience; transformative conformity; propagation of the setting, not of regeneration; corroboration that does not ground Scripture's authority; the manifestation of Christ's life as a substantive ontological witness in its own right, potentially consequential before proclamation, and the ground of its credibility. Seven processes kept apart; complementary to faith through hearing (Romans 10:17), not in dissonance (2.9.1).", "theological inferences and RS working hypotheses", "working", 3, 4, True, True, "that witness from being replaces proclamation; that recognition is saving faith; that it is only the credibility of words", "1 Peter 3:1-2: won without the word"),
 "endurance-hope": ("From tribulation to hope", "For the justified: hope already held, tested in tribulation; endurance, tested character, hope developed; hope not shamed because God's love is poured out by the Spirit (the ground). Hope may be consolidated and expanded (2.9.1); endurance may enlarge the capacity to receive, appreciate and respond (hypothesis). Suffering is not good in itself.", "scriptural commitment + RS working hypothesis (theological)", "working", 3, 3, True, True, "that suffering earns gifts; a duty to remain in harm; a universal law of hope", "2 Corinthians 1:10: delivered, doth deliver, will yet deliver"),
 "six-relations": ("Six relations across categories", "Linguistic metaphor, structural analogy, typology, designed representation (general or specific), causal connection, ontological identity (rejected). Refines the four of Chapter 1; no relation inferred from another.", "ontological inference", "working", 3, 4, True, True, "that resemblance shows design; that design shows common mechanism", "the tabernacle: typology and designed representation at once"),
 "representation-direction": ("Two directions of light-language", "The linguistic direction (familiar light speaks of spiritual illumination) and a candidate ontological direction (created light made to represent a prior reality) are distinct and may coincide; language alone cannot decide between them.", "ontological inference + RS working hypothesis", "frontier", 4, 5, True, True, "that metaphor makes its referent unreal; that the word pattern proves design", "2 Corinthians 4:6; 'the true Light'"),
 "b1-light": ("B1 light: capability and manifestation", "The capability for light belongs to B1 (Genesis 1:1); Genesis 1:3 is its manifestation, with no intervening bara; the mechanism is open; the light-givers come on the fourth day.", "theological interpretation (author-adopted)", "working", 3, 3, False, False, "the lightbulb picture as a mechanism", "Genesis 1:3, 14-18"),
 "darkness-candidates": ("Darkness: seven concepts", "Optical absence; definite condition of created order; an underlying non-manifest relational state of which darkness is the manifestation (the author's hypothesis); possible entity (no textual anchor); rest as a characteristic of that state (unresolved, not rejected); non-manifestation as a structure across categories (promising, not asserted at every level); the manifestation interface. Not exclusive, not conflated; darkness is not evil as such.", "empirical observation to open question (per concept)", "frontier", 4, 4, True, True, "that darkness is nothing; that it is a substance; that a dark room is inactive", "the dark room: the chair is still there"),
 "manifestation-interface": ("Manifestation interface", "A conceptual distinction between the manifest order and its non-manifest basis; architecture open; 'non-manifest' must say which it means (God or heavenly things, or the basis of physical order).", "RS working hypothesis (conceptual)", "frontier", 4, 5, False, True, "that the spiritual and the substrate are one 'unseen'", "Hebrews 11:3; 2 Corinthians 4:18"),
 # ---- revision 2.9.1: the author's refinement
 "darkness-hidden-state": ("Darkness as an underlying non-manifest state", "The author's hypothesis: physical darkness may be the manifestation of a definite relational state on the invisible side of the manifestation interface. Distinct from optical absence and from a condition of the manifest world; open question: for which receiver.", "RS working hypothesis (the author's)", "frontier", 4, 5, False, True, "that it is merely the absence of light; that it is the darkness of the manifest world", "Job 38:19-20: the place of darkness"),
 "equivalence-access": ("Equivalence, discrimination and access", "Observational, ontological and mechanistic equivalence are distinct, and so are discrimination and direct access; observational equivalence does not establish ontological equivalence; lack of direct discrimination justifies neither adoption nor rejection.", "methodological principle", "working", 3, 4, False, True, "that what cannot be tested is false; that what is coherent is established", "two accounts of a dark room that predict the same observations"),
 "covering-attenuation": ("Divine covering as attenuation", "Open hypothesis: the darkness of divine covering may attenuate, withhold or limit the manifestation of God's glory to what creatures can perceive and bear; divine reality, manifested glory, creaturely capacity, concealment, physical and moral darkness kept apart; never a diminution of God's glory.", "RS working hypothesis (theological)", "frontier", 4, 4, False, True, "that God's glory is diminished; that a mechanism or magnitude is known", "Exodus 33:22: I will cover thee with my hand"),
 "hope-growth": ("Consolidation and expansion of hope", "Consolidation: hope strengthened when comparable pressures recur and are met again in faith. Expansion: the range of what can be faced in faith extended. Neither mechanically guaranteed; not a universal law; distinct from fulfilment; God's faithfulness the foundation.", "RS working hypotheses (theological)", "frontier", 3, 3, False, True, "that suffering produces growth automatically; that hope rests on resilience", "1 Samuel 17:37: the lion, the bear, the Philistine"),
 "heavenly-referents": ("Heavenly referents", "The visible heavens, the created cosmos, the non-manifest foundation of physical order (created, not heaven), heavenly things (the created heavenly realm included), the third heaven (on the author's reading God's dwelling) and God's own nature and presence are distinct; no heaven contains God.", "working definition + interpretation", "working", 3, 4, False, True, "that the unseen substrate is heaven; that God is confined to a place", "1 Kings 8:27: the heaven of heavens cannot contain thee"),
 "representation-programme": ("Designed representation as a programme", "Light and the tabernacle may be examples of a wider correspondence between created realities and prior heavenly realities, investigated case by case (bread, marriage); 'true' does not always mark priority.", "RS working hypothesis (research programme)", "frontier", 4, 5, True, True, "that every created thing is a designed figure; that John 1:9 contrasts true and created light", "John 6:32: the true bread from heaven"),
 # ---- revision 2.9.2: corrections after the whole-book review
 "spiritual-senses": ("Five senses of 'spiritual'", "God's own being (uncreated); moral truth and purpose grounded in God (not a creature, not a realm beside him); the created heavenly realm; created spiritual creatures and human persons, soul as well as body; God's own work in persons (his act in a creature). Only the first two are prior to the material creation.", "working definition + scriptural commitment", "working", 3, 4, True, True, "that the whole spiritual realm is uncreated; that heaven or souls are divine; that moral truth is a thing beside God", "an angel and the God who made it"),
}

# Evidence and Scripture nodes (sources, not reader concepts)
E = {
 "E-sc": "Stochastic calculator SC-001–SC-027R (2026-09)",
 "E-cl": "Constraint Laboratory Generation 001 (2026-10-03)",
 "E-topo": "Topological instantiation anchors (2026-07)",
 "E-order": "Order-effect corroboration on fatigue data (2026-06)",
 "E-statmech": "Statistical mechanics and kinetic theory (mainstream)",
 "E-qm": "Quantum theory: Born-rule probabilities; interpretations divided (mainstream)",
 "E-decay": "Radioactive decay statistics (mainstream)",
 "E-compprob": "Comparative probability (Keynes 1921; Koopman 1940; Kraft, Pratt and Seidenberg 1959)",
 "E-specgeo": "Spectral geometry (Kac 1966; Gordon, Webb and Wolpert 1992)",
 "E-synergetics": "Synergetics and the laser (Haken 1977)",
 "E-compmech": "Computational mechanics: causal states (Crutchfield and Young 1989; Shalizi and Crutchfield 2001)",
 "E-acoustics": "Musical acoustics and pitch perception (mainstream)",
 "E-barandes": "Indivisible stochastic processes (Barandes 2025): a connection, not support",
 "E-relphys": "Relational positions in philosophy of physics (Leibniz, Rovelli, structural realism)",
 "E-cogsci": "Cognitive science of inference under uncertainty (predictive processing, Bayesian cognition)",
 "E-multipath": "False-attractor observations behind Multipath Reasoning (method origin; unvalidated)",
 "E-hysteresis": "Physical hysteresis and path dependence (mainstream)",
 "E-noether": "Conservation laws and symmetry (mainstream)",
 "E-cl1b": "Constraint Laboratory Generation 1b (2026-10-03): exact kernels hidden within coarse families",
 "E-cl2": "Constraint Laboratory Generation 2 (2026-10-03): count-gated prohibitions open supports; soft weights do not",
 "E-cl3": "Constraint Laboratory Generation 3 (2026-10-03): hidden triadic relation yields non-Markov pairwise process",
 "E-cl8": "Constraint Laboratory Generations 4–8D (2026-10): current gate efficacy versus forgotten initial value; two-gate log-weight composition",
 "E-conv": "Author-supplied conversational research (502-series, ring, hidden fibres, coherence dimensions); not repository experiments",
 "E-lex": "Hebrew lexica on bara, asah and yatsar (BDB 1906; HALOT): consistent with the B-reading, not entailing it",
 "E-fitness": "Fitness of the environment (Henderson 1913): consistent with anticipatory coherence, not proof of it",
 "E-animal": "Animal planning (Raby et al. 2007; Mulcahy and Call 2006)",
 "E-bio": "Responsiveness without animal agency (Berg and Brown 1972; Nakagaki et al. 2000; Leys 2015)",
 "E-ed": "Ed Hebrew cases or-hoshekh (b19470b), ra and lev (3a3ae20): independent; Greek study not done",
}
S = {
 "S-gen1": "Genesis 1:1–5", "S-gen27": "Genesis 2:7", "S-col1": "Colossians 1:16–17",
 "S-heb113": "Hebrews 11:3", "S-rom120": "Romans 1:20,25", "S-ps100": "Psalm 100:3",
 "S-john1": "John 1:1–4", "S-acts17": "Acts 17:25–28", "S-rom8": "Romans 8:19–22",
 "S-1cor15": "1 Corinthians 15", "S-eccl127": "Ecclesiastes 12:7", "S-john424": "John 4:24",
 "S-gen822": "Genesis 8:22; Jeremiah 31:35–36", "S-james1": "James 1:14–15", "S-rev21": "Revelation 21:1–5",
 "S-heb13": "Hebrews 1:3", "S-prov252": "Proverbs 25:2", "S-1thes523": "1 Thessalonians 5:23",
 "S-isa55": "Isaiah 55:10–11", "S-rom10": "Romans 10:14–17",
 "S-gen216": "Genesis 2:16–17; 1:31", "S-isa4022": "Isaiah 40:22",
 "S-gen3": "Genesis 3:6, 17–21", "S-john146": "John 14:6; 10:30", "S-1pet120": "1 Peter 1:18–20",
 "S-ps9012": "Psalm 90:12; Luke 12:48", "S-gen114": "Genesis 1:14",
 "S-isa4518": "Isaiah 45:18; 46:9-10", "S-acts1724": "Acts 17:24-28", "S-gen120": "Genesis 1:11-12, 20-25, 30; 2:19-20",
 "S-luke1428": "Luke 14:28-30; Exodus 31:1-5; Proverbs 6:6-8; Jeremiah 8:7", "S-john316": "John 3:16-21; Romans 1:19-20; Proverbs 16:9; Ephesians 2:10",
 "S-eph110": "Ephesians 1:9-10; 1 Corinthians 15:20-23; Colossians 1:15-20; 3:10", "S-gen65": "Genesis 6:5; 9:6; 11:4-6", "S-ps5110": "Psalm 51:10",
 "S-rom829": "Romans 8:28-30; 2 Corinthians 3:18; Galatians 4:19; 1 John 3:2", "S-2cor46": "2 Corinthians 4:2-11",
 "S-heb85": "Hebrews 8:1-5; 9:24; Ezekiel 1:26-28", "S-rom535": "Romans 5:1-5; Hebrews 10:36; 12:5-11",
 "S-ps1811": "Psalm 18:11; 104:20; 139:11-12; Isaiah 45:7; John 3:19-21",
 "S-ex33": "Exodus 33:18-23; 34:29-35; 1 Timothy 6:16", "S-2cor12": "2 Corinthians 12:2-4; Hebrews 9:23-24; 1 Kings 8:27",
 "S-neh96": "Nehemiah 9:6",
 "S-1sam17": "1 Samuel 17:37; 2 Corinthians 1:8-10; Philippians 4:11-13; 2 Timothy 2:3",
}

R = "REQUIRES"
EDGES = [
 # method spine
 ("creator-creature", R, "scripture"), ("creation-real", R, "scripture"), ("darkness", R, "creation-real"),
 ("ontology", R, "description"), ("desc-not-ont", R, "ontology"), ("desc-not-ont", R, "description"),
 ("assumptions", R, "ontology"), ("epistemic-levels", R, "desc-not-ont"), ("epistemic-levels", R, "assumptions"),
 ("local-coherence", R, "coherence"), ("regional-coherence", R, "local-coherence"),
 ("global-coherence", R, "regional-coherence"), ("connectivity", R, "coherence"),
 ("boundary-validity", R, "connectivity"), ("boundary-validity", R, "category"), ("propagation-cycle", R, "boundary-validity"),
 ("global-coherence", R, "propagation-cycle"), ("global-coherence", R, "desc-not-ont"),
 ("global-coherence", R, "empirical-constraint"), ("knowing-coherence", R, "coherence"),
 ("coherence-not-fidelity", R, "knowing-coherence"), ("empirical-constraint", R, "description"),
 ("not-proof", R, "desc-not-ont"), ("not-proof", R, "global-coherence"), ("not-proof", R, "empirical-constraint"),
 ("analogy-vs-identity", R, "category"), ("category", R, "creator-creature"),
 # physical spine
 ("object-first", R, "assumptions"), ("relation", R, "object-first"),
 ("substrate", R, "relation"), ("substrate", R, "creator-creature"), ("runtime", R, "substrate"),
 ("runtime", R, "creation-real"), ("mediation", R, "relation"),
 ("possibility", R, "substrate"), ("admissibility", R, "possibility"), ("tendency", R, "admissibility"),
 ("actualisation", R, "possibility"), ("stochasticity", R, "tendency"),
 ("constrained-stochasticity", R, "stochasticity"), ("constrained-stochasticity", R, "admissibility"),
 ("constrained-stochasticity", R, "actualisation"),
 ("identity-invariant", R, "constrained-stochasticity"), ("projection", R, "identity-invariant"),
 ("discriminability", R, "admissibility"), ("equivalence", R, "identity-invariant"), ("equivalence", R, "discriminability"),
 ("equivalence", R, "projection"), ("provenance", R, "equivalence"), ("persistence", R, "equivalence"),
 ("information-loss", R, "identity-invariant"), ("memory-configuration", R, "provenance"),
 ("memory-configuration", R, "admissibility"),
 ("difference", R, "relation"), ("transmit", R, "difference"), ("carry", R, "transmit"),
 ("carry", R, "persistence"), ("carry", R, "equivalence"), ("substitutability", R, "carry"),
 ("compatibility", R, "admissibility"), ("receive", R, "carry"), ("receive", R, "compatibility"), ("tcr", R, "transmit"), ("tcr", R, "carry"), ("tcr", R, "receive"),
 ("nested-tcr", R, "tcr"), ("joint-process", R, "stochasticity"), ("aggregation", R, "stochasticity"),
 ("layered-stability", R, "aggregation"), ("layered-stability", R, "coordination"), ("regularity", R, "aggregation"),
 ("recovery-kinds", R, "equivalence"), ("individual-continuity", R, "provenance"), ("individual-continuity", R, "equivalence"),
 ("resurrection", R, "individual-continuity"), ("recovery-kinds", R, "individual-continuity"), ("individual-continuity", "NOT_IDENTICAL_TO", "equivalence"), ("recovery-kinds", R, "provenance"), ("endogenous-carrier", R, "carry"), ("coordination", R, "joint-process"),
 ("coordination", R, "constrained-stochasticity"), ("coordination", R, "relation"),
 ("local-global", R, "coordination"), ("regularity", R, "constrained-stochasticity"),
 ("regularity", R, "identity-invariant"), ("regularity", R, "coordination"),
 ("mathematics", R, "regularity"), ("mathematics", R, "desc-not-ont"),
 ("time", R, "actualisation"), ("matter", R, "persistence"), ("manifestation", R, "matter"),
 ("purpose-upstream", R, "possibility"), ("purpose-upstream", R, "creator-creature"),
 ("non-agentic", R, "runtime"), ("non-agentic", R, "purpose-upstream"),
 ("constraint-generative", R, "admissibility"),
 # v2.4
 ("bidirectional", R, "global-coherence"), ("bidirectional", R, "desc-not-ont"), ("bidirectional", R, "epistemic-levels"),
 ("interoperability", R, "object-first"), ("relation", R, "interoperability"), ("interoperability", "SUPPORTS", "relation"),
 ("t0-open", R, "possibility"), ("reachable", R, "possibility"), ("reachable", R, "actualisation"), ("reachable", R, "provenance"),
 ("tcr-recursive", R, "tcr"), ("tcr-recursive", "EXPLAINS", "reachable"), ("causation", R, "tcr"), ("causation", R, "admissibility"),
 ("causation", R, "tendency"), ("causation", "EVIDENCED_BY", "E-cl8"), ("causation", "NOT_ESTABLISHED_BY", "E-cl8"),
 ("bidirectional", "CONSTRAINS", "mathematics"), ("tcr", "EXPLAINS", "manifestation"),
 ("substrate", "SCRIPTURALLY_BOUNDED_BY", "S-isa4022"), ("restoration", "SCRIPTURALLY_BOUNDED_BY", "S-gen216"),
 ("tcr", "NOT_IDENTICAL_TO", "consciousness"), ("t0-open", "NOT_IDENTICAL_TO", "creator-creature"),
 # bridge and theology
 ("bridge", R, "relation"), ("bridge", R, "global-coherence"), ("bridge", R, "tcr"),
 ("bridge", R, "analogy-vs-identity"), ("life", R, "persistence"), ("life", R, "tcr"),
 ("higher-order", R, "coordination"), ("higher-order", R, "life"),
 ("consciousness", R, "manifestation"), ("consciousness", R, "category"),
 ("embodiment", R, "matter"), ("personhood", R, "embodiment"), ("personhood", R, "category"),
 ("soul-spirit", R, "personhood"), ("image", R, "personhood"),
 ("three-admissibility", R, "admissibility"), ("three-admissibility", R, "personhood"),
 ("alignment", R, "three-admissibility"), ("corruption", R, "alignment"), ("corruption", R, "tcr"),
 ("limitation", R, "corruption"), ("restoration", R, "corruption"), ("resurrection", R, "restoration"),
 ("resurrection", R, "equivalence"), ("divine-action", R, "non-agentic"),
 ("restoration", R, "divine-action"),
 # v2.1 relation types
 ("projection", "CAN_HIDE", "provenance"), ("discriminability", "CAN_REVEAL", "provenance"),
 ("provenance", "CONSEQUENTIAL_FOR", "receive"), ("identity-invariant", "PRESERVES", "equivalence"),
 ("carry", "CARRIES", "difference"), ("equivalence", "QUALIFIES", "identity-invariant"),
 ("compatibility", "QUALIFIES", "receive"), ("joint-process", "QUALIFIES", "regularity"),
 ("equivalence", "SUPERSEDES", "information-loss"),
 ("tcr", "NOT_ESTABLISHED_BY", "E-sc"), ("constrained-stochasticity", "NOT_ESTABLISHED_BY", "E-qm"),
 ("relation", "NOT_ESTABLISHED_BY", "E-cl"),
 ("coordination", "QUALIFIES", "aggregation"), ("recovery-kinds", "DISTINGUISHES", "information-loss"),
 ("recovery-kinds", "CONSTRAINS", "resurrection"), ("endogenous-carrier", "NOT_ESTABLISHED_BY", "E-sc"),
 ("projection", "EVIDENCED_BY", "E-cl3"), ("memory-configuration", "EVIDENCED_BY", "E-cl3"),
 ("recovery-kinds", "EVIDENCED_BY", "E-conv"), ("aggregation", "EVIDENCED_BY", "E-statmech"),
 # revision 2.6
 ("material", R, "relation"), ("handling-perturbation", R, "material"), ("material-organisation", R, "handling-perturbation"),
 ("material-organisation", R, "identity-invariant"), ("two-emergences", R, "material-organisation"), ("two-emergences", R, "matter"),
 ("propositions-abc", R, "material"), ("propositions-abc", R, "qualitative-plausibility"), ("propositions-abc", R, "elasticity"),
 ("qualitative-plausibility", R, "global-coherence"), ("elasticity", R, "desc-not-ont"), ("epistemic-boundary", R, "desc-not-ont"),
 ("identity-organiser", R, "transmit"), ("identity-coherer", R, "receive"), ("identity-coherer", R, "compatibility"),
 ("receiver-constitution", R, "identity-coherer"), ("relational-identity-compat", R, "equivalence"), ("relational-identity-compat", R, "tcr"),
 ("relational-identity-compat", R, "identity-organiser"), ("relational-identity-compat", R, "identity-coherer"),
 ("emergence-grammar", R, "relational-identity-compat"), ("emergence-grammar", R, "higher-order"), ("order-parameter", R, "emergence-grammar"),
 ("propositions-abc", "SUPPORTS", "relation"), ("two-emergences", "NOT_IDENTICAL_TO", "emergence-grammar"),
 ("relational-identity-compat", "NOT_IDENTICAL_TO", "soul-spirit"), ("receiver-constitution", "NOT_IDENTICAL_TO", "creation-real"),
 ("elasticity", "CONSTRAINS", "propositions-abc"), ("material", "CONSTRAINS", "propositions-abc"),
 ("qualitative-plausibility", "EVIDENCED_BY", "E-compprob"), ("epistemic-boundary", "EVIDENCED_BY", "E-specgeo"),
 ("order-parameter", "EVIDENCED_BY", "E-synergetics"), ("equivalence", "EVIDENCED_BY", "E-compmech"),
 ("relational-identity-compat", "EVIDENCED_BY", "E-acoustics"), ("constrained-stochasticity", "NOT_ESTABLISHED_BY", "E-barandes"),
 # supports / explains / constrains
 ("relation", "SUPPORTS", "global-coherence"), ("bridge", "SUPPORTS", "global-coherence"),
 ("knowing-coherence", "SUPPORTS", "global-coherence"), ("regularity", "EXPLAINS", "mathematics"),
 ("identity-invariant", "EXPLAINS", "persistence"), ("tcr", "EXPLAINS", "mediation"),
 ("admissibility", "CONSTRAINS", "actualisation"), ("purpose-upstream", "CONSTRAINS", "possibility"),
 ("scripture", "CONSTRAINS", "substrate"), ("empirical-constraint", "CONSTRAINS", "substrate"),
 ("coherence-not-fidelity", "CONSTRAINS", "global-coherence"), ("matter", "EXPLAINS", "manifestation"),
 ("constraint-generative", "SUPPORTS", "identity-invariant"), ("memory-configuration", "EXPLAINS", "persistence"),
 # distinctions and guardrails
 ("stochasticity", "DISTINGUISHES", "constrained-stochasticity"), ("admissibility", "DISTINGUISHES", "tendency"),
 ("regularity", "DISTINGUISHES", "mathematics"), ("receive", "DISTINGUISHES", "transmit"),
 ("limitation", "DISTINGUISHES", "corruption"), ("three-admissibility", "DISTINGUISHES", "admissibility"),
 ("local-coherence", "DISTINGUISHES", "global-coherence"),
 ("substrate", "NOT_IDENTICAL_TO", "creator-creature"), ("substrate", "NOT_IDENTICAL_TO", "soul-spirit"),
 ("tcr", "NOT_IDENTICAL_TO", "soul-spirit"), ("personhood", "NOT_IDENTICAL_TO", "embodiment"),
 ("alignment", "NOT_IDENTICAL_TO", "admissibility"), ("corruption", "NOT_IDENTICAL_TO", "limitation"),
 ("restoration", "NOT_IDENTICAL_TO", "persistence"), ("regularity", "NOT_IDENTICAL_TO", "mathematics"),
 ("coherence", "NOT_IDENTICAL_TO", "coherence-not-fidelity"), ("consciousness", "NOT_IDENTICAL_TO", "matter"),
 ("divine-action", "NOT_IDENTICAL_TO", "actualisation"), ("purpose-upstream", "NOT_IDENTICAL_TO", "non-agentic"),
 # cross-domain analogy (form, not identity)
 ("tcr", "ANALOGOUS_TO", "corruption"), ("tcr", "ANALOGOUS_TO", "life"),
 ("identity-invariant", "ANALOGOUS_TO", "resurrection"), ("persistence", "ANALOGOUS_TO", "personhood"),
 ("coordination", "ANALOGOUS_TO", "higher-order"), ("knowing-coherence", "ANALOGOUS_TO", "constrained-stochasticity"),
 # taxonomy
 ("global-coherence", "GENERALISES", "regional-coherence"), ("nested-tcr", "GENERALISES", "tcr"),
 ("constrained-stochasticity", "SPECIALISES", "stochasticity"), ("three-admissibility", "GENERALISES", "admissibility"),
 # evidence
 ("identity-invariant", "EVIDENCED_BY", "E-sc"), ("identity-invariant", "EVIDENCED_BY", "E-topo"),
 ("identity-invariant", "EVIDENCED_BY", "E-noether"), ("projection", "EVIDENCED_BY", "E-cl1b"),
 ("equivalence", "EVIDENCED_BY", "E-conv"), ("provenance", "EVIDENCED_BY", "E-conv"), ("joint-process", "EVIDENCED_BY", "E-conv"),
 ("coordination", "EVIDENCED_BY", "E-conv"), ("propagation-cycle", "EVIDENCED_BY", "E-conv"), ("admissibility", "EVIDENCED_BY", "E-cl2"),
 ("admissibility", "EVIDENCED_BY", "E-cl"), ("tendency", "EVIDENCED_BY", "E-cl"),
 ("coordination", "EVIDENCED_BY", "E-sc"), ("local-global", "EVIDENCED_BY", "E-sc"),
 ("information-loss", "EVIDENCED_BY", "E-sc"), ("regularity", "EVIDENCED_BY", "E-statmech"),
 ("regularity", "EVIDENCED_BY", "E-decay"), ("regularity", "EVIDENCED_BY", "E-sc"),
 ("constrained-stochasticity", "EVIDENCED_BY", "E-qm"), ("memory-configuration", "EVIDENCED_BY", "E-order"),
 ("memory-configuration", "EVIDENCED_BY", "E-hysteresis"), ("relation", "EVIDENCED_BY", "E-relphys"),
 ("knowing-coherence", "EVIDENCED_BY", "E-cogsci"), ("coherence-not-fidelity", "EVIDENCED_BY", "E-multipath"),
 # scripture
 ("creation-real", "SCRIPTURALLY_BOUNDED_BY", "S-gen1"), ("darkness", "SCRIPTURALLY_BOUNDED_BY", "S-gen1"),
 ("creator-creature", "SCRIPTURALLY_BOUNDED_BY", "S-ps100"), ("creator-creature", "SCRIPTURALLY_BOUNDED_BY", "S-rom120"),
 ("substrate", "SCRIPTURALLY_BOUNDED_BY", "S-col1"), ("substrate", "SCRIPTURALLY_BOUNDED_BY", "S-heb113"),
 ("runtime", "SCRIPTURALLY_BOUNDED_BY", "S-heb13"), ("non-agentic", "SCRIPTURALLY_BOUNDED_BY", "S-gen822"),
 ("regularity", "SCRIPTURALLY_BOUNDED_BY", "S-gen822"), ("desc-not-ont", "SCRIPTURALLY_BOUNDED_BY", "S-prov252"),
 ("purpose-upstream", "SCRIPTURALLY_BOUNDED_BY", "S-john1"), ("life", "SCRIPTURALLY_BOUNDED_BY", "S-acts17"),
 ("embodiment", "SCRIPTURALLY_BOUNDED_BY", "S-gen27"), ("personhood", "SCRIPTURALLY_BOUNDED_BY", "S-john424"),
 ("soul-spirit", "SCRIPTURALLY_BOUNDED_BY", "S-eccl127"), ("soul-spirit", "SCRIPTURALLY_BOUNDED_BY", "S-1thes523"),
 ("corruption", "SCRIPTURALLY_BOUNDED_BY", "S-james1"), ("corruption", "SCRIPTURALLY_BOUNDED_BY", "S-rom8"),
 ("restoration", "SCRIPTURALLY_BOUNDED_BY", "S-rev21"), ("resurrection", "SCRIPTURALLY_BOUNDED_BY", "S-1cor15"),
 ("tcr", "SCRIPTURALLY_BOUNDED_BY", "S-isa55"), ("tcr", "SCRIPTURALLY_BOUNDED_BY", "S-rom10"),
 ("divine-action", "SCRIPTURALLY_BOUNDED_BY", "S-col1"),
 # revision 2.7
 ("true-logic", R, "creator-creature"), ("inferential-logic", R, "true-logic"), ("inferential-logic", R, "knowing-coherence"),
 ("not-proof", R, "inferential-logic"), ("coherence-factor", R, "not-proof"), ("convergence", R, "coherence-not-fidelity"),
 ("convergence", R, "coherence-factor"), ("relational-error", R, "coherence-not-fidelity"), ("bridge-relations", R, "analogy-vs-identity"),
 ("grounding", R, "runtime"), ("constraint-levels", R, "admissibility"), ("constraint-levels", R, "actualisation"),
 ("opportunity", R, "admissibility"), ("opportunity", R, "actualisation"), ("succession", R, "time"),
 ("cadence", R, "opportunity"), ("cadence", R, "succession"), ("moral-opportunity", R, "cadence"), ("moral-opportunity", R, "personhood"),
 ("embodied-act", R, "bridge-relations"), ("embodied-act", R, "embodiment"), ("history-record", R, "provenance"),
 ("subjection", R, "constraint-levels"), ("subjection", R, "corruption"), ("wonder", R, "true-logic"),
 ("relational-error", "NOT_IDENTICAL_TO", "corruption"), ("bridge-relations", "CONSTRAINS", "tcr"),
 ("true-logic", "NOT_IDENTICAL_TO", "inferential-logic"), ("constraint-levels", "DISTINGUISHES", "constrained-stochasticity"),
 ("convergence", "EVIDENCED_BY", "E-multipath"), ("subjection", "SCRIPTURALLY_BOUNDED_BY", "S-gen3"),
 ("subjection", "SCRIPTURALLY_BOUNDED_BY", "S-rom8"), ("wonder", "SCRIPTURALLY_BOUNDED_BY", "S-john146"),
 ("history-record", "SCRIPTURALLY_BOUNDED_BY", "S-1pet120"), ("moral-opportunity", "SCRIPTURALLY_BOUNDED_BY", "S-ps9012"),
 ("cadence", "SCRIPTURALLY_BOUNDED_BY", "S-gen114"), ("bridge-relations", "SCRIPTURALLY_BOUNDED_BY", "S-rom120"),
 # revision 2.8
 ("bara-acts", R, "scripture"), ("bara-acts", R, "creation-real"), ("b0", R, "bara-acts"), ("creation-formation", R, "bara-acts"),
 ("anticipatory-coherence", R, "bara-acts"), ("anticipatory-coherence", R, "creator-creature"), ("two-orders", R, "anticipatory-coherence"),
 ("suitability", R, "anticipatory-coherence"), ("suitability", R, "possibility"), ("theatre", R, "constrained-stochasticity"),
 ("theatre", R, "purpose-upstream"), ("tcr-domains", R, "tcr"), ("tcr-domains", R, "compatibility"), ("tcr-domains", R, "bara-acts"),
 ("capability-domain", R, "bara-acts"), ("capability-domain", R, "emergence-grammar"), ("non-emergence", R, "capability-domain"),
 ("non-emergence", R, "two-emergences"), ("closure", R, "non-emergence"), ("closure", R, "admissibility"),
 ("discontinuity-unity", R, "non-emergence"), ("discontinuity-unity", R, "anticipatory-coherence"), ("non-emergence", "CONSTRAINS", "macro-agency"),
 ("macro-agency", R, "life"), ("macro-agency", R, "bara-acts"), ("human-ac", R, "image"), ("human-ac", R, "anticipatory-coherence"), ("three-coherences", R, "human-ac"),
 ("three-coherences", R, "inferential-logic"), ("intention-fulfilled", R, "restoration"), ("intention-fulfilled", R, "two-orders"),
 ("dependency-types", R, "discontinuity-unity"), ("dependency-types", R, "tcr-domains"),
 ("b0", "NOT_IDENTICAL_TO", "possibility"), ("macro-agency", "NOT_IDENTICAL_TO", "life"), ("tcr-domains", "NOT_IDENTICAL_TO", "bara-acts"),
 ("suitability", "DISTINGUISHES", "non-emergence"),
 ("warrant-proof", R, "proof-senses"), ("evidential-symmetry", R, "equal-standards"), ("evidential-symmetry", R, "warrant-proof"),
 ("cap-expr-orig", R, "suitability"), ("cap-expr-orig", "DISTINGUISHES", "non-emergence"), ("descriptive-tiers", R, "cap-expr-orig"),
 ("evidential-audit", R, "descriptive-tiers"), ("evidential-audit", R, "evidential-symmetry"), ("evidential-audit", R, "fully-costed"),
 ("absence-kinds", R, "evidential-symmetry"), ("fully-costed", R, "equal-standards"), ("non-emergence", "CONSTRAINS", "evidential-audit"),
 ("tcr-modes", R, "carry"), ("tcr-modes", "NOT_IDENTICAL_TO", "tcr-domains"), ("tcr-domains", R, "tcr-modes"),
 ("macro-agency", R, "descriptive-tiers"),
 ("non-emergence", "DISTINGUISHES", "two-emergences"), ("three-coherences", "DISTINGUISHES", "coherence"),
 ("anticipatory-coherence", "SUPPORTS", "global-coherence"), ("anticipatory-coherence", "EXPLAINS", "bridge"),
 ("tcr-domains", "EXPLAINS", "bridge"), ("non-emergence", "CONSTRAINS", "emergence-grammar"), ("non-emergence", "CONSTRAINS", "bridge"),
 ("bara-acts", "EVIDENCED_BY", "E-lex"), ("bara-acts", "NOT_ESTABLISHED_BY", "E-lex"), ("suitability", "EVIDENCED_BY", "E-fitness"),
 ("anticipatory-coherence", "NOT_ESTABLISHED_BY", "E-fitness"), ("human-ac", "CONSTRAINED_BY", "E-animal"), ("macro-agency", "CONSTRAINED_BY", "E-bio"),
 ("anticipatory-coherence", "SCRIPTURALLY_BOUNDED_BY", "S-isa4518"), ("two-orders", "SCRIPTURALLY_BOUNDED_BY", "S-acts1724"),
 ("macro-agency", "SCRIPTURALLY_BOUNDED_BY", "S-gen120"), ("creation-formation", "SCRIPTURALLY_BOUNDED_BY", "S-gen120"),
 ("human-ac", "SCRIPTURALLY_BOUNDED_BY", "S-luke1428"), ("theatre", "SCRIPTURALLY_BOUNDED_BY", "S-john316"),
 ("intention-fulfilled", "SCRIPTURALLY_BOUNDED_BY", "S-eph110"), ("three-coherences", "SCRIPTURALLY_BOUNDED_BY", "S-gen65"),
 ("intention-fulfilled", "SCRIPTURALLY_BOUNDED_BY", "S-ps5110"), ("dependency-types", "SCRIPTURALLY_BOUNDED_BY", "S-eph110"),
 # revision 2.8.1
 ("creaturely-access", R, "desc-not-ont"), ("proof-senses", R, "not-proof"), ("proof-senses", R, "desc-not-ont"),
 ("equal-standards", R, "bidirectional"), ("equal-standards", R, "global-coherence"), ("central-question", R, "global-coherence"),
 ("central-question", R, "anticipatory-coherence"), ("tcr", "EXPLAINS", "creaturely-access"), ("creaturely-access", "SUPPORTS", "knowing-coherence"),
 ("proof-senses", "CONSTRAINS", "non-emergence"), ("equal-standards", "CONSTRAINS", "non-emergence"), ("anticipatory-coherence", "EXPLAINS", "central-question"),
 # revision 2.9
 ("maturity-label", R, "not-proof"), ("truth-reality", R, "coherence"), ("commitment-entrenchment", R, "truth-reality"),
 ("inquiry-limits", R, "creaturely-access"), ("inquiry-limits", R, "truth-reality"),
 ("conformity", R, "image"), ("conformity", R, "restoration"), ("embodied-revelation", R, "image"), ("conformity", R, "embodied-revelation"),
 ("ontological-healing", R, "conformity"), ("witness-being", R, "conformity"), ("witness-being", R, "manifestation"),
 ("witness-being", "ANALOGOUS_TO", "tcr"), ("endurance-hope", R, "restoration"), ("endurance-hope", "SUPPORTS", "witness-being"),
 ("conformity", "SUPPORTS", "intention-fulfilled"), ("conformity", R, "human-ac"),
 ("six-relations", R, "bridge-relations"), ("six-relations", R, "analogy-vs-identity"), ("representation-direction", R, "six-relations"),
 ("representation-direction", R, "anticipatory-coherence"), ("b1-light", R, "bara-acts"), ("b1-light", R, "manifestation"),
 ("b1-light", "SUPPORTS", "succession"), ("darkness-candidates", R, "darkness"), ("darkness-candidates", R, "six-relations"),
 ("manifestation-interface", R, "manifestation"), ("manifestation-interface", R, "inquiry-limits"), ("darkness-candidates", "DISTINGUISHES", "manifestation-interface"),
 ("conformity", "NOT_IDENTICAL_TO", "embodied-revelation"), ("witness-being", "NOT_IDENTICAL_TO", "restoration"),
 ("darkness-candidates", "EVIDENCED_BY", "E-ed"), ("b1-light", "EVIDENCED_BY", "E-ed"),
 ("conformity", "SCRIPTURALLY_BOUNDED_BY", "S-rom829"), ("witness-being", "SCRIPTURALLY_BOUNDED_BY", "S-2cor46"),
 ("six-relations", "SCRIPTURALLY_BOUNDED_BY", "S-heb85"), ("endurance-hope", "SCRIPTURALLY_BOUNDED_BY", "S-rom535"),
 ("darkness-candidates", "SCRIPTURALLY_BOUNDED_BY", "S-ps1811"), ("representation-direction", "SCRIPTURALLY_BOUNDED_BY", "S-2cor46"),
 # revision 2.9.1
 ("darkness-hidden-state", R, "manifestation-interface"), ("darkness-hidden-state", R, "equivalence-access"), ("darkness-candidates", "DISTINGUISHES", "darkness-hidden-state"),
 ("darkness-hidden-state", "NOT_IDENTICAL_TO", "darkness"), ("equivalence-access", R, "inquiry-limits"), ("equivalence-access", "SUPPORTS", "commitment-entrenchment"),
 ("covering-attenuation", R, "darkness-candidates"), ("covering-attenuation", R, "manifestation"), ("covering-attenuation", "SCRIPTURALLY_BOUNDED_BY", "S-ex33"),
 ("hope-growth", R, "endurance-hope"), ("hope-growth", "SUPPORTS", "witness-being"), ("hope-growth", "SCRIPTURALLY_BOUNDED_BY", "S-1sam17"),
 ("heavenly-referents", R, "six-relations"), ("heavenly-referents", "NOT_IDENTICAL_TO", "substrate"), ("heavenly-referents", "SCRIPTURALLY_BOUNDED_BY", "S-2cor12"),
 ("representation-programme", R, "representation-direction"), ("representation-programme", R, "heavenly-referents"), ("representation-programme", "SCRIPTURALLY_BOUNDED_BY", "S-heb85"),
 ("darkness-hidden-state", "EVIDENCED_BY", "E-ed"),
 # revision 2.9.2
 ("spiritual-senses", R, "creator-creature"), ("spiritual-senses", R, "category"), ("heavenly-referents", R, "spiritual-senses"),
 ("representation-direction", R, "spiritual-senses"), ("spiritual-senses", "NOT_IDENTICAL_TO", "substrate"),
 ("spiritual-senses", "SCRIPTURALLY_BOUNDED_BY", "S-neh96"),
]

# Chapter of first introduction under the selected architecture (see architecture-candidates.md).
INTRO = {}  # filled from analysis/chapter-map.json if present


def load_intro():
    p = OUT / "chapter-map.json"
    if p.exists():
        return json.loads(p.read_text())["first_introduction"]
    return {}


def metrics():
    req = defaultdict(set)      # node -> prerequisites
    dep = defaultdict(set)      # node -> direct dependents
    und = defaultdict(set)
    for a, t, b in EDGES:
        if a in N and b in N:
            und[a].add(b); und[b].add(a)
            if t == R:
                req[a].add(b); dep[b].add(a)
    # prerequisite depth (longest chain), memoised
    depth = {}
    def d(n, stack=()):
        if n in depth:
            return depth[n]
        if n in stack:
            raise SystemExit(f"cycle in REQUIRES at {n}: {stack}")
        depth[n] = 1 + max((d(p, stack + (n,)) for p in req[n]), default=0)
        return depth[n]
    for n in N:
        d(n)
    # transitive dependents
    trans = {}
    for n in N:
        seen, q = set(), deque(dep[n])
        while q:
            x = q.popleft()
            if x not in seen:
                seen.add(x); q.extend(dep[x])
        trans[n] = len(seen)
    # Brandes betweenness on the undirected all-type graph (concept nodes only)
    bc = dict.fromkeys(N, 0.0)
    for s in N:
        stack, pred, sigma, dist = [], defaultdict(list), dict.fromkeys(N, 0), dict.fromkeys(N, -1)
        sigma[s], dist[s] = 1, 0
        q = deque([s])
        while q:
            v = q.popleft(); stack.append(v)
            for w in und[v]:
                if dist[w] < 0:
                    dist[w] = dist[v] + 1; q.append(w)
                if dist[w] == dist[v] + 1:
                    sigma[w] += sigma[v]; pred[w].append(v)
        delta = dict.fromkeys(N, 0.0)
        while stack:
            w = stack.pop()
            for v in pred[w]:
                delta[v] += sigma[v] / sigma[w] * (1 + delta[w])
            if w != s:
                bc[w] += delta[w]
    n = len(N)
    norm = (n - 1) * (n - 2)
    bc = {k: v / norm for k, v in bc.items()}
    # cross-domain reach: count of distinct domains among neighbours
    dom = {k: ("method" if k in METHOD else "physical" if k in PHYS else "theology") for k in N}
    reach = {k: len({dom[x] for x in und[k]} | {dom[k]}) for k in N}
    return req, dep, depth, trans, bc, reach, dom


METHOD = {"scripture", "creator-creature", "creation-real", "darkness", "description", "ontology", "desc-not-ont",
          "assumptions", "epistemic-levels", "coherence", "local-coherence", "regional-coherence", "global-coherence",
          "knowing-coherence", "coherence-not-fidelity", "empirical-constraint", "not-proof", "analogy-vs-identity",
          "category", "connectivity", "boundary-validity", "propagation-cycle", "bidirectional", "three-coherences",
        "creaturely-access", "proof-senses", "equal-standards", "central-question",
        "warrant-proof", "evidential-symmetry", "cap-expr-orig", "descriptive-tiers", "evidential-audit", "absence-kinds", "fully-costed",
        "maturity-label", "truth-reality", "commitment-entrenchment", "inquiry-limits", "six-relations", "representation-direction",
        "equivalence-access", "representation-programme", "heavenly-referents", "spiritual-senses"}
PHYS = {"relation", "object-first", "interoperability", "t0-open", "reachable", "tcr-recursive", "causation", "substrate", "runtime", "mediation", "possibility", "admissibility", "tendency",
        "actualisation", "stochasticity", "constrained-stochasticity", "identity-invariant", "persistence",
        "information-loss", "memory-configuration", "difference", "equivalence", "provenance",
        "discriminability", "projection", "compatibility", "joint-process", "aggregation", "layered-stability",
        "recovery-kinds", "endogenous-carrier", "individual-continuity", "transmit", "carry", "substitutability", "receive",
        "tcr", "nested-tcr", "coordination", "local-global", "regularity", "mathematics", "time", "matter",
        "manifestation", "purpose-upstream", "non-agentic", "constraint-generative", "capability-domain", "closure",
        "suitability", "tcr-domains", "theatre", "tcr-modes", "b1-light", "manifestation-interface", "darkness-hidden-state"}


def main():
    intro = load_intro()
    req, dep, depth, trans, bc, reach, dom = metrics()
    interacting = {k: len(req[k]) + 1 for k in N}
    # load-bearing index components (reported separately; ranking uses rank-sum, not weights)
    ranks = {}
    for key, vals in (("trans", trans), ("bc", bc), ("depth", depth), ("reach", reach)):
        order = sorted(N, key=lambda k: -vals[k])
        for i, k in enumerate(order):
            ranks.setdefault(k, 0)
            ranks[k] += i
    ranked = sorted(N, key=lambda k: ranks[k])
    nodes = []
    for k, v in N.items():
        term, defi, cat, mat, diff, absn, decomp, lb, mis, ex = v
        nodes.append({
            "id": k, "term": term, "definition": defi, "epistemic_category": cat, "research_maturity": mat,
            "domain": dom[k], "prerequisites": sorted(req[k]), "dependents": sorted(dep[k]),
            "cross_domain_relations": sorted({b for a, t, b in EDGES if a == k and t in ("ANALOGOUS_TO", "NOT_IDENTICAL_TO")}
                                             | {a for a, t, b in EDGES if b == k and t in ("ANALOGOUS_TO", "NOT_IDENTICAL_TO")}),
            "evidence": sorted(b for a, t, b in EDGES if a == k and t == "EVIDENCED_BY"),
            "scripture_bounds": sorted(b for a, t, b in EDGES if a == k and t == "SCRIPTURALLY_BOUNDED_BY"),
            "intended_first_introduction": intro.get(k, {}).get("first"),
            "reactivation_points": intro.get(k, {}).get("reactivate", []),
            "example_needed": ex, "common_misunderstanding": mis, "conceptual_difficulty": diff,
            "abstraction_level": absn, "simultaneously_interacting_concepts": interacting[k],
            "decomposable": decomp, "context_load_hint": diff + absn + interacting[k],
            "load_bearing_declared": lb,
            "metrics": {"prerequisite_depth": depth[k], "transitive_dependents": trans[k],
                        "betweenness": round(bc[k], 4), "cross_domain_reach": reach[k],
                        "rank_sum": ranks[k], "rank": ranked.index(k) + 1},
        })
    graph = {"version": "2.0", "generated_by": "books/v2/tools/build_concept_graph.py",
             "edge_types": sorted({t for _, t, _ in EDGES}),
             "nodes": nodes,
             "evidence_nodes": [{"id": k, "label": v} for k, v in E.items()],
             "scripture_nodes": [{"id": k, "reference": v} for k, v in S.items()],
             "edges": [{"source": a, "type": t, "target": b} for a, t, b in EDGES]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "concept-graph.json").write_text(json.dumps(graph, indent=1, ensure_ascii=False) + "\n")

    # Mermaid: REQUIRES backbone (B --> A means B is needed for A) plus NOT_IDENTICAL guardrails
    lines = ["%% Generated by books/v2/tools/build_concept_graph.py — prerequisite backbone and guardrails",
             "flowchart TB"]
    for k, v in N.items():
        lines.append(f'  {k.replace("-", "_")}["{v[0]}"]')
    for a, t, b in EDGES:
        if a in N and b in N and t == R:
            lines.append(f"  {b.replace('-', '_')} --> {a.replace('-', '_')}")
        elif a in N and b in N and t == "NOT_IDENTICAL_TO":
            lines.append(f"  {a.replace('-', '_')} -. not identical .- {b.replace('-', '_')}")
    for dname, members in (("Method", METHOD), ("Physical ontology", PHYS),
                           ("Life, persons, theology", set(N) - METHOD - PHYS)):
        lines.append(f'  subgraph {dname.split(",")[0].replace(" ", "_")}["{dname}"]')
        lines.append("    " + " & ".join(m.replace("-", "_") for m in sorted(members)))
        lines.append("  end")
    (OUT / "concept-graph.mmd").write_text("\n".join(lines) + "\n")

    # Markdown
    md = ["# Concept graph — *Coherent Biblical Ontology*, second edition", "",
          "Generated by `books/v2/tools/build_concept_graph.py` (the single source of truth); machine-readable form in "
          "`concept-graph.json`, Mermaid in `concept-graph.mmd`.", "",
          f"{len(N)} reader concepts, {len(E)} evidence nodes, {len(S)} Scripture nodes, {len(EDGES)} typed edges.", "",
          "## Load-bearing analysis", "",
          "Ranked by **rank-sum** across four separately reported measures (no weighted scalar): transitive "
          "dependents (how much of the book rests on it), betweenness (how often it lies on the shortest path between "
          "other concepts, undirected over all edge types), prerequisite depth (how much must precede it), and "
          "cross-domain reach (method / physical / theology neighbours).", "",
          "| Rank | Concept | Transitive dependents | Betweenness | Prereq depth | Cross-domain reach | Declared load-bearing | Difficulty | Abstraction |",
          "|---:|---|---:|---:|---:|---:|---|---:|---:|"]
    for i, k in enumerate(ranked[:25], 1):
        v = N[k]
        md.append(f"| {i} | {v[0]} | {trans[k]} | {bc[k]:.3f} | {depth[k]} | {reach[k]} | {'yes' if v[7] else 'no'} | {v[4]} | {v[5]} |")
    md += ["", "## Inventory", ""]
    for dname, members in (("Method and epistemology", METHOD), ("Physical ontology", PHYS),
                           ("Life, persons and theology", set(N) - METHOD - PHYS)):
        md += [f"### {dname}", ""]
        for k in [x for x in N if x in members]:
            v = N[k]
            node = next(n for n in nodes if n["id"] == k)
            md += [f"**{v[0]}** (`{k}`) — {v[1]}", "",
                   f"- category: {v[2]}; maturity: {v[3]}; difficulty {v[4]}/5; abstraction {v[5]}/5; "
                   f"decomposable: {'yes' if v[6] else 'no'}; interacting concepts at introduction: {interacting[k]}",
                   f"- requires: {', '.join(sorted(req[k])) or '—'}; direct dependents: {', '.join(sorted(dep[k])) or '—'}",
                   f"- first introduction: {node['intended_first_introduction'] or 'tbd'}"
                   + (f"; reactivated: {', '.join(node['reactivation_points'])}" if node['reactivation_points'] else ""),
                   f"- example: {v[9]}; common misunderstanding: {v[8] or '—'}"]
            if node["evidence"] or node["scripture_bounds"]:
                md.append(f"- evidence: {', '.join(E[e] for e in node['evidence']) or '—'}; Scripture: "
                          f"{', '.join(S[s] for s in node['scripture_bounds']) or '—'}")
            md.append("")
    md += ["## Guardrail edges (NOT_IDENTICAL_TO)", ""]
    for a, t, b in EDGES:
        if t == "NOT_IDENTICAL_TO":
            md.append(f"- {N[a][0]} ≠ {N[b][0]}")
    md += ["", "## Structural analogies (ANALOGOUS_TO — form, not identity)", ""]
    for a, t, b in EDGES:
        if t == "ANALOGOUS_TO":
            md.append(f"- {N[a][0]} ∼ {N[b][0]}")
    (OUT / "concept-graph.md").write_text("\n".join(md) + "\n")

    # terms file for the readability script
    alias = {"tcr": ["T-C-R", "TCR", "Transmit, Carry, Receive"], "possibility": ["T0"], "actualisation": ["T1", "actualised"],
             "manifestation": ["T2"], "stochasticity": ["stochastic"], "admissibility": ["admissible"],
             "identity-invariant": ["invariant"], "substrate": ["Relational Substrate"],
             "global-coherence": ["globally coherent"], "regularity": ["effective determinism"],
             "bara-acts": ["creative acts", "B1", "B2", "B3"], "non-emergence": ["non-emergence principle"],
             "suitability": ["suitability", "anticipatorily suitable"], "capability-domain": ["capability domains"],
             "tcr-modes": ["propagation", "retention", "transduction"], "descriptive-tiers": ["descriptive tiers"], "cap-expr-orig": ["conditions of expression", "origination"]}
    terms = []
    for k, v in N.items():
        short = {"equivalence": "equivalence class", "provenance": "provenance", "projection": "projection",
                 "joint-process": "joint process", "compatibility": "compatible receiver",
                 "boundary-validity": "boundary validity", "propagation-cycle": "cycle consistency","tcr": "Transmit–Carry–Receive", "possibility": "constrained possibility", "actualisation": "actualisation",
                 "identity-invariant": "invariant", "substrate": "substrate", "constrained-stochasticity": "constrained stochastic",
                 "regularity": "regularity", "carry": "carrier", "transmit": "transmit", "receive": "reception",
                 "difference": "difference", "persistence": "persistence", "coordination": "coordination",
                 "global-coherence": "global coherence", "local-coherence": "local coherence",
                 "regional-coherence": "regional coherence", "admissibility": "admissibility", "tendency": "tendency",
                 "stochasticity": "stochasticity", "relation": "relation", "personhood": "personhood",
                 "corruption": "corruption", "alignment": "alignment", "restoration": "restoration",
                 "analogy-vs-identity": "structural analogy", "category": "category",
                 "true-logic": "true logic", "inferential-logic": "inferential logic", "coherence-factor": "coherence factor",
                 "opportunity": "opportunity", "succession": "succession", "cadence": "cadence",
                 "convergence": "independent relational convergence", "constraint-levels": "intrinsic constraint",
                 "anticipatory-coherence": "anticipatory coherence", "bara-acts": "creative act", "macro-agency": "macroscale integrated agency",
                 "non-emergence": "non-emergence", "capability-domain": "capability domain", "suitability": "suitable"}.get(k)
        if short:
            terms.append({"id": k, "term": short, "aliases": alias.get(k, []),
                          "requires": [p for p in sorted(req[k]) if p in {
                              "tcr", "possibility", "actualisation", "identity-invariant", "substrate",
                              "constrained-stochasticity", "regularity", "carry", "transmit", "receive", "difference",
                              "persistence", "coordination", "global-coherence", "local-coherence", "regional-coherence",
                              "admissibility", "tendency", "stochasticity", "relation", "personhood", "corruption",
                              "alignment", "restoration", "analogy-vs-identity", "category",
                              "true-logic", "inferential-logic", "coherence-factor", "opportunity", "succession", "cadence",
                              "convergence", "constraint-levels", "anticipatory-coherence", "bara-acts",
                              "macro-agency", "non-emergence", "capability-domain", "suitability"}]})
    (OUT / "terms-edition2.json").write_text(json.dumps({"terms": terms}, indent=1, ensure_ascii=False) + "\n")
    print("top load-bearing:", ", ".join(N[k][0] for k in ranked[:15]))


OUTPUTS = ("concept-graph.json", "concept-graph.mmd", "concept-graph.md", "terms-edition2.json")


def check():
    """Build into a scratch directory and compare. Writes nothing in the repository."""
    global OUT
    committed = OUT
    intro_map = committed / "chapter-map.json"
    with tempfile.TemporaryDirectory() as scratch:
        OUT = Path(scratch)
        if intro_map.exists():
            shutil.copy(intro_map, OUT)
        main()
        stale = [n for n in OUTPUTS if not (committed / n).exists() or (OUT / n).read_bytes() != (committed / n).read_bytes()]
    if stale:
        print(f"out of date: {', '.join(stale)}; run build_concept_graph.py", file=sys.stderr)
        return 1
    print("concept graph is current")
    return 0


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        sys.exit(check())
    main()
