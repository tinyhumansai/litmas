# Chemlean

**A simple, agent-friendly programming language to understand our world.**
Specialized for chemistry, physics, and quantum mechanics.

In Chemlean you write down something you believe about the physical world, and the computer checks
it. You can say that a reaction balances, that a satellite at 9 km/s stays in orbit, or that liquid
oxygen sticks to a magnet. If a claim is false, the checker names the line and says what is wrong.

It comes with a library of over 160 programs that describe nature, from quarks to the expansion of
the universe. Your own programs can build on any of them.

Chemlean is written inside Python, so if you can read a little Python you can read it. Programs are
files whose names end in `.chem.py`.

- [Learn it](https://tinyhumansai.github.io/totum/learn/) in fifteen minutes
- [Try it in your browser](https://tinyhumansai.github.io/totum/play/), with nothing to install
- [Read the documentation](https://tinyhumansai.github.io/totum/)
- [Ask and share in the forum](https://github.com/tinyhumansai/chemlean/discussions), or
  [talk to us on Discord](https://discord.tinyhumans.ai/)

## A first program

This one burns methane, the main part of natural gas. Save it as `burn.chem.py`:

```python
from chemlean import *

# Build molecules from atoms. `H * 4` is four hydrogen atoms.
methane = molecule(C + H * 4)
oxygen = molecule(O * 2)
carbon_dioxide = molecule(C + O * 2)
water = molecule(H * 2 + O)

# `>>` is the arrow of a reaction. This line is an error unless both sides have
# the same atoms and the same charge.
burn = reaction(methane + 2 * oxygen >> carbon_dioxide + 2 * water)

# An assert is a claim on one line. `exact` keeps 18.015 from being rounded.
assert mass(water) == exact("18.015")


# A theorem is a claim with a name, and can take several steps.
@theorem
def oxygen_runs_out():
    # Start with 5 methane and 6 oxygen, and let the reaction happen until it stops.
    after = simulate([burn], 5 * methane + 6 * oxygen, steps=100)
    # Each methane uses two oxygen, so three burn and two are left over.
    return amount(oxygen, after) == 0 and amount(methane, after) == 2


# The program starts here, but only if every claim above is true.
@main
def burn_methane():
    # `balance` finds the numbers for you.
    print(balance(methane + oxygen >> carbon_dioxide + water))  # CH4 + 2 O2 -> CO2 + 2 H2O
```

Then check it. With [uv](https://docs.astral.sh/uv/) there is nothing to install first:

```sh
uvx chemlean burn.chem.py
```

```text
CH4 + 2 O2 -> CO2 + 2 H2O
burn.chem.py: ok (1 assertions, 1 theorems)
```

Now forget the two numbers in the reaction, and write
`burn = reaction(methane + oxygen >> carbon_dioxide + water)`. The checker counts the atoms and
tells you which ones do not add up:

```text
burn.chem.py:11: error: not balanced: CH4 + O2 -> CO2 + H2O
  H: 4 on the left, 2 on the right
  O: 2 on the left, 3 on the right
```

Common molecules, these four included, are already defined, so from here on the examples just use
them.

## Install it

```sh
uv tool install chemlean   # the `chemlean` command, on its own
pip install chemlean       # or into a Python 3.11 or later environment
```

It has no other dependencies. Give it a file or a folder:

```sh
chemlean burn.chem.py
chemlean my_programs
```

Checking a program runs it as Python, so only check programs you trust.

## What you can write

### Molecules with bonds

A formula is enough to balance a reaction or weigh something. But drinking alcohol and an old
anaesthetic have the same formula, and only their bonds tell them apart. Draw bonds with `-`:

```python
from chemlean import *

# Brackets hang atoms from another atom, so `C(H * 3)` is a carbon with three hydrogens.
drinking_alcohol = molecule(C(H * 3) - C(H * 2) - O - H)
anaesthetic = molecule(C(H * 3) - O - C(H * 3))

# The same atoms, joined differently.
assert formula(drinking_alcohol) == formula(anaesthetic)
assert drinking_alcohol != anaesthetic

# SMILES is how chemists write molecules as text. It can be read too.
assert drinking_alcohol == read_smiles("OCC")
```

### Numbers with units

Units follow along in every step. Adding joules to kelvin is an error. Dividing whole numbers is
exact: `1 / 10` is one tenth, and not the nearest number a computer can store. Use `//` to count
whole things.

```python
from chemlean import *

# How long does a kettle take to heat a mug of water from 20 to 100 degrees?
water_in_mug = quantity("250 g")
heat_needed = quantity("4.184 J/g/K")  # to warm one gram by one degree
kettle = quantity("2 kW")

time = water_in_mug * heat_needed * quantity("80 K") / kettle

# Grams and degrees cancel, and watts are joules per second, so a time is left.
assert quantity("41 s") < time < quantity("42 s")
```

Measured numbers carry their error with them. If the error is too large to decide a claim, the
checker says so and does not guess.

## The laws of nature

[`src/lib/`](https://github.com/tinyhumansai/chemlean/blob/main/src/lib) describes the physical
world in the language itself. There is a folder each for particles, quantum mechanics, nuclei,
atoms, chemistry, the chemistry of life, matter in bulk, fields, motion, astronomy, and the cosmos. `use` brings in one
program by name:

```python
from chemlean import *

gases = use("gases")
phases = use("phases")

# How much room does a mole of gas take, at freezing point and normal pressure?
volume = gases.ideal_gas_volume(quantity("1 bar"), quantity("1 mol"), quantity("273.15 K"))
assert quantity("22.7 L") < volume < quantity("22.8 L")

# Is it a liquid or a gas in an ordinary room?
assert phases.state(water) == phases.liquid
assert phases.state(oxygen) == phases.gas
```

Most laws only work within a range. Where that range can be computed, using a law outside it is an
error. The [map of the world](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/world.md)
lists every program, where its laws stop holding, and which deeper theory takes over there. It also
lists what is still missing, and what nobody knows.

Some programs go down to the equations themselves. One differentiates a field and checks it against
Maxwell's equations. Another works out the curvature of spacetime around a black hole, and finds
that Einstein's equation holds exactly.

### Formulas, compared with the real thing

A formula is a shortcut for something that happens step by step. The library checks its shortcuts
against a simulation: light bounces between two mirrors that are pushed, molecules collide in a box,
two stars pull on each other. The results must match E = m c^2, the ideal gas law, and Kepler's law.
After that the formula answers alone, often thousands of times faster.

```python
from chemlean import *

orbits = use("orbits")
sun = orbits.sun

# Two stars as heavy as the Sun, three times as far apart as the Earth and the Sun,
# on an orbit that is stretched a little (0.3, where 0 is a circle).
stars = quantity("3 au"), exact("0.3"), sun.pull, sun.pull

# How long one round takes, by the formula.
year = orbits.two_body_period(*stars)

# `gap` also moves the stars step by step, and says how far the formula is off.
assert orbits.two_body_period.gap(*stars) < exact("0.0001")
```

A single motion from an exact start can be shown to exist, to be the only one, and to stay in boxes
for a whole time. `encloses` follows it in steps, and the checker works every box out again.

```python
from chemlean import *

x, v = unknown("x"), unknown("v")


@theorem
def the_spring_after_one_unit():
    return encloses(
        [(x, v), (v, -x)],
        start=[x == 1, v == 0],
        time=1,
        steps=100,
        goal=[x > exact("0.5402"), x < exact("0.5404")],
        always=[x > 0, x < 2],
    )
```

### Let time run

Some things have no formula. Put them into a world, say which rules act on them, and go to any
moment, forwards or backwards:

```python
from chemlean import *

bodies = use("moving_bodies")

# A ball of 1 kg, 20 metres up, not moving yet.
ball = bodies.body(quantity("1 kg"), [quantity("20 m")], [quantity("0 m/s")])

# Two rules act on it: it moves, and it falls.
start = world().add("ball", ball).let(bodies.moves, bodies.falls)

# Two seconds later it has almost reached the ground.
later = start.after(quantity("2 s"))
assert later.ball.place[0] < quantity("0.4 m")

# Run time backwards, and everything is where it was.
assert later.before(quantity("2 s")) == start
```

A magnet steers an electron round in a circle. After half a turn, which takes 18 billionths of a
second, it comes straight back:

```python
from chemlean import *

fields = use("charges_in_fields")
electron, e = use("particles").electron, use("constants").elementary_charge
still, off = quantity("0 m/s"), quantity("0 T")

# It starts along x at a million metres per second. The magnetic field points along z.
speed = [quantity("1e6 m/s"), still, still]
fired = fields.charged_body(electron.mass, -e, [quantity("0 m")] * 3, speed)
steered = fields.pushed_by(magnetic=(off, off, quantity("1 mT")))

start = world(tick=quantity("100 ps")).add("electron", fired).let(fields.moves, steered)

# Just as fast as before, and the other way.
assert start.after(quantity("17.9 ns")).electron.velocity[0] < quantity("-0.999e6 m/s")
```

Fluids flow the same way, cell by cell, by the equations of Navier and Stokes. In
[one example](https://github.com/tinyhumansai/chemlean/blob/main/examples/world_in_time.chem.py),
sand sinks through whirling water. The flow around each grain is too fine to follow, so a formula
for its drag stands in for it, and the program checks that this makes no difference.

### Molecules from nothing but nuclei and electrons

The library can solve atoms and small molecules from quantum mechanics. You give it the nuclei, how
far apart they are, and how many electrons are unpaired. Here it finds out why liquid oxygen sticks
to a magnet:

```python
from chemlean import *

orbitals = use("molecular_orbitals")

distance = exact("2.28")  # As measured. The unit is the size of a hydrogen atom.

# Electrons are small magnets. In pairs they cancel, and two unpaired ones do not.
magnetic = orbitals.in_pairs(O, O, distance, unpaired=2)
all_paired = orbitals.in_pairs(O, O, distance)

# Nature takes the lower energy, so oxygen is magnetic.
assert magnetic.energy < all_paired.energy
```

Electrons also dodge each other, and that helps to hold molecules together. In nitrogen, taking it
into account makes the bond more than three times stronger:

```python
from chemlean import *

orbitals = use("molecular_orbitals")
correlation = use("electron_correlation")

# First each electron feels only the average of the others. Then they dodge each other.
nitrogen = orbitals.in_pairs(N, N, exact("2.07"))
dodging = correlation.correlated(nitrogen, cutoff=exact("1e-4"))
# The strength of a bond is the energy it takes to pull the atoms apart.
apart = 2 * orbitals.alone(N, unpaired=3)
assert apart - dodging.energy > 3 * (apart - nitrogen.energy)
```

In benzene the electrons can be arranged in 24 million billion ways, so listing them is hopeless.
But most are several separate events at once, and `coupled_clusters` only needs to know each event.
[`examples/benzene.chem.py`](https://github.com/tinyhumansai/chemlean/blob/main/examples/benzene.chem.py)
finds how much stronger benzene is than its bonds.
[`examples/carbon_monoxide_and_steam.chem.py`](https://github.com/tinyhumansai/chemlean/blob/main/examples/carbon_monoxide_and_steam.chem.py)
works out a heat of reaction where bond energies fail. Five such heats were 4 to 14 kJ/mol off.

Most computed chemistry uses only the density of the electrons (density functional theory). Nobody
knows the exact rule for its energy, but good guesses cost little and get bonds nearly right.
[`examples/bond_strengths.chem.py`](https://github.com/tinyhumansai/chemlean/blob/main/examples/bond_strengths.chem.py)
compares three of them. Nitrogen comes out at 994 kJ/mol, where 958 is measured. Oxygen is a fifth too
strong, and for bonds that are pulled apart the library refuses to use them.

Two molecules that share no bond still pull on each other, because their electrons sway together. For two
hydrogen atoms far apart, at a distance R, the pull is C / R^6. The Schrodinger equation alone puts C
between two exact fractions, here in atomic units (hartrees, with R in Bohr radii of 0.0529 nm):

```python
from chemlean import *

low, high = use("far_atoms").london_constant()
assert exact("6.4990") < low < high < exact("6.4992")
```

This leaves out terms that are 10% at 14 Bohr radii (0.74 nm) and less beyond. From some hundred Bohr
radii on the pull falls faster, as it takes time to arrive. For real molecules it is added to density
functional theory: with the functional PBE, two methanes 0.37 nm apart hold together only with it, if 1.8
times too strongly ([example](https://github.com/tinyhumansai/chemlean/blob/main/examples/why_methane_condenses.chem.py)).

Molecules also find their own shape. Put the nuclei of ammonia down unevenly, and their electrons
push them into a low pyramid. Chemists get nearly the same angle by counting groups of electrons,
which keep as far apart as they can. Chemlean holds that rule against the nuclei:

```python
from chemlean import *

bond_angle = use("bond_angles").bond_angle

# One nitrogen with three hydrogens, which move until nothing pushes them any more.
simulated = bond_angle.raw(N, (H, H, H))  # 104 degrees, and 106.7 when measured
counted = bond_angle(N, (H, H, H))  # 109.5 degrees, for 3 bonds and 1 pair of electrons
assert abs(counted / simulated - 1) < exact("0.06")
```

Water then swings in three ways, the colors of infrared light that it takes in. The program moves
each nucleus a little, and asks the electrons how the energy rises. Each swing alone is 8 to 32% too
fast. Electrons that dodge each other brought that to 6%, in one run. Two compared are closer:

```python
from chemlean import *

vibrations = use("molecule_vibrations")

# The second number counts the protons and neutrons. Heavy water has heavy hydrogen in it.
light = vibrations.swings((O, 16), ((H, 1), (H, 1)))
heavy = vibrations.swings((O, 16), ((H, 2), (H, 2)))
# The slowest is the angle that opens and closes. Heavy water has 0.730 of it here, and 0.739 measured.
assert abs(heavy[0] / light[0] - exact("0.739")) < exact("0.01")
```

For molecules of two atoms, `moving_nuclei` finds the length of the bond and how fast it swings.

### Laws that a search found

One search looked at every way to link up to 14 carbon atoms in a flat molecule, and at the levels of their shared electrons.
Another made up forces, and asked which ones give two bodies a rhythm. An AI wrote the proofs, which no mathematician has checked:

```python
from chemlean import *

flat, forces = use("flat_molecules"), use("invented_forces")

links = [(a, (a + 1) % 10) for a in range(10)] + [(0, 5)]  # naphthalene: two rings share a side
# At most (11 + 1) / 3 levels lie higher than the empty level of a double bond.
assert flat.one_high_level_takes_three_links(10, links)

# Pairs that grow and turn near u = 0 and w = 2 are caught between two fences, and keep a rhythm.
assert forces.rhythms_shown(forces.turning_drag, (0, 2), [1, exact("2.5")], 200) == 1
```

We do not know whether they are new. The stories of [the molecules](https://github.com/tinyhumansai/chemlean/blob/main/docs/research/flat-molecules/README.md)
and [the forces](https://github.com/tinyhumansai/chemlean/blob/main/docs/research/invented-forces/README.md) say where we looked, what is open, and how the searches fooled us.

### Stars, planets, and black holes

The same laws reach the sky. In a white dwarf, the rest of a star like the Sun, only electrons that
refuse to share a state hold up the weight, and it comes out about as large as the Earth. Light that
comes too close to a black hole is caught, which gives the shadow in the pictures of 2019 and 2022.
A star like the Sun gets 94% of the real power, once one number is set to give it the right size:

```python
from chemlean import *

dead_stars, paths, stars = use("compact_stars"), use("black_hole_paths"), use("ageing_stars")

# This one weighs 0.573 suns, as much as 40 Eridani B, a white dwarf near us.
dwarf = dead_stars.white_dwarf_of(exact("0.573") * use("stars").solar_mass)
assert abs(dwarf.radius / use("orbits").sun.radius - exact("0.0130")) < exact("0.0003")

# How far to the side of the hole light is aimed. The unit is half the radius of the hole.
assert paths.is_caught(exact("5.19")) and not paths.is_caught(exact("5.20"))

young = stars.new_star(1)
for star in (young, stars.older(young, stars.sun_age)):  # at birth, and today
    print(stars.look(star).power, "suns")  # 0.6716474599 suns, and then 0.9395577095 suns
```

With the force between neutrons taken from experiments on nuclei, the heaviest neutron star has 1.5
to 2.1 suns. The heaviest pulsar weighed by radio timing has 2.08(7), and one weighed by the light
of its partner has 2.35(17), which would ask for stiffer matter. The
[planets](https://github.com/tinyhumansai/chemlean/blob/main/src/lib/astronomy/solar_system.chem.py)
turn each other's orbits a little, and leave 42 arcseconds a century of Mercury's to Einstein.
[Eleven nuclear reactions](https://github.com/tinyhumansai/chemlean/blob/main/src/lib/cosmos/light_nuclei.chem.py)
leave the young universe with the helium that is seen, and with three times too much lithium.
[Experiments](https://github.com/tinyhumansai/chemlean/blob/main/examples/experiments/README.md)
draw a black hole, find a planet of another star, and see in the galaxies of 1929 that space grows.

### The chemistry of life

[`biochemistry`](https://github.com/tinyhumansai/chemlean/blob/main/src/lib/biochemistry) has the
molecules of metabolism, the ten steps of glycolysis, and the energy eQuilibrator measured for them:

```python
from chemlean import *

pathways, energy = use("pathways"), use("bioenergetics")
assert pathways.made(use("metabolites").atp, pathways.glycolysis) == 2  # two ATP per glucose
assert energy.atp_split_at_millimolar < energy.atp_split  # more in a cell than at 1 M
```

### Genes and genomes

DNA, RNA, and proteins are written as letters, and anything else is refused. `read_fasta` reads
sequence files, and `read_genotypes` reads the raw file of 23andMe or AncestryDNA on your computer:

```python
from chemlean import *

gene = dna("ATGGTGCAT")
assert gene.reverse_complement() == dna("ATGCACCAT")
assert gene.transcribed() == rna("AUGGUGCAU")
```

## Famous experiments

[`examples/experiments/`](https://github.com/tinyhumansai/chemlean/blob/main/examples/experiments)
repeats experiments that changed physics and chemistry, such as the eclipse that made Einstein
famous, the first chain reaction, and the first teleportation. Each compares the library with a
published measurement or a step-by-step simulation, and says where they disagree.

In the [double slit](https://github.com/tinyhumansai/chemlean/blob/main/examples/experiments/double_slit.chem.py),
electrons are fired one at a time at a wall with two slits. This is the heart of it:

```python
from chemlean import *

matter_waves = use("matter_waves")
superposition = use("superposition")
decoherence = use("decoherence")
electron = use("particles").electron

# Electrons are also waves. This is the length of theirs, at the energy of the real experiment.
wavelength = matter_waves.wavelength_at_energy(electron.mass, quantity("600 eV"))
slit_width, screen_distance = quantity("62.3 nm"), quantity("240 mm")


def through(slit_position, spot):
    """The amplitude to reach a spot through one slit. Squared, it is a chance."""
    return matter_waves.opening_amplitude(
        slit_position, slit_width, spot, screen_distance, wavelength, strips=24
    )


# Look at one spot, 20 micrometres from the middle of the screen. There are two ways to it.
spot = quantity("20 um")
ways = [through(quantity("-136.3 nm"), spot), through(quantity("136.3 nm"), spot)]

# If nothing records which slit the electron took, the two ways almost cancel: a dark stripe.
unseen = superposition.chance(ways)
# If something does record it, the chances add, and the stripe is gone.
seen = superposition.chance_if_recorded(ways)
assert unseen < seen / 4

# If half of the interference is left, the stripe is only faint.
faint = decoherence.chance(ways, exact("1/2"))
assert unseen < faint < seen
```

The full program fires 3000 of them and draws where they land:

```text
Both slits open, 3000 electrons
                                          ##
                               #         ###         #
                              ####      #####       ####
                   ###       ######    #######    ######        ##
                  ######    #######   ########    #######    ######
     ######### ###########################################  ########## ########
```

## What a checked claim means

Claims are checked by exact computation, or with guaranteed bounds on the error of measured numbers,
roots, and waves. Hidden rounding never decides one.

There are limits. A theorem is a fact about the molecules and mixtures that it names. It can be about
[every mass, distance, or speed at once](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/every-case.md), [by cases at an `if`](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/cases.md), [any number of steps](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/every-case.md#any-number-of-steps), [motion with sudden changes](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/every-case.md#through-sudden-changes), [amounts that a reaction never uses up](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/every-case.md#what-never-runs-out), [speeds that settle](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/every-case.md#what-it-settles-at), [the integral of an exhibited antiderivative](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/integrals.md), [how far two nearby motions drift apart](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/growth.md), and [every motion from a box](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/orbits.md), each with [a proof that a second program can check](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/certificates.md),
but not about every reaction. It takes the laws of nature as
given, and tests cases against them without proving them. It also cannot know whether a balanced
reaction really happens. An
[early decision](https://github.com/tinyhumansai/chemlean/blob/main/docs/adr/0002-embed-the-language-in-python.md)
explains why, and the [roadmap](https://github.com/tinyhumansai/chemlean/blob/main/ROADMAP.md) has what is missing. A program can also [search for laws](https://github.com/tinyhumansai/chemlean/blob/main/docs/learn.md#search-and-keep-every-guess), and
[leave a step of a proof open](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/sorry.md).

## Use it with an agent

The whole language fits on one page, which is published as plain text at
[`llms.txt`](https://tinyhumansai.github.io/totum/llms.txt). Give that to your agent. The checker
prints problems as `file:line: error: message` and exits with code 1. It reports every false claim
in one run, so an agent can fix them all before it tries again.

## Work on Chemlean

```sh
git clone https://github.com/tinyhumansai/chemlean
cd chemlean
uv sync
uv run chemlean examples                      # every program in a folder
uv run chemlean examples/combustion.chem.py   # one program
```

The [language reference](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/language.md)
lists everything a program can say, [values](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/values.md)
what each word gives back, and [the command](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/command.md)
every option. [`examples/`](https://github.com/tinyhumansai/chemlean/blob/main/examples) has complete programs.
[CONTRIBUTING.md](https://github.com/tinyhumansai/chemlean/blob/main/CONTRIBUTING.md) explains how to send a change.

## License

GPL-3.0-only. See [LICENSE](https://github.com/tinyhumansai/chemlean/blob/main/LICENSE).
