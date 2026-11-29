# करणी — root quantities

Original Sanskrit is primary. Eligible pre-1500 CE Sanskrit commentary supplements it; 1500–1600 and uncertain compositions are on hold; post-1600 reference only. Modern notation is an editorial representation of the arithmetic; modern methods are isolated to comparison and validation. All translations here are independent working renderings, not a critical edition. Textually stated, derived, and engineering decisions remain distinct. No new direct manuscript transcriptions or early commentary collation are claimed. OCR is not frozen as a verified reading. Sanskrit public-domain root passages only are reproduced, not modern commentary or translations.

![Technical diagram](../assets/images/karani-construction.svg)

<a id="advanced-bij-karani-34"></a>
### बीजगणितम् — karani 34 — Combination and separation of root quantities

**मूलपाठः** (as retrieved; witness-local numbering)

> योगम् करण्योस् महतीम् प्रकल्प्य घातस्य मूलम् द्वि-गुणम् लघुम् च ।
> योग-अन्तरे रूप-वत् एतयोस् ते वर्गेण वर्गम् गुणयेत् भजेत् च ॥
> लघ्व्या हृतायास् तु पदम् महत्या स-एकम् निर्-एकम् स्व-हतम् लघु-घ्नम् ।
> योग-अन्तरे स्तस् क्रमशस् तयोस् वा पृथक्-स्थितिस् स्यात् यदि न अस्ति मूलम् ॥

**पदविभाग / पदार्थ (selected):** करणी — root quantity; घात — product; मूल — root; द्विगुण — twice; पृथक् स्थिति — separate retention.

**अनुवादः — working translation:** Take the sum of the two radicands as the larger and twice the root of their product as the smaller; use their sum and difference. Multiply or divide the squares in the respective operations. Alternatively take the root of the larger divided by the smaller, add or subtract one, square and multiply by the smaller; if the root is unavailable, keep them separate.

**भावार्थः / प्रक्रियार्थः:** This witness expresses addition and subtraction at the radicand level. The executable rule combines only when the cross root is rational; otherwise two exact root terms are kept. The alternative ratio construction is recorded but not implemented as a separate API.

**गणितसूत्रम् / derived notation:** (√a ± √b)² = a+b ± 2√(ab); alternative b(√(a/b)±1)².

**उदाहरणम्:** √2+√8=√18; √8−√2=√2; √2+√3 stays separate.

**Implementation:** src/karani.py: add_roots, Karani.multiply, Karani.divide

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented Sanskrit witness, verse 34 grouped subparts; no automatic sandhi normalization. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-bij-karani-41"></a>
### बीजगणितम् — karani 41 — Inverse square of two root terms

**मूलपाठः** (as retrieved; witness-local numbering)

> वर्गे करण्यास् यदि वा करण्योस् तुल्यानि रूपाणि अथ वा बहूनाम् ।
> विशोधयेत् रूप-कृतेस् पदेन शेषस्य रूपाणि युत-ऊनितानि ॥
> पृथक् तद्-अर्धे करणी-द्वयम् स्यात् मूले अथ बह्वी करणी तयोस् या ।
> रूपाणि तानि एवम् अतस् अपि भूयस् शेषास् करण्यस् यदि सन्ति वर्गे ॥

**पदविभाग / पदार्थ (selected):** रूप — rational constant; रूपकृति — its square; शेष — remainder; युत/ऊन — increased/decreased; अर्ध — half.

**अनुवादः — working translation:** If a square contains root quantities and rational terms, subtract the relevant root-quantity contribution from the square of the rational term; increase and decrease the rational term by the root of the remainder and halve to obtain two root quantities. For more terms continue as prescribed.

**भावार्थः / प्रक्रियार्थः:** For a rational term S and one root cross term √T, the unknown radicands sum to S and have product T/4. The two-term API is deliberately restricted; the multi-root continuation of the verse remains a separate research gate.

**गणितसूत्रम् / derived notation:** u=(S+√(S²−T))/2; v=(S−√(S²−T))/2.

**उदाहरणम्:** S=10,T=96 → 8,2; √8+√2 squares to 10+√96.

**Implementation:** src/karani.py: root_of_binomial_square

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented witness, grouped 41 subparts; multi-root grammar and procedure need collation. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-bij-karani-42"></a>
### बीजगणितम् — karani 42 — Negative cross term

**मूलपाठः** (as retrieved; witness-local numbering)

> ऋण-आत्मिका चेद् करणी कृतौ स्यात् धन-आत्मिकाम् ताम् परिकल्प्य साध्ये ।
> मूले करण्यौ अनयोस् अभीष्टा क्षय-आत्मिका एका सु-धिया अवगम्या ॥

**पदविभाग / पदार्थ (selected):** ऋणात्मिका — negative; धनात्मिका — positive; कल्प्य — treating as; क्षयात्मिका — negative root term.

**अनुवादः — working translation:** If the root term in the square is negative, treat it as positive in finding the two root quantities; understand that one of them is to be negative.

**भावार्थः / प्रक्रियार्थः:** The radicand pair is unchanged by the sign of the cross term. Choosing the smaller term negative yields the nonnegative square-root representative. This is a software convention, not an assertion that the verse chooses that representative.

**गणितसूत्रम् / derived notation:** (√u−√v)² = u+v−2√(uv).

**उदाहरणम्:** 10−√96 → √8−√2.

**Implementation:** src/karani.py: root_of_binomial_square

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented Sanskrit witness. No new eligible commentary or direct handwritten folio verified.


## Exact representation

`Karani(radicand, sign)` retains rational radicands. For a sum of two roots the square identity gives a+b+2√(ab); a rational cross root is the gate for consolidation. Otherwise preserve both terms. A general multi-term simplifier and proof of completeness are not implemented.
