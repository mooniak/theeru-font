## FontSpector report

fontspector version: 1.9.1






## Check results




<details><summary>[13] fonts/variable/TheeruCANARY[wght].ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check that OS/2 fsSelection WWS bit is set correctly. (opentype/fsselection_wws)</summary>
    <div>








- ⚠️ **WARN** OS/2 fsSelection WWS bit is not set, and the font does not have name IDs 21/22 (WWS Family/Subfamily). If the font's naming is WWS-conformant, the WWS bit should be set. [code: no-wws-without-wws-names]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check GDEF mark glyph class doesn't have characters that are not marks. (opentype/GDEF_non_mark_chars)</summary>
    <div>








- ⚠️ **WARN** The following non-mark characters should not be in the GDEF mark glyph class:

* U+0DDA (uni0DDA)
* U+0DDC (uni0DDC)
* U+0DDD (uni0DDD)
* U+0DDE (uni0DDE) [code: non-mark-chars]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check glyphs in mark glyph class are non-spacing. (opentype/GDEF_spacing_marks)</summary>
    <div>








- ⚠️ **WARN** The following glyphs seem to be spacing (because they have width > 0 on the hmtx table) so they may be in the GDEF mark glyph class by mistake, or they should have zero width instead:

* uni0DDA
* uni0DDC
* uni0DDD
* uni0DDE [code: spacing-mark-glyphs]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* uni0D89 (U+0D89): found 1, expected one of: [2, 3, 4]
* uni0D8D (U+0D8D): found 2, expected one of: [3, 4, 6]
* uni0D8E (U+0D8E): found 3, expected one of: [5, 6, 8]
* uni0D93 (U+0D93): found 3, expected one of: [4, 5, 6]
* uni0D95 (U+0D95): found 2, expected one of: [3, 4]
* uni0D9A (U+0D9A): found 1, expected one of: [2, 3, 4]
* uni0D9E (U+0D9E): found 1, expected one of: [2, 3, 4]
* uni0DA1 (U+0DA1): found 1, expected one of: [3, 4, 5]
* uni0DA3 (U+0DA3): found 1, expected one of: [3, 4]
* uni0DA4 (U+0DA4): found 1, expected one of: [3, 4, 6]
* uni0DA5 (U+0DA5): found 1, expected one of: [2, 3, 5]
* uni0DA8 (U+0DA8): found 1, expected one of: [2, 3]
* uni0DAD (U+0DAD): found 1, expected one of: [2, 3, 4]
* uni0DAE (U+0DAE): found 1, expected one of: [2, 3]
* uni0DB1 (U+0DB1): found 1, expected one of: [2, 3, 4]
* uni0DB5 (U+0DB5): found 1, expected one of: [2, 3]
* uni0DB7 (U+0DB7): found 2, expected one of: [1, 3, 4]
* uni0DB9 (U+0DB9): found 1, expected one of: [2, 3]
* uni0DBB (U+0DBB): found 1, expected one of: [2, 3]
* uni0DC5 (U+0DC5): found 1, expected one of: [2, 3, 4]
* uni0DD3 (U+0DD3): found 1, expected one of: [2, 3] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure variable fonts include an avar table. (mandatory_avar_table)</summary>
    <div>








- ⚠️ **WARN** The font does not include an avar table.  If the progression rates of axes is linear and no user-mapping is expected, this is fine, and this check can be ignored or excluded. [code: missing-avar]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check math signs have the same width. (math_signs_width)</summary>
    <div>








- ⚠️ **WARN** The most common width is 438 among a set of 6  math glyphs.
The following math glyphs have a different width, though:
width=466: divide, equal
width=424: greater
width=523: approxequal [code: width-outliers]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure indic fonts have the Indian Rupee Sign glyph. (rupee)</summary>
    <div>








- ⚠️ **WARN** Font is missing the Indian Rupee Sign glyph. Please add a glyph for Indian Rupee Sign (₹) at codepoint U+20B9. (Overriden: Sinhala fonts: U+20B9 is optional (Sri Lanka writes රු / Rs)) [code: missing-rupee]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check font contains no unreachable glyphs (unreachable_glyphs)</summary>
    <div>








- ⚠️ **WARN** The following glyphs could not be reached by codepoint or substitution rules:

* mooniak
* aaMatraviramasinhala [code: unreachable-glyphs]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure font has overlaps bit set correctly. (overlaps_bit)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have overlaps but the overlaps bit is not set:
* uni0DA8 (U+0DA8)
* bracketleft (U+005B)
* uni0D9F (U+0D9F)
* dhiisinhala
* three (U+0033)
* nine (U+0039)
* uni0DB0 (U+0DB0)
* uni0DAB (U+0DAB)
* khiisinhala
* ngisinhala
* uni0D94 (U+0D94)
* uni0DBA (U+0DBA)
* uni0DD3._tha
* uni0DF2 (U+0DF2)
* uni0DF3 (U+0DF3)
* nduusinhala
* duusinhala
* rusinhala
* uni0DAF (U+0DAF)
* jhisinhala
* uni0DA4 (U+0DA4)
* numbersign (U+0023)
* drasinhala
* misinhala
* uni0D89 (U+0D89)
* guilsinglright (U+203A)
* uni0DA9 (U+0DA9)
* dusinhala
* guusinhala
* shuusinhala
* tuusinhala
* asterisk (U+002A)
* visinhala
* uni0DB8 (U+0DB8)
* guilsinglleft (U+2039)
* seven (U+0037)
* six (U+0036)
* uni0D9D (U+0D9D)
* ruusinhala
* uni0DD0 (U+0DD0)
* bhusinhala
* uni0D8F (U+0D8F)
* asciicircum (U+005E)
* gusinhala
* uni0D88 (U+0D88)
* uni0DD1 (U+0DD1)
* one (U+0031)
* khaviramasinhala
* four (U+0034)
* uni0DBB0DD1
* uni0DC5 (U+0DC5)
* bhuusinhala
* nnddiisinhala
* ampersand (U+0026)
* uni0D8A (U+0D8A)
* uni0DA1 (U+0DA1)
* biisinhala
* maviramasinhala
* mbiisinhala
* ngaviramasinhala
* uni0DB9 (U+0DB9)
* ttaviramasinhala
* uni0D8D (U+0D8D)
* lluusinhala
* uni0DC3 (U+0DC3)
* uni0DBB0DD0
* uni0D90 (U+0D90)
* uni0DA0 (U+0DA0)
* ddiisinhala
* jhiisinhala
* lusinhala
* tusinhala
* uni0D9C (U+0D9C)
* miisinhala
* uni0DD3._pa
* uni0DD4 (U+0DD4)
* uni0D86 (U+0D86)
* nnddisinhala
* uni0D9B (U+0D9B)
* uni0DB1 (U+0DB1)
* five (U+0035)
* uni0D91 (U+0D91)
* uni0DA2 (U+0DA2)
* uni0DB5 (U+0DB5)
* dhaviramasinhala
* viisinhala
* uni0D96 (U+0D96)
* llusinhala
* uni0DC1 (U+0DC1)
* uni0DD3 (U+0DD3)
* uni0DC2 (U+0DC2)
* uni0DAE (U+0DAE)
* uni0DA5 (U+0DA5)
* baviramasinhala
* uni0D93 (U+0D93)
* caviramasinhala
* uni0D9A (U+0D9A)
* uni0DAA (U+0DAA)
* nngusinhala
* uni0DC6 (U+0DC6)
* uni0DBB (U+0DBB)
* uni0D92 (U+0D92)
* ciisinhala
* uni0D9E (U+0D9E)
* greater (U+003E)
* uni0DB7 (U+0DB7)
* uni0D8E (U+0D8E)
* kusinhala
* nnguusinhala
* uni0D87 (U+0D87)
* mbisinhala
* eight (U+0038)
* uni0DAC (U+0DAC)
* ndusinhala
* uni0DD3._ja
* ddaviramasinhala
* ttiisinhala
* uni0DA3 (U+0DA3)
* mbaviramasinhala
* luusinhala
* shusinhala
* uni0DC0 (U+0DC0)
* two (U+0032)
* uni0DD8 (U+0DD8)
* uni0DA6 (U+0DA6)
* uni0D95 (U+0D95)
* uni0DB3 (U+0DB3)
* uni0DF4 (U+0DF4)
* ddisinhala
* dhisinhala
* kuusinhala
* khisinhala
* vaviramasinhala
* plus (U+002B)
* trademark (U+2122)
* uni0D85 (U+0D85)
* uni0DBD (U+0DBD)
* nnddaviramasinhala
* cisinhala
* at (U+0040)
* bracketright (U+005D)
* uni0DC4 (U+0DC4)
* jhaviramasinhala
* ngiisinhala
* uni0DAD (U+0DAD)
* yansasinhala
* dollar (U+0024)
* uni0DD6 (U+0DD6) [code: no-overlaps-bit]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Ensure fonts have ScriptLangTags declared on the 'meta' table. (googlefonts/meta/script_lang_tags)</summary>
    <div>








