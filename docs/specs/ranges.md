---
description: How far each formula and law in the library can be trusted, and how each was compared with the physics it replaces.
---

# Shortcuts and ranges

- Status: accepted. A test keeps every line here the same as the code.

The [map of the world](world.md) says what each program of the library claims. This page says how far
two kinds of claims can be trusted: formulas that were compared with the physics they replace, and
laws that refuse to be used where they do not hold.

## Shortcuts that were compared

A formula spares us a simulation. Each of these was compared with the raw physics it replaces, in
which things interact one by one, and differed by at most the share under "Within". The comparison
runs again whenever the library is checked, and a test keeps each line the same as the one in the
code.

| Reduction | Program | Raw physics it replaces | Within | Holds when |
| --- | --- | --- | --- | --- |
| `pressure_of_molecules` | `gases` | Let molecules fly, collide, and bounce off the walls, and add up what the walls are given. | 0.02 | The molecules fill less than 1/500 of the box. |
| `front_radius` | `moving_gas` | Cut the air into shells of 1 m, heat the innermost, and let them push each other. | 0.03 | The pressure behind the front is over 10 times the pressure `outside`, ahead of it. |
| `flow_between_plates` | `flowing_fluid` | Push still fluid between two plates, cell by cell, until its speed stops growing. | 0.01 | The flow stays smooth: a Reynolds number below 1000, from the mean speed and the gap. |
| `spread_of_mean` | `errors` | Draw 4000 sets of readings, average each set, and see how far the averages scatter. | 0.05 | Always. |
| `spread_after` | `errors` | Draw 4000 readings, put each into the formula, and see how far the results scatter. | 0.05 | The slope changes by less than a tenth anywhere within one spread of the value. |
| `visibility_left` | `decoherence` | Let 4000 waves meet, each with a phase of its own, and compare bright with dark stripes. | 0.05 | The phase trembles by at most 1 radian, beyond which chance swamps what is left. |
| `spread_of_counts` | `noise` | Let events happen at random times, and count them in 2000 stretches of time. | 0.07 | Always. |
| `flat_flicker` | `flicker_noise` | Add the Lorentzian of each of 41 traps, each twice as slow as the one before it. | 0.02 | The frequency is far from both corners: at least 100 over the slowest, at most 1/100 of the fastest. |
| `chance_of_quanta` | `statistical_mechanics` | Give 500 particles the same energy, let them trade it at random, and count who has what. | 0.03 | Always. |
| `halves_at_rest` | `kinetics` | Follow 1000 pairs of molecules that fall apart, while halves that meet join up again. | 0.02 | Always. |
| `bond_length` | `moving_nuclei` | Solve the electrons for one length after another, until the nuclei are not pushed. | 0.06 | The bond joins C, N, or O to another of them or to H, and is single, double, or triple. |
| `swing_time` | `moving_nuclei` | Pull two nuclei apart, let go, and move them as their electrons push, until they turn back. | 0.01 | The atoms are H, He, Li, C, N, or O, and the molecule is not O2, so its electrons pair up. |
| `bond_angle` | `bond_angles` | Put the nuclei down unevenly, and let their electrons push them until they rest. | 0.1 | C, N, or O has two or more bonds, a charge of 0 or 1, and no lone pair near a double bond. |
| `turning_time` | `molecule_vibrations` | Pull one nucleus out, let go, and move all as their electrons push, until they turn back. | 0.02 | The molecule is water, of any isotopes, and the hydrogens turn back once or twice. |
| `field_of_shell` | `electrostatics` | Cut a charged shell into 1600 equal pieces, and add up the push of every one. | 0.001 | The place is further from the centre than twice the radius of the shell. |
| `two_body_period` | `orbits` | Let two bodies pull on each other, step by step, and time them from closest to furthest. | 0.0001 | The eccentricity is at most 0.9, and the orbit is over 1000 times larger than pull / c^2. |
| `vibration_period` | `oscillations` | Join two bodies by a spring, stretch it by a tenth, let go, and time a quarter swing. | 1e-05 | Always. |
| `pendulum_period` | `oscillations` | Let go of the bob and follow it along its arc, step by step, until it hangs straight down. | 1e-05 | The pendulum swings to each side, by less than half a turn. |
| `spring_energy_at_turn` | `rubbing` | Let go of a mass on a spring, pulled out by `reach` and held back by drag, and follow it step by step until its speed has changed sign `turns` times, and give the energy of the spring. | 1e-06 | The damping is above zero and below the critical value, and the mass turns back between one and ten times. |
| `steady_amplitude` | `rubbing` | Push a mass on a spring from rest, step by step, and read how far it swings once the start has faded. | 1e-05 | The damping is from a tenth of sqrt(m k) up to the critical value, so that Q is from 1/2 to 10, and the push is from half to twice the natural frequency. |
| `area_left` | `hamiltonian_motion` | Follow 32 pendulums whose starts lie on a loop in phase space, step by step, and compare the area inside the loop at the end with that at the start. | 0.001 | The drag is from 0 to 1/2 of the momentum per unit of time, and the time is above 0 and up to 4, which is over half of a small swing. |
| `mass_of_trapped_energy` | `relativity` | Push a box with a pulse of light bouncing in it, and see how hard it resists. | 1e-06 | The box picks up less than a millionth of light speed while light crosses it. |
| `level_around_nucleus` | `schrodinger` | Find the energy at which a wave around a nucleus fades away instead of growing. | 0.002 | The numbers are whole, with protons from 1 up and n > l >= 0. |
| `chance_to_stay` | `time_evolution` | Follow one level that is linked to each of 81 others, by Schroedinger's equation. | 0.03 | At most two lifetimes, below pi / spacing, and over 20 / width; the width is 20 rates. |
| `chance_to_jump` | `time_evolution` | Start in the lower level, sweep the energies past each other in small steps, and look. | 0.01 | The link is not zero, the energies sweep, and the chance to jump is over a thousandth. |
| `phase_of_a_round_trip` | `geometric_phase` | Lead a spin by a slowly turning field, once each way, and compare the two phases. | 0.005 | The field leans from upright by more than nothing and less than a sixth of a turn. |
| `phase_left` | `open_systems` | Link a qubit to spins that are each up and down at once, and look at the qubit alone. | 0.01 | Many links of about the same strength: each turns by at most 0.3, and together by 1. |
| `lowest_energy` | `spin_chains` | Start with every spin along the field, and take away what has more energy, step by step. | 1e-06 | The ring has from 3 to 7 spins, and the field is not below zero. |
| `chance_flipped` | `physical_qubits` | Follow the spin in a field that shakes along one line, 40 steps for each of its rounds. | 0.02 | The wave turns the spin over 40 times more slowly than the spin itself, by 1/5 to 4/5. |
| `circuit_gap` | `physical_qubits` | Let pairs of electrons hop on and off the island, and find the lowest two levels. | 0.005 | The energy of the junction is from 50 to 1000 times that of one charge on the island. |
| `chance_to_arrive` | `path_integrals` | Cut the time into 400 slices, and integrate over every place at each moment between them. | 0.0001 | The time is above zero and at most 3, before half a round (pi) is over. |
| `lowest_swing` | `path_integrals` | Add up every path with the weight exp(-energy * slice), until one slice is like the next. | 0.002 | The strength is from 1/4 to 2: slices of 1/10 are short, and 61 places close enough. |
| `level_by_area` | `wells` | Guess an energy, follow the wave out from the middle, and count where it crosses zero. | 0.02 | The level is from 2 to 8, and the well grows as the 2nd, 4th, or 6th power. |
| `errors_in_the_key` | `quantum_information` | Send each bit in each kind, let somebody read it in either kind and send on what they saw. | 0 | The share of the qubits that somebody reads on the way is from 0 to 1. |
| `chance_to_find` | `quantum_algorithms` | Run the circuit: ask, then reverse everything but the even sum, and measure all qubits. | 0 | There are 1 to 6 qubits, and at most 12 steps. |
| `chance_of_each` | `stabilizers` | Run the circuit on the full state, and take the chance of its most likely outcome. | 0 | There are at most 12 qubits, so that every amplitude can be written down. |
| `three_fail` | `error_correction` | Flip the three qubits in each of the eight ways, look after them, and add up the failures. | 0 | The chance that a qubit flips is from 0 to 1. |
| `phenomenological_fail` | `faulty_mending` | List every one of the faults on the qubits and the readings, and add up the loss. | 0 | A line of 3, 5, or 7 qubits has at most 16 readings in all, and each chance is 0 to 1/2. |
| `circuit_fail` | `faulty_mending` | List every fault of every step of the circuit, run it through, and add up the loss. | 0 | A line of 3, 5, or 7 qubits has at most 16 readings in all, and each chance is 0 to 1/2. |
| `mended_each_round_fail` | `faulty_mending` | List every fault, and mend round by round with the lighter error, the way it is said. | 0 | A line of 3, 5, or 7 qubits is followed for 1 to 12 rounds, and each chance is 0 to 1/2. |
| `tunnelling_chance` | `wells` | Follow the wave of a particle through the barrier, one thin slice at a time. | 0.0001 | The energy is above zero and below the barrier, which is far below the rest energy. |
| `well_energy` | `wells` | Guess the energy of a level, follow the wave out, and count where it crosses zero. | 0.0001 | The well holds this level and 8 at most, and its depth is far below the rest energy. |
| `narrow_well_binding` | `wells` | Guess how far below the rim the lowest level lies, and follow the wave out of the well. | 0.015 | The phase to the edge, squared, is from 1e-6 to 0.01, and the depth is far below m c^2. |
| `shadow_edge` | `black_hole_paths` | Fire light past the hole, closer and closer, until one ray falls in. | 0.0001 | The turn is from 0 up to, but not including, 1, and the way is 1 or -1. |
| `last_orbit` | `black_hole_paths` | Put bodies on circles, nudge each inwards, and find the smallest circle that holds. | 0.005 | The turn is from 0 up to, but not including, 1, and the way is 1 or -1. |
| `binding_number` | `star_interiors` | Build the star shell by shell, and add up the pull on each from all that lies inside it. | 0.0001 | The index is from 0 up to, but not including, 5. |
| `slow_electron_push` | `small_stars` | The pressure that `compact_stars` finds for cold electrons that move at this speed. | 0.02 | The electrons move at under a fifth of m c. |
| `heaviest_white_dwarf` | `compact_stars` | Build a star of cold electrons that move at 0.9998 of the speed of light in its middle. | 0.003 | Always. |
| `tidal_stretch` | `tides` | Cut a round body into small blocks, add up the pull on each half, and compare the two. | 0.01 | The other body is at least 10 times as far away as the radius of this one. |
| `moon_distance` | `tidal_friction` | Move the Moon out in 200 small steps in time, forwards or back, at the rate of the lag. | 1e-06 | The Moon is at least 10 radii of the Earth out, at the start and at the end. |
| `balance_point` | `tides` | Put a third body on the line, and move it until it keeps its distance from both. | 0.03 | The lighter body has less than a thousandth of the mass of the other, and side is 1 or -1. |
| `wobble_speed` | `exoplanets` | Let a star and a planet circle each other, step by step, and watch how fast the star goes. | 0.001 | The eccentricity is at most 0.9, and the orbit is over 1000 times larger than pull / c^2. |
| `tunnelling_rate` | `star_fusion` | Let pairs of nuclei in a hot gas meet at every speed, and add up how often they fuse. | 0.005 | Most pairs fuse at 3.5 to 40 times kT, where the strength is within a tenth of that at rest. |
| `places` | `starlight` | Let an electron be any wave that fits in a box, and count how easily heat makes each. | 1e-06 | It is above zero, and so low that k T is under a hundredth of an electron's rest energy. |
| `way_nearby` | `distances` | Let light cross a universe that grows, step by step, and stretch what lies behind it. | 0.01 | The light is stretched by at most a tenth, and the share of matter is from 0 to 1. |
| `light_white_dwarf_radius` | `compact_stars` | Build cold stars of carbon, shell by shell, until one has this mass, and measure it. | 0.02 | The star weighs less than a tenth of the Sun, so its electrons are slow. |
| `moment_of_inertia` | `turning_bodies` | Cut the body into many equal pieces and add mass times distance squared for each. | 0.001 | Always. |
| `string_frequency` | `waves` | Hang `count` equal beads (24 unless said) on a thread, pull them into a wave, let go. | 0.01 | The mode is a whole number from 1 to 3, so each wave spans many of the 24 beads. |
| `sound_speed` | `waves` | Cut a 1 m tube of gas, closed at both ends, into 16 cells, and let it slosh once. | 0.005 | The heat ratio is above 1, and the molar mass and the temperature are above zero. |
| `shoaled_height` | `shoaling_waves` | Step the linear shallow water equations over a bed and channel that change in a line. | 0.01 | The waves are long, the change is slow, the change is small, the wave is small, and it steps. |
| `atwood_fall` | `guided_motion` | Let go, follow both masses on a stretchy string over a pulley: how far did the first fall? | 0.003 | Each mass is 50 g to 2 kg, they differ by a tenth of their sum to a factor of ten, and the fall lasts 0.2 to 0.5 s. |
| `free_ball_speed` | `uneven_flow` | The speed of a ball that nothing pushes: the flow averaged over its surface in pieces. | 5e-05 | The ball is at most a fifth as wide as the pipe, and lies wholly inside it. |
| `free_ball_spin` | `uneven_flow` | The spin of a ball that nothing turns, about the y axis, found from n x u on its surface. | 5e-05 | The ball is at most a fifth as wide as the pipe, lies inside it, and is off its axis. |
| `steps_to_part` | `chaos` | Follow two paths of the map at r = 4 that start `start` apart until they are `limit` apart. | 0.1 | The start is from 2^-160 up, and below 2^-30 of the limit, and the limit is below a tenth. |
| `rod_middle` | `heat_flow` | Cut a rod into 21 cells that pass heat to their neighbours, and follow them in small steps. | 0.01 | The rod is watched for at most a quarter of L^2 / D, so that the hump has not faded far. |
| `glowing_lump` | `heat_flow` | A lump loses heat only by glowing, at e * sigma * A * (T^4 - T_s^4), and gains none back. | 0.05 | The lump is within a sixtieth of its surroundings' absolute temperature of them, and the time is at most 20 time constants. The capacity and area are above zero, the emissivity is above zero and at most 1, and the time is not negative. |
| `lumped_cooling` | `convection` | Cut half of a slab into 6 cells, from its middle to a face that loses heat to a flow. | 0.0666667 | The Biot number, h times the half thickness over k, is at most 1/10: the inside of the body is nearly as warm as its face, and the time is from nothing up to 2 time constants. The half thickness, the conductivity, the heat per volume, and the coefficient are above zero. |
| `drop_excess_pressure` | `surfaces` | Blow up a drop a little and down a little, and find the pressure that balances the energy. | 1e-06 | The radius is at least 1 nm, as for Laplace's law, and the tension is above zero. |
| `jurin_height` | `surfaces` | Lift a liquid in a tube and find the height of least energy, by halving. | 0.01 | The tube is under two ninths of the capillary length wide, and the liquid wets it at an angle of at most 60 degrees. |
| `ripple_area_change` | `surfaces` | Ripple a jet with the same volume and add up its area, piece by piece along its length. | 0.05 | The ripple is at most a twentieth of the radius high, gentle, and not near the neutral one. |
| `drop_vapour_ratio` | `surfaces` | Take a thousandth of a drop's moles away and put as many back, and read off the vapour. | 0.0001 | The radius is at least 9 nm, as for Kelvin's law, and the rest are above zero. |
| `field_on_loop_axis` | `currents` | Cut a loop into 48 pieces, and add the field of each on the axis, at a height above it. | 1e-06 | The radius is above zero and the current is not zero. |
| `field_near_long_wire` | `currents` | Cut a straight wire into pieces an eighth of the distance long, and add them up. | 0.01 | The wire is at least twenty times as long as the place is far from it. |
| `field_in_long_coil` | `currents` | Stack one loop of 8 pieces for every turn of a coil, and add the field at its middle. | 0.01 | The coil is at least twenty times as long as its radius, and its turns are at most half a radius apart. |
| `turning_of_loop_about_y` | `currents` | Push on each of 24 pieces of a loop in the xy plane, and add up each push's turning. | 1e-06 | The radius is above zero, and neither the current nor the field along x is zero. |
| `field_of_small_loop` | `currents` | Cut a loop into 48 pieces, and add the field of each on the axis, at a height above it. | 0.02 | The place is at least ten times the radius of the loop from it, on its axis. |
| `cyclotron_period` | `charges_in_fields` | Follow a charge across a magnetic field, and time one turn. | 1e-06 | The speed is above zero and below a tenth of light's, and mass and field are above zero. |
| `drift_speed` | `charges_in_fields` | Start a charge in crossed fields, moving at `start` along x, and follow it one turn. | 1e-06 | Twice E / B, and the speed of the start, together are below a tenth of the speed of light. |
| `rising_current` | `coils` | Close the switch and follow the current in 400 steps. | 1e-05 | The time is from 0 to 400 times L / R, so each of the 400 steps is shorter than L / R. |
| `swinging_charge` | `coils` | Let a charged capacitor push current through a coil, and follow it in 2000 steps. | 5e-05 | The time is from 0 to 8 radians of the swing, and the charge is at least half its start. |
| `current_peak` | `coils` | Switch on a source of peak `voltage` and follow the loop, at least 400 steps to a cycle. | 0.001 | The resistance is between half and twice sqrt(L / C), and the frequency between half and four times that of the swing, all in their units and above zero. |
| `spin_moment` | `magnetic_materials` | Weigh each of the 2S + 1 levels of one spin by its Boltzmann chance and average m. | 0.001 | The magnetic energy g mu_B S B is at least 1e-5 of k T, so the level sum keeps its digits. |
| `curie_weiss_susceptibility` | `magnetic_materials` | 1600 spins of 1/2, each pulling on all others, counted state by state. | 0.01 | The temperature is at least 3/2 of the Curie temperature, and all are above zero. |
| `switching_field` | `remembering_magnets` | Raise the field against a moment in steps, and let the moment roll downhill after each. | 0.01 | The anisotropy and the saturation are above zero, and the angle is from 0 to 88.2 degrees, not including either. |
| `antiferromagnet_susceptibility` | `opposite_spins` | Go through all 65,536 states of a 4 by 4 sheet that wraps around, unlike ones preferred. | 0.01 | The temperature is at least five times the Weiss temperature, and all are above zero. |
| `pauli_magnetization` | `opposite_spins` | Fill one sphere of waves for each spin, up to E_F + mu_B B and E_F - mu_B B, and count. | 0.001 | The magnetic energy mu_B B is from 1e-5 to 1e-3 of the Fermi energy. |
| `chain_pair` | `lined_up_spins` | Go through all 16,384 states of a ring of 14 spins and average s0 times s_distance. | 0.005 | The spacing is at most 3, and tanh(K) to the 8th is under 1/250. |
| `sheet_energy` | `lined_up_spins` | Go through all 65,536 states of a 4 by 4 sheet that wraps around, and average the energy. | 0.002 | The sheet is well below its critical temperature: u is in (0, 1/3], so kT is under 1.82 J. |
| `sheet_order` | `lined_up_spins` | Let an 8 by 8 sheet that wraps around flip one random spin at a time, and average its order. | 0.005 | The sheet is well below its critical temperature: u is in (0, 3/10], so kT < 1.66 J. |
| `dice_drift_speed` | `conduction` | Push electrons with a field, and throw a die a thousand times in `time` for a collision. | 0.01 | The mass and the time are above zero, and the field and the charge are not zero. |
| `radiation_rate` | `first_minutes` | Add up the energy of every mode of light, electron pairs, and neutrinos. | 0.01 | The temperature is from 100 eV up to 10 MeV, there is at least one neutrino family, and electron pairs are all still there or all gone: above 1.533 MeV or below 51.1 keV. |
| `weak_rate` | `first_minutes` | Count every neutrino and positron a neutron can meet, with blocking and electron mass. | 0.09 | The temperature is from 1 MeV, twice the electron's mass, so electrons are light, up to 10 MeV, before muons. |
| `photon_density` | `oldest_light` | Add up the photons of every frequency, in 150 slices of equal width in the logarithm. | 1e-06 | The temperature is above zero. |
| `doubling_time` | `galaxies` | Follow a ripple in gas that pushes with pressure and pulls with gravity. | 0.003 | The sound speed, density, and wavelength are above zero, and the wave is at least 1.1 times the Jeans length. |
| `free_fall_time` | `galaxies` | Drop a shell from rest inside a uniform cloud and follow it to the centre. | 0.0003 | The density is above zero. |
| `growth_factor` | `galaxies` | Step the growth equation for Planck's share of matter. | 0.005 | The start is after the size passed a hundredth, the end is not before the start, and dark energy is under 2% of matter. |
| `alternating_gap` | `bands` | The gap above the fourth level of a ring of four cells, from the table of hops. | 1e-06 | Both hops are positive and differ by more than 2%, so that the gap is wider than the search for the levels can tell (1 in 1e6 is lost for a difference of 0.1%). |
| `band_states` | `bands` | Add up e^(-E/kT) over the waves that fit a periodic box 50 nm wide, with two spins. | 1e-08 | The thermal wavelength, h / sqrt(2 pi m k T), is less than a third of the box. |
| `junction_step` | `bands` | Find the filling level on each side of a junction by bisection, and take the difference. | 1e-06 | Both sides hold more than 500 n_i dopants. |
| `junction_peak_field` | `semiconductors` | Solve Poisson's equation with Boltzmann carriers, without emptying anything. | 0.05 | Both sides hold more than 500 n_i dopants, and the step across the layer leaves each side at least 2 kT/e: a layer at least twice as wide as the Debye length of that side, the length over which the carriers of a side screen a charge. Below it, carriers spill past the edge. |
| `saturation_current_density` | `semiconductors` | The saturation current density of a diode, found by marching the continuity equation of the minority carriers across each neutral region, with 50 steps per diffusion length. | 0.001 | Each neutral region is between a fifth of a diffusion length and eight of them wide, and both sides hold more than 500 n_i dopants. |
| `velocity_limited_current` | `semiconductors` | Follow a channel whose carriers level off in speed, v = mu E / (1 + E / E_c), and search for the current at which it is as long as the device. | 0.001 | The gate is above threshold and the drain is above zero and at or below pinch-off, so that the search for the current is bracketed. |
| `standing_wave_frequency` | `waves_of_atoms` | Put `atoms` equal masses on a ring, shift them as a standing wave, and follow them. | 0.0002 | The ring has 3 to 16 atoms, and the wave number is from 1 to half the number of atoms. |
| `band_edge` | `waves_of_atoms` | Make a ring of eight alternating atoms swing as one pure wave, and follow it. | 0.0001 | The atoms differ, and the heavy one is at most 30 times the light one. |
| `crystal_heat_capacity` | `waves_of_atoms` | Add up the quanta of every standing wave of a cubic crystal of 8 atoms a side. | 0.065 | The temperature is at least half the Debye temperature of the crystal. |
| `lopsided_stretch` | `waves_of_atoms` | Two atoms joined by a bond that pushes back harder than it pulls, followed for a half swing. | 0.015 | The lopsided part of the pull at the release point is between a ten-thousandth and a tenth of the spring's. |
| `plasma_period` | `plasma` | Six sheets of electrons among ions that stay still are pulled back, let go, and followed. | 0.0001 | The density is above zero. |
| `hard_ball_tan_shift` | `scattering` | Start at the surface of a hard ball, where the wave is zero, and step the radial equation. | 1e-05 | The orbital is from 0 to 6, the ball is not too small for the steps (k a is at least a third of the orbital number), and tan(delta) is not nearly 0 or infinite: past k a = orbital + 1 the free waves j and n must both be above 1/20 in size. |
| `well_depth` | `nuclear_force` | Step the radial equation through the well, and change the depth until the wave fits. | 1e-05 | The radius, binding energy and mass are above zero, and kappa R is at most 1. |
| `square_well_tan_shift` | `scattering` | Step the radial equation of an s-wave through a square well, and then out of it. | 1e-05 | The steps can follow the well: k a is below 3 and K a is below 6, with K^2 = k^2 + k0^2. |
| `critical_temperature` | `cold_atoms` | Warm a trap until its excited levels hold all the atoms, and give that temperature. | 0.04 | There are from ten thousand to a hundred million atoms, so that levels lie close enough for a smooth sum, and the sum over levels is short enough to run. |
| `larmor_power` | `radiating_charges` | Fly 1 km out and add up the flow of energy through 128 patches of equal solid angle. | 0.005 | The charge moves at under a fortieth of the speed of light. |
| `fall_time` | `radiating_charges` | Follow a classical hydrogen electron as it radiates, until it is a hundredth as far out. | 0.02 | The orbit is over 100 classical electron radii wide, so the electron moves under 0.1 c. |
| `short_dipole_resistance` | `radiating_charges` | Add up a wire whose current falls in a straight line from the feed point to each tip. | 0.01 | The antenna is at most a tenth of a wavelength long. |
| `dipole_dipole` | `weak_attractions` | Place the four charges in space and add up the Coulomb energy of the four pairs across. | 0.005 | The dipoles are more than 20 lengths apart, and u1.u2 - 3 u1z u2z is at least a half. |
| `keesom` | `weak_attractions` | Average the energy of two dipoles over all their directions, each weighted by its Boltzmann factor. Directions: 24 slices of equal area for each polar angle, and 24 turns. | 0.01 | The distance and the temperature are above zero, and the energy of two dipoles side by side is under a fifth of kT. |
| `debye_induction` | `weak_attractions` | Bend an atom by the field of a dipole, made of two charges 0.01 nm apart and found with `electrostatics`, with the dipole along each of the 3 axes in turn. The energy of the bent atom is -1/2 a E^2, where the polarizability a is a' over k. Average the 3 turns. | 0.001 | The atom is further than 0.25 nm from the dipole, 25 times the gap between its charges. |
| `london_of_oscillators` | `weak_attractions` | Two charges on springs, one in each atom, pull on each other as dipoles do. Find the normal modes exactly, 3 pairs, and take the drop of the zero-point energy, a half hbar w a mode. | 0.05 | The atoms are so far apart that 25 times the product of their polarizability volumes is less than r^6. |
| `pairs_and_triples` | `swaying_together` | The energy of all atoms swaying together, less that of each by itself, in hartrees. | 0.04 | At least two atoms, and no atom coupled by more than 1/4: sum of 2 sqrt(a a') / R^3 <= 1/4. |
| `axilrod_teller` | `weak_attractions` | A charge on a spring in each of three atoms, 9 swings in all, coupled as dipoles are. Find their speeds, and take the drop of the zero-point energy that no two atoms by themselves have. | 0.05 | The next term is at most 1/25 of the first: 3/2 of the sum over the atoms of a (1 + cos^2) (far / (near near'))^3, over the size of 1 + 3 cos cos cos. For each atom, a is its volume, the angle is its own, near and near' are its two sides, and far is the third. |
| `lattice_excess` | `alloys` | Go through all 65,536 ways to place A and B atoms on a 4 by 4 sheet that wraps around. | 0.1 | The share is a multiple of 1/16 above 0 and below 1, and u is from 61/100 to 99/100: kT is at least 1.01 times zw/2, the critical temperature that the formula itself gives. |
| `mean_field_speed_change` | `crowd_correlations` | Follow every member of a crowd that starts independent, in 8 steps, and average one speed. | 0.03 | The step is under a sixtieth of the time to cross the spread at the highest speed, its square under a fiftieth of mass / (others * stiffness * spread^2), the square of the time in which the pull swings a particle across the spread, and 25 times the largest change of the pull in the step is below the average pull (which must not nearly cancel). |
| `one_path_is_enough` | `least_time` | Add the waves of all paths off a mirror that reaches 30 wavelengths past both ends. | 0.05 | The ends of the mirror add under 4%, the zone of agreeing waves is small, and light is far. |
| `space_charge_limit` | `photocurrents` | Step Poisson's equation across the gap, to find the current that gives the anode its voltage. | 0.003 | The voltage is above zero and at most 10 kV, so the electrons are slow enough for Newton. |
| `photocurrent_by_counting` | `photocurrents` | Send 40000 photons, one at a time. Each frees an electron with the chance of the yield. | 0.02 | The photons carry more than the work function, and the yield is a share of 1/2 to 1. |
| `freezing_drop` | `solutions` | Find where ice and a counted solution have the same chemical potential. | 0.03 | The solute is under 2% of the molecules. |
| `osmotic_pressure` | `solutions` | Push pure water until its chemical potential matches the counted solution's. | 0.012 | The solute is under 2% of the molecules: under 1.1 mol per litre of water. |
| `light_through` | `solutions` | Send light through a solution one layer of molecules after another. | 0.005 | The solute is under 2% of the molecules, a layer of molecules stops under a thousandth of the light, and at least a ten-thousandth gets through. |
| `steady_state_product` | `barriers` | Follow a reactant, an intermediate that it makes and unmakes, and the product. | 0.03 | The intermediate goes 50 times as fast as it comes, and the time is 200 times its life. |
| `slowest_step_product` | `barriers` | Follow a reactant through one intermediate to the product, each step going one way. | 0.01 | One step is 50 times slower than the other, and the time is 100 times what that takes. |
| `turnover_rate` | `catalysts` | Follow enzyme, substrate, the two bound together, and product, in small steps in time. | 0.005 | The enzyme is under a thousandth of the substrate plus the Michaelis constant, and uses under 0.4% of the substrate while the rate is measured. |
| `share_covered` | `catalysts` | Let 200 sites catch and let go of gas molecules, one chance event at a time. | 0.03 | The first gas lands on at least half of the occasions on which any gas lands, which is a limit of the dice and not of Langmuir's law. |
| `strongest_line` | `molecular_spectra` | Give each J its Boltzmann weight with 2J + 1 states, up to J = 60, and find the peak. | 0.05 | The thermal energy is 10 to 2000 times the gap hcB, so many levels are filled. |
| `coulomb_energy` | `ionic_crystals` | Build a crystal of rock salt as a cube of ions, and add up the push on its centre ion. | 0.0003 | Always. |
| `field_splitting` | `metal_complexes` | The gap between the e-type and t-type d orbitals, by adding up the push of each point charge. | 1e-06 | The d electron stays inside the ligands: its mean r^4 is below distance^4, and the numbers are those of an electron, with a ligand charge above zero and mean r^2 squared under mean r^4. |
| `rotation_left` | `reaction_kinds` | Let iodide replace iodide in 400 steps, and count both hands after each. | 0.0002 | A rate above zero in 1/s, a time above zero in s, and at most 2 exchanges a molecule. |
| `inverted_share` | `carbon_cations` | Release 5000 nucleophiles on a box round a flat cation and see which face they reach. | 0.04 | The box is two or three sites each way, the sizes that were run. |
| `chain_product` | `radical_chains` | Follow every amount in a chain, step by step, and say how much product was made. | 0.06 | Everything is above zero; chains are long and settled; little is used; pairs end them. |
| `kinetic_ratio` | `competing_products` | Follow a start A that turns to B and to C, each way able to go back, in steps of time. | 0.05 | Time is above zero, under a twenty-fifth of the life of the faster way back, at least a millionth of the start has gone to each product, and the raw run takes at most 20,000 steps. |
| `thermodynamic_ratio` | `competing_products` | Follow a start A that turns to B and to C, each way able to go back, in steps of time. | 0.0001 | Time is above zero, over twenty lives of the slowest of the four rates, and the raw run takes at most 20,000 steps. |
| `curtin_hammett_ratio` | `competing_products` | Follow forms F and G that swap, and each turn to its own product, until all has reacted. | 0.02 | The temperature is above zero, each form swaps out 100 times as fast as it reacts, and the raw run takes at most 20,000 steps. |
| `ideal_chain_squared` | `polymers` | Take every walk of N steps of length b on a cubic lattice, and average its squared length. | 0 | Always. |
| `entropic_pull` | `polymers` | Count the shapes of a chain on a line at two lengths, and read the pull from the loss. | 0.02 | The chain is stretched to less than a quarter of its full length, N b. |

The raw physics is a model too, and starts from the laws of a deeper program. Hard balls obey
Newton, and the wave in a well obeys Schrodinger. Most laws on the [map](world.md) have no raw
physics behind them yet, and are taken as given or checked against another formula. Nothing is
simulated for particles, nuclei, or the universe as a whole. Molecules with one atom in the middle
find their lengths, angles, and swings, but larger ones do not yet. The next ones to add are those
whose raw physics is already in the library.

## Ranges that are checked

"Holds when" on the [map](world.md) describes a whole program. These laws also compute their own
range and refuse any case outside it. A test keeps each line the same as the one in the code, and
checks that the library tries every law here both inside its range and outside it.

| Law | Program | Holds when |
| --- | --- | --- |
| `quarks_come_in_three_colors` | `strong_force` | The energy is between 5 and 40 GeV, well below the Z boson, so that only photons matter. |
| `flips_travel` | `spin_chains` | The ring has at least three spins, so each has two neighbours. |
| `copies_only_what_can_be_told_apart` | `quantum_information` | The circuit copies both states. |
| `box_levels` | `wells` | The particle's energy is below a thousandth of its rest energy. |
| `s_wave_binds` | `nuclear_force` | The depth, radius and mass are above zero, and the depth is under a tenth of m c^2. |
| `liquid_drop` | `binding` | The nucleus has at least 40 protons and neutrons. |
| `one_particle_sets_the_spin` | `shell_model` | One of the two numbers is magic, and the other is one more or one less than magic. |
| `decay_goes_downhill` | `decay` | This way to decay was measured, and so were the masses before and after. |
| `geiger_nuttall` | `alpha_tunnelling` | The numbers of protons and neutrons are both even, and it nearly always emits alphas. |
| `fermi_rule` | `beta_spectrum` | The nucleus has at most 10 protons, so that its pull on the electron is gentle. |
| `weisskopf_estimate` | `gamma_decay` | The photon has over 10 keV; below that, electrons of the atom take the energy. |
| `fine_structure_rule` | `fine_structure` | The nucleus has at most 10 protons. |
| `harder_to_ionize_to_the_right` | `periodic_trends` | The two atoms are in the same row of the table. |
| `smaller_to_the_right` | `periodic_trends` | The two atoms are in the same row of the table. |
| `larger_and_looser_below` | `periodic_trends` | The two atoms have the same number of outer electrons, in different rows. |
| `weak_acid` | `acids` | The acid makes at least a hundred times more H+ than water does. |
| `buffer` | `acids` | Both forms are at least a hundred times more common than H+ and OH-. |
| `dodging_is_found` | `coupled_clusters` | No two electrons leave their orbitals with an amount over 1/4, as in bonds at rest. |
| `gives_the_bond` | `density_functionals` | The rule is `sloped`, with rich orbitals, for a molecule of H, N, and O near its rest. That is where, for each spin, the lowest empty orbital is over 6 eV above the highest full one. |
| `pulls_as_measured` | `cloud_attraction` | The molecule has H, C, N, and O, and its empty orbitals are over 5 eV above the full ones. |
| `aromatic` | `conjugation` | The ring has an even number of atoms, so each electron can have a partner. |
| `one_high_level_takes_three_links` | `flat_molecules` | Every atom can be reached from every other along links. |
| `weak_levels_and_double_bonds_share_the_links` | `flat_molecules` | Every atom can be reached from every other along links. |
| `weak_levels_take_two_links` | `flat_molecules` | Every atom can be reached from every other along links, and has at most three. |
| `levels_at_zero_take_three_links` | `flat_molecules` | Every atom can be reached from every other along links, and has at most three. |
| `levels_at_zero_cost_double_bonds` | `flat_molecules` | Every atom can be reached from every other along links, and has at most three. |
| `outer_levels_need_double_bonds` | `flat_molecules` | No atom has more than three links, as for carbon in a flat molecule. |
| `one_ratio_for_all` | `superconductivity` | The attraction is weak: the gap is below 2 k T_c, which leaves out lead and mercury. |
| `clausius_clapeyron` | `phases` | The temperature is within 5% of the boiling point at one atmosphere. |
| `van_t_hoff` | `heat_and_pressure` | The change in heat capacity times the temperature span is under a tenth of the heat. |
| `ideal_mixture_balance` | `heat_and_pressure` | The total pressure is at most 100 bar. |
| `hooke` | `solids` | The solid stretches by less than a thousandth. |
| `dulong_petit` | `solids` | The solid is warmer than its Einstein temperature. |
| `matches_simulation` | `electron_gas` | The spacing is at most 100 Bohr radii. At about that, electrons settle into a crystal. |
| `collinear_three_body_ratio` | `orbits` | Three positive masses on a line in order 1-2-3, with Newtonian gravity. |
| `stokes_drag` | `viscous_flow` | The fluid must flow far more smoothly than in a tap: a Reynolds number below 0.1. |
| `faxen_force` | `uneven_flow` | The ball creeps: the Reynolds number of its speed against the fluid is below 0.1. |
| `faxen_torque` | `uneven_flow` | The ball turns slowly against the fluid: the Reynolds number of its rim is below 0.1. |
| `brownian_motion` | `diffusion` | The time is over a thousand times as long as a grain remembers its last push. |
| `blast_wave` | `blast_waves` | The pressure behind the front is over 10 times the pressure `outside`, ahead of it. |
| `currents_balance` | `circuits` | The circuit is at most a tenth as long as the waves its signals would make. |
| `voltages_balance` | `circuits` | The circuit is at most a tenth as long as the waves its signals would make. |
| `johnson_nyquist` | `noise` | The highest frequency is so low that h f is below a fiftieth of k T. |
| `hooge` | `flicker_noise` | The frequency is from 10 Hz to 30 kHz, and the sample has carriers (more than none). |
| `rayleigh` | `photon_scattering` | The particle is at most a tenth of a wavelength across. |
| `thin_lens` | `optics` | The opening is over 100 wavelengths wide, so light can be drawn as rays. |
| `fermat` | `least_time` | The nearest the light comes to a surface or an edge is over 100 wavelengths. |
| `equal_times` | `least_time` | The nearest the light comes to a surface or an edge is over 100 wavelengths. |
| `stoletov` | `photocurrents` | The current is below the Child and Langmuir limit of a flat gap, so no cloud forms. |
| `hellmann_feynman` | `energy_slopes` | H and dH are real symmetric matrices of one size at x, `index` counts a level of H from 0 at the bottom, and no other level touches it at x or a thousandth to either side. |
| `mean_field_closure` | `crowd_correlations` | Every other particle is distributed as a product with the particles in `who`, so each distribution of `who` with one more is the product of the two. |
| `momentum_is_conserved` | `mechanics` | Every speed is below a tenth of the speed of light. |
| `energy_of_motion` | `mechanics` | The speed is below a tenth of the speed of light. |
| `small_pendulum` | `oscillations` | The pendulum swings less than 0.1 radians, about 6 degrees, to each side. |
| `lagging_tide_moves_a_moon_out` | `tidal_friction` | The friction is above zero and the moon is at least 10 radii of the planet away. |
| `static_friction` | `rubbing` | The surfaces do not slide on each other. |
| `kinetic_friction` | `rubbing` | The surfaces slide on each other, at any speed above zero. |
| `resonance_peak` | `rubbing` | The damping is above zero and below sqrt(2 m k), so that the swing is widest at a frequency above zero. |
| `patches_keep_their_area` | `hamiltonian_motion` | Nothing rubs: the share of its momentum that a body loses each second is zero. |
| `kepler_third` | `orbits` | Gravity is weak: the orbit is over 1000 times larger than pull / c^2. |
| `pressure_holds_the_weight` | `star_interiors` | Gravity is weak: the layer is over 1000 times further out than G M / c^2. |
| `a_boiling_star_is_lit_by_protons` | `small_stars` | The star has 0.35 suns or less, and the electrons in its middle are not far above ideal. |
| `a_planet_hides_its_share_of_the_star` | `exoplanets` | The planet is smaller than the star. |
| `light_bends` | `curved_spacetime` | Light passes over 1000 times further out than pull / c^2. |
| `orbits_turn` | `curved_spacetime` | The closest point of the orbit is over 1000 times further out than pull / c^2. |
| `orbits_shrink` | `gravitational_waves` | The masses move slowly: one orbit takes over 10,000 times G M / c^3. |
| `friedmann` | `expansion` | Distances were over a hundredth of what they are today. |
| `hubble_law` | `expansion` | The galaxy moves away at less than a tenth of the speed of light. |
| `rolling_acceleration` | `turning_bodies` | The friction needed to keep the body from slipping is no more than the ground can give. |
| `top_precession` | `turning_bodies` | The top spins over 100 times faster than it precesses, and its sideways inertia is small. |
| `foucault_turn` | `turning_bodies` | The pendulum swings less than 0.1 radians, and its own turn is under 1% of the Earth's. |
| `clairaut` | `turning_bodies` | The outward acceleration at the equator is above zero, under a two-hundredth of gravity. |
| `doppler` | `waves` | The source is slower than sound, and the listener does not run away faster than sound. |
| `mach_cone` | `waves` | The source moves faster than sound, which is above zero. |
| `shallow_water` | `waves` | The water is under a twentieth of a wavelength deep, and the waves are 25 cm or longer. |
| `deep_water` | `waves` | The water is deeper than half a wavelength, and the waves are 25 cm or longer. |
| `harmonic` | `waves` | The mode is a whole number from 1 up, and the lowest note is above zero. |
| `closed_pipe_harmonic` | `waves` | The mode is a whole number from 1 up, and the lowest note is above zero. |
| `green` | `shoaling_waves` | The same range as for `shoaled_height`: the end height is only what is being checked. |
| `d_alembert` | `guided_motion` | The shift is not zero, and no constraint changes along it. |
| `feigenbaum_scaling` | `chaos` | The last gap, between the second and third values, is below a two-hundredth. |
| `full_map_exponent` | `chaos` | r is 4, and k is between 0 and 2^length - 1. |
| `grows_exponentially` | `chaos` | The first gap is above zero, the later one below a hundredth of a radian, and time is not negative. |
| `fourier` | `heat_flow` | The slab is at least a micrometre thick: in a thinner film heat can fly across unhindered. |
| `newton_cooling` | `heat_flow` | The body is within a sixtieth of its surroundings' absolute temperature of them, and the time constant is above zero and the time is not negative. |
| `linear_expansion` | `heat_flow` | The temperature changes by at most 30 K: a metal's coefficient then moves by under 5%. |
| `kirchhoff` | `heat_flow` | Both are for the same wavelength of light (and the same direction and polarization). |
| `convection_onset` | `heat_flow` | The layer is warmer below and at least ten times wider than deep, so sides hardly matter. |
| `laminar_plate` | `convection` | The flow stays smooth along the plate: a Reynolds number below 500,000 (from the length), and motion spreads in the fluid at least 0.6 times as fast as heat does: a Prandtl number of at least 0.6. |
| `zuber` | `convection` | The surface is at least ten times as wide as the capillary length, so the vapour leaves by waves and not by one bubble. The heat of boiling, the densities, and the tension are above zero, and the liquid is denser than its vapour. |
| `laplace` | `surfaces` | The smaller radius of the surface is at least 1 nm, and the tension is above zero. |
| `jurin` | `surfaces` | The tube is under two ninths of the capillary length wide, and the liquid wets it at an angle of at most 60 degrees. |
| `kelvin` | `surfaces` | The smallest radius of the surface is at least 9 nm, and the rest are above zero. |
| `film_pull` | `surfaces` | The tension and the length are above zero. |
| `rayleigh_plateau` | `surfaces` | The radius and the wavelength are above zero. |
| `biot_savart` | `currents` | The piece is shorter than a tenth of the distance from it to the place. |
| `cyclotron_law` | `charges_in_fields` | The speed is above zero and below a tenth of light's, and mass and field are above zero. |
| `drift_law` | `charges_in_fields` | The electric field is across the magnetic one, and E / B is below a tenth of light's. |
| `velocity_filter` | `charges_in_fields` | The speed is below a tenth of the speed of light, and the magnetic field is not zero. |
| `magnetic_mirror` | `charges_in_fields` | The circle is under a twentieth of the bottle, and the pitch sine is 3/5 up to below 1. |
| `long_coil` | `coils` | The coil is at least ten times as long as it is wide. |
| `curie_law` | `magnetic_materials` | The magnetic energy g mu_B S B is below a tenth of k T. |
| `curie_weiss` | `magnetic_materials` | The Weiss temperature is above zero, and the sample is at 3/2 of it or warmer. |
| `langevin_diamagnetism` | `magnetic_materials` | The atom has no net angular momentum, so only the diamagnetic part is left. |
| `stoner_wohlfarth_switching` | `remembering_magnets` | The anisotropy and the saturation are above zero, and the angle is from 0 to a quarter turn. |
| `bloch_wall_width` | `remembering_magnets` | The exchange stiffness and the anisotropy are above zero. |
| `bloch_wall_energy` | `remembering_magnets` | The exchange stiffness and the anisotropy are above zero. |
| `mean_field_neel_point` | `opposite_spins` | The coupling is above zero, there is a neighbour, and the spin is 1/2, 1, 3/2, ... |
| `curie_weiss_antiferromagnet` | `opposite_spins` | The Weiss temperature is above zero, and the sample is at five times it or warmer. |
| `pauli_paramagnetism` | `opposite_spins` | The electrons are degenerate: kT is at most a hundredth of the Fermi energy. |
| `landau_diamagnetism_of_free_electrons` | `opposite_spins` | The electrons are degenerate: kT is at most a hundredth of the Fermi energy. |
| `lever_rule` | `alloys` | The overall composition lies strictly between those of the two phases, the first below. |
| `miscibility_gap` | `alloys` | The heat of mixing and the temperature are above zero. |
| `on_the_ideal_lens` | `alloys` | The metals are listed, the first melts lower, and T is between their melting points. |
| `hume_rothery_size` | `alloys` | Radii are listed for both metals. |
| `spontaneous_magnetization` | `lined_up_spins` | Yang's formula needs a temperature below the critical one: sinh(2J/kT) above 1. |
| `mean_field_magnetization` | `lined_up_spins` | Mean field has a magnetic solution only when zJ is above kT. |
| `drude` | `conduction` | The field changes less than once in a tenth of a turn per collision: 2 pi f time < 1/10. |
| `hall` | `conduction` | An electron turns by less than a tenth of a radian between collisions: e B time / mass. |
| `wiedemann_franz` | `conduction` | The temperature is within 1 K of 273 K, and k T < E_Fermi / 10. The 30% is the spread of the table that it is tested on, and predicts nothing for metals outside that table. |
| `quantum_hall` | `conduction` | The filling is a whole number, and the level spacing is over ten times k T. |
| `balance_of_neutrons_and_protons` | `first_minutes` | The weak reactions are at least 20 times faster than the expansion. |
| `photons_hold_deuterium_back` | `first_minutes` | The temperature and baryons per photon are above zero, the deuterons are not negative, and the temperature is under a tenth of the rest energy of a nucleon. |
| `neutrons_end_up_in_helium` | `first_minutes` | The temperature and baryons per photon are above zero, neutrons per proton are not negative, and fewer than one photon per baryon can split a deuteron. |
| `saha` | `oldest_light` | The share is between 0 and 1, the temperature and atoms are above zero, and helium is under a hundredth ionised, so hydrogen gives nearly all the electrons. |
| `acoustic_angle` | `oldest_light` | The angle, horizon, and distance are above zero, and the angle is under a tenth of a radian, where an angle and its sine agree. |
| `tully_fisher` | `galaxies` | The mass is above zero, the flat speed is 50 km/s or more, or its bounds reach it, and those bounds stay above zero. |
| `einstein_ring` | `galaxies` | The angle and the distances are above zero, and the ring is under a hundredth of a radian across from its centre. |
| `tight_binding` | `bands` | The wave number is within pi / a of zero, where each state is listed once. |
| `effective_mass` | `bands` | The wave number is less than a quarter of one over the spacing. |
| `counting` | `bands` | The cell holds 1 to 4 electrons, both hops are above zero, and the cell has an odd number of electrons or the two hops differ by more than 2%. |
| `mass_action` | `bands` | Electrons are fewer than a twentieth of the states of the conduction band, and holes fewer than a twentieth of those of the valence band. |
| `junction_voltage` | `bands` | Both sides hold more than 500 n_i dopants, and the donors are fewer than a twentieth of the states of the conduction band and the acceptors of the valence band. |
| `shockley` | `bands` | The forward voltage is below the built-in step, so a barrier is left. |
| `square_law` | `semiconductors` | The gate is above threshold by at least 10 kT/e, the drain is not below the source, and the most that the drain takes off the channel, V_D or V_G - V_T if less, is at most a twentieth of the voltage that the critical field E_c makes along the channel, E_c L: velocity saturation then changes the current by at most 5%, as `channel_with_velocity_limit` finds it. |
| `dispersion` | `waves_of_atoms` | The wave is longer than two spacings: the wavenumber is at most pi over the spacing. |
| `sound_speed` | `waves_of_atoms` | The wave is more than 60 spacings long: the wavenumber times the spacing is below 1/10. |
| `gap_between_branches` | `waves_of_atoms` | The two masses differ. |
| `cold_solid` | `waves_of_atoms` | The temperature is below a fortieth of the Debye temperature. |
| `debye` | `waves_of_atoms` | The temperature is at least a quarter of the Debye temperature. |
| `debye_shielding` | `plasma` | The shielding sphere holds at least ten electrons, and an electron in the potential has less energy than k T. |
| `saha_equation` | `plasma` | The Debye sphere of the freed electrons holds at least ten of them. |
| `frozen_in_field` | `plasma` | The field takes 100 times longer to seep through the matter than the matter to move. |
| `lawson_criterion` | `plasma` | Bremsstrahlung is under a fifth of the helium heat, and the temperature is at most 100 keV, where the table of reactivities ends. |
| `low_energy_area` | `scattering` | The wave is slow: k times the scattering length is below 1/20 and k times the reach is below 1/10, and the length is not far below the reach: at least 50 k^2 reach^3. |
| `born_shift` | `scattering` | The well is shallow: k0 a is below 1/2. |
| `rutherford` | `scattering` | The two particles differ, the screen is wide (q L above 20), and Born holds: C / (hbar v) is below 1/10. |
| `trap_condensate_fraction` | `cold_atoms` | The temperature is at or below the transition temperature that counting gives, which is `transition_temperature` and not the large-N `critical_temperature`, and there are at least 10,000 atoms. |
| `doppler_floor` | `cold_atoms` | The atom has two levels: one ground state, so that `ground_sublevels` is 1. |
| `quantized_whirls` | `cold_atoms` | The phase of the condensate turns a whole number of times around the loop. |
| `larmor` | `radiating_charges` | The charge moves at under a fortieth of the speed of light. |
| `raoult` | `solutions` | The solvent is more than nine tenths of the molecules, and at most all of them. |
| `henry` | `solutions` | The dissolved gas is under 0.1 mol/L, which is under 0.2% of the molecules. |
| `solubility_product` | `solutions` | Concentrations stand in for activities to a fifth, by the law of Debye and Hueckel. |
| `common_ion_effect` | `solutions` | Concentrations stand in for activities to a tenth, by the law of Debye and Hueckel. |
| `debye_hueckel` | `solutions` | Charges multiply to at most 2, and that times the ionic strength is at most 0.006 mol/kg. |
| `extended_debye_hueckel` | `titrations` | The ions are single charges and the strength is at most 0.1 mol/kg. |
| `davies` | `titrations` | The ions are single charges and the strength is at most 0.2 mol/kg. |
| `ion_pairing` | `ion_pairs` | Ions of charge two, and a salt of 0.25 to 0.5 mol/kg, the span of the two measurements. |
| `klevens` | `ion_pairs` | An even chain of 8 to 14 carbon atoms, the lengths between the octyl and tetradecyl. |
| `oxidation_number_of` | `oxidation` | The species is drawn (or is one atom), and no bond in it is a close call. |
| `numbers_add_up_to_the_charge` | `oxidation` | There is one number for each atom of the species. |
| `electrons_lost_equal_electrons_gained` | `oxidation` | Every species in the reaction is drawn (or one atom), and no bond is a close call. |
| `half_reactions_add_up` | `oxidation` | The first half-reaction gives off electrons and the second takes them up. |
| `dissolves_in` | `oxidation` | The first couple is a metal and its ion, and the second takes up hydrogen ions. |
| `gibbs_energy_adds` | `oxidation` | The steps' half-reactions, added up, make the whole half-reaction, or several of it. |
| `disproportionates` | `oxidation` | The first half-reaction makes the species, and the second uses it up. |
| `eyring` | `barriers` | The barrier is over ten times the thermal energy, so few molecules are at the top. |
| `diffusion_limit` | `barriers` | At least one of the two is uncharged, so nothing pulls them together or pushes them apart. |
| `sustained_swing` | `catalysts` | A is from 1/2 to 2, and B is from 10% to 20% above 1 plus A squared, as was compared. |
| `no_faster_than_meeting` | `catalysts` | At least one of the two is uncharged, so nothing pulls them together or pushes them apart. |
| `encodes` | `genetic_code` | The gene is whole codons, begins with a start codon, and ends with its only stop. |
| `melts_within` | `dna_melting` | The salt is 1 M NaCl, for which the parameters were measured. |
| `carries` | `variants` | The file is on a reference genome on the list, and reads two of the listed bases there. |
| `born_lande` | `ionic_crystals` | Both elements are listed and differ in electronegativity by more than 1.7, and the Born exponent is from 5 to 12. |
| `spin_follows_the_gap` | `metal_complexes` | The ion is octahedral with 4 to 7 d electrons, the only counts that can fill either way, and its gap is not within 10% of the pairing energy, which is no test. |
| `spin_only` | `metal_complexes` | The ion is octahedral and its t_2g set is empty, half full, or full. |
| `eighteen_electrons` | `metal_complexes` | Every ligand is a pi acid, carbon monoxide, cyclopentadienyl, or cyanide, around a d-block metal: the rule is a tendency, and V(CO)6, ferrocenium and flat [Ni(CN)4]2- break it. |
| `rotation_lines_are_two_b_apart` | `molecular_spectra` | J is a whole number from 0, and the next turning term is under a millionth of the line. |
| `zaitsev` | `reaction_kinds` | An open-chain bromide with one Br, no carbon joined to four others, and ethoxide. |
| `proton_transfer` | `carbon_acids` | Both acids were measured in one solvent, water or DMSO, where their pKa share a scale. |
| `lowest_pka_leaves` | `carbon_acids` | All were measured in one solvent, and one has a pKa at least two units below every other. |
| `hammett` | `carbon_acids` | A meta group, or para with sigma from -0.25 to 0.3, in water, with an anchor above 0.3. |
| `more_carbons_steady_the_cation` | `carbon_cations` | Both are plain alkyl cations (no double bond beside the charge); `more` has more carbons. |
| `markovnikov` | `carbon_cations` | The alkene is drawn, and a measured energy is listed for every cation a proton can make. |
| `the_roads_run_in_opposite_orders` | `carbon_cations` | Both alkyl groups have a rate on both roads, and `more` has more carbons by the carbon. |
| `a_hydride_shift_goes_to_the_steadier_cation` | `carbon_cations` | A measured energy is listed for both cations. |
| `huckel_and_mobius` | `closing_rings` | The ring has 3 or more atoms, and an even number of electrons, no more than the atoms. |
| `light_swaps_the_rule` | `closing_rings` | The ring has 3 or more atoms, and an even number of electrons, no more than the atoms. |
| `suprafacial_cycloaddition` | `closing_rings` | Two flat chains of pi electrons, each with a pair or more, in a ring of up to 16 atoms. |
| `electrocyclic_closing` | `closing_rings` | The chain has an even number of atoms, from 4 to 16. |
| `a_rate_carries_to_another_temperature` | `closing_rings` | The rates, the barrier and the temperatures are above zero, and the new temperature is within a fifth of the known one. |
| `share_follows_count_times_reactivity` | `radical_chains` | The share is at least 10%, and the temperature is above zero and within 20 K of the one the reactivities were set at. |
| `product_ratio` | `competing_products` | The temperature is above zero. |
| `a_beat_grows_as_the_sideways_push_says` | `invented_forces` | The sideways push has only parts with `w` and `uw`, and not exactly 2 of `uw`. |
| `a_mirror_leaves_no_rhythm` | `invented_forces` | The force is the same in a mirror, and its sideways push has not exactly 2 of `uw`. |
| `freely_rotating_chain` | `polymers` | The cosine of the angle between one bond and the next is above -1 and below 1. |
| `flory_size` | `polymers` | The dimension is a whole number from 1 to 4, and the chain is swollen beyond N^(1/2) b. |
| `rubber_stress` | `polymers` | The strands are not taut: 16 times the stretch squared is below their number of steps. |
| `carothers` | `polymers` | The extent of reaction is at least 0 and below 1, so every chain is still of a size. |
| `vogel_fulcher_tammann` | `glasses` | The temperature gives a viscosity between the least and the most that the fit was made on. |
| `arrhenius_flow` | `glasses` | The temperature gives a viscosity between the least and the most that the fit was made on. |
