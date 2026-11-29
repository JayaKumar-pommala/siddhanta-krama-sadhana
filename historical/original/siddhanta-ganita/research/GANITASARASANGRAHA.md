# गणितसारसङ्ग्रहः — new source leads

Original Sanskrit is primary. Eligible pre-1500 CE Sanskrit commentary supplements it; 1500–1600 and uncertain compositions are on hold; post-1600 reference only. Modern notation is an editorial representation of the arithmetic; modern methods are isolated to comparison and validation. All translations here are independent working renderings, not a critical edition. Textually stated, derived, and engineering decisions remain distinct. No new direct manuscript transcriptions or early commentary collation are claimed. OCR is not frozen as a verified reading. Sanskrit public-domain root passages only are reproduced, not modern commentary or translations.

![Technical diagram](../assets/images/choice-count.svg)

<a id="advanced-gss-mishraka-218"></a>
### गणितसारसङ्ग्रहः — mishraka 218 — Unordered selections — provisional transcription

**मूलपाठः** (as retrieved; witness-local numbering)

> एकाद्योकोत्तरतः पदमूर्वधर्यतः क्रमोत्क्रमशः ।
> स्थाप्य प्रतिलोमनं प्रतिलोमग्नेन भाजितं सारम् ॥ २१८ ॥

**पदविभाग / पदार्थ (selected):** एकादि — beginning with one; क्रम/उत्क्रम — direct/reverse order; भाजित — divided. Corrupted compounds not silently repaired.

**अनुवादः — working translation:** Working procedural sense: arrange successive numbers in direct and reverse rows; divide the product from the reverse side by the corresponding product in the other row.

**भावार्थः / प्रक्रियार्थः:** The electronic reading is damaged. A second OCR transcription has पदमूर्ध्वाधर्यतः and प्रतिलोमन्नं; neither is a verified manuscript reading. The selection rule is a working reconstruction, supported independently by prosodic counts.

**गणितसूत्रम् / derived notation:** C(n,r)=n(n−1)…(n−r+1)/(1×2×…×r).

**उदाहरणम्:** Six objects: choice counts 6,15,20,15,6,1; total nonempty 63.

**Implementation:** src/combinatorics.py: choice_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/गणितसारसङ्ग्रहः); Provisional OCR (1912 Sanskrit edition, p.94); alternative OCR https://jainqq.org/booktext/Ganitasara_Sangraha_of_Mahavira/011112. No exact reading frozen. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-gss-mishraka-219"></a>
### गणितसारसङ्ग्रहः — mishraka 219 — Six taste example

**मूलपाठः** (as retrieved; witness-local numbering)

> वर्णाश्च रसानां कषायतिक्ताम्लकटुकलवणानाम्।
> मधुररसन युतानां भेदान् कथयाधुना गणक ॥ २१९॥

**पदविभाग / पदार्थ (selected):** कषाय — astringent; तिक्त — bitter; अम्ल — sour; कटु — pungent; लवण — salty; मधुर — sweet; भेद — varieties.

**अनुवादः — working translation:** Tell the varieties of the tastes astringent, bitter, sour, pungent and salty together with sweet.

**भावार्थः / प्रक्रियार्थः:** The application distinguishes selecting taste categories from ordering them. It anchors the six-object problem. The OCR spelling मधुररसन is retained; a second OCR reads मधुररसेन.

**गणितसूत्रम् / derived notation:** C(6,r) for r=1…6.

**उदाहरणम्:** 63 nonempty selections.

**Implementation:** src/combinatorics.py: choice_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/गणितसारसङ्ग्रहः); Provisional OCR, Sanskrit printed page 94; no folio examined. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-gss-parikarma-1"></a>
### गणितसारसङ्ग्रहः — parikarma 1 — Multiplication — source lead

**मूलपाठः** (as retrieved; witness-local numbering)

> गुणयेद्गुणेन गुण्यं कवाटसन्धिक्रमेण संस्थाप्य ।
> राश्यर्धखण्डतत्स्थैरनुलोमविलोममार्गाभ्याम् ॥ १ ॥

**पदविभाग / पदार्थ (selected):** गुण्य — multiplicand; गुण — multiplier; कवाटसन्धि — door-joint arrangement; खण्ड — parts; अनुलोम/विलोम — forward/reverse.

**अनुवादः — working translation:** Multiply the multiplicand by the multiplier, setting it out in the door-joint arrangement, by the stated split/position methods in forward and reverse directions.

**भावार्थः / प्रक्रियार्थः:** The verse points to alternative written multiplication arrangements. Exact reconstruction requires the layout and Sanskrit explanation; a general distributive identity does not establish the particular historical arrangement.

**गणितसूत्रम् / derived notation:** No new source-specific formula frozen for this verse.

**उदाहरणम्:** A source lead only; ordinary product examples are not evidence of the specific layout.

**Implementation:** Not yet implemented.

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/गणितसारसङ्ग्रहः); Provisional OCR; Sanskrit printed parikarma chapter, first multiplication rule. Implementation outstanding. No new eligible commentary or direct handwritten folio verified.


## Evidence gate

The Sanskrit 1912 edition is accessible as OCR, but the combination rule contains damaged compounds. The working interpretation is not a critically established reading. A scanned page and independent eligible commentary must be acquired. The modern comparison tools are not used to define the Sanskrit terminology.