- ⚠️ **WARN** This font file does not have a 'meta' table. [code: lacks-meta-table]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - eight (U+0038): X=374,Y=-1.5 (should be at baseline 0?)
* - period (U+002E): X=114,Y=2 (should be at baseline 0?)
* - exclam (U+0021): X=31.5,Y=-2.5 (should be at baseline 0?)
* - numbersign (U+0023): X=107,Y=-1 (should be at baseline 0?)
* - numbersign (U+0023): X=297,Y=-1 (should be at baseline 0?)
* - ampersand (U+0026): X=534.5,Y=2 (should be at baseline 0?)
* - uni0D87 (U+0D87): X=726.5,Y=2 (should be at baseline 0?)
* - uni0D8D (U+0D8D): X=188.5,Y=-1 (should be at baseline 0?)
* - uni0D8E (U+0D8E): X=188.5,Y=-1 (should be at baseline 0?)
* - uni0D8F (U+0D8F): X=874,Y=1 (should be at baseline 0?)
* - uni0D90 (U+0D90): X=874,Y=1 (should be at baseline 0?)
* - uni0D95 (U+0D95): X=235,Y=698 (should be at cap-height 700?)
* - uni0D9B (U+0D9B): X=135,Y=-2.5 (should be at baseline 0?)
* - uni0DA0 (U+0DA0): X=226,Y=702 (should be at cap-height 700?)
* - uni0DA4 (U+0DA4): X=832,Y=1.5 (should be at baseline 0?)
* - uni0DA4 (U+0DA4): X=183,Y=2 (should be at baseline 0?)
* - uni0DA5 (U+0DA5): X=374,Y=2.5 (should be at baseline 0?)
* - uni0DA6 (U+0DA6): X=161.5,Y=-1.5 (should be at baseline 0?)
* - uni0DAD (U+0DAD): X=334,Y=-2 (should be at baseline 0?)
* - uni0DB1 (U+0DB1): X=181,Y=1.5 (should be at baseline 0?)
* - uni0DB3 (U+0DB3): X=127,Y=-2 (should be at baseline 0?)
* - uni0DB3 (U+0DB3): X=127,Y=-2 (should be at baseline 0?)
* - uni0DB6 (U+0DB6): X=135,Y=-2.5 (should be at baseline 0?)
* - uni0DC3 (U+0DC3): X=351.5,Y=-2.5 (should be at baseline 0?)
* - uni0DF4 (U+0DF4): X=311,Y=2 (should be at baseline 0?)
* - uni0DD2 (U+0DD2): X=-50.5,Y=701.5 (should be at cap-height 700?)
* - uni0DD6 (U+0DD6): X=-51,Y=1 (should be at baseline 0?)
* - uni0DD6 (U+0DD6): X=-51,Y=1 (should be at baseline 0?)
* - uni0DD2._pa: X=-372,Y=698 (should be at cap-height 700?)
* - uni0DD0 (U+0DD0): X=158.5,Y=2 (should be at baseline 0?)
* - uni0DF3 (U+0DF3): X=203.5,Y=-2 (should be at baseline 0?)
* - bisinhala: X=104.5,Y=-2.5 (should be at baseline 0?)
* - biisinhala: X=104.5,Y=-2.5 (should be at baseline 0?)
* - baviramasinhala: X=135,Y=-2.5 (should be at baseline 0?)
* - baviramasinhala: X=262,Y=698 (should be at cap-height 700?)
* - caviramasinhala: X=207,Y=698 (should be at cap-height 700?)
* - ddaviramasinhala: X=235,Y=698 (should be at cap-height 700?)
* - dhaviramasinhala: X=235,Y=698 (should be at cap-height 700?)
* - jhaviramasinhala: X=705,Y=698 (should be at cap-height 700?)
* - khisinhala: X=135,Y=-2.5 (should be at baseline 0?)
* - khisinhala: X=434,Y=-1.5 (should be at baseline 0?)
* - khiisinhala: X=135,Y=-2.5 (should be at baseline 0?)
* - khiisinhala: X=434,Y=-1.5 (should be at baseline 0?)
* - khaviramasinhala: X=135,Y=-2.5 (should be at baseline 0?)
* - khaviramasinhala: X=495.5,Y=1.5 (should be at baseline 0?)
* - khaviramasinhala: X=416,Y=1 (should be at baseline 0?)
* - khaviramasinhala: X=262,Y=698 (should be at cap-height 700?)
* - luusinhala: X=174,Y=-377 (should be at descender -379?)
* - maviramasinhala: X=203,Y=698 (should be at cap-height 700?)
* - mbaviramasinhala: X=235,Y=698 (should be at cap-height 700?)
* - ndusinhala: X=183,Y=2 (should be at baseline 0?)
* - nduusinhala: X=183,Y=2 (should be at baseline 0?)
* - ngaviramasinhala: X=235,Y=698 (should be at cap-height 700?)
* - nnddaviramasinhala: X=396,Y=698 (should be at cap-height 700?)
* - rusinhala: X=735.5,Y=2 (should be at baseline 0?)
* - shuusinhala: X=573,Y=2.5 (should be at baseline 0?)
* - shuusinhala: X=568,Y=2 (should be at baseline 0?)
* - tusinhala: X=334,Y=-2 (should be at baseline 0?)
* - tusinhala: X=703,Y=2 (should be at baseline 0?)
* - tuusinhala: X=334,Y=-2 (should be at baseline 0?)
* - ttaviramasinhala: X=183,Y=698 (should be at cap-height 700?)
* - vaviramasinhala: X=178,Y=698 (should be at cap-height 700?) [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check the direction of the outermost contour in each glyph (outline_direction)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have a counter-clockwise outer contour:

* mooniak has a counter-clockwise outer contour
* mooniak has a counter-clockwise outer contour [code: ccw-outer-contour]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check there are no overlapping path segments (overlapping_path_segments)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have overlapping path segments:

* three (U+0033): Quad(QuadBez { p0: (257.0, 252.0), p1: (242.0, 247.0), p2: (228.0, 255.0) }) has the same coordinates as a previous segment.
* three (U+0033): Quad(QuadBez { p0: (228.0, 255.0), p1: (214.0, 263.0), p2: (206.0, 277.0) }) has the same coordinates as a previous segment.
* three (U+0033): Quad(QuadBez { p0: (206.0, 277.0), p1: (198.0, 291.0), p2: (199.5, 304.5) }) has the same coordinates as a previous segment.
* three (U+0033): Quad(QuadBez { p0: (199.5, 304.5), p1: (201.0, 318.0), p2: (216.0, 323.0) }) has the same coordinates as a previous segment.
* uni0D9D (U+0D9D): Quad(QuadBez { p0: (86.0, 196.0), p1: (71.0, 191.0), p2: (57.5, 199.5) }) has the same coordinates as a previous segment.
* uni0D9D (U+0D9D): Quad(QuadBez { p0: (57.5, 199.5), p1: (44.0, 208.0), p2: (36.0, 222.0) }) has the same coordinates as a previous segment.
* uni0D9D (U+0D9D): Quad(QuadBez { p0: (36.0, 222.0), p1: (28.0, 236.0), p2: (30.0, 249.5) }) has the same coordinates as a previous segment.
* uni0D9D (U+0D9D): Quad(QuadBez { p0: (30.0, 249.5), p1: (32.0, 263.0), p2: (47.0, 268.0) }) has the same coordinates as a previous segment.
* uni0D9E (U+0D9E): Quad(QuadBez { p0: (332.0, 209.0), p1: (335.0, 226.0), p2: (348.0, 229.0) }) has the same coordinates as a previous segment.
* uni0D9E (U+0D9E): Quad(QuadBez { p0: (348.0, 229.0), p1: (361.0, 232.0), p2: (375.0, 225.0) }) has the same coordinates as a previous segment.
* uni0D9E (U+0D9E): Quad(QuadBez { p0: (375.0, 225.0), p1: (389.0, 218.0), p2: (399.0, 205.0) }) has the same coordinates as a previous segment.
* uni0D9E (U+0D9E): Quad(QuadBez { p0: (399.0, 205.0), p1: (409.0, 192.0), p2: (406.0, 177.0) }) has the same coordinates as a previous segment.
* uni0DA3 (U+0DA3): Quad(QuadBez { p0: (781.0, 273.0), p1: (784.0, 290.0), p2: (796.5, 293.0) }) has the same coordinates as a previous segment.
* uni0DA3 (U+0DA3): Quad(QuadBez { p0: (796.5, 293.0), p1: (809.0, 296.0), p2: (823.5, 289.5) }) has the same coordinates as a previous segment.
* uni0DA3 (U+0DA3): Quad(QuadBez { p0: (823.5, 289.5), p1: (838.0, 283.0), p2: (848.0, 270.0) }) has the same coordinates as a previous segment.
* uni0DA3 (U+0DA3): Quad(QuadBez { p0: (848.0, 270.0), p1: (858.0, 257.0), p2: (855.0, 241.0) }) has the same coordinates as a previous segment.
* uni0DA4 (U+0DA4): Quad(QuadBez { p0: (1093.0, 128.0), p1: (1104.0, 139.0), p2: (1118.5, 135.5) }) has the same coordinates as a previous segment.
* uni0DA4 (U+0DA4): Quad(QuadBez { p0: (1118.5, 135.5), p1: (1133.0, 132.0), p2: (1144.5, 120.0) }) has the same coordinates as a previous segment.
* uni0DA4 (U+0DA4): Quad(QuadBez { p0: (1144.5, 120.0), p1: (1156.0, 108.0), p2: (1160.0, 93.5) }) has the same coordinates as a previous segment.
* uni0DA4 (U+0DA4): Quad(QuadBez { p0: (1160.0, 93.5), p1: (1164.0, 79.0), p2: (1153.0, 68.0) }) has the same coordinates as a previous segment.
* uni0DA5 (U+0DA5): Quad(QuadBez { p0: (960.0, 128.0), p1: (971.0, 139.0), p2: (985.5, 135.5) }) has the same coordinates as a previous segment.
* uni0DA5 (U+0DA5): Quad(QuadBez { p0: (985.5, 135.5), p1: (1000.0, 132.0), p2: (1011.5, 120.0) }) has the same coordinates as a previous segment.
* uni0DA5 (U+0DA5): Quad(QuadBez { p0: (1011.5, 120.0), p1: (1023.0, 108.0), p2: (1026.5, 93.5) }) has the same coordinates as a previous segment.
* uni0DA5 (U+0DA5): Quad(QuadBez { p0: (1026.5, 93.5), p1: (1030.0, 79.0), p2: (1019.0, 68.0) }) has the same coordinates as a previous segment.
* uni0DA8 (U+0DA8): Quad(QuadBez { p0: (280.0, 209.0), p1: (283.0, 226.0), p2: (296.0, 229.0) }) has the same coordinates as a previous segment.
* uni0DA8 (U+0DA8): Quad(QuadBez { p0: (296.0, 229.0), p1: (309.0, 232.0), p2: (323.5, 225.0) }) has the same coordinates as a previous segment.
* uni0DA8 (U+0DA8): Quad(QuadBez { p0: (323.5, 225.0), p1: (338.0, 218.0), p2: (347.5, 205.0) }) has the same coordinates as a previous segment.
* uni0DA8 (U+0DA8): Quad(QuadBez { p0: (347.5, 205.0), p1: (357.0, 192.0), p2: (354.0, 177.0) }) has the same coordinates as a previous segment.
* uni0DA9 (U+0DA9): Quad(QuadBez { p0: (332.0, 209.0), p1: (335.0, 226.0), p2: (348.0, 229.0) }) has the same coordinates as a previous segment.
* uni0DA9 (U+0DA9): Quad(QuadBez { p0: (348.0, 229.0), p1: (361.0, 232.0), p2: (375.0, 225.0) }) has the same coordinates as a previous segment.
* uni0DA9 (U+0DA9): Quad(QuadBez { p0: (375.0, 225.0), p1: (389.0, 218.0), p2: (399.0, 205.0) }) has the same coordinates as a previous segment.
* uni0DA9 (U+0DA9): Quad(QuadBez { p0: (399.0, 205.0), p1: (409.0, 192.0), p2: (406.0, 177.0) }) has the same coordinates as a previous segment.
* uni0DAA (U+0DAA): Quad(QuadBez { p0: (332.0, 209.0), p1: (335.0, 226.0), p2: (348.0, 229.0) }) has the same coordinates as a previous segment.
* uni0DAA (U+0DAA): Quad(QuadBez { p0: (348.0, 229.0), p1: (361.0, 232.0), p2: (375.0, 225.0) }) has the same coordinates as a previous segment.
* uni0DAA (U+0DAA): Quad(QuadBez { p0: (375.0, 225.0), p1: (389.0, 218.0), p2: (399.0, 205.0) }) has the same coordinates as a previous segment.
* uni0DAA (U+0DAA): Quad(QuadBez { p0: (399.0, 205.0), p1: (409.0, 192.0), p2: (406.0, 177.0) }) has the same coordinates as a previous segment.
* uni0DAB (U+0DAB): Quad(QuadBez { p0: (96.0, 11.0), p1: (87.0, -2.0), p2: (73.0, -0.5) }) has the same coordinates as a previous segment.
* uni0DAB (U+0DAB): Quad(QuadBez { p0: (73.0, -0.5), p1: (59.0, 1.0), p2: (46.0, 11.5) }) has the same coordinates as a previous segment.
* uni0DAB (U+0DAB): Quad(QuadBez { p0: (46.0, 11.5), p1: (33.0, 22.0), p2: (27.5, 36.0) }) has the same coordinates as a previous segment.
* uni0DAB (U+0DAB): Quad(QuadBez { p0: (27.5, 36.0), p1: (22.0, 50.0), p2: (30.0, 63.0) }) has the same coordinates as a previous segment.
* uni0DAC (U+0DAC): Quad(QuadBez { p0: (493.0, 209.0), p1: (496.0, 226.0), p2: (508.5, 229.0) }) has the same coordinates as a previous segment.
* uni0DAC (U+0DAC): Quad(QuadBez { p0: (508.5, 229.0), p1: (521.0, 232.0), p2: (535.5, 225.0) }) has the same coordinates as a previous segment.
* uni0DAC (U+0DAC): Quad(QuadBez { p0: (535.5, 225.0), p1: (550.0, 218.0), p2: (559.5, 205.0) }) has the same coordinates as a previous segment.
* uni0DAC (U+0DAC): Quad(QuadBez { p0: (559.5, 205.0), p1: (569.0, 192.0), p2: (566.0, 177.0) }) has the same coordinates as a previous segment.
* uni0DAF (U+0DAF): Quad(QuadBez { p0: (399.0, 163.0), p1: (410.0, 174.0), p2: (424.5, 170.5) }) has the same coordinates as a previous segment.
* uni0DAF (U+0DAF): Quad(QuadBez { p0: (424.5, 170.5), p1: (439.0, 167.0), p2: (450.5, 155.0) }) has the same coordinates as a previous segment.
* uni0DAF (U+0DAF): Quad(QuadBez { p0: (450.5, 155.0), p1: (462.0, 143.0), p2: (465.5, 129.0) }) has the same coordinates as a previous segment.
* uni0DAF (U+0DAF): Quad(QuadBez { p0: (465.5, 129.0), p1: (469.0, 115.0), p2: (458.0, 104.0) }) has the same coordinates as a previous segment.
* uni0DB0 (U+0DB0): Quad(QuadBez { p0: (311.0, 273.0), p1: (314.0, 290.0), p2: (326.5, 293.0) }) has the same coordinates as a previous segment.
* uni0DB0 (U+0DB0): Quad(QuadBez { p0: (326.5, 293.0), p1: (339.0, 296.0), p2: (353.5, 289.5) }) has the same coordinates as a previous segment.
* uni0DB0 (U+0DB0): Quad(QuadBez { p0: (353.5, 289.5), p1: (368.0, 283.0), p2: (378.0, 270.0) }) has the same coordinates as a previous segment.
* uni0DB0 (U+0DB0): Quad(QuadBez { p0: (378.0, 270.0), p1: (388.0, 257.0), p2: (385.0, 241.0) }) has the same coordinates as a previous segment.
* uni0DB3 (U+0DB3): Quad(QuadBez { p0: (571.0, 156.0), p1: (582.0, 167.0), p2: (596.5, 163.5) }) has the same coordinates as a previous segment.
* uni0DB3 (U+0DB3): Quad(QuadBez { p0: (596.5, 163.5), p1: (611.0, 160.0), p2: (622.5, 148.0) }) has the same coordinates as a previous segment.
* uni0DB3 (U+0DB3): Quad(QuadBez { p0: (622.5, 148.0), p1: (634.0, 136.0), p2: (637.5, 121.5) }) has the same coordinates as a previous segment.
* uni0DB3 (U+0DB3): Quad(QuadBez { p0: (637.5, 121.5), p1: (641.0, 107.0), p2: (630.0, 96.0) }) has the same coordinates as a previous segment.
* uni0DC3 (U+0DC3): Quad(QuadBez { p0: (86.0, 196.0), p1: (71.0, 191.0), p2: (57.5, 199.5) }) has the same coordinates as a previous segment.
* uni0DC3 (U+0DC3): Quad(QuadBez { p0: (57.5, 199.5), p1: (44.0, 208.0), p2: (36.0, 222.0) }) has the same coordinates as a previous segment.
* uni0DC3 (U+0DC3): Quad(QuadBez { p0: (36.0, 222.0), p1: (28.0, 236.0), p2: (30.0, 249.5) }) has the same coordinates as a previous segment.
* uni0DC3 (U+0DC3): Quad(QuadBez { p0: (30.0, 249.5), p1: (32.0, 263.0), p2: (47.0, 268.0) }) has the same coordinates as a previous segment.
* uni0DC6 (U+0DC6): Quad(QuadBez { p0: (383.0, 194.0), p1: (379.0, 178.0), p2: (365.5, 175.5) }) has the same coordinates as a previous segment.
* uni0DC6 (U+0DC6): Quad(QuadBez { p0: (365.5, 175.5), p1: (352.0, 173.0), p2: (338.0, 181.0) }) has the same coordinates as a previous segment.
* uni0DC6 (U+0DC6): Quad(QuadBez { p0: (338.0, 181.0), p1: (324.0, 189.0), p2: (315.0, 202.5) }) has the same coordinates as a previous segment.
* uni0DC6 (U+0DC6): Quad(QuadBez { p0: (315.0, 202.5), p1: (306.0, 216.0), p2: (310.0, 231.0) }) has the same coordinates as a previous segment.
* ddisinhala: Quad(QuadBez { p0: (332.0, 209.0), p1: (335.0, 226.0), p2: (348.0, 229.0) }) has the same coordinates as a previous segment.
* ddisinhala: Quad(QuadBez { p0: (348.0, 229.0), p1: (361.0, 232.0), p2: (375.0, 225.0) }) has the same coordinates as a previous segment.
* ddisinhala: Quad(QuadBez { p0: (375.0, 225.0), p1: (389.0, 218.0), p2: (399.0, 205.0) }) has the same coordinates as a previous segment.
* ddisinhala: Quad(QuadBez { p0: (399.0, 205.0), p1: (409.0, 192.0), p2: (406.0, 177.0) }) has the same coordinates as a previous segment.
* ddiisinhala: Quad(QuadBez { p0: (332.0, 209.0), p1: (335.0, 226.0), p2: (348.0, 229.0) }) has the same coordinates as a previous segment.
* ddiisinhala: Quad(QuadBez { p0: (348.0, 229.0), p1: (361.0, 232.0), p2: (375.0, 225.0) }) has the same coordinates as a previous segment.
* ddiisinhala: Quad(QuadBez { p0: (375.0, 225.0), p1: (389.0, 218.0), p2: (399.0, 205.0) }) has the same coordinates as a previous segment.
* ddiisinhala: Quad(QuadBez { p0: (399.0, 205.0), p1: (409.0, 192.0), p2: (406.0, 177.0) }) has the same coordinates as a previous segment.
* ddaviramasinhala: Quad(QuadBez { p0: (332.0, 209.0), p1: (335.0, 226.0), p2: (348.0, 229.0) }) has the same coordinates as a previous segment.
* ddaviramasinhala: Quad(QuadBez { p0: (348.0, 229.0), p1: (361.0, 232.0), p2: (375.0, 225.0) }) has the same coordinates as a previous segment.
* ddaviramasinhala: Quad(QuadBez { p0: (375.0, 225.0), p1: (389.0, 218.0), p2: (399.0, 205.0) }) has the same coordinates as a previous segment.
* ddaviramasinhala: Quad(QuadBez { p0: (399.0, 205.0), p1: (409.0, 192.0), p2: (406.0, 177.0) }) has the same coordinates as a previous segment.
* dhisinhala: Quad(QuadBez { p0: (311.0, 273.0), p1: (314.0, 290.0), p2: (326.5, 293.0) }) has the same coordinates as a previous segment.
* dhisinhala: Quad(QuadBez { p0: (326.5, 293.0), p1: (339.0, 296.0), p2: (353.5, 289.5) }) has the same coordinates as a previous segment.
* dhisinhala: Quad(QuadBez { p0: (353.5, 289.5), p1: (368.0, 283.0), p2: (378.0, 270.0) }) has the same coordinates as a previous segment.
* dhisinhala: Quad(QuadBez { p0: (378.0, 270.0), p1: (388.0, 257.0), p2: (385.0, 241.0) }) has the same coordinates as a previous segment.
* dhiisinhala: Quad(QuadBez { p0: (324.0, 273.0), p1: (327.0, 290.0), p2: (340.0, 293.0) }) has the same coordinates as a previous segment.
* dhiisinhala: Quad(QuadBez { p0: (340.0, 293.0), p1: (353.0, 296.0), p2: (367.0, 289.5) }) has the same coordinates as a previous segment.
* dhiisinhala: Quad(QuadBez { p0: (367.0, 289.5), p1: (381.0, 283.0), p2: (391.0, 270.0) }) has the same coordinates as a previous segment.
* dhiisinhala: Quad(QuadBez { p0: (391.0, 270.0), p1: (401.0, 257.0), p2: (398.0, 241.0) }) has the same coordinates as a previous segment.
* dhaviramasinhala: Quad(QuadBez { p0: (311.0, 273.0), p1: (314.0, 290.0), p2: (326.5, 293.0) }) has the same coordinates as a previous segment.
* dhaviramasinhala: Quad(QuadBez { p0: (326.5, 293.0), p1: (339.0, 296.0), p2: (353.5, 289.5) }) has the same coordinates as a previous segment.
* dhaviramasinhala: Quad(QuadBez { p0: (353.5, 289.5), p1: (368.0, 283.0), p2: (378.0, 270.0) }) has the same coordinates as a previous segment.
* dhaviramasinhala: Quad(QuadBez { p0: (378.0, 270.0), p1: (388.0, 257.0), p2: (385.0, 241.0) }) has the same coordinates as a previous segment.
* jhisinhala: Quad(QuadBez { p0: (781.0, 273.0), p1: (784.0, 290.0), p2: (796.5, 293.0) }) has the same coordinates as a previous segment.
* jhisinhala: Quad(QuadBez { p0: (796.5, 293.0), p1: (809.0, 296.0), p2: (823.5, 289.5) }) has the same coordinates as a previous segment.
* jhisinhala: Quad(QuadBez { p0: (823.5, 289.5), p1: (838.0, 283.0), p2: (848.0, 270.0) }) has the same coordinates as a previous segment.
* jhisinhala: Quad(QuadBez { p0: (848.0, 270.0), p1: (858.0, 257.0), p2: (855.0, 241.0) }) has the same coordinates as a previous segment.
* jhiisinhala: Quad(QuadBez { p0: (781.0, 273.0), p1: (784.0, 290.0), p2: (796.5, 293.0) }) has the same coordinates as a previous segment.
* jhiisinhala: Quad(QuadBez { p0: (796.5, 293.0), p1: (809.0, 296.0), p2: (823.5, 289.5) }) has the same coordinates as a previous segment.
* jhiisinhala: Quad(QuadBez { p0: (823.5, 289.5), p1: (838.0, 283.0), p2: (848.0, 270.0) }) has the same coordinates as a previous segment.
* jhiisinhala: Quad(QuadBez { p0: (848.0, 270.0), p1: (858.0, 257.0), p2: (855.0, 241.0) }) has the same coordinates as a previous segment.
* jhaviramasinhala: Quad(QuadBez { p0: (781.0, 273.0), p1: (784.0, 290.0), p2: (796.5, 293.0) }) has the same coordinates as a previous segment.
* jhaviramasinhala: Quad(QuadBez { p0: (796.5, 293.0), p1: (809.0, 296.0), p2: (823.5, 289.5) }) has the same coordinates as a previous segment.
* jhaviramasinhala: Quad(QuadBez { p0: (823.5, 289.5), p1: (838.0, 283.0), p2: (848.0, 270.0) }) has the same coordinates as a previous segment.
* jhaviramasinhala: Quad(QuadBez { p0: (848.0, 270.0), p1: (858.0, 257.0), p2: (855.0, 241.0) }) has the same coordinates as a previous segment.
* ngisinhala: Quad(QuadBez { p0: (332.0, 209.0), p1: (335.0, 226.0), p2: (348.0, 229.0) }) has the same coordinates as a previous segment.
* ngisinhala: Quad(QuadBez { p0: (348.0, 229.0), p1: (361.0, 232.0), p2: (375.0, 225.0) }) has the same coordinates as a previous segment.
* ngisinhala: Quad(QuadBez { p0: (375.0, 225.0), p1: (389.0, 218.0), p2: (399.0, 205.0) }) has the same coordinates as a previous segment.
* ngisinhala: Quad(QuadBez { p0: (399.0, 205.0), p1: (409.0, 192.0), p2: (406.0, 177.0) }) has the same coordinates as a previous segment.
* ngiisinhala: Quad(QuadBez { p0: (332.0, 209.0), p1: (335.0, 226.0), p2: (348.0, 229.0) }) has the same coordinates as a previous segment.
* ngiisinhala: Quad(QuadBez { p0: (348.0, 229.0), p1: (361.0, 232.0), p2: (375.0, 225.0) }) has the same coordinates as a previous segment.
* ngiisinhala: Quad(QuadBez { p0: (375.0, 225.0), p1: (389.0, 218.0), p2: (399.0, 205.0) }) has the same coordinates as a previous segment.
* ngiisinhala: Quad(QuadBez { p0: (399.0, 205.0), p1: (409.0, 192.0), p2: (406.0, 177.0) }) has the same coordinates as a previous segment.
* ngaviramasinhala: Quad(QuadBez { p0: (332.0, 209.0), p1: (335.0, 226.0), p2: (348.0, 229.0) }) has the same coordinates as a previous segment.
* ngaviramasinhala: Quad(QuadBez { p0: (348.0, 229.0), p1: (361.0, 232.0), p2: (375.0, 225.0) }) has the same coordinates as a previous segment.
* ngaviramasinhala: Quad(QuadBez { p0: (375.0, 225.0), p1: (389.0, 218.0), p2: (399.0, 205.0) }) has the same coordinates as a previous segment.
* ngaviramasinhala: Quad(QuadBez { p0: (399.0, 205.0), p1: (409.0, 192.0), p2: (406.0, 177.0) }) has the same coordinates as a previous segment.
* nnddisinhala: Quad(QuadBez { p0: (493.0, 209.0), p1: (496.0, 226.0), p2: (508.5, 229.0) }) has the same coordinates as a previous segment.
* nnddisinhala: Quad(QuadBez { p0: (508.5, 229.0), p1: (521.0, 232.0), p2: (535.5, 225.0) }) has the same coordinates as a previous segment.
* nnddisinhala: Quad(QuadBez { p0: (535.5, 225.0), p1: (550.0, 218.0), p2: (559.5, 205.0) }) has the same coordinates as a previous segment.
* nnddisinhala: Quad(QuadBez { p0: (559.5, 205.0), p1: (569.0, 192.0), p2: (566.0, 177.0) }) has the same coordinates as a previous segment.
* nnddiisinhala: Quad(QuadBez { p0: (493.0, 209.0), p1: (496.0, 226.0), p2: (508.5, 229.0) }) has the same coordinates as a previous segment.
* nnddiisinhala: Quad(QuadBez { p0: (508.5, 229.0), p1: (521.0, 232.0), p2: (535.5, 225.0) }) has the same coordinates as a previous segment.
* nnddiisinhala: Quad(QuadBez { p0: (535.5, 225.0), p1: (550.0, 218.0), p2: (559.5, 205.0) }) has the same coordinates as a previous segment.
* nnddiisinhala: Quad(QuadBez { p0: (559.5, 205.0), p1: (569.0, 192.0), p2: (566.0, 177.0) }) has the same coordinates as a previous segment.
* nnddaviramasinhala: Quad(QuadBez { p0: (493.0, 209.0), p1: (496.0, 226.0), p2: (508.5, 229.0) }) has the same coordinates as a previous segment.
* nnddaviramasinhala: Quad(QuadBez { p0: (508.5, 229.0), p1: (521.0, 232.0), p2: (535.5, 225.0) }) has the same coordinates as a previous segment.
* nnddaviramasinhala: Quad(QuadBez { p0: (535.5, 225.0), p1: (550.0, 218.0), p2: (559.5, 205.0) }) has the same coordinates as a previous segment.
* nnddaviramasinhala: Quad(QuadBez { p0: (559.5, 205.0), p1: (569.0, 192.0), p2: (566.0, 177.0) }) has the same coordinates as a previous segment.
* shuusinhala: Quad(QuadBez { p0: (304.0, 250.0), p1: (294.0, 239.0), p2: (279.0, 241.0) }) has the same coordinates as a previous segment.
* shuusinhala: Quad(QuadBez { p0: (279.0, 241.0), p1: (264.0, 243.0), p2: (251.0, 253.5) }) has the same coordinates as a previous segment.
* shuusinhala: Quad(QuadBez { p0: (251.0, 253.5), p1: (238.0, 264.0), p2: (233.0, 277.5) }) has the same coordinates as a previous segment.
* shuusinhala: Quad(QuadBez { p0: (233.0, 277.5), p1: (228.0, 291.0), p2: (238.0, 303.0) }) has the same coordinates as a previous segment. [code: overlapping-path-segments]
  
  

</div>
</details>


</div>
</details>


<details><summary>[1] fonts/variable</summary>
<div>


<details>
    <summary>🔥 <b>FAIL</b> Verify that specific names and specific combined names are unique within the family. (opentype/family/unique_names)</summary>
    <div>








- 🔥 **FAIL** Missing or non-array config key 'unique_name_ids' for opentype/family/unique_names. [code: invalid-config]
  
  

</div>
</details>


</div>
</details>






### Summary

| 🔥 FAIL | ⚠️ WARN | ℹ️ INFO | ✅ PASS | ⏩ SKIP | 
| ---|---|---|---|---|
| 1 | 13 | 12 | 96 | 35 | 
| 1% | 8% | 8% | 61% | 22% | 



