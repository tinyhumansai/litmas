"""Orbits of a light body around a heavy one (Kepler and Newton).

Gravity is written as `pull`: the gravitational constant times the heavy mass. Astronomers
measure that product far better than either factor.
"""

from totum.units import middle

_c = use("constants").speed_of_light
_bodies = use("interacting_bodies")
_counting = use("counting")

# Conventional values, exact by definition (IAU 2015 Resolution B3).
sun = thing(
    "Sun",
    pull=quantity("1.3271244e20 m^3 s^-2"),
    radius=quantity("6.957e8 m"),
    brightness=quantity("3.828e26 W"),
    temperature=quantity("5772 K"),
)
earth = thing("Earth", pull=quantity("3.986004e14 m^3 s^-2"), radius=quantity("6378.1 km"))
jupiter = thing("Jupiter", pull=quantity("1.2668653e17 m^3 s^-2"), radius=quantity("71492 km"))


def _path(name, half_length, eccentricity):
    """A named orbit, from its half length and its eccentricity: 0 for a circle,
    near 1 if long.
    """
    return thing(name, half_length=quantity(half_length), eccentricity=exact(eccentricity))


# Average orbits for the year 2000 (JPL, https://ssd.jpl.nasa.gov/planets/approx_pos.html).
# `half_length` is the semi-major axis: half the longest distance across the ellipse.
mercury_orbit = _path("orbit of Mercury", "0.38709927 au", "0.20563593")
venus_orbit = _path("orbit of Venus", "0.72333566 au", "0.00677672")
earth_orbit = _path("orbit of Earth", "1.00000261 au", "0.01671123")
mars_orbit = _path("orbit of Mars", "1.52371034 au", "0.09339410")
jupiter_orbit = _path("orbit of Jupiter", "5.20288700 au", "0.04838624")
saturn_orbit = _path("orbit of Saturn", "9.53667594 au", "0.05386179")
uranus_orbit = _path("orbit of Uranus", "19.18916464 au", "0.04725744")
neptune_orbit = _path("orbit of Neptune", "30.06992276 au", "0.00859048")


def _weak(pull, distance):
    """Whether gravity is weak at this distance: over 1000 times pull / c^2.

    Pull / c^2 is half the radius of a black hole of that mass, so this keeps
    far away from one.
    """
    return pull * 1000 < distance * _c**2


def _weak_gravity(period, half_length, pull):
    """Gravity is weak: the orbit is over 1000 times larger than pull / c^2."""
    return _weak(pull, half_length)


def _collinear(m1, m2, m3, r12, r23):
    """Three positive masses on a line in order 1-2-3, with Newtonian gravity."""
    shortest = r12 if r12 < r23 else r23
    return (m1 > 0 * m1 and m2 > 0 * m2 and m3 > 0 * m3
            and r12 > 0 * r12 and r23 > 0 * r23
            and _weak(m1 + m2 + m3, shortest))


def orbit_period(half_length, pull):
    """How long one orbit takes, whatever its shape."""
    return 2 * pi * sqrt(half_length**3 / pull)


@law(when=_weak_gravity)
def kepler_third(period, half_length, pull):
    """The period squared grows as the cube of the size of the orbit."""
    return agrees(period**2 * pull, 4 * pi**2 * half_length**3)


@law(when=_collinear)
def collinear_three_body_ratio(m1, m2, m3, r12, r23):
    """For three masses m1, m2, m3 on a line in order 1-2-3,
    there is exactly one positive ratio r23/r12 such that the
    configuration maintains its shape under Newtonian gravity
    (the Lagrange-Euler collinear solution).
    The ratio satisfies the Euler quintic equation:
    (m1+m2)(r23/r12)^5 + (3m1+2m2)(r23/r12)^4 + (3m1+m2)(r23/r12)^3
    = (m2+3m3)(r23/r12)^2 + (2m2+3m3)(r23/r12) + (m2+m3)."""
    rho = r23 / r12
    lhs = (m1 + m2) * rho**5 + (3*m1 + 2*m2) * rho**4 + (3*m1 + m2) * rho**3
    rhs = (m2 + 3*m3) * rho**2 + (2*m2 + 3*m3) * rho + (m2 + m3)
    return agrees(lhs, rhs)


