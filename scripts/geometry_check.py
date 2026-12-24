"""Synthetic covariance interpolation checks. Requires NumPy, no model or data."""
import numpy as np


def power_spd(a, p):
    if not np.allclose(a, a.T):
        raise ValueError("expected a symmetric matrix")
    w, v = np.linalg.eigh(a)
    if np.min(w) <= 0:
        raise ValueError("the SPD geodesic requires strictly positive eigenvalues")
    return (v * (w ** p)) @ v.T


def geodesic(a, b, t):
    root = power_spd(a, 0.5)
    inv = power_spd(a, -0.5)
    return root @ power_spd(inv @ b @ inv, t) @ root


def rotation(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, -s, 0.], [s, c, 0.], [0., 0., 1.]])


def report():
    a = np.diag([9., 1., 1.])
    b = np.diag([1., 9., 1.])
    r = rotation(np.pi / 4)
    truth = r @ a @ r.T
    print("path,determinant,volume_ratio,rotation_error_F")
    for label, m in (("linear", (a+b)/2), ("affine", geodesic(a,b,0.5)), ("rigid", truth)):
        print(f"{label},{np.linalg.det(m):.6f},"
              f"{np.sqrt(np.linalg.det(m)/np.linalg.det(a)):.6f},"
              f"{np.linalg.norm(m-truth):.6f}")
    np.testing.assert_allclose(geodesic(a,b,0.5), np.diag([3.,3.,1.]), atol=1e-10)
    rng = np.random.default_rng(17)
    for _ in range(32):
        x, y, z = rng.normal(size=(3,3,3))
        a, b = x @ x.T + np.eye(3), y @ y.T + np.eye(3)
        c = np.eye(3) + z @ z.T
        for t in (0., 0.25, 0.5, 0.75, 1.):
            m = geodesic(a,b,t)
            if np.min(np.linalg.eigvalsh(m)) <= 0:
                raise ArithmeticError("nonpositive eigenvalue")
            np.testing.assert_allclose(np.linalg.det(m), np.linalg.det(a)**(1-t)*np.linalg.det(b)**t)
            np.testing.assert_allclose(geodesic(c@a@c.T, c@b@c.T, t), c@m@c.T, atol=1e-8)
            if t in (0., 1.):
                np.testing.assert_allclose(m, a if t==0. else b, atol=1e-9)
    print("Passed 160 SPD path checks.")


if __name__ == "__main__":
    report()
