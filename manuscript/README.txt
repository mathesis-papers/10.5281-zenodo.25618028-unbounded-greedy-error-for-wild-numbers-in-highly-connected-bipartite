Unbounded greedy error for wild numbers in highly connected bipartite graphs via the wheel of Anders, Foster-Greenwood, Garcia and Krawzik

Haobo Ma and Wenlin Zhang. CC BY 4.0. 20 December 2026.

Run these commands in the extracted directory using Tectonic 0.17.0 and
standard Python 3.9 or newer with assertions enabled.

    tectonic note.tex
    python3 verify.py --output reproduced.json
    python3 -c 'import json; assert json.load(open("reproduced.json")) == json.load(open("verification.json"))'

Alternatively run pdflatex note.tex twice. All references are in note.tex.
SHA256SUMS covers the five other files in the archive.

The wheel of Anders et al., Example 5.12, has fourteen edges. The program
checks its minimum over all 16,384 edge subsets. Union-find and bitset
reachability agree on 65,536 component counts. Traversal of all greedy
choices gives 34 states, 38 transitions and 24 terminal states of size six.
The program also checks 156 component identities for one to three wheels.

For each of s = 8 and 9, the program selects one representative of every
reachable wheel state in the bipartite graph. It compares all edge dips
before and after every available matching-edge choice at nonterminal
states and checks the complete set of maximizing choices. The written
proof in Sections 2 to 4 handles arbitrary parameters and representatives.
The Lean declarations linked in Section 5 cover the wheel, sorted-list
comparison and the original common-center construction.
