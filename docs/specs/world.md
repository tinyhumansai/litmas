# The world

- **Status:** Accepted. Every row is defined. That does not make the map complete: see
  [What is still missing](#what-is-still-missing).

This is the map of the physical world that [`src/lib/`](../../src/lib) describes. It says what
exists, what each theory claims, where each theory stops working, and which deeper theory
takes over there. The map comes first: a program is added here before it is written.

## How to read it

Physics is not one set of rules. It is a set of theories, each good within a range. So each
row below is one program in the library, and has:

- **Things and state:** what exists at this level, and what you must know to describe it.
- **Laws:** what the program claims.
- **Holds when:** its range. "Always" means that no exception is known.
- **Deeper theory:** the program it should agree with inside that range. A dash means that
  the library has nothing deeper.
- **Status:** `defined` if the program holds everything in its row, `partial` if it exists
  but lacks some of it, and `planned` if it does not exist.

Each approximate theory has a theorem that builds on its deeper theory, where the library
has both. A test checks that the two programs are linked. Where a range can be computed, using a
law outside it is an error. [Shortcuts and ranges](ranges.md) lists those ranges, and the formulas
that were compared with raw physics.

Each section is a folder in `src/lib/`. Bring a program in by name alone, as in `use("gases")`.
Names are unique across the library.

Pass counts, indices and integer charges as numbers, for example `0` or `1`.
`False` and `True` express conditions, not counts, and are refused.

## Foundations

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `constants` | the exact SI constants, the gas and Faraday constants, gravity, and measured constants such as the fine-structure constant | how the constants fix one another | always | - | defined |
| `counting` | numbers of things | 0 and 1 are numbers, and `False` and `True` are not, though Python takes them for such | always; how large a number may be is for each program to say | - | defined |
| `probability` | outcomes and their chances | chances add to 1; independent chances multiply; mean and spread | always | - | defined |
| `errors` | readings, each off by a scatter of its own and an offset that all share | independent errors add as squares; repeating shrinks the scatter and not the offset; errors pass through a formula by its slope, refused where the slope bends over the spread; the best mean; readings that disagree | the spreads are known, and say how errors are spread, not how far off one can be | `probability` | defined |
| `calculus` | functions as series around a point | slopes and areas of any formula, with guaranteed bounds | smooth functions | - | defined |
| `columns` | many numbers at once, one for each place, with the steps that led to them | any formula of them, and how fast its result changes with each number that went in | rounded to 2^-160, with no bound kept, so for searches and estimates | `calculus` | defined |
| `simulation` | events picked by dice, and motion in small steps | fair dice; paths that follow any rule of change; means and how far luck moves them | estimates without a bound, so enough events and small enough steps | `oscillations` | defined |
| `matrices` | square tables of amplitudes | observables, unitary changes, eigenstates, and energy levels; a whole that remembers the order of its parts | a finite number of states | - | defined |
| `tensors` | tables of numbers with any number of indices | sums of products over shared indices, however they are grouped | entries stay below 2^7, and are rounded to 2^-56 | `matrices` | defined |
| `variation` | a state as a mixture of chosen functions | every state has at least the lowest energy (Ritz); a search for the lowest one, whose result is computed again with bounds, from every digit that was found | the functions are not too much alike | `matrices` | defined |
| `spacetime` | events, frames, and intervals | the interval is the same in every frame; time dilation, length contraction, and adding speeds | gravity is negligible | `curved_spacetime` | defined |

## Particles

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `particles` | quarks, leptons, force carriers, the Higgs boson, antiparticles, and common hadrons; mass, charge, spin, and lifetime | a hadron's charge and baryon number come from its quarks | always | - | defined |
| `interactions` | decays and collisions, as particles in and particles out | conservation of energy, momentum, charge, baryon number, and lepton number; a decay has two products or more, and they weigh less than what decays | always, as far as anyone has seen; each lepton family alone is not conserved by neutrinos | - | defined |
| `hadrons` | all 305 well established particles made of quarks, with masses and widths | charge, spin, and baryon number from quarks; the mass rules of Gell-Mann | well established particles only | `strong_force` | defined |
| `strong_force` | quarks and gluons in three colors | the algebra of color; the strength at each energy; counting colors; confinement as a string | two loops, so energies well above 1 GeV; the strength is solved between 0.01 and 1.5 and anything else is refused | - | defined |
| `weak_force` | left-handed particles, and how quarks mix | lifetimes of the muon and tau; the rare decay of the pion; a broken mirror; matter against antimatter | energies far below the mass of the W | `electroweak` | defined |
| `electroweak` | the W, Z, photon, and the Higgs field | masses from the Higgs field; widths of the W and Z; charges that cancel | tree level, with the largest corrections | - | defined |
| `neutrino_oscillation` | three kinds of neutrino and three masses | change on the way, in empty space and in the Sun | they move at nearly the speed of light, as every neutrino seen so far did | `weak_force` | defined |

## Quantum

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `superposition` | alternatives, each with a complex amplitude | amplitudes add when nothing records the alternative; the Born rule; chances add when something does | always | - | defined |
| `decoherence` | alternatives, and how much the surroundings know about which one happened | partial interference, from the overlap of what was recorded; stripes against knowledge of the path; a trembling phase; coherence dies at least half as fast as excitement | always for the rule of overlaps; the trembling phase follows the bell curve | `superposition` | defined |
| `mixed_states` | a system that is not fully known, as a matrix of chances and phases | what makes a matrix a state; what is left when a part is out of reach; entropy of a whole and its parts | a finite number of states, up to 16 | `superposition` | defined |
| `measurement` | a measurement, as a matrix for each result | the chance of each result and the state it leaves; uncertainty for any two observables; watched spins turn more slowly | a finite number of states, up to 16; it says what happens and not why | `mixed_states` | defined |
| `matter_waves` | a free particle with a momentum | de Broglie waves; amplitude along a path; the uncertainty principle | particles are not created or destroyed | `schrodinger` | defined |
| `wells` | a particle in a box, a flat well, a harmonic well, or a spike, or at a barrier | energy levels, and how many a well holds; tunnelling | much slower than light | `schrodinger` | defined |
| `schrodinger` | a wave function of any shape in any potential | the equation itself, checked point by point; flow of probability | much slower than light | `dirac` | defined |
| `perturbation` | states under a small disturbance | shifts of energy, linked levels that never cross, and bounds on the lowest level | the disturbance is small compared with the steps between levels | `schrodinger` | defined |
| `energy_slopes` | a level of H(x), its state, and the slope of H | the theorem of Hellmann and Feynman, for matrices, hydrogen, a swing, a box, and a proton of H2+ | no other level at its energy | `matrices` | defined |
| `time_evolution` | any finite number of states, and the matrix of their energy | the state at any time, with a proven bound on the error; averages change by commutators; leaking into a crowd of levels; two levels swept past each other | the energy does not change in time, or for two levels steadily; an error in the energy adds that error times the time | - | defined |
| `ladder_states` | a swing, or light of one color, counted in quanta | adding and taking away a quantum do not commute, and so place and momentum do not; steady and squeezed states; forces as slopes | a spring that pulls evenly; at most 100 quanta on average | `superposition` | defined |
| `geometric_phase` | a state led around a closed loop, and a charge that passes a hidden field | the phase of a loop (Berry); only the flux inside counts (Aharonov and Bohm) | the loop is slow compared with the gap between levels | `superposition` | defined |
| `open_systems` | a qubit and surroundings that nobody looks at | loss, blur, and noise; which changes can happen at all; the equation of Lindblad; the phase lasts at most twice as long as the energy | surroundings that forget at once, or that stand still | `measurement` | defined |
| `dirac` | an electron at any speed, with four amplitudes | the Dirac equation; spin, antiparticles, and g = 2 | the number of particles does not change | `quantum_electrodynamics` | defined |
| `quantum_electrodynamics` | electrons, positrons, and photons | the magnetism of the electron to twelve digits; Compton scattering and muon pairs from diagrams; the running strength of light | energies where the weak force does not matter | `electroweak` | defined |
| `spin` | spin-1/2 states, alone or in entangled pairs | measuring along an axis; the limit on local hidden variables (CHSH), and the quantum limit | always | `angular_momentum` | defined |
| `angular_momentum` | spins of any size, alone or added | the turning algebra; adding spins; selection by direction | always | - | defined |
| `magnetic_moments` | the magnetism of electrons, protons, neutrons, and nuclei | splitting in a field; resonance; turning of a spin | weak and steady fields | `quantum_electrodynamics` | defined |
| `identical_particles` | fermions and bosons; how many fill each state | exclusion; the Fermi-Dirac and Bose-Einstein distributions | the particles do not interact | `superposition` | defined |
| `scattering` | waves bent by a hard ball, a square well, or a screened charge | phase shifts by partial wave; the area 4 pi a^2 at low energy; the optical theorem; Born; Rutherford for two particles that differ; neutron-proton lengths | the wave is slow, the well is shallow, or the screen is wide, as each law says; two identical particles (Mott) are not covered and are refused | `schrodinger` | defined |
| `cold_atoms` | a trap or box of cold bosons, and the excitations of a superfluid | `critical_temperature` (ideal Bose gas in a trap), `trap_condensate_fraction`, `degenerate_gas_condenses`, `doppler_floor` (two-level atoms), `landau_criterion`, `quantized_whirls` | at least 10,000 atoms in a trap; at or below the counted transition temperature (`transition_temperature`, not the large-N `critical_temperature`), with at least 10,000 atoms, for the fraction; two-level atoms for the Doppler floor; whole turns for whirls | `identical_particles`, `lasers` | defined |
| `many_particles` | how many particles are in each one-particle state | adding and removing fermions and bosons; determinants; electrons written as qubits; two atoms that share a pair | any number of places, but every filling is written out | `identical_particles` | defined |
| `spin_chains` | spins in a ring, each linked to its neighbours | flips that travel as waves; the least energy of a ring in a field; the order that is lost where the field matches the link | rings of 3 to 7 spins for the least energy, and the gap of an endless chain; flips in a ring of any size | `angular_momentum` | defined |
| `path_integrals` | a particle that takes every way there is, with time cut into slices | the sum over every way as steps in time; Newton's path as the one where the phase stands still; the lowest energy of a well | one particle in one dimension, with a potential that does not depend on its speed | `wells` | defined |
| `quantum_light` | photons counted in each beam, and an atom alone with light | pairs that leave a mirror together; how often photons come together; an atom that trades a photon back and forth | mirrors and boxes that lose nothing | `many_particles` | defined |

## Quantum information

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `qubits` | any number of systems with two states, and circuits of gates that turn them | gates keep the chances; when two circuits do the same; measuring some of the qubits | up to 4096 outcomes with an amplitude, or 8 qubits as a matrix, and no noise | `spin` | defined |
| `physical_qubits` | particles, atoms, light, and circuits that have two levels of their own | levels from spin, charge, mass, and g; pulses as gates; links that make gates of two; the energy of a superconducting qubit | the wave is weak and fits one step only; the rest of the world is left out | `magnetic_moments` | defined |
| `entanglement` | qubits whose whole is known better than its parts | how much a part shares with the rest; a known whole as one qubit and the rest in matched pairs (Schmidt); when a noisy pair is entangled; one partner at a time | mixtures of two qubits, or any number if the whole is fully known | `mixed_states` | defined |
| `quantum_information` | states that are sent, hidden, or told apart | what can be copied; moving a state and its entanglement; two bits in one qubit; the best guess between two states; a key that shows who listened | always; the key is as safe as its proof by Shor and Preskill, which is quoted | `entanglement` | defined |
| `quantum_algorithms` | a circuit that asks a question about every outcome at once | finding a hidden sum, one among many, a phase, and the factors of 15; the Fourier circuit | gates without errors, and at most 12 qubits | `qubits` | defined |
| `stabilizers` | many qubits, by the products of Pauli matrices that are sure | gates and measurements as changes of a short table, which says the same as the full state | Hadamard gates, quarter turns, and controlled flips, but no eighth of a turn | `qubits` | defined |
| `error_correction` | one qubit that is spread over several | which errors a code can mend; codes of 5, 7, and 9 qubits; a small turn becomes a whole flip or none | the checks themselves are measured without errors | `stabilizers` | defined |
| `faulty_mending` | a line of qubits whose checks are read by faulty gates and measurements, again and again | the loss of a stored bit summed exactly over every fault, for 3, 5, and 7 qubits; the best decoder over all rounds against one that mends each round; the size a target loss asks for | bit flips on a line, not phases; at most 16 readings in all; the threshold, and the form that gives the size, are quoted | `error_correction` | defined |
| `nonlocality` | results of measurements far apart | the quantum limit for every state; plans made in advance fail even without averages; no message can be sent | always | `entanglement` | defined |

## Nuclei

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `isotopes` | nuclei, as protons, neutrons, and atomic mass | mass number; average atomic weight from abundance | always | `nuclides` | defined |
| `binding` | the energy that holds a nucleus together | mass defect; the semi-empirical mass formula; energy of fission and fusion | the formula suits nuclei of 40 nucleons and more, to 2% | `isotopes` | defined |
| `nuclear_force` | a neutron and a proton in a flat well, with the reach of the pion | the pion's reach, hbar / (m c); a well that binds the deuteron, and one that leaves two nucleons of opposite spin unbound; scattering length, effective range, and the binding energy they imply | slow nucleons in an s-wave; the range 2.1 fm and the depths were fitted, so the effective ranges are checks that are off by 2% and 15% | `schrodinger`, `scattering` | defined |
| `nuclear_matter` | protons and neutrons with the same density everywhere, from soft to stiff | energy and pressure from five numbers measured on nuclei; neutrons alone never hold together; the share of protons; sound is slower than light | slow nucleons; measured near the density of nuclei, and a guess far above it | `binding`, `identical_particles` | defined |
| `fission` | heavy nuclei that a neutron splits | the parts, and the energy at once and later; how many neutrons come out, and when; how likely nuclei of a reactor are to catch, split, or bounce one; the chance that a chain dies out | slow neutrons for the chances to hit; a few common ways to split | `binding` | defined |
| `nuclides` | all 3340 known kinds of nuclei, with mass, half-life, spin, and decays | spins of paired nuclei; which elements have a stable form | as measured up to 2020 | - | defined |
| `shell_model` | protons and neutrons on levels of their own | the magic numbers; spin and parity of a nucleus | one nucleon outside a closed or nearly closed shell | `wells` | defined |
| `decay` | unstable nuclei and particles, with a half-life | exponential decay; alpha, beta, positron, capture, and double beta decay; energy released; chains | there are many nuclei, or the answer is a chance | `interactions` | defined |
| `alpha_tunnelling` | an alpha particle behind a wall of charge | half-life from the energy | heavy nuclei, to a factor of about 100 | `wells` | defined |
| `beta_spectrum` | an electron and a neutrino that share energy | the shape of the spectrum; the lifetime of the neutron | allowed decays, with slow-electron corrections | `weak_force` | defined |
| `gamma_decay` | excited nuclei that give out light | which waves are allowed; rates for each kind; recoil | one nucleon moves; real rates can differ greatly | `light` | defined |
| `nuclear_reactions` | nuclei that collide | thresholds; fusion through the barrier; chain reactions | energies near the Gamow peak | `alpha_tunnelling` | defined |

## Atoms

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `hydrogen` | one electron around a nucleus, with quantum numbers n, l, and m | energy levels; the Rydberg formula; allowed transitions | one electron and at most 13 protons, ignoring fine structure | `schrodinger` | defined |
| `fine_structure` | the small splittings of hydrogen | spin and orbit; the Lamb shift; the 21 cm line; splitting in a field | light atoms with one electron | `dirac` | defined |
| `shells` | the electron configuration of each element | exclusion; filling order; Hund's rule | neutral atoms in their lowest state, with listed exceptions | `identical_particles`, `many_electrons` | defined |
| `periodic_trends` | ionization energy, electronegativity, and radius | trends along periods and groups | as a tendency, with exceptions | `shells`, `many_electrons` | defined |
| `two_electrons` | helium and the hydride ion, with the distance between the two electrons | the energy from above, to a part in 100,000 for helium | a still nucleus, and electrons much slower than light | `identical_particles` | defined |
| `far_atoms` | two or three hydrogen atoms far apart | the constant of the pull C / R^6 between two exact fractions, 0.0002% apart; how easily hydrogen leans, 9/2 exactly; the constant of three atoms | the clouds do not touch, and light crosses the gap faster than the electrons sway, so up to some hundred Bohr radii; the next term is 10% at 14 | `hydrogen` | defined |
| `many_electrons` | an orbital for each electron of an atom or ion, up to calcium, and of chromium and copper | the best energy with one orbital each (Hartree and Fock); ionization energies; Hund's rule; why 4s fills before 3d | electrons dodge each other only on average, which leaves out about 1 eV for each pair; light atoms, as electrons are slow | `schrodinger` | defined |

## Chemistry

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `matter` | moles, molar mass, and particles | definite proportions | the isotope mix is the usual one | `isotopes` | defined |
| `conservation` | reactions | conservation of atoms, charge, and mass | chemical reactions; nuclear ones change atoms | `interactions` | defined |
| `molecules` | atoms joined by bonds, with lone pairs | valence and the octet rule; shape from electron pairs; energy from bonds | main-group elements; energies from 67 average bonds, whose totals are up to 17% off in the 28 small molecules compared | `shells`, `isotopes`, `molecular_orbitals` | defined |
| `gaussian_orbitals` | functions on several nuclei, and clouds of charge | every integral for s, p, d, and f functions, with one bound on the error; blocks of pushes that Schwarz puts under a chosen size can be left out, and the bound on any sum counts them one by one | s, p, d, and f functions; leaving out pushes pays more the larger and the more spread the molecule is (naphthalene took 31 seconds instead of 56, with 1e-8 hartrees, and benzene 6 instead of 7), and the bound of a coupled-clusters energy grows far more than that of orbitals alone | `variation` | defined |
| `molecular_orbitals` | molecules of H, He, Li, C, N, and O, as nuclei in places and electrons in shared orbitals | energy, shape, charges, dipole, and magnetism from nothing but the nuclei and electrons | electrons dodge each other only on average, so shapes are good and bonds too weak; nuclei stand still | `many_electrons`, `electron_correlation` | defined |
| `electron_correlation` | electrons of a molecule in a mixture of thousands of arrangements | the energy from above, and an estimate of what is left out; most of the bond energy of nitrogen and water; molecules that come apart into atoms; singlet oxygen | small molecules of H, C, N, and O with the inner electrons in pairs; bonds still come out up to 15% too weak | `covalent_bonds` | defined |
| `coupled_clusters` | pairs of electrons that dodge each other, several at once | energies of larger molecules such as benzene, with three electrons at once added approximately; far molecules add up | all electrons in pairs, and one arrangement is a fair start, so not for molecules pulled apart; the energy is not a bound | `electron_correlation` | defined |
| `dodging_pairs` | pairs of electrons that dodge each other, each blind to the others | a quick estimate of what electrons gain by dodging, and what many orbitals add to a careful one in few | all electrons in pairs, at rest; alone it finds about 3/4 of the gain in H2; the energy is not a bound | `coupled_clusters` | defined |
| `molecular_grids` | points all over a molecule, each standing for some space | integrals over space as sums over points; mirrors that save points | estimates without a bound, checked where a formula is known: overlaps to 0.001 | `gaussian_orbitals` | defined |
| `density_functionals` | molecules as the density of their electrons, with three rules for its energy | energies, bonds, charges, and dipoles at the price of orbitals alone; a density gives its field away; limits that any exact rule has | the rules are guesses, so the energy is not a bound; bonds at rest, and oxygen comes out 22% too strong; no weak attraction between molecules, which `cloud_attraction` adds; points cost 0.0001 hartrees, and 0.0007 in naphthalene | `electron_correlation` | defined |
| `cloud_attraction` | atoms in molecules, with the share of the density that is theirs, and two molecules side by side | how hard each atom pulls, from its size in the molecule (Tkatchenko and Scheffler); pairs such as hydrogen and methane that hold together only by it | H, C, N, and O, with two of the rules of `density_functionals`; the constant of a molecule is up to 35% too high, and a pair of methanes holds 1.8 times too well, though it is one of the 22 pairs that the method was fitted to; atoms sway one by one, so not for large molecules whose electrons move freely; an estimate, not a bound | `density_functionals`, `weak_attractions` | defined |
| `reaction_heats` | molecules of H, C, N, and O whose shapes were measured, before and after a reaction | the heat of a reaction at absolute zero, from nuclei and electrons, and the measured swings of cold molecules | H2, N2, CO, CO2, H2O, NH3, and CH4, as gases; 4 to 14 kJ/mol off in five reactions, and the bound on a heat does not include that | `dodging_pairs` | defined |
| `moving_nuclei` | nuclei that their electrons push around, moment by moment | none of its own: a bond is the length where nothing pushes, and it swings; heavy isotopes swing slower | H, He, Li, C, N, and O; lengths good to 6%, and swings 10 to 35% too fast, or lengths to 2% and swings up to 4% too slow for H, C, N, and O with electrons that dodge each other; nuclei move without quantum mechanics | `electron_correlation` | defined |
| `bond_angles` | a central atom and two to four nuclei that their electrons push until they rest | none of its own for the raw physics; groups of electrons spread evenly, with a cosine of -1 / (groups - 1) | C, N, or O in the centre and a charge of 0 or 1; angles settle to 0.3 degrees; the formula is good to 10%, and is refused where lone pairs are crowded; nuclei stand still at the end | `molecular_orbitals` | defined |
| `molecule_vibrations` | a central atom and two to four nuclei that swing around their rest | none of its own for the raw physics; any small motion is a sum of steady swings | small swings of molecules with all electrons in pairs; water is 8 to 32% too fast, or within 6% with more orbitals and electrons that dodge, in one run that no check repeats; nuclei move without quantum mechanics | `bond_angles`, `coupled_clusters` | defined |
| `normal_modes` | molecules of any shape, with nuclei that their electrons push, and the turns and mirrors that carry them onto each other | none of its own for the raw physics; any small motion is a sum of steady swings; slides and turns of the whole cost nothing, so N nuclei have 3N - 6 swings, or 3N - 5 if straight; each swing has a symmetry | small swings of molecules with all electrons in pairs, in their axes (a plank, or one axis along z), and at rest to 0.0005 hartrees per Bohr radius; with few orbitals hydrogen cyanide, acetylene, formaldehyde, and ethylene swing 10 to 28% too fast, and the bends of the two straight ones 34 to 55%; the bound on each eigenvalue is on the table found by nudges of 0.02 and not on nature's; nuclei move without quantum mechanics | `molecule_vibrations`, `molecular_orbitals` | defined |
| `covalent_bonds` | two protons with one or two electrons | a proof that they bind; the length, stiffness, and depth of the bond in hydrogen; why spins must be opposite | nuclei stand still, and electrons are slow | `schrodinger` | defined |
| `conjugation` | electrons that step along a chain or around a ring of atoms | levels of chains, rings, and any other links; the 4 k + 2 rule; bond orders | flat molecules with alternating bonds; the order of levels and not their energies | `molecular_orbitals` | defined |
| `flat_molecules` | flat molecules as atoms and links, all shapes at once | bounds on how many levels lie above 1, between -1 and 1, or at zero, from the number of links or double bonds | one piece, and for four of the six at most three links for each atom; theorems about the model of `conjugation`, and as rough as that about real molecules | `conjugation` | defined |
| `acids` | acids, bases, and water; concentrations | pH; the ionization of water; buffers | dilute solutions | `equilibrium` | defined |
| `titrations` | an acid with one to three protons, or several acids in one flask, a strong acid or base added, and salts in water | the charge balance with the balances of mass, of each proton, and of water, solved as an enclosure of H+; titration curves and their equivalence points; the pH of phosphate and carbonate buffers; the one charge balance of a mixture of acids; activity coefficients by the extended law of Debye and Hueckel and by Davies | 25 C; ions of single charge up to 0.1 mol/kg (extended) or 0.2 mol/kg (Davies); H+ from pH -1 to 15; no complexes or ion pairs (those are in `ion_pairs`); neutral molecules have activity 1 | `acids`, `solutions` | defined |
| `ion_pairs` | magnesium sulfate in water, sodium alkyl sulfates in water, and the water dimer | Bjerrum's distance and integral for the constant of an ion pair, with a bound; the share of ions that pair and the coefficient of the whole salt, by Davies' law on the free ions; the critical micelle concentration of sodium alkyl sulfates (Klevens) and the tension above it; two dipoles for a hydrogen bond | 25 C; charge two on both ions and 0.25 to 0.5 mol/kg of salt, held for MgSO4 only, two measured coefficients; the contact distance is fitted to the measured constant, not predicted; chains of 8 to 14 carbon atoms, even, with no salt added; the tension is one preprint's plateau; the dimer is electrostatics only, without repulsion, induction, dispersion, or zero-point energy | `titrations`, `solutions`, `surfaces`, `weak_attractions`, `calculus` | defined |
| `kinetics` | reactions with a rate | rate laws; half-life; the Arrhenius equation | the mechanism does not change with temperature | `statistical_mechanics` | defined |
| `equilibrium` | reversible reactions and concentrations | the reaction quotient; mass action | dilute mixtures | `thermodynamics` | defined |
| `electrochemistry` | electrodes, cells, and charge passed | Faraday's law of electrolysis; cell energy; the Nernst equation | no side reactions | `thermodynamics` | defined |
| `swaying_together` | any number of atoms, each one charge on a spring, that pull on each other as dipoles do | the energy of all swings at once from the eigenvalues of a 3N by 3N matrix (Tkatchenko and others), each with a bound that is certain; to second order London's pairs, to third Axilrod and Teller's triples, held against the series of Willby and others; the many-body part of argon in a line, a triangle, a needle and a plane | the atoms do not touch: pairs and triples hold to 4% where no atom is coupled by more than 1/4, and the matrix has no spring left below 2.8 Bohr radii for argon; one frequency for each atom, no overlap or exchange, no light delay; argon only, from a calculation of its pair (Lang and others), and no published number of the many-body energy was read, only the signs of Gatica and others | `weak_attractions`, `far_atoms`, `matrices` | defined |
| `weak_attractions` | two dipoles, a dipole and an atom, two or three atoms, and a pair of argon atoms | Keesom, Debye, and London pulls (1/r^6); the energy of three atoms that no two have (Axilrod and Teller); Lennard-Jones; boiling points of H2O, H2S, H2Se, H2Te | dipoles more than 20 lengths apart with a leading term u1.u2 - 3 u1z u2z of at least a half; pull small against heat, at a distance and temperature above zero; atoms far enough that the 1/r^6 series holds, and for three atoms, a next term at most 1/25 of the first | `electrostatics`, `far_atoms` | defined |
| `solutions` | solutes and solvents; concentrations, pressures, ionic strength | Raoult; Henry; solubility product; common ion; Debye-Hueckel; freezing and boiling constants; osmotic pressure; light that gets through (Beer and Lambert), by how much is dissolved | dilute: under 2% of molecules; ions of charge product 2 or less, charge product times ionic strength at most 0.006 mol/kg; solubility product: concentrations within a fifth of activities by Debye-Hueckel (silver chloride: ionic strength under 0.006 mol/L, less for charges above one); common ion: within a tenth (silver chloride: under 0.0017 mol/L) | `equilibrium` | defined |
| `oxidation` | oxidation numbers of drawn molecules, half-reactions, and a table of standard potentials | oxidation numbers from electronegativity, summing to the charge; electrons lost equal electrons gained; half-reactions add up; a metal dissolves in an acid if the cell energy falls; Gibbs energies add along a chain (Latimer); disproportionation | the molecule is drawn and no bond is a close call in electronegativity; a metal dissolves: the first couple is a metal and its ion, the second takes up hydrogen ions; steps make the whole couple; acid at standard concentrations, energy only | `periodic_trends`, `electrochemistry` | defined |
| `barriers` | a barrier crossed, a bond with a light or heavy hydrogen, steps in a row, and molecules that must meet | Eyring rate; Arrhenius energy is enthalpy plus RT; isotope ceiling from zero-point energy; steady state; slowest step; diffusion limit | the barrier is over 10 RT; the charges do not pull (the factor of 3 of the diffusion limit is read off its two measured cases); the isotope ceiling needs the wavenumbers of the bond in its molecule (methyl C-H 2960 cm^-1 gives 6.7 at 298 K, the diatomic CH 6.25); one step is 50 times slower; the intermediate is short-lived | `kinetics`, `statistical_mechanics` | defined |
| `catalysts` | catalysts, enzymes, and surfaces with gas on them | a catalyst keeps the balance and the equilibrium; Michaelis and Menten; Langmuir; the swings of the Brusselator; the meeting limit of enzymes | the enzyme is under 1/1000 of substrate plus Km and uses under 0.4% of the substrate while the rate is read (Michaelis and Menten); the first gas has half of the landings, a limit of the dice and not of Langmuir's law (Langmuir dice); A from 1/2 to 2 and B from 10% to 20% above 1 + A^2, as compared (Brusselator, a toy model); the meeting limit is not asked of two charged molecules | `kinetics` | defined |
| `molecular_spectra` | diatomic molecules: turn (J), swing (v), isotopes, protons in a magnet | rotor lines, branches with a missing middle line, selection rules, Raman shifts, strongest line, isotope scaling, Morse break, chemical shift | strongest line: kT from 10 to 2000 hcB; rotor lines: the next term is under a millionth of the line, J up to 12 for CO | `angular_momentum` | defined |
| `heat_and_pressure` | gases N2, H2, and NH3 with Shomate fits of heat capacity; a reaction of gases, a temperature, a total pressure; a gas with a Helmholtz energy | Kirchhoff's law; the Gibbs-Helmholtz and van 't Hoff equations; the constant carried from 298 K and held against measured Haber constants; Le Chatelier for pressure (Kx from K); Helmholtz energy, Maxwell's relations, and Joule's law of energy and volume for ideal and van der Waals gases; the third law for a Debye solid | fits 298 to 1400 K (nitrogen 100 K, hydrogen to 2500 K); fixed heat: heat capacity change times the span under a tenth of the heat; ideal mixtures: total pressure at most 100 bar, and at 300 atm the measured NH3 fraction is 10 to 12% above the central prediction and out of reach of its error budget | `thermodynamics`, `equilibrium` | defined |
| `ionic_crystals` | a salt as a crystal of point ions | Madelung sum for rock salt; Born-Lande energy; Born-Haber cycle by Hess's law; radius-ratio rule | Born-Lande: the bond is mostly ionic (electronegativity difference above 1.7) and the Born exponent is from 5 to 12 | `thermodynamics` | defined |
| `metal_complexes` | a metal ion with point-charge ligands (octahedral or tetrahedral), its d electrons | splitting of the d orbitals (10 Dq, tetrahedral -4/9 of octahedral); high and low spin by gap against pairing energy; spin-only moment sqrt(n(n+2)); 18-electron count | point charges with the d electron inside the ligands, a ligand charge above zero and mean r^2 squared under mean r^4; spin from 4 to 7 d electrons, octahedral, with a gap not within 10% of the pairing energy; spin-only where t2g is empty, half or full; 18 electrons with pi-acid ligands only, a tendency, for Ca to Zn, Sr to Cd and Hf to Hg | `magnetic_moments` | defined |
| `reaction_kinds` | molecules, the atoms that take part, and the electrons that move | substitution that flips the hand; elimination; addition to C=C and to C=O; steps add up; the alkene with more carbons around it wins (Zaitsev) | one step at a time; Zaitsev only for open-chain bromides with single bonds and a base that is not crowded; says what is possible, and not how much forms | `kinetics` | defined |
| `carbon_acids` | acids with measured pKa, proton transfers as arrows, groups on benzene rings | proton_transfer, lowest_pka_leaves, hammett | one solvent; hydrogens clearly apart; meta or mild para groups in water | `acids` | defined |
| `carbon_cations` | carbocations, alkenes, alkyl halides, hydride shifts | cation steadiness by carbons, Markovnikov by cation energy, the two roads of substitution, the hydride shift | gas-phase energies listed, where those of primary cations are thresholds and not minima; rates for ethyl and isopropyl | - | defined |
| `closing_rings` | Diels-Alder and ring-closing arrows; rings of overlapping p orbitals; heat and rates of butadiene + ethylene | huckel_and_mobius, light_swaps_the_rule, suprafacial_cycloaddition, electrocyclic_closing, a_rate_carries_to_another_temperature | a ring of 3 or more atoms with an even number of electrons, no more than the atoms; chains of 4 to 16 atoms; pi systems that add up to 16 atoms; a step that keeps its route | `conjugation` | defined |
| `radical_chains` | halogen atoms, alkyl radicals, alkanes, halogen molecules; steady radical amounts | `heat_of_a_step`, `a_step_climbs_at_least_its_heat`, `share_follows_count_times_reactivity`; `chain_product` (reduction) | shares of 10% or more, hydrogens taken within 20 K of where the reactivities were set; chains of 10 or more, settled for 60 lifetimes, under 1% used, radicals ending in pairs | `barriers` | defined |
| `competing_products` | one start with two ways out, products that can go back or not, and two forms that swap | ratio of products from the barrier gap (kinetic) or the energy gap (thermodynamic); Curtin and Hammett; error in energy to error in ratio | few products have turned back; or the time is twenty lives of the slowest way; or each form swaps out 100 times as fast as it reacts; temperature above zero | `barriers`, `conjugation` | defined |

## Biochemistry

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `metabolites` | glucose, the sugar phosphates and acids of glycolysis, pyruvate, lactate, ATP, ADP, phosphate, NAD+, and NADH, each drawn as the ion that textbooks write near pH 7 | each is PubChem's molecule less the protons of its charge; NADH is NAD+ with a hydride | one charged form for each, not the mixture of forms in a cell | - | defined |
| `pathways` | reactions in a row, and the one reaction they add up to; glycolysis, and lactate from pyruvate | each step keeps its atoms and charge; the net reaction is the sum of the steps, as textbooks write it; glycolysis makes 2 ATP and 2 NADH; glucose burns with 6 O2 | the steps are the ones listed; nothing about rates, enzymes, or other routes in a cell | `conservation` | defined |
| `bioenergetics` | ATP, and the Gibbs energy of reactions and pathways | a reaction goes forwards only if its Gibbs energy falls; splitting ATP falls, more at 1 mM; mass action; glycolysis runs after making 2 ATP, and frees under a tenth of what burning glucose does | eQuilibrator's estimates at pH 7.5, pMg 3, ionic strength 0.25 M, and 298.15 K, at the concentrations given | `thermodynamics` | defined |

## Genetics

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `nucleic_acids` | the four nucleotides of DNA, drawn; strands and their partners | a strand is its nucleotides less a water for each bond; A pairs with T by 2 hydrogen bonds and G with C by 3; Chargaff's rule for a double strand | neutral molecules, not the ions of a strand in water | - | defined |
| `dna_melting` | two strands that match base for base, and their concentration | the nearest-neighbour model of SantaLucia: H and S summed over each two pairs in a row, and the melting temperature from them | 1 M NaCl; no mismatch, folding, or magnesium; within 1 K of four duplexes of 8 pairs, 3.8 K off for GTAGCTAC | `nucleic_acids` | defined |
| `genetic_code` | genes as codons; NCBI's standard and vertebrate mitochondrial tables | 64 codons for 20 amino acids and stop; a gene spells its protein; RefSeq's insulin and haemoglobin genes spell UniProt's proteins | the coding sequence, after splicing; no rare 21st or 22nd amino acid; nothing done to the protein afterwards | - | defined |
| `amino_acids` | the 20 amino acids, drawn; proteins as chains of them | a protein is its amino acids less a water for each bond; its mass from its formula; ubiquitin weighs what its sequence says | the chain the gene spells, with no bonds between cysteines or groups added | - | defined |
| `mutations` | a change of one base in a gene | synonymous, missense, nonsense, or stop lost, from the code alone, named in HGVS, and a changed start as p.Met1?; transitions and transversions; HBB c.20A>T is p.Glu7Val | what changes in the protein, not what that does to a body | `genetic_code` | defined |
| `variants` | five variants of the human genome, each with its place on GRCh37 and GRCh38, its two bases, and a measured effect with its source; a person's genotypes | how many copies a person carries; each listed change of an amino acid follows from its RefSeq codon | the file is on a listed reference genome and reads two listed bases; what was measured on a molecule, never on health ([ADR 51](../adr/0051-describe-the-chemistry-of-life.md)) | `mutations` | defined |

## Matter in bulk

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `gases` | pressure, volume, amount, and temperature | the ideal gas law, Boyle, Charles, and Dalton; gases that react in small whole volumes (Gay-Lussac); the van der Waals correction | low pressure and high temperature | `statistical_mechanics` | defined |
| `colliding_molecules` | equal hard balls in a box, each with a place and a velocity | none of its own: they fly, collide, and bounce off the walls, and pressure comes out | molecules do not attract each other, and keep their shape | `mechanics` | defined |
| `thermodynamics` | heat, work, energy, and entropy | the first and second laws; Gibbs energy; Hess's law; the Carnot limit | there are many particles | `statistical_mechanics` | defined |
| `statistical_mechanics` | energy levels and how likely each is | the Boltzmann distribution; entropy from counting; molecular speeds; blackbody radiation | thermal equilibrium | `identical_particles` | defined |
| `superconductivity` | electrons in pairs that share one state | the gap against the critical temperature; fields stay outside; steps of flux; junctions | weak attraction between electrons; lead and mercury are refused | `superposition` | defined |
| `phases` | solid, liquid, gas, and the lines between them | latent heat; Clausius-Clapeyron | a vapour near its boiling point, acting as an ideal gas | `thermodynamics` | defined |
| `solids` | crystals, elastic bodies, and band gaps | density from the unit cell; Bragg's law; Hooke's law; heat capacity | small strains; the heat capacity is for warm solids | `identical_particles` | defined |
| `electron_gas` | electrons with the same density everywhere, with spins in pairs or not | the energy of motion and of exchange, exactly; that of electrons that dodge each other, from a fit to simulations; why simple metals are no magnets | a smooth background in place of nuclei; up to 100 Bohr radii for each electron, where they settle into a crystal | `identical_particles` | defined |
| `fluids` | pressure, density, speed, and viscosity | hydrostatics; a push passed on through a closed fluid (Pascal); buoyancy; continuity; Bernoulli; the Reynolds number | steady flow, with no friction for Bernoulli | `viscous_flow` | defined |
| `blast_waves` | a ball of hot gas that grows into still air | the radius grows as time to the power 2/5; the energy from radius and time; the flow inside, checked against the equations of a moving gas | far more air swept up than the bomb or star weighed, far more pressure than outside, and no light lost | `mechanics` | defined |
| `moving_gas` | an explosion as shells of gas that push each other | the second law of Newton for each shell, and heat from work; a front that forms by itself | round explosions; no light lost; an error from the width of the shells | `mechanics` | defined |
| `diffusion` | small grains in a liquid, kicked by its molecules | the spread from temperature and friction (Einstein); the diffusion equation; blind steps | times far longer than a grain remembers a push; grains on their own | `statistical_mechanics` | defined |
| `polymers` | long chains of units, as walks of bonds; rubber as a net of such chains; chains that grow by joining | the size N b^2 of a freely-jointed chain, held against every lattice walk; the freely-rotating chain, and the measured ratio of polyethylene; self-avoiding walks counted on a sheet, and Flory's exponent 3/(d+2); the pull of a stretched chain (entropy), G = n k T, and a stress of a stretched rubber; Carothers' length 1/(1 - p) and Flory's most probable lengths | one kind of chain: no branches, rings, or two kinds of unit; the pull of a chain checked on a line, to a quarter of its length; Flory's exponent is exact in 1, 2, and 4 dimensions and 2% high in 3; rubber under a stretch that leaves its strands slack, with no entanglements (natural rubber is 6.7% stiffer than the count of joins gives); Carothers for units with two ends and no rings | `statistical_mechanics` | defined |
| `glasses` | supercooled liquids with a fitted viscosity (Arrhenius or Vogel-Fulcher-Tammann) and a range; the excess entropy of a liquid over its crystal; a glass as a spring and a dashpot | Arrhenius and VFT viscosity, each only over the range fitted; Angell's fragility; the glass transition at 10^12 Pa s and how it moves with the cooling rate (Moynihan); the Kauzmann temperature of o-terphenyl from its heat capacity, under its glass transition; Maxwell's time eta / G and the cathedral-glass myth; viscosity from a falling ball | a fit is for one liquid and the viscosities it was made on, the fits are empirical and nobody has derived them, and the room-temperature viscosity of glass is an extrapolation | `thermodynamics`, `viscous_flow` | defined |
| `flowing_fluid` | a flat sheet of fluid in square cells, in a world with a clock, with walls or without | none of its own: each cell follows Navier and Stokes; whirls that fade, flow between plates, and a box under a sliding lid come out | slower than sound, the same at every depth, so without real turbulence; no whirl smaller than a few cells | `viscous_flow` | defined |
| `crowd_correlations` | a crowd of particles on a line that pull on each other in pairs | the BBGKY equation for one and two particles; what is lost when correlations are dropped | the extra particle is not correlated with the rest; a short step | `interacting_bodies` | defined |
| `viscous_flow` | pressure and velocity at each point of a fluid with friction | the equations of Navier and Stokes, checked against known flows; pipes; creeping drag, and how air slips past tiny drops | the fluid is not squeezed; exact flows are few | `mechanics` | defined |
| `uneven_flow` | a small ball in slow, uneven flow; its speed and its spin | Faxén's force and torque, from the flows of Stokes; a free ball in a pipe lags the water | creeping flow, no wall near the ball | `viscous_flow` | defined |
| `heat_flow` | slabs, rods, and layers with a temperature; warm bodies; a fluid layer | Fourier; the heat equation; layers in a row; Newton cooling; linear expansion; Wiedemann-Franz (a check); Kirchhoff; Rayleigh onset 1708 | the slab is thick, the body is within a sixtieth of its surroundings' temperature, the change is under 30 K, the layer is wide and between rigid plates | `thermodynamics` | defined |
| `convection` | a layer warmed from below; a body in a flow; a boiling pool | the least Rayleigh number of a layer between free surfaces, 27 pi^4 / 4, proved to be the least; a bound on it for rigid plates; a Nusselt number for a smooth plate (Pohlhausen); Newton cooling with that coefficient; Nukiyama's regimes; Zuber's largest heat flux | the plate is smooth and laminar (Reynolds number under 500,000, Prandtl at least 0.6); the surface is over ten capillary lengths wide; the body has a Biot number of at most 1/10 | `heat_flow`, `phases`, `surfaces` | defined |
| `surfaces` | the surface of a liquid, as energy per area; drops, bubbles, tubes, and jets | surface tension as energy per area; Young and Laplace; Jurin; the capillary length; Plateau and Rayleigh; Kelvin | drops over 1 nm; tubes under two ninths of the capillary length, with liquids that wet at up to 60 degrees; small ripples that are not near the neutral wavelength; vapour over radii of at least 9 nm | - | defined |
| `magnetic_materials` | spins and electron orbits in matter, and the field they add | Curie's law; the Brillouin function; Curie-Weiss; Langevin diamagnetism; B = mu0 (H + M) | weak field and warm for Curie (the level sum is compared from g mu_B S B = 1e-5 k T; the Brillouin series covers below); from 3/2 of the Weiss temperature up for Curie-Weiss; no net angular momentum for Langevin | `statistical_mechanics` | defined |
| `lined_up_spins` | spins of +1 or -1 on a chain or a square sheet, with a coupling J | the exact chain; counting a 4 by 4 sheet; Onsager's critical point; Yang's order; mean field and why it is off | a chain: always; a sheet: order colder than Tc, the energy checked to u of 1/3 and the order (dice) to u of 3/10; mean field: zJ above kT | `statistical_mechanics` | defined |
| `alloys` | two metals melted together: a regular solution, an ideal lens, a simple eutectic, and the size of atoms | the miscibility gap below T_c = Omega / 2R, proved for every Omega and T (curvature, spinodal, the flat common tangent of a symmetric mixing energy), with the binodal found with a bound; the lever rule proved from the balance of mass; the lens of copper and nickel from two melting points and two heats of fusion, held against the quoted melting ranges of two cupronickels; the eutectic of bismuth and cadmium, and of lead and tin, from the lowering of a freezing point on each side; Hume-Rothery's 15% rule of size, checked on 6 pairs; mean field held against a counted 4 by 4 sheet, and its T_c held against Onsager's | regular solution: Omega a single number, and the binodal for T from 1/14 of T_c up to T_c; lens: both phases ideal, the two metals mix in every proportion, and T between their melting points; eutectic: ideal liquid and pure solids (bismuth and cadmium: 11 K off; lead and tin: 100 K off, as tin dissolves in solid lead); the counted sheet is within 1/16 from 1.01 times mean field's own T_c up, below which mean field is off by 11% and more; the rule of size is necessary and not sufficient (silver and copper are inside it and do not mix), for the 5 metals with a radius listed | `phases`, `thermodynamics`, `lined_up_spins` | defined |
| `order_in_three_dimensions` | spins of +1 or -1 on a cube; its critical coupling and exponents; fluids that share them | two proved walls on K_c (Fisher's walks, 0.2027; the sheet's 0.4407); the high-temperature series of the susceptibility, counted from small boxes to v^7 and equal to the published terms; the ratio estimate of K_c against Monte Carlo; exponents from the conformal bootstrap against Monte Carlo, xenon, SF6 and CO2, and two lattices | nearest-neighbour spins on a simple cubic lattice; K_c is bracketed and estimated, not found exactly; the exponents are quoted, and the fluid values are one fit of 1976 with an assumed bound | `lined_up_spins` | defined |
| `remembering_magnets` | a single-domain grain with one easy axis in a field at an angle; a Bloch wall; a sphere that may split into domains | the switching field H_K / (cos^(2/3) + sin^(2/3))^(3/2) and the astroid; a field swept down and up in a world with a clock, so that the state depends on history; wall width pi sqrt(A/K) and energy 4 sqrt(AK); the single-domain radius 9 gamma / (mu0 Ms^2); why a real coercive field is far below H_K (Brown's paradox) | grain: spins turn together, one easy axis, no heat, a field from the easy axis to the hard one, the sweep checked from 0 to 88.2 degrees; wall: one easy axis, not iron, whose measured wall is 5 times the formula; size: an order of magnitude | `magnetic_materials`, `magnetic_moments` | defined |
| `opposite_spins` | spins whose neighbours prefer the other way (antiferromagnets), and free electrons in a metal | mean-field Neel point and Curie-Weiss with a plus sign, held against a counted 4 by 4 sheet; the Neel point of a sheet from Onsager, and why theta exceeds T_N (MnO, MnF2); Pauli paramagnetism and Landau diamagnetism of free electrons, Pauli held against split spheres of waves, compared with sodium and potassium | Curie-Weiss: from 5 theta up, spin 1/2 on 4 neighbours counted; Pauli: kT under a hundredth of the Fermi energy, mu_B B between 1e-5 and 1e-3 of it; free electrons fall short of sodium and potassium (62% and 73%), and Landau is not held against counted levels | `magnetic_materials`, `lined_up_spins`, `electron_gas` | defined |
| `conduction` | electrons that collide; field; temperature | Drude conductivity; Hall coefficient 1/(nq); Wiedemann-Franz pi^2/3 (k/e)^2; quantum Hall h/(n e^2) | field slow against collisions; weak field; Wiedemann-Franz at 273 K only, the one temperature of its table, with kT under a tenth of Fermi energy; whole filling and Landau gap over 10 kT | `identical_particles` | defined |
| `bands` | bands of a crystal, carriers in silicon, a p-n junction | Bloch's theorem; tight-binding band; effective mass; counting electrons; mass action; built-in step; Shockley's diode equation | nearest-atom hops, wave number inside the first zone and below a quarter of 1/a; carriers below a twentieth of the band's states; doping above 500 n_i; forward voltage below the built-in step | `schrodinger` | defined |
| `crystal_bands` | the reciprocal lattice and Brillouin zone of the fcc lattice; silicon and germanium as plane waves with a fitted potential | the reciprocal lattice is body-centred cubic and the zone a truncated octahedron; the bands of silicon and germanium from three fitted form factors (Cohen and Bergstresser), with bounds on each level; indirect gaps, the silicon valley near 0.85 of the way to X, valley masses held against cyclotron resonance; where the fit misses, said so | plane waves cut off at energy 12 (at most 64): gaps not converged, no spin-orbit coupling; form factors fitted to measured energies, so the gaps are no prediction | `matrices` | defined |
| `semiconductors` | silicon, germanium, and gallium arsenide as bands of states; a p-n junction as a diode and as a capacitor; a field-effect transistor (MOSFET) | carriers from the gap and the masses, held against the printed figures; Einstein's D = mu kT / e; the depletion layer, held against Poisson's equation with Boltzmann carriers; the saturation current of a diode, held against the continuity equation of the minority carriers; a series diode and resistor, and a transistor with a load, by Kirchhoff's law; threshold voltage from the doping; the square law of the channel, and where velocity saturation ends it | parabolic bands, one mass each, Varshni's gap, sparse carriers; layer: each side emptied over at least 2 Debye lengths and doped above 500 n_i, field within 5% (1% seen); diode: regions of 1/5 to 8 diffusion lengths, no recombination in the layer and low injection; square law: 10 kT/e above threshold, no drain below the source, a velocity limit under 5%; no transistor is compared with a measurement, and weak inversion is missing | `bands`, `circuits` | defined |
| `waves_of_atoms` | a chain, ring, or cubic crystal of masses on springs; waves, heat, and a bond that is not symmetric | dispersion of a chain; the speed of sound; the gap of two kinds of atoms; Debye heat capacity and its T^3 limit; expansion from a lopsided bond | waves in the first zone; long waves; unequal masses; T^3 below a fortieth of the Debye temperature; Debye above a quarter of it; small lopsidedness | `oscillations` | defined |
| `plasma` | electrons and ions freed from atoms; density, temperature, field | Debye shielding (electrons and ions); plasma frequency; radio reflection; Saha ionization; frozen-in field; Alfven speed; magnetic pressure and beta; Lawson's condition | many electrons in a shielding sphere and weak potential; field seeps slowly; bremsstrahlung under a fifth of alpha heat, up to 100 keV | `electromagnetism` | defined |

## Fields

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `electrostatics` | charges at rest, fields, and potentials | Coulomb's law; superposition; Gauss's law for a sphere | charges at rest | `electromagnetism` | defined |
| `magnetism` | currents and magnetic fields | the field of a wire; the Lorentz force; induction | steady or slowly changing currents | `electromagnetism` | defined |
| `circuits` | voltage, current, resistance, and capacitance | Ohm's law; Kirchhoff's laws; power; the heat of a current (Joule) | a circuit much smaller than the wavelength of its signals | `electromagnetism` | defined |
| `noise` | a resistor at a temperature, a current of separate charges, and a steady hum | thermal noise (Johnson and Nyquist); shot noise; the spread of a count; signal against noise; a hum cancels over whole periods | noise as strong at every frequency that matters, and charges that arrive on their own | `statistical_mechanics` | defined |
| `flicker_noise` | traps that flip at random, each with its own speed; a homogeneous sample with N carriers | the Lorentzian of one trap; traps spread evenly in log tau make 1/f between their two corners, with the error near the corners bounded; the 1/f spectrum cannot reach zero frequency (every decade has the same power); Hooge's S_V / V^2 = alpha / (N f), with alpha about 2e-3, checked against gold films | 1/f only between the corners of the traps, and for the Hooge law from 10 Hz to 30 kHz in a uniform sample with good contacts; alpha is a fit, with a spread of a factor of three, and its origin is not known in general | `noise`, `calculus`, `probability` | defined |
| `electromagnetism` | electric and magnetic fields in space | Maxwell's equations for plane waves; the energy and pressure of light | many photons | `maxwell` | defined |
| `maxwell` | fields from any potential, at any event | all four equations by differentiating; moving charges; flow of energy; gauge symmetry | fields far weaker than 1.3e18 V/m, and many photons | `quantum_electrodynamics` | defined |
| `light` | waves and photons | wave speed; photon energy; matter waves; the photoelectric effect | in a vacuum | `electromagnetism` | defined |
| `photocurrents` | a metal, light of a power and a wavelength, and a plate that collects | Stoletov's law; the threshold; the Child-Langmuir limit | one photon for each electron, below the space-charge limit of a flat gap | `light` | defined |
| `polarization` | which way light shakes, and filters and plates | Malus; wave plates; glare; the spin of a photon | light that does not change its color | `angular_momentum` | defined |
| `photon_scattering` | photons that bounce off electrons and atoms | the Compton shift; Klein and Nishina; Rayleigh; making pairs | free electrons, or particles far smaller than the wavelength | `quantum_electrodynamics` | defined |
| `lasers` | atoms that give out and take in light | glow rates; light that makes more light; gain and width of a line | one strong transition | `light` | defined |
| `optics` | rays, lenses, slits, and gratings | reflection; Snell's law; the thin lens; interference and diffraction | rays need openings much wider than the wavelength | `electromagnetism` | defined |
| `least_time` | paths of light between points, and the time of each | Fermat's principle; equal times for a mirror and a lens; reflection, refraction, and a mirage from a search | everything is over 100 wavelengths in size | `optics` | defined |
| `currents` | steady currents of any shape, as short pieces of wire; wires and loops in a field | Biot-Savart for a piece; the push on a wire; torque and energy of a moment; the long wire, long coil, and loop on the axis against many pieces; Helmholtz coils; Earth as a loop | steady currents; a piece short against its distance; a long wire (20 lengths) and a long coil (20 radii, turns under half a radius apart); far from a loop (10 radii) | `maxwell` | defined |
| `charges_in_fields` | charged bodies: mass, charge, place, velocity, in steady fields | turning at 2 pi m / (q B); E x B drift and the depth of its cycloid; velocity filter; magnetic mirror; Coulomb push of slow charges | charges slower than a tenth of light's speed (the run is Newtonian; the drift itself stays E / B up to c); the mirror needs a turning circle under a twentieth of the bottle and a pitch sine of 3/5 or more (0.9% short there, more at a smaller pitch) | `magnetism` | defined |
| `coils` | coils with resistors, capacitors, alternating sources, and a second coil | inductance from flux; energy L I^2/2; rising current; swing of a coil and capacitor; impedance, resonance, power; ideal transformer | ideal lumped parts; long coil (10 widths, about 5% high there) for L = mu0 N^2 A/l; rise within 400 L/R; swing within 8 radians; Q between 1/2 and 2 for alternating current; amp-turns balancing to a tenth for the transformer | `electromagnetism` | defined |
| `radiating_charges` | an accelerating charge and the light it sends out | Larmor and Lienard power; the pattern; dipole antennas; synchrotron loss; Thomson scattering | charge under a fortieth of c for the simple form; antennas under a tenth of a wavelength | `electromagnetism` | defined |

## Motion

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `mechanics` | bodies with mass, position, and velocity | Newton's laws; gravity; energy and momentum | much slower than light, in weak gravity, and far larger than an atom | `relativity` | defined |
| `interacting_bodies` | any number of bodies, each with a mass, a place, and a velocity | none of its own: every pair pushes or pulls, and Newton's second law moves them step by step | much slower than light, with small steps | `mechanics` | defined |
| `moving_bodies` | bodies in a world with a clock, each with a mass, a place, and a velocity | none of its own: falling, pushes between pairs, and drag from what is around add up, forwards or backwards in time | much slower than light, with small ticks; drag only for slow bodies, and never backwards | `mechanics` | defined |
| `invented_forces` | two bodies under pushes that nature does not have | how growth and turning change, whatever the force; a push that is the same in a mirror gives no rhythm; how a beat grows; one push that tells left from right is enough for three rhythms | pushes that grow with the distance, in a plane; not forces of nature | `moving_bodies` | defined |
| `least_action` | any system with places and speeds | the rule of Euler and Lagrange; conservation from symmetry | no friction | `relativity` | defined |
| `guided_motion` | bodies held to a path, a surface, or a wire; Atwood machine, wedge, pendulum | d'Alembert's principle, and the accelerations it gives | the constraints do no work; rough surfaces and moved wires are refused | `least_action`, `mechanics` | defined |
| `hamiltonian_motion` | any system with an energy, as points of place and momentum, and small patches of them | Hamilton's equations; the area of a patch stays (Liouville), and the volume; energy stays if its formula does not change with time; what a canonical change keeps; leapfrog steps keep areas | no friction, and with a drag in proportion to momentum areas fall as e to the minus rate times time; small patches, 1 to 3 directions for areas and 1 to 2 for the volume | `least_action` | defined |
| `oscillations` | springs and pendulums | simple harmonic motion; the period of a pendulum | small swings | `mechanics` | defined |
| `rubbing` | blocks on surfaces, and masses on springs with drag, with or without a push | Coulomb friction, static and kinetic; the angle where a block slides; damped swings, their three kinds and Q; the steady swing under a push, resonance, its lag, and its width | static: only without sliding; kinetic: only sliding; the peak: damping under sqrt(2 m k); steady swing by steps: Q from 1/2 to 10, pushes from half to twice the natural frequency | `oscillations` | defined |
| `orbits` | two bodies bound by gravity, or three on a line | Kepler's laws; escape speed; the turning of an ellipse; Euler's collinear three-body equilibrium | weak gravity | `curved_spacetime` | defined |
| `relativity` | bodies at any speed, with energy and momentum | energy and momentum; mass and energy; the Doppler shift | gravity is negligible | `spacetime` | defined |
| `turning_bodies` | rods, discs, balls, tops, turning frames, the Earth's turn | moment of inertia; torque; kept spin; parallel axes; rolling; top precession; centrifugal and Coriolis; Foucault; Clairaut; lunisolar precession | the top spins over 100 times faster than it precesses, with small sideways inertia; swing under 0.1 radians and its own (Airy) turn under 1%; the equator's outward pull under a two-hundredth of gravity; no slipping | `mechanics` | defined |
| `waves` | a string, a gas, or water that carries a wave | wave speed on a string; overtones; beats; sound speed in gas and liquid; Doppler shift; Mach cone; water waves by depth | Doppler: source slower than sound; Mach cone: faster; shallow water: depth under a twentieth of the wavelength; deep: over half; both only for waves of 25 cm or more, as shorter ones belong to surface tension | `oscillations` | defined |
| `shoaling_waves` | a long wave over a bed and a channel that change in a line | Green's law; the height past a step | long, small waves and a slow change | `waves` | defined |
| `chaos` | logistic map, doubling cycles, double pendulum, nearby paths | Feigenbaum scaling, exponent log 2 at r = 4, exponential growth of gaps | last gap below 0.005; r = 4 on a cycle; starts of 2^-30 of the limit or less; gaps below 0.01; a double pendulum step of at most 1/20 | `oscillations` | defined |

## Astronomy

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `stars` | mass, radius, brightness, and temperature | Stefan-Boltzmann; Wien; energy from fusion; the white-dwarf limit | a star acts as a blackbody | `star_interiors`, `statistical_mechanics` | defined |
| `star_interiors` | the inside of a star, shell by shell | each layer holds up what lies above it; pressure, density, and heat in the middle; the energy that binds a star; how much light holds up | round stars that do not turn, with one rule between pressure and density throughout | `gases` | defined |
| `compact_stars` | dead stars, as cold fermions under their own weight | white dwarfs shrink as they gain mass, up to a limit; neutron stars with Einstein's gravity; the smallest star that can stand | no heat and no electric forces; neutrons that do not repel each other, so real neutron stars are heavier | `identical_particles`, `curved_spacetime` | defined |
| `neutron_stars` | neutrons that pull and push each other, under their own weight | none of its own: stars built shell by shell with Einstein's gravity, from 1.5 to 2.1 suns at most; pulsars that were weighed and measured | neutrons only, without crust or protons; sound slower than light; matter up to ten times denser than nuclei, where the force is a guess | `nuclear_matter`, `compact_stars` | defined |
| `solar_system` | the Sun, eight planets, and large moons, with their places at any time | planets on ellipses; how planets turn each other's orbits; moons that keep in step | pulls of other planets are left out of `place`, and added up step by step in a `sky` | `orbits`, `moving_bodies` | defined |
| `tides` | a body that is pulled harder on its near side | stretching; how close a comet or moon can come; places where a third body balances, and when it stays there; days that grow as long as months | bodies of one density, far apart or at rest towards each other; friction is in `tidal_friction` | `solar_system`, `orbits` | defined |
| `tidal_friction` | a moon and its planet, when the tide of the planet lags | the Moon's speed outwards from k2 / Q, held to laser ranging; the day that grows as the orbit gains; the turning of the pair kept while energy falls; how long a moon takes to lock; the Moon back to the Earth in 1.5 billion years, and why that cannot be so | a circular orbit above the equator; a lag at a fixed angle (constant Q); the Moon alone, no tide of the Sun; the Earth's k2 / Q taken from the ranging, not from its seas | `tides`, `solar_system`, `orbits` | defined |
| `star_fusion` | nuclei in the hot gas of a star | how often they fuse; the chain of protons and the cycle of carbon; the power of a star; its neutrinos | gas that has burned for a while, and is not so dense that electrons change much | `nuclear_reactions`, `star_interiors` | defined |
| `star_opacity` | light on its way through the hot gas of a star | none of its own: how much area the gas puts in the way, read from published tables, and held against free electrons | 0.63 to 63 million kelvin; 2% of the mass heavier than helium, in the proportions of the Sun, which has a little less | `quantum_electrodynamics` | defined |
| `ageing_stars` | a star in layers that gives off light and burns its hydrogen, from its birth on | none of its own: weight, heat, and power fit in every layer at once; the Sun at any age, and which stars boil inside | 0.9 to 1.2 and 1.5 to 6 suns, while the middle has hydrogen; all atoms have lost their electrons; one number is set by the size of the Sun, so sizes up to 1.2 suns are no prediction | `star_fusion`, `star_opacity`, `star_interiors` | defined |
| `small_stars` | red dwarfs that boil all through, and the mass below which none shines | a boiling star is a ball of index 3/2; burning by protons sets its size; the hottest middle of a star with cold electrons peaks, which gives an edge at 0.07 to 0.083 suns; red dwarfs outlive the universe | stars of 0.35 suns or less; electrons at the edge of degeneracy are taken as ideal; bare nuclei where screening is strong; the edge of 0.35 suns is quoted, not derived; no spots, fields, or atmosphere | `star_fusion`, `star_interiors`, `compact_stars`, `expansion` | defined |
| `giants` | helium in the middle of a star that has left the main sequence, and what stars leave behind | three heliums make carbon through beryllium-8 and the Hoyle state, and the rate grows as T^41; a core of electrons that pushes whatever the heat, so helium runs away; the hottest that squeezing alone can make a core, which grows as mass^(4/3), and so the lightest that lights helium; the tip of the giants and the horizontal branch, read from models; the white dwarf that each star leaves | helium alone in the middle; the width of the Hoyle state is 3.7(4) meV, and measurements of it disagree; the tip, the horizontal branch, and the white dwarfs are read, not worked out | `nuclear_reactions`, `star_interiors`, `compact_stars`, `neutron_stars`, `expansion` | defined |
| `starlight` | light from a star, and the atoms it passed | magnitudes; colour and heat; how many atoms lose an electron (Saha), and which lines show | stars as black surfaces; thin gas in balance | `statistical_mechanics`, `hydrogen` | defined |
| `distances` | stars and galaxies, and how far away they are | parallax; stars that pulse; light in a universe that grows; exploding stars | flat space with matter and dark energy, and no dust left in the light | `expansion`, `starlight` | defined |
| `exoplanets` | a star and a planet that is not seen | how fast the star comes and goes; how much light the planet hides; its mass, size, and warmth | orbits that close, seen from their edge; stars as bright at the edge as in the middle | `stars`, `orbits` | defined |
| `accretion` | gas that falls onto a black hole, through a disc | the limit of Eddington; the energy that falling frees; the heat and colour of a disc; how fast holes grow | a thin disc of hydrogen, with Newton's gravity for its heat | `rotating_black_holes`, `statistical_mechanics` | defined |

## The cosmos

| Program | Things and state | Laws | Holds when | Deeper theory | Status |
| --- | --- | --- | --- | --- | --- |
| `curved_spacetime` | the space around one round, still mass | the Schwarzschild radius; gravitational time dilation; bending of light; precession | outside the mass; the bending and precession formulas need weak gravity; the turn from the exact path is refused if 1 - s (2 near + far) is not above 0, where s is the Schwarzschild radius and near and far are the inverse closest and furthest distances | `einstein_equations` | defined |
| `einstein_equations` | any metric, with its curvature at an event | R = 0 in empty space; matter sets curvature; the metrics of Schwarzschild, Kerr, and Friedmann, exactly | gravity where quantum effects do not matter | - | defined |
| `rotating_black_holes` | black holes with mass and turn | the last orbit; dragging of space; area never shrinks; temperature and entropy | the hole is far larger than a Planck length | `einstein_equations` | defined |
| `black_hole_paths` | light and bodies close to a black hole, still or turning | a steering rule that matches the curvature exactly; the shadow, the last orbit, falling in, and the way light winds round | the path stays over the equator, and the thing is far lighter than the hole | `einstein_equations` | defined |
| `gravitational_waves` | two masses that circle each other | power from a changing shape; the chirp; shrinking orbits | slow masses in weak gravity, so not the last moment of a merger | `einstein_equations` | defined |
| `expansion` | the universe on average, with its density and expansion rate | Hubble's law; the Friedmann equation; redshift | the same everywhere on the largest scales | `curved_spacetime` | defined |
| `first_minutes` | neutrons and protons cooling with light, electron pairs, and neutrinos, from 5 MeV to 50 keV | the Boltzmann balance of neutrons and protons; the weak rate against the expansion; neutron decay; why deuterium waits for fewer photons; helium as 2n/(n+p); more neutrino families give more helium | the weak rate is 20 times the expansion for the balance; a simple rule for when helium starts gives 6% too much of it; lithium is not explained | `expansion` | defined |
| `light_nuclei` | neutrons, protons, and the nuclei up to beryllium-7, from 200 keV to 10 keV | none of its own: eleven measured reactions run both ways while space cools; helium and deuterium come out as seen, and lithium three times too high | nuclei up to mass 7; weak rates without small corrections, which would add 1.84% to helium | `first_minutes`, `nuclear_reactions` | defined |
| `oldest_light` | the glow of the sky, hydrogen atoms forming, sound in the early gas | the Saha balance; photon counting; the blackbody spectrum; three measures of the dipole; the sound horizon and the angle of the spots; the first peak; flatness | the gas is in equilibrium; the sky is blackbody; small angles | `statistical_mechanics` | defined |
| `first_atoms` | electrons, protons, and hydrogen atoms in their first two levels, from redshift 1800 to 200 | none of its own: electrons are caught, torn loose, and stuck until light loses its pitch or two photons leave at once; when the light got out | the higher levels are in balance with the second; helium has its electrons; gas as warm as the light | `oldest_light`, `hydrogen` | defined |
| `galaxies` | rotation speeds of stars and gas, clusters, gas clouds, lumps, lenses | circular speed from enclosed mass; visible matter against measured speed; mass inside grows in a flat curve; cluster mass from galaxy speeds; Tully-Fisher; Einstein ring; Jeans collapse; free fall; growth of lumps | round mass; Tully-Fisher above 50 km/s; Jeans ripples are linear and 1.1 Jeans lengths or more; growth is in the matter era; rings are small angles | `curved_spacetime` | defined |

## Experiments

Each is a program in [`examples/experiments/`](../../examples/experiments), and uses what is
listed here. No experiment was written before every program on this map was `defined`, and a
test keeps it that way.

| Experiment | Needs |
| --- | --- |
| double slit | `decoherence`, `particles`, `superposition`, `matter_waves`, `probability` |
| photoelectric effect | `light`, `particles` |
| Stern-Gerlach | `spin`, `probability` |
| Bell test | `spin`, `probability`, `errors` |
| hydrogen spectrum | `hydrogen`, `light` |
| tunnelling | `wells`, `particles` |
| Rutherford scattering | `electrostatics`, `mechanics`, `isotopes` |
| radioactive decay | `decay`, `isotopes`, `probability` |
| blackbody radiation | `statistical_mechanics`, `stars` |
| muon lifetime | `particles`, `spacetime`, `decay` |
| orbit of Mercury | `orbits`, `curved_spacetime` |
| pendulum | `oscillations`, `mechanics` |
| mass and energy | `binding`, `relativity`, `isotopes`, `light`, `calculus`, `simulation` |
| Chicago pile | `fission`, `decay`, `nuclear_reactions`, `simulation` |
| Trinity test | `blast_waves`, `nuclear_reactions`, `simulation`, `fission`, `moving_gas` |
| Michelson Morley | `spacetime`, `orbits`, `simulation` |
| oil drop | `viscous_flow`, `fluids`, `simulation`, `diffusion` |
| weighing the Earth | `mechanics`, `oscillations`, `orbits`, `simulation` |
| eclipse of 1919 | `curved_spacetime`, `einstein_equations`, `orbits`, `simulation` |
| falling light | `curved_spacetime`, `light`, `relativity`, `simulation`, `noise` |
| Compton scattering | `photon_scattering`, `light`, `particles`, `simulation`, `interactions` |
| electron diffraction | `matter_waves`, `solids`, `optics`, `superposition`, `simulation` |
| Franck Hertz | `light`, `hydrogen`, `simulation` |
| Brownian motion | `diffusion`, `simulation` |
| burning mercury | `conservation`, `gases`, `matter`, `simulation`, `equilibrium` |
| first exoplanet | `exoplanets`, `orbits`, `simulation` |
| galaxies that flee | `distances`, `expansion`, `simulation` |
| star around our black hole | `curved_spacetime`, `orbits`, `expansion`, `simulation` |
| picture of a black hole | `black_hole_paths`, `rotating_black_holes`, `curved_spacetime`, `expansion`, `orbits`, `simulation` |
| glow of the universe | `oldest_light`, `expansion`, `errors` |
| turning nuclei | `magnetic_moments`, `physical_qubits` |
| two photons at a mirror | `quantum_light`, `constants` |
| hidden magnet | `geometric_phase`, `superconductivity`, `constants` |
| quantum eraser | `decoherence`, `matrices` |
| three photons | `entanglement`, `mixed_states`, `matrices`, `errors` |
| teleportation | `quantum_light`, `matrices`, `constants` |

## What is still missing

These are known to science and are not in the library yet, or only in part. An
[audit](../research/coverage/README.md) compares the library with outside lists, subject by subject,
and proposes an order for filling the gaps:

- **Quantum fields in general.** Electrodynamics has two processes at the lowest order and the
  magnetism of the electron, whose higher terms are quoted and not derived. The masses of
  hadrons are quoted too, as computing them takes a supercomputer.
- **Larger molecules.** Coupled clusters reach about 30 outer electrons, as in benzene. Orbitals
  alone reach 66, as in anthracene (`examples/anthracene.totum.py`), by leaving out the pushes
  between two pairs of orbitals that the bound of Schwarz puts under 1e-8 hartrees, and counting
  each left-out block in the bound of the energy. That took 80 seconds instead of 118, and the
  energy agrees with PySCF to 1e-8 hartrees, within a bound of 4e-6. A trial run (not kept) took
  the density functional PBE to anthracene in 47 more seconds, 1.2e-3 hartrees from PySCF, as
  the points are an estimate with no bound. The short cut saves under half of the time, as the
  rest goes on the steps that treat every push alike and on the search for orbitals. Far electrons
  hardly noticing each other is still missing as a way to add pushes up without making them
  (multipoles). So are coupled clusters with unpaired electrons, coupled clusters past benzene
  (what is left out grows their bound by a factor of about 10^4, so only far molecules gain), and
  molecules with atoms heavier than oxygen. Heavy atoms would also need relativity.
- **Many atoms that sway together.** `swaying_together` now keeps every swing at once for any number of
  atoms that are one charge on a spring each, with a certain bound on the energy. Pairs and triples
  are its first two orders, and are checked against it. Three argon atoms in a line pull 1.33 times what
  the triple formula says, and in a triangle push 0.90 times as much. An atom before a needle of four
  is pulled more than the pairs say, and before a square less, as Gatica and others find. Missing: a
  published number to hold the many-body energy against (only signs were read); atoms of molecules, with the
  sizes of `cloud_attraction`; crystals, which need a sum over a lattice and not a matrix; atoms that
  touch, where the model has no overlap or exchange; a different frequency for each direction; light taking time to cross.
- **Nuclear forces.** A flat well and the reach of the pion bind the deuteron and leave the singlet pair
  unbound, but the well was fitted, and its effective ranges are 2% and 15% off. Missing: the tensor force,
  so the quadrupole moment of the deuteron; the repulsion at short range; forces between three nucleons;
  and the force from the quarks. The shell model, the mass formula, and a formula for even matter that was
  fitted to nuclei still stand in for the force in larger nuclei.
- **Magnets.** Magnets that remember and their domains are in `remembering_magnets`, but a grain is
  one easy axis without heat, and many grains that talk to each other, and real coercive fields
  (Brown's paradox), are missing. Antiferromagnets are held only in mean field and for 4 neighbours
  (`opposite_spins`): the sublattice order below the Neel point, the susceptibility along the axis,
  and a Landau diamagnetism held against counted levels are not.
  Moving charges push each other only by Coulomb's law, as a magnetic force between two of them needs
  a field that carries momentum, and no field is followed in time.
- **Everyday mechanics.** Friction is Coulomb's, with two measured pairs of metals, and not the
  friction of wet, lubricated, or rolling contact. Swings with drag that grows with speed are there,
  but not drag that grows with the square of the speed, and a push that is not a single sine.
- **Alloys.** `alloys` has the regular solution (its gap, spinodal, and binodal), the lever rule, the lens of an
  ideal copper-nickel alloy, and eutectics of bismuth-cadmium and lead-tin, with the size rule of Hume-Rothery. Nature
  disagrees in three places, and the program says so: the ideal lens is 3 times narrower than the melting ranges quoted for
  two cupronickels (alloys with iron and manganese; the table has no uncertainty), the bismuth-cadmium eutectic is
  11 K colder than the assessed 146 C, and lead-tin 100 K too cold. No table of measured liquidus and solidus points of
  copper and nickel could be read at its source, so only those two quoted ranges and the melting points are compared.
  Missing: a heat of mixing worked out from the atoms (Omega is a number that is given); a liquid or a solid that is
  not ideal (Redlich-Kister, or Omega for each phase); solid solubility at a eutectic, compounds, peritectics, and the
  phase rule for three metals; the exact critical point of a three-dimensional lattice, where `order_in_three_dimensions` is
  not on the map yet; and radii of lead, tin, and bismuth in the same table as the others.
- **Heat that flows.** `convection` works out when a layer between two free surfaces churns, exactly,
  and bounds it from above between two rigid plates, and it finds the cooling of a body in a flow
  and the largest heat flux of a boiling pool. Missing: the lower bound for rigid plates (the number
  1708 in `heat_flow` is still the published one), a Nusselt number worked out and not quoted, a
  comparison of the Nusselt number with measurements (no table of measured laminar flat-plate heat
  transfer could be read at its source), a comparison of Zuber's flux with a heater large enough for
  its range (one measured 12 mm heater is compared, outside the range, and passes 19% more than
  Zuber's number), heat carried by flow
  through a pipe, the rate of heat in bubbling boiling (Rohsenow), and the edges of Nukiyama's
  regimes, which are quoted.
- **Chemistry in water and on surfaces.** Ion pairs are covered for magnesium sulfate only (`ion_pairs`), at
  0.25 and 0.5 mol/kg; other salts that pair, and any salt stronger than 0.2 mol/kg that does not pair
  (sodium chloride past 0.5 mol/kg), are missing. Mixtures of acids are covered in `titrations`, but no
  measured mixture was held against it. Soaps are covered for the sodium alkyl sulfates in pure water: the
  critical micelle concentration and the tension above it, and not the size or shape of the micelle, the
  Krafft point, salt, or other heads. The strength of a hydrogen bond is covered for the water dimer by two
  dipoles, which miss the measured binding by a fifth; its repulsion, induction, and dispersion are missing.
  Reactions on metals
  are missing. Swings of molecules with more than two atoms are covered by
  `normal_modes` for four small molecules with few orbitals. Missing: more orbitals or dodging electrons
  for them (so that the 10 to 55% is not an error of the orbitals), molecules in a solvent, and the
  width of a swing, which makes the fundamentals measured lower than the harmonic ones found here.
- **Organic reactions.** Named kinds of reactions are covered, and which product wins where that was
  measured. What happens in any flask, and how much a reaction yields, are not. Missing too are the side
  that a group adds from, metals that join carbon atoms, and the planning of a synthesis.
- **Quantum computers that make mistakes.** Faulty readings and faulty gates are covered for one kind of code: a
  line of 3, 5, or 7 qubits against bit flips, whose loss is summed exactly over every fault, with the best
  decoder over all rounds, a circuit of controlled flips, and the decoder that mends each round (which makes
  longer lines worse). The size that a target loss asks for is worked out from the form of Fowler and others,
  which is quoted, with the thresholds that were read in the papers: Dennis and others (0.1094, repetition code,
  equal chances) and Fowler and others (0.57% per step, surface code, their circuit), and the experiments of
  Google Quantum AI (2023, 2024). A repetition-code threshold of about 3% and a circuit-level surface-code
  threshold of about 1% were looked for in those papers and not found, so they are not used. Missing are the
  surface code under faults (too many faults to sum), phase flips, the threshold itself (it needs lines and
  rounds that grow together, past 16 readings, so no crossing is shown here), and programs sent to real
  hardware.
- **Matter in bulk.** Bands in three dimensions are covered for silicon and germanium only, from a fitted potential (empirical pseudopotential method) with plane waves that are not yet converged; no band of another crystal, no tight binding, no spin-orbit coupling, and no band from a potential that is worked out and not fitted. Transistors are covered for the MOSFET in the square-law model only (`semiconductors`): no measured transistor is compared, weak inversion (below threshold), short channels beyond a speed limit, and bipolar transistors are missing. Germanium, silicon, and gallium arsenide have carriers from their gaps (silicon 18% under its lowest printed figure). Polymers are covered for one kind of chain only: branched, ring, and copolymer chains, chains in a melt that tangle, crystallising chains, and the flow of a polymer (viscoelasticity) are not. No
  plasma is followed charge by charge. Order is worked out exactly for spins on a line and a flat sheet. For
  a cube of spins (`order_in_three_dimensions`) it is bounded and estimated, not solved: the critical
  coupling lies between two proved walls, a series counted here finds it to 0.4% to 1.2%, and the
  exponents are quoted from the bootstrap and agree with Monte Carlo and with three fluids. Missing:
  a derivation of the exponents (the renormalization group), amplitudes, the specific heat, other lattices
  (only the quoted gamma of the body-centred one), and spins that are not Ising spins.
- **Glasses.** `glasses` has the two fits of viscosity, each tied to the range and the liquid it was made on
  (silica, glycerol, o-terphenyl), fragility, how the glass transition moves with the cooling rate, the
  Kauzmann temperature of o-terphenyl, and the time glass takes to flow (the cathedral-window myth). Nature
  disagrees in three places: the fit of glycerol puts its glass transition 9 K under the measured 190 K, and
  runs 25% and 49% high above its range; the two measurements of silica give barriers of 712 and 480 to 614
  kJ/mol; and the cooling-rate rule gives 2.4 K per decade for o-terphenyl against a general "3 to 5 K". Missing:
  a rate-by-rate measurement of the glass transition, the Kauzmann temperature of glycerol worked out from its
  heat capacity (it is quoted from a table), glass that has aged (non-equilibrium viscosity), metallic and
  polymer glasses, the heat capacity jump from a model, and a measured viscosity of any glass at room
  temperature (Vannoni's silica flats give 6e17 Pa s from a nanometre of sag; the medieval glass of
  Gulbiten gives 1e24 to 1e25 from a model, and no one has settled which).
- **Fluids with depth.** Fluid is followed as a flat sheet, so there is no turbulence, and nothing
  that floats pushes back on it.
- **Slow noise.** `flicker_noise` has 1/f noise from traps spread in log time, and Hooge's law. It
  does not explain why alpha_H is near 2e-3, which is not known in general, and it has no MOSFET
  or other device measurement: no source with a corner frequency and the sizes of the device was read.
  Its only comparison is the gold films of Hooge and Hoppenbrouwers (1969), taken from the review of
  1981. A world still follows no random kicks. Nor can a `Quantity` know that two errors have the same
  cause; `errors` takes that from the program.
- **The early universe.** Inflation and the heights of the peaks in the oldest light are missing. Light
  nuclei are followed up to beryllium-7, and atoms with two levels. The small corrections
  to the decay of neutrons, which add 1.84% to helium, are quoted and not worked out.
- **Giants, and how stars die.** Stars age until the hydrogen in their middle runs out. `giants`
  now burns the helium in the middle: the rate of three heliums making carbon is worked out from
  the masses of nuclei, and agrees to 11% with a fit; the core that cannot cool, so a flash must
  run away; and the lightest helium star that heats itself enough, 0.52 suns where models flash at
  0.48 to 0.50. The tip of the giants (the mass of the core, its light, and its magnitude in the
  I band, which agrees with the measured -4.05) and the horizontal branch are read from models, not
  worked out, and the white dwarf that each star leaves is read from clusters. Still missing: the
  flash itself, the shells that flash later and the loss of mass, burning of carbon and oxygen,
  which stars end as neutron stars and which as black holes, and stars lighter than 0.9 suns.
  `small_stars` has red dwarfs of 0.35 suns or less as balls that boil all through, with their size
  set by burning, and an edge for fusion at 0.07 to 0.083 suns, next to 0.070 to 0.077 in detailed
  models. Its sizes are rough: CM Draconis comes out 0.5% to 7% too large, and stars of 0.6 suns 18%
  too small. Missing there are why 0.35 suns is the edge of boiling (the cool gas of a red dwarf has
  no opacity here), atmospheres, spots, and how brown dwarfs cool. How fast gas boils near a surface
  and helium that sinks are missing too. The opacity of gas is read from tables. Dust between the
  stars and the shape of the dark matter around a galaxy are missing too.
- **How planets form and change.** They are given as they are today. `tidal_friction` has the time that
  a tide takes for the Moon and the Earth, for a lag of fixed angle, with its k2 / Q taken from laser
  ranging, so that the Moon's past is not predicted: today's friction puts it at the Earth 1.5 billion
  years ago, and the oceans of today are anomalously lossy. Missing are the seas themselves (basins,
  resonance, how the friction changed), the Sun's tide, the tilt and the eccentricity of the orbit,
  and friction in rings and in moons other than ours. So are air and weather.
- **Matter of neutron stars.** The force between neutrons is taken from nuclei and carried on to matter
  ten times denser, so the heaviest star is only known to lie between 1.5 and 2.1 suns. The crust,
  muons, and particles with strange quarks that may appear in the middle are missing.
- **Strong gravity in motion.** Merging black holes and the collapse of a star need a supercomputer.
  So do the jets of black holes, which need magnetic fields in moving gas.

## What nobody knows

The library cannot define these, and does not guess:

- **Dark matter:** what makes up most of the mass in galaxies.
- **Dark energy:** why the expansion of the universe is speeding up.
- **Quantum gravity:** how gravity works where quantum effects matter, as inside black holes
  and at the very start of the universe.
- **Measurement:** why a quantum measurement has one outcome. The library uses the Born
  rule, which predicts the chances without explaining them.
- **More matter than antimatter:** how the early universe came to be lopsided.
- **Neutrino masses:** their values. Only the differences between their squares are measured.
- **Genotype to phenotype:** which trait, or which disease, a given genome produces. Over half of
  the variants in ClinVar are of uncertain clinical significance, even where an effect on a
  molecule is measured, and the methods that estimate a causal effect
  from genetics rest on assumptions that no data can test.
- **The glass transition:** whether a liquid that is cooled slowly enough would meet a true phase transition
  into an ideal glass at about the Kauzmann temperature, or whether it only freezes in and nothing happens
  below. The viscosity of many liquids fits a law that is infinite at a temperature T0, but the data stop 30
  K or more above it, so it is not known that the viscosity ever diverges. Kauzmann's argument says the entropy
  of the liquid would meet the crystal's, and nobody can wait long enough to see what stops it.
- **Enzyme rates:** the turnover number of most enzymes. Even in *E. coli*, the best-studied
  organism, about nine in ten pairs of an enzyme and its reaction have never been measured.

## What cannot be computed

Known laws do not make everything computable. Describing many quantum particles exactly takes
effort that grows exponentially with their number, so a glass of water cannot be simulated
from its electrons. A full state of qubits stops at 12 here if every outcome can happen, and only
circuits without an eighth of a turn go further. Large magnets without a simple pattern, and the
states behind the fractional quantum Hall effect, are out of reach for the same reason. A theorem
about qubits is checked for the number of them that it names, and its docstring says why a finite
check covers every state, where it does. Turbulent and chaotic motion loses its predictability over time. Each
experiment uses the level of theory that suits it.

A cell cannot be computed from its parts either. Whole-cell models exist, but each is a list of the
processes somebody wrote down, with constants borrowed from other organisms, and none has a range
that can be computed. They help to find where biology is misunderstood, not to predict.

## Outside this map

Cells, physiology, organisms, ecology, geology, weather, and engineering. They rest on these
theories but need maps of their own. Of biology, only biochemistry and genetics are inside, and of
a person's genome, only the variants with a measured effect on a molecule
([ADR 51](../adr/0051-describe-the-chemistry-of-life.md)).
