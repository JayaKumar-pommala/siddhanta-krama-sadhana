# अङ्कपाश — arrangements and selections

Original Sanskrit is primary. Eligible pre-1500 CE Sanskrit commentary supplements it; 1500–1600 and uncertain compositions are on hold; post-1600 reference only. Modern notation is an editorial representation of the arithmetic; modern methods are isolated to comparison and validation. All translations here are independent working renderings, not a critical edition. Textually stated, derived, and engineering decisions remain distinct. No new direct manuscript transcriptions or early commentary collation are claimed. OCR is not frozen as a verified reading. Sanskrit public-domain root passages only are reproduced, not modern commentary or translations.

![Technical diagram](../assets/images/ankapasha.svg)

<a id="advanced-lil-ankapasha-76"></a>
### लीलावती — ankapasha 76 — Fixed distinct digits and total

**मूलपाठः** (as retrieved; witness-local numbering)

> स्थानान्तमेकादिचयाङ्कघातः संख्याविभेदा नियतैः स्युरङ्कैः ।
> भक्तोऽङ्कमित्याऽङ्कसमासनिघ्नः स्थानेषु युक्तो मितिसंयुतिः स्यात् ॥७६॥

**पदविभाग / पदार्थ (selected):** स्थानान्त — up to number of places; एकादिचय — succession from one; घात — product; अङ्कसमास — sum of digits.

**अनुवादः — working translation:** The product of successive integers beginning with one up to the number of places gives the numerical arrangements of fixed distinct digits. Divided by the number of digits and multiplied by their sum, the result placed in all places gives the sum of arrangements.

**भावार्थः / प्रक्रियार्थः:** Each digit occurs equally often at every place. Count arrangements and multiply the aggregate digit occupancy by the positional values. Leading zero is excluded in this executable profile.

**गणितसूत्रम् / derived notation:** N=1×2×…×n; sum=(N/n)(sum of digits)(1+10+…+10^(n−1)).

**उदाहरणम्:** 3,9,8: six arrangements; total 4440.

**Implementation:** src/combinatorics.py: fixed_digit_count, fixed_digit_sum

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic लीलावती ३ numbering 76; UoH typed edition gives 261. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-ankapasha-77"></a>
### लीलावती — ankapasha 77 — Repeated digits

**मूलपाठः** (as retrieved; witness-local numbering)

> यावत् स्थानेषु तुल्याऽङ्कास्तद्भेदैस्तु पृथक् कृतैः ।
> प्राग्भेदा विहृता भेदास्तत् संख्यैक्यं च पूर्व्ववत् ॥७७॥

**पदविभाग / पदार्थ (selected):** तुल्याङ्क — equal digits; प्राग्भेद — earlier count; विहृत — divided; संख्यैक्य — sum.

**अनुवादः — working translation:** For each group of equal digits divide the earlier arrangement count by its separately computed number of arrangements; their total value is computed as before.

**भावार्थः / प्रक्रियार्थः:** Swapping equal symbols does not generate a different row. Divide once per multiplicity group; counting and place occupancy remain separate.

**गणितसूत्रम् / derived notation:** N=n!/(m1! m2! …), factorial notation here shorthand for successive product.

**उदाहरणम्:** 1,1,2,2 → six distinct numbers, total 9999.

**Implementation:** src/combinatorics.py: fixed_digit_count, fixed_digit_sum

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic witness 77; UoH typed edition 264. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-ankapasha-unnumbered-before-78"></a>
### लीलावती — ankapasha unnumbered-before-78 — Different digits chosen from an inventory

**मूलपाठः** (as retrieved; witness-local numbering)

> स्थानान्तमेकापचितान्तिमाङ्क-घातोऽसमाङ्कैश्च मितिप्रभेदाः ।

**पदविभाग / पदार्थ (selected):** एकापचित — decreasing by one; अन्तिमाङ्क — last/upper digit; असमाङ्क — unequal digits; घात — product.

**अनुवादः — working translation:** The product beginning at the largest allowed digit and decreasing by one up to the number of places gives the arrangements of distinct digits.

**भावार्थः / प्रक्रियार्थः:** For each successive place one option is removed. This counts ordered arrangements, not unordered choices. The example specifies six places excluding zero.

**गणितसूत्रम् / derived notation:** P(n,r)=n(n−1)…(n−r+1).

**उदाहरणम्:** 9×8×7×6×5×4=60480.

**Implementation:** src/combinatorics.py: arrangement_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Unnumbered half-verse in electronic witness; UoH typed edition 266. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-ankapasha-78"></a>
### लीलावती — ankapasha 78 — Fixed digit sum

**मूलपाठः** (as retrieved; witness-local numbering)

> निरेकमङ्कैक्यमिदं निरेकस्थानान्तमेकापचितं विभक्तम् ।
> रूपादिभिस्तन्निहतेः समाः स्युः संख्याविभेदाः नियतेऽङ्कयोगे ॥७८॥

**पदविभाग / पदार्थ (selected):** निरेक — less one; अङ्कैक्य — digit total; स्थान — places; रूपादि — integers starting one.

**अनुवादः — working translation:** Decrease the digit sum by one, and write successive decreasing values up to one fewer than the places. Divide by successive integers beginning with one; the product gives the number of arrangements with prescribed digit sum.

**भावार्थः / प्रक्रियार्थः:** The positive digits split a total into ordered nonempty parts. There are total−1 internal gaps and places−1 cuts. The following verse states the bound ensuring the decimal digit cap is not exceeded.

**गणितसूत्रम् / derived notation:** C(total−1,places−1).

**उदाहरणम्:** Total 13, five places: 12×11×10×9/(1×2×3×4)=495.

**Implementation:** src/combinatorics.py: positive_digit_sum_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-ankapasha-79"></a>
### लीलावती — ankapasha 79 — Validity bound

**मूलपाठः** (as retrieved; witness-local numbering)

> नवान्वितस्थानक-संख्यकाया ऊनेऽङ्कयोगे कथितं तु वेद्यम् ।
> संक्षिप्तमुक्तं पृथुताभयेन नान्तोऽस्ति यस्माद् गणितार्णवस्य ॥७९॥

**पदविभाग / पदार्थ (selected):** नवान्वित — augmented by nine; ऊन — less; अङ्कयोग — digit sum; गणितार्णव — ocean of mathematics.

**अनुवादः — working translation:** The stated rule is to be known when the digit sum is less than the number of places plus nine. It is stated briefly to avoid excessive length, for the ocean of mathematics has no end.

**भावार्थः / प्रक्रियार्थः:** If each digit is at least one, the largest possible single digit is total−places+1. The bound keeps it at most nine. Beyond the bound the simple rule counts inadmissible digits.

**गणितसूत्रम् / derived notation:** places≤total<places+9.

**उदाहरणम्:** For five places, 13 is admitted, 14 rejected by this profile.

**Implementation:** src/combinatorics.py: positive_digit_sum_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


## Count versus total

The fixed-digit arrangement profile assumes nonzero digits. For 3,9,8 the six distinct arrangements are 398,389,938,983,839,893; sum 4440. For repeated 1,1,2,2 the six rows sum to 9999. For six choices from nine distinct digits, the order matters and 60480 is not the unordered selection count.
