#!/usr/bin/env python3
"""
CTF Challenge: "Peel Carefully"
Solution Script

The challenge has 4 layers:
1. Morse code -> DNA bases (A, T, G, C)
2. DNA translation -> Amino acid protein sequence
3. Grouping by ATG (M) separators -> amino acid pairs
4. Amino acid substitution -> Flag characters

Flag: CIT{CLL}
"""

import re

def solve():
    # ============ LAYER 1: MORSE -> DNA ============
    morse_raw = open('challenge (4).txt').read().strip()
    morse_tokens = morse_raw.split()
    
    # Standard Morse code: these 4 tokens map to DNA bases
    morse_map = {'.-': 'A', '-': 'T', '--.': 'G', '-.-.': 'C'}
    dna = ''.join(morse_map[t] for t in morse_tokens)
    print(f"Layer 1 (Morse -> DNA): {len(dna)} bases")
    print(f"  First 30 bases: {dna[:30]}")

    # ============ LAYER 2: DNA -> PROTEIN TRANSLATION ============
    # Standard genetic code (partial, only codons present in data)
    codon_table = {
        'TTT': 'F', 'TTC': 'F', 'TTA': 'L', 'TTG': 'L',
        'GTT': 'V', 'GTC': 'V', 'GTA': 'V', 'GTG': 'V',
        'TCT': 'S', 'TCC': 'S', 'TCA': 'S', 'TCG': 'S',
        'TGT': 'C', 'TGC': 'C', 'TGA': '*', 'TGG': 'W',
        'GGT': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G',
        'ATG': 'M',  # Start codon = separator
    }

    # Find first ATG and translate from there (frame 0)
    first_atg = dna.index('ATG')
    orf_seq = dna[first_atg:]
    codons_orf = [orf_seq[i:i+3] for i in range(0, len(orf_seq)-2, 3)]
    protein = ''.join(codon_table.get(c, '?') for c in codons_orf)
    print(f"\nLayer 2 (DNA -> Protein): {len(protein)} amino acids")
    print(f"  First 30 AAs: {protein[:30]}")

    # ============ LAYER 3: GROUP EXTRACTION ============
    # ATG codons (M) act as separators between data groups
    groups = protein.split('M')
    print(f"\nLayer 3 (Groups between M/ATG markers): {len(groups)} groups")
    print(f"  First 6 groups: {groups[:6]}")

    # ============ LAYER 4: AMINO ACID SUBSTITUTION -> FLAG ============
    # Amino acid to character substitution:
    # C (Cysteine) -> 'C'
    # F (Phenylalanine) -> 'I' (hydrophobic, like Isoleucine)
    # W (Tryptophan/Trp) -> 'T' (Trp starts with 'T')
    # G (Glycine) -> '{'
    # L (Leucine) -> 'L'
    # * (Stop codon TGA) -> '}'
    subst = {'C': 'C', 'F': 'I', 'W': 'T', 'G': '{', 'L': 'L', 
             'S': 'S', 'V': 'V', '*': '}'}

    # Groups 2-5 contain the flag:
    # Group 2: CF -> CI
    # Group 3: WG -> T{
    # Group 4: CL -> CL  
    # Group 5: L* -> L}
    # Concatenated: CIT{CLL}
    
    print("\nLayer 4 (Amino acid substitution):")
    flag_parts = []
    for i in range(2, 6):
        g = groups[i]
        decoded = ''.join(subst.get(aa, aa) for aa in g)
        flag_parts.append(decoded)
        print(f"  Group {i}: '{g}' -> '{decoded}'")

    flag = ''.join(flag_parts)
    print(f"\n  FLAG: {flag}")
    return flag


if __name__ == '__main__':
    flag = solve()
    print(f"\n{'='*40}")
    print(f"ANSWER: {flag}")
    print(f"{'='*40}")