def distance_at(path, angle):
    """The distance from the heavy body, at an angle from the closest point (Kepler's first law).

    The path is a closed ellipse: after a full turn it returns to where it began. In reality
    it turns slightly, which `curved_spacetime` describes.
    """
    e = path.eccentricity
    return path.half_length * (1 - e**2) / (1 + e * cos(angle))


def orbit_speed(distance, half_length, pull):
    """The speed at a distance from the heavy body, from conservation of energy."""
    return sqrt(pull * (2 / distance - 1 / half_length))


@law
def equal_areas(near, speed_near, far, speed_far):
    """At its closest and furthest points, distance times speed is the same (Kepler's second)."""
    return agrees(near * speed_near, far * speed_far)


def follow_past(pair, both, parts):
    """Follow two bodies that pull on each other from their closest point, for half an orbit.

    Gives the time and the state after each step. A step is a share of the time that it takes to
    move by as much as they are apart, and `parts` says how small. So steps are short where the
    bodies rush past each other. `both` is their pull together.
    """
    _counting.no_truth_values(parts=parts)

    def pace(now):
        """How long the next step is: sqrt(r^3 / pull), the time scale of an
        orbit this size.
        """
        # The step needs no error bound: it is only chosen, so its middle is
        # taken.
        square = sum((a - b) ** 2 for a, b in zip(now[0].place, now[1].place, strict=True))
        return middle(sqrt(square * sqrt(square) / both)) / parts

    # The time since the start.
    passed = 0

    # A circle takes pi times `parts`, and an eccentricity of 0.99 not quite twice as many.
    for count, (step, now) in enumerate(_bodies.follow_closely(pair, _bodies.gravity(1), pace)):
        passed = step + passed if count else step
        yield step, passed, now

        # Half an orbit is done once the second body has crossed back over the
        # long axis.
        if now[1].place[1] - now[0].place[1] < 0 * now[0].place[1]:
            return
        if count > 20 * parts:
            raise ChemError("these bodies do not come back, or their orbit is too stretched")


def _follow_two_bodies(half_length, eccentricity, pull_a, pull_b):
    """Let two bodies pull on each other, step by step, and time them from closest to furthest."""
    both = pull_a + pull_b

    # Start at the closest point, where the distance is the half length times 1
    # - e.
    near = half_length * (1 - eccentricity)
    still = 0 * orbit_speed(near, half_length, both)

    # Weighing each body by its own pull makes the gravitational constant 1.
    pair = [
        _bodies.body(pull_a, (0 * near, 0 * near), (still, still)),
        _bodies.body(pull_b, (near, 0 * near), (still, orbit_speed(near, half_length, both))),
    ]

    # Only the last step matters: the time it ended, and where both bodies were.
    *_, (_, passed, (one, other)) = follow_past(pair, both, 300)

    # It crossed the line through both ends of the ellipse during the last step.
    over = (other.place[1] - one.place[1]) / (other.velocity[1] - one.velocity[1])

    # Back up to that crossing. Closest to furthest is half an orbit, so double
    # it.
    return 2 * (passed - over)


def _closed_and_weak(half_length, eccentricity, pull_a, pull_b):
    """The eccentricity is at most 0.9, and the orbit is over 1000 times larger than pull / c^2."""
    return 0 <= eccentricity <= exact("0.9") and _weak(pull_a + pull_b, half_length)


# A body so light that it hardly pulls back: Kepler's own case.
_light = quantity("1 m^3 s^-2")


@reduction(
    of=_follow_two_bodies,
    when=_closed_and_weak,
    # Earth around the Sun; Mercury, almost without pull; two equal suns; the
    # Moon around Earth, with about 1/81 of its mass; and an orbit stretched as
    # far as the range allows.
    tried=[
        (earth_orbit.half_length, earth_orbit.eccentricity, sun.pull, earth.pull),
        (mercury_orbit.half_length, mercury_orbit.eccentricity, sun.pull, _light),
        (quantity("1 au"), exact("1/2"), sun.pull, sun.pull),
        (quantity("384400 km"), exact("0.0549"), earth.pull, earth.pull / 81),
        (quantity("1 au"), exact("0.9"), sun.pull, earth.pull),
    ],
    within=exact("0.0001"),
)
def two_body_period(half_length, eccentricity, pull_a, pull_b):
    """Two bodies circle each other in a time set by their distance and their pulls together.

    The shape of the orbit does not matter (Kepler's third law, as Newton corrected it). That holds
    for every orbit that closes, but steps cannot follow the most stretched ones closely enough.
    """
    return orbit_period(half_length, pull_a + pull_b)


