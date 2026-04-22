import itertools

class expr:
    def __init__(self, op, *args):
        self.op = op
        self.args = args

    def eval(self, values):
        if self.op == 'var':
            return values[self.args[0]]

        if self.op == 'not':
            return not self.args[0].eval(values)

        if self.op == 'and':
            return self.args[0].eval(values) and self.args[1].eval(values)

        if self.op == 'or':
            return self.args[0].eval(values) or self.args[1].eval(values)

        if self.op == 'imp':
            return (not self.args[0].eval(values)) or self.args[1].eval(values)

        if self.op == 'iff':
            return self.args[0].eval(values) == self.args[1].eval(values)

    def __repr__(self):
        if self.op == 'var':
            return self.args[0]
        if self.op == 'not':
            return f"(~{self.args[0]})"
        if self.op == 'and':
            return f"({self.args[0]} ∧ {self.args[1]})"
        if self.op == 'or':
            return f"({self.args[0]} ∨ {self.args[1]})"
        if self.op == 'imp':
            return f"({self.args[0]} → {self.args[1]})"
        if self.op == 'iff':
            return f"({self.args[0]} ↔ {self.args[1]})"


def var(name): return expr('var', name)
def not_op(x): return expr('not', x)
def and_op(x, y): return expr('and', x, y)
def or_op(x, y): return expr('or', x, y)
def imp_op(x, y): return expr('imp', x, y)
def iff_op(x, y): return expr('iff', x, y)


def truth_table(e, vars_list):
    print("\nExpression:", e)
    print(" | ".join(vars_list), "| result")
    print("-" * (len(vars_list)*4 + 10))

    for vals in itertools.product([False, True], repeat=len(vars_list)):
        val_map = dict(zip(vars_list, vals))
        result = e.eval(val_map)

        row = ["T" if val_map[v] else "F" for v in vars_list]
        row.append("T" if result else "F")
        print(" | ".join(row))


p = var('p')
q = var('q')
r = var('r')


expr1 = imp_op(not_op(p), q)
expr2 = and_op(not_op(p), not_op(q))
expr3 = or_op(not_op(p), not_op(q))
expr4 = imp_op(not_op(p), not_op(q))
expr5 = iff_op(not_op(p), not_op(q))
expr6 = and_op(or_op(p, q), imp_op(not_op(p), q))
expr7 = or_op(or_op(p, q), not_op(r))
expr8 = iff_op(
    imp_op(or_op(p, q), not_op(r)),
    imp_op(and_op(not_op(p), not_op(q)), not_op(r))
)
expr9 = imp_op(
    and_op(imp_op(p, q), imp_op(q, r)),
    imp_op(p, r)
)
expr10 = imp_op(
    or_op(imp_op(p, q), r),
    imp_op(not_op(p), and_op(not_op(q), not_op(r)))
)


truth_table(expr1, ['p','q'])
truth_table(expr2, ['p','q'])
truth_table(expr3, ['p','q'])
truth_table(expr4, ['p','q'])
truth_table(expr5, ['p','q'])
truth_table(expr6, ['p','q'])
truth_table(expr7, ['p','q','r'])
truth_table(expr8, ['p','q','r'])
truth_table(expr9, ['p','q','r'])
truth_table(expr10, ['p','q','r'])