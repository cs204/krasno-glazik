#include"MatrixIO.h"

using Matrix = Numeric_lib::Matrix<double, 2>;
using Vector = Numeric_lib::Matrix<double, 1>;
using Numeric_lib::scale_and_add;
using Numeric_lib::dot_product;
using Numeric_lib::Index;

struct Elim_failure { };

struct Back_subst_failure{
	public:
		Index i;
};

void classical_elimination(Matrix &A, Vector &b)
{
    const Index n = A.dim1();

    for (Index j = 0; j < n-1; ++j) {
        const double pivot = A(j, j);
        if (pivot == 0) throw Elim_failure{};

        for (Index i = j+1; i < n; ++i) {
            const double factor = A(i, j) / pivot;
            A(i, j) = 0;

            for (Index k = j+1; k < n; ++k) {
                A(i, k) -= factor * A(j, k);
            }

            b(i) -= factor * b(j);
        }
    }
}

Vector back_substitution(const Matrix& A, const Vector& b)
{
    const Index n = A.dim1();
    Vector x(n);

    for (Index i = n-1; i >= 0; --i) {
        double sum = b(i);

        for (Index j = i+1; j < n; ++j) {
            sum -= A(i, j) * x(j);
        }

        if (A(i, i) == 0) {
            Back_subst_failure bsf;
            bsf.i = i;
            throw bsf;
        }
        x(i) = sum / A(i, i);
    }

    return x;
}

Vector classical_gaussian_elimination(Matrix A, Vector b)
{
    classical_elimination(A, b);
    return back_substitution(A, b);
}

int main()
{
    Matrix A(3, 3);
    Vector b(3);
    Vector r(3);

    A(0, 0) = 1; A(0, 1) = 4; A(0, 2) = 3;
    A(1, 0) = 3; A(1, 1) = 2; A(1, 2) = 1;
    A(2, 0) = 4; A(2, 1) = 2; A(2, 2) = 3;

    b(0) = 17; b(1) = 13; b(2) = 17;

    r = classical_gaussian_elimination(A, b);
    std::cout << r << std::endl;

    return 0;
}