def escape_speed(pull, distance):
    """The speed needed to leave for good, without air and without thrust after the start."""
    return sqrt(2 * pull / distance)


@theorem
def a_year_is_about_365_and_a_quarter_days():
    """Kepler's period for Earth's orbit is the year measured against the stars,
    365.256 days.
    """
    year = orbit_period(earth_orbit.half_length, sun.pull)
    return abs(year - quantity("365.256 day")) < quantity("0.005 day")


@theorem
def mercury_goes_round_in_88_days():
    """Mercury, the closest planet to the Sun, goes round in about 88 days."""
    period = orbit_period(mercury_orbit.half_length, sun.pull)
    return abs(period - quantity("87.97 day")) < quantity("0.01 day")


@theorem
def the_period_obeys_kepler():
    """The period of Mars, worked out from its orbit, fits Kepler's
    third law.
    """
    size = mars_orbit.half_length
    return kepler_third(orbit_period(size, sun.pull), size, sun.pull)


@theorem
def two_equal_stars_circle_faster_than_kepler_said():
    """Kepler's own rule ignores the lighter body, which is fine for planets and not for stars."""
    size, shape = quantity("1 au"), exact("1/2")
    kepler = orbit_period(size, sun.pull)
    return agrees(kepler / two_body_period(size, shape, sun.pull, sun.pull), sqrt(2)) and abs(
        kepler / two_body_period(size, shape, sun.pull, earth.pull) - 1
    ) < exact("1e-5")


@theorem
def a_body_that_leaves_for_good_has_no_period():
    """An eccentricity of 1 is not a closed orbit: the body escapes, and the
    reduction refuses.
    """
    return not two_body_period.applies(quantity("1 au"), exact(1), sun.pull, earth.pull)


@theorem
def mercury_sweeps_equal_areas():
    """At Mercury's closest and furthest points, distance times speed is the
    same.
    """
    size = mercury_orbit.half_length
    near, far = distance_at(mercury_orbit, 0), distance_at(mercury_orbit, pi)
    return equal_areas(
        near, orbit_speed(near, size, sun.pull), far, orbit_speed(far, size, sun.pull)
    )


@theorem
def leaving_earth_takes_about_11_2_kilometres_per_second():
    """From Earth's surface, without air, about 11.2 km/s is enough to leave it
    for good.
    """
    speed = escape_speed(earth.pull, earth.radius)
    return abs(speed - quantity("11.18 km/s")) < quantity("0.01 km/s")


@theorem
def kepler_does_not_cover_orbits_beside_a_black_hole():
    """An orbit only ten times pull / c^2 in size, near a black hole, is out of
    Kepler's range.
    """
    size = 10 * sun.pull / _c**2
    return not kepler_third.applies(orbit_period(size, sun.pull), size, sun.pull)


@theorem
def the_ellipse_has_the_right_ends():
    """The ellipse of Mercury is closest at a(1 - e), and its two ends add up to
    2a.

    Here a is the half length and e the eccentricity. At a right angle it is in
    between.
    """
    path = mercury_orbit
    near, far = distance_at(path, 0 * pi), distance_at(path, pi)
    return (
        agrees(near, path.half_length * (1 - path.eccentricity))
        and agrees(near + far, 2 * path.half_length)
        and near < distance_at(path, pi / 2) < far
    )


@theorem
def three_equal_masses_balance_at_equal_distances():
    """Three equal masses on a line balance when the middle one is
    halfway between the two outer ones, so r23/r12 = 1."""
    m = quantity("1 m^3 s^-2")
    r = quantity("1 au")
    return collinear_three_body_ratio(m, m, m, r, r)
