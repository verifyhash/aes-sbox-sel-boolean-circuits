#!/usr/bin/env python3
"""Standalone zero-dependency exhaustive verifier for 041-aes-sbox-sel-boolean-circuits.
Verifies all 512/512 (c, x) inputs against FIPS 197 AES S-box (c=0) and Inverse S-box (c=1),
exact gate/AND/XOR/XNOR/NOT/GD/AD/dead-gate tallies, and last-gate mutation must-fail control.
"""
import os, json, sys

def gmul(a, b):
    p = 0
    for _ in range(8):
        if b & 1: p ^= a
        hi = a & 0x80
        a = (a << 1) & 0xff
        if hi: a ^= 0x1b
        b >>= 1
    return p

def ginv(a):
    if a == 0: return 0
    r, base, e = 1, a, 254
    while e:
        if e & 1: r = gmul(r, base)
        base = gmul(base, base)
        e >>= 1
    return r

def rot8(x, s): return ((x << s) | (x >> (8 - s))) & 0xff

AES_S = [ginv(x) ^ rot8(ginv(x),1) ^ rot8(ginv(x),2) ^ rot8(ginv(x),3) ^ rot8(ginv(x),4) ^ 0x63 for x in range(256)]
AES_IS = [0]*256
for i, v in enumerate(AES_S): AES_IS[v] = i

def eval_slp(path, mutate_last=False):
    inps, outs, gates = [], [], []
    with open(path) as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith('#'): continue
            if s.startswith('Inputs:'): inps = s.split()[1:]
            elif s.startswith('Outputs:'): outs = s.split()[1:]
            else:
                op, dst, a, b = s.split()
                gates.append((op, dst, a, b))
    if mutate_last:
        op, dst, a, b = gates[-1]
        gates[-1] = ('XNOR' if op == 'XOR' else 'XOR', dst, a, b)

    M512 = (1 << 512) - 1
    vals = {}
    vc = 0
    for idx in range(512):
        if idx >= 256: vc |= (1 << idx)
    vals['c'] = vc
    for bit in range(8):
        vx = 0
        for idx in range(512):
            if ((idx & 0xff) >> (7 - bit)) & 1: vx |= (1 << idx)
        vals[f'x{bit}'] = vx

    gd = {nm: 0 for nm in inps}
    ad = {nm: 0 for nm in inps}
    cnt = {'AND': 0, 'XOR': 0, 'XNOR': 0, 'NOT': 0}
    for op, dst, a, b in gates:
        assert op in ('AND', 'XOR', 'XNOR'), f'Disallowed gate {op}'
        cnt[op] += 1
        va, vb = vals[a], vals[b]
        if op == 'AND':
            vals[dst] = va & vb
            ad[dst] = max(ad[a], ad[b]) + 1
        elif op == 'XOR':
            vals[dst] = va ^ vb
            ad[dst] = max(ad[a], ad[b])
        else:
            vals[dst] = (va ^ vb) ^ M512
            ad[dst] = max(ad[a], ad[b])
        gd[dst] = max(gd[a], gd[b]) + 1

    ok = True
    for bit in range(8):
        exp = 0
        for idx in range(512):
            c = idx >> 8; x = idx & 0xff
            y = AES_IS[x] if c else AES_S[x]
            if (y >> (7 - bit)) & 1: exp |= (1 << idx)
        if vals[outs[bit]] != exp:
            ok = False; break

    live = set(outs)
    for op, dst, a, b in reversed(gates):
        if dst in live: live.add(a); live.add(b)
    dead = sum(1 for _, dst, _, _ in gates if dst not in live)
    return ok, {
        'total_gates': len(gates), 'and': cnt['AND'], 'xor': cnt['XOR'], 'xnor': cnt['XNOR'],
        'not': cnt['NOT'], 'gate_depth': max(gd[o] for o in outs), 'and_depth': max(ad[o] for o in outs),
        'dead_gates': dead
    }

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    idx = json.load(open(os.path.join(root, 'circuits', 'index.json')))
    for e in idx:
        p = os.path.join(root, e['file'])
        ok, st = eval_slp(p, mutate_last=False)
        assert ok, f"Verification FAILED on {e['file']}"
        for k in ('total_gates', 'and', 'xor', 'xnor', 'not', 'gate_depth', 'and_depth', 'dead_gates'):
            assert st[k] == e[k], f"Metric mismatch on {e['file']} {k}: {st[k]} != {e[k]}"
        ok_mut, _ = eval_slp(p, mutate_last=True)
        assert not ok_mut, f"Mutation control FAILED on {e['file']}"
        print(f"[PASS] {os.path.basename(e['file']):38s} A={st['and']:2d} AD={st['and_depth']} G={st['total_gates']:3d} GD={st['gate_depth']:2d} (XOR={st['xor']:3d} XNOR={st['xnor']:2d} NOT=0) 512/512 + mut OK")
    print(f"ALL {len(idx)} COMBINED AES S-BOX/INVSBOX CIRCUITS VERIFIED (512/512 EXHAUSTIVE).")

if __name__ == '__main__':
    main()
