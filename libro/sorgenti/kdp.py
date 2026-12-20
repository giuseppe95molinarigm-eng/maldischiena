# Remove the bleed on the spine side: KDP wants 6.125 x 9.25 in (bleed on outer, top and bottom only)
import sys, pymupdf
d = pymupdf.open(sys.argv[1])
for i, p in enumerate(d):
    box = "[0 -9 441 657]" if i % 2 == 0 else "[-9 -9 432 657]"
    for k in ("MediaBox", "BleedBox", "CropBox"):
        d.xref_set_key(p.xref, k, box)
d.save(sys.argv[2], garbage=3, deflate=True)
