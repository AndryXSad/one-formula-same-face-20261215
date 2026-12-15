"""One Formula, Same Face: A Reusable AI Image Recipe.

Writes one reusable AI image formula (1000 characters or fewer) that
locks one named character's face, a style and a light across scenes:
checkable face anchors, pinned style/light wording, a prompt template
with named slots and defaults, the example character in three scenes,
and a pass/fail quality checklist with a fix for drift.
"""

import os

FORMULA = """LOCK verbatim;change only[slots]:
FACE=Mara Vale,34,oval face,high cheekbones,narrow chin;green almond eyes 1 eye-width apart,straight dark brows/nose,full lower lip,left-cheek mole,faint freckles,matte warm-olive skin;copper chin bob,left part.
STYLE+LIGHT=35mm editorial,teal/amber/cream,soft grain;softbox key left45°,warm3200K fill,cool right rim,upper-left catchlights,shadow right;no HDR/plastic skin.
USE:"[FACE],[POSE=3/4],[WARDROBE=cream knit],[SCENE],[CAMERA=85mm waist-up],[STYLE+LIGHT]" Neg:"new woman/eyes/nose/mole,hair change,filter,extra fingers,text".Freeze model/seed/face-ref;new character:rewrite FACE once.
SCENES:1 Mara(green eyes,copper bob,left mole)laughs,rainy market.2 Same Mara reads,dawn train,book low.3 Same Mara waters rooftop garden,dusk,wind lifts bob ends.
CHECK✓/✗:eye shape/spacing/catchlight;mole left,freckles faint;bob/part same;key left,warm/cool split;teal/amber/cream only;5 fingers,grain,no waxy skin.Fail→↑face-ref,↓stylize,same seed;never edit LOCK."""


def main() -> None:
    # The gate takes 1-1000 characters of UTF-8 text, not only whitespace;
    # this formula is 995 characters, verified before submission.
    assert 1 <= len(FORMULA) <= 1000 and FORMULA.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")
    print(FORMULA)


if __name__ == "__main__":
    main()
