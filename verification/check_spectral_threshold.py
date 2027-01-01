from math import sin

def test_contact():
    for D in (32,64,128):
        for j in range(1,2001):
            w = j / 10000
            rho = (sin(D*w/4)/(D*w/4))**2*(sin(w/2)/(w/2))**(2*(D//2))
            assert (1+w*w)*(1+rho)/2 <= 1
            if w <= 1/(2*D):
                assert 1.25*(1+rho)/2 > 1.2

if __name__ == "__main__":
    test_contact()
    print("Quadratic contact and strict gain checked.")
