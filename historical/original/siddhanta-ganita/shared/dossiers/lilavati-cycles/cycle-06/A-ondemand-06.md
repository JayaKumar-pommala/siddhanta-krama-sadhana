# Worker A — LIL-095–110: मिश्रव्यवहार, रत्न and सुवर्ण

**Status:** working individual-locus review; no full locus or gate is declared complete by this patch. Edition numbering follows the existing continuous 272-slot ledger. Root witness: [लीलावती 2, electronic segmented Sanskrit](https://sa.wikisource.org/wiki/लीलावती_2), markers लीला_९५ through लीला_११०, including associated numbered-prose suffixes. The electronic text contains visibly corrupted syllables and inconsistent numerical fields; use the linked root witness for the exact displayed readings, not the explanatory terms below as diplomatic transcription. Supplementary evidence: [Paramēśvara critical Sanskrit edition](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed pp.65–70 (PDF indices 74–79), incipits matched to continuous loci, not local verse numbers. Original Sanskrit primary; early commentary supplementary only. No modern mathematics as textual authority. See [implementation](src/lilavati_mixtures_and_constructions.py) and [tests](tests/test_cycle06.py).

## LIL-095

**पदार्थ / working translation:** आदि-धन initial capital; मिश्र-धन combined proceeds; वाणिज्य trade. Three merchants invest 51,68,85 and obtain 300 collectively; distribute their proceeds. From preceding 94, multiply each capital by combined money, divide by their sum 204. Shares 75,100,125. The profit is respectively 24,32,40. Two routes coincide because distributing total and subtracting each contribution gives exactly the same result as distributing profit 96 alone. This assumes return proportional to capital, not an independently specified risk allocation. Paramēśvara p.65 discusses both routes.

## LIL-096

**परिपूर्ति:** reciprocate each filling duration, sum the resulting per-day fillings, divide one by the sum. The numbering attaches the half-verse before the 96p example header. Working procedural reading, not a newly normalized stanza. For positive times t_i expressed in a single unit, T=1/sum(1/t_i). The quantity filled per day by each stream follows by त्रैराशिक. Constant independent inflows and one common vessel capacity assumed. Commentary local 63, p.65.

## LIL-097

The four streams fill separately in 1, 1/2, 1/3, 1/6 day. Their per-day capacities are 1,2,3,6 vessels. Their total is 12; simultaneous filling requires 1/12 day. This was previously implemented in `lilavati_procedures.py` (no duplicate implementation created). Check 1/12 × (1+2+3+6)=1.

## LIL-098

**पण्य / मूल्य / स्वभाग:** lot quantity, corresponding price, chosen proportion. Compute share cost c_i=price_i × share_i/lot_i; form total cost C. Divide budget M by C. Each desired quantity is share_i × M/C and its cost is c_i × M/C. Commentary pp.65–66 explains these as consecutive proportional questions. This is a fixed-ratio mixture, not an optimization over commodity combinations. Positive lots/prices/shares and common money unit required.

## LIL-099

Rice lot 7/2 for 1 द्रम्म, mung lot 8 for 1 द्रम्म. Desired ratio 2:1; budget 13/64 द्रम्म (13 काकिणी). Trial costs 4/7 and 1/8, total 39/56. Scale 7/24. Quantities 7/12 and 7/24. Costs 1/6 and 7/192, sum 13/64. Both cost and quantity computed exactly. Segmented witness contains a conflicting `१_२` in the prose where the stated share is 2; maintain the reading separately, do not treat it as a new root rule.

## LIL-100

Camphor, sandalwood and agaru in proportions 1:16:8. Numerical layout: prices 32, 1/8, 1/8 द्रम्म for lots 1,1,1/2 respectively; budget 16. Trial cost 32+2+2=36. Scale 4/9. Desired weights 4/9,64/9,32/9 पल. Their costs are **128/9,8/9,8/9**, totaling 16. The electronic prose displays camphor cost `२_९`, which does not multiply the given lot and cannot satisfy the budget. Provisional electronic-layout inconsistency, not established manuscript variant; retain both, require independent witness. The Sanskrit number-word sequence in this source also contains corrupted syllables; do not freeze an emended verse from this calculation alone.

## LIL-101

**नर, दान, रत्न, शेष, इष्ट:** merchants, gift quantity, gem, residual, chosen value. For n merchants each giving g of their own type to each of the others, let N_i be original count, p_i its unit value. Final holding of merchant i is (N_i-(n-1)g)p_i + g Σ_{j≠i} p_j = (N_i-ng)p_i + g Σ_j p_j. For all to be equal, (N_i-ng)p_i must be equal. The rule therefore divides a chosen positive common remainder K by each residual R_i=N_i-ng. The other textual route chooses the product of all residuals for K; integral residuals then give integral unit values. This reasoning is a reconstruction of the text's arithmetic and the p.67 explanation. No unique scale unless the chosen value is supplied. Restricted to positive residuals; zero/negative residual cases are not silently admitted.

## LIL-102

Four types: माणिक्य 8, इन्द्रनील 10, मुक्ताफल 100, वज्र 5; one gem given to each other merchant. Residuals 4,6,96,1. Chosen common value 96 yields unit values 24,16,1,96; equal final value 233. In the product method K=2304; values 576,384,24,2304; common final value 5592. Electronic prose has `५९६` for first value in the product route, although 2304/4=576 and the stated final value 5592 supports 576. Preserve this as a provisional numerical inconsistency, not a manuscript reading. Directly verify each merchant's final holding rather than rely solely on the formula. [Diagram](assets/gem-exchange.svg).

## LIL-103

**सुवर्ण-वर्ण-आहति:** each weight times its grade. Sum these products P; sum weights M; grade = P/M. During idealized purification as prescribed, P is retained; to obtain new grade divide P by new mass, and to obtain new mass divide P by new grade. The native वर्ण scale is not mapped to modern units; this is mathematical modelling in the source, not an experimental metallurgy claim. Commentary pp.67–68 explicitly maintains the product quantity.

## LIL-104

Four initial lots, weights 10,4,2,4 माष and grades 13,12,11,10. Products 130,48,22,40; total 240. Total mass 20, grade 12. The electronic root number-words are corrupted in places; numerical layout and the commentary example support the quantities. No attempt at silently reconstructing corrupted Sanskrit.

## LIL-105

After the prescribed purification, mass 16 gives grade 240/16=15; desired grade 16 gives mass 240/16=15. Distinguish these two inverse problems and their dimensions. No modern refining assumptions substituted. Commentary p.68 also gives an alternative procedure based on the difference of grades, separately recorded by Source Worker.

## LIL-106

Recover unknown grade with known unknown mass u. Known mass M and product P; target grade T. Subtract P from (M+u)T, divide by u. This is the direct computation of the missing product, not a numerical approximation. Requires u>0; software rejects a negative inferred grade. Commentary local 69, p.69.

## LIL-107

Known lots 8 at grade 10, 2 at grade 11; unknown grade for mass 6; desired grade 12. Known product 102, total desired product 192, missing product 90; grade 15. Exact check (80+22+90)/16=12.

## LIL-108

Recover unknown mass x with given unknown grade G. Known mass M, known grade-product P, desired grade T. Rearranging the prescribed difference yields x=(MT-P)/(G-T). If G=T, either the problem is inconsistent or the mass is undetermined; the implementation rejects both from this particular function. Nonnegative inferred mass required. Commentary local 70, p.70, explains the cancellation of common products.

## LIL-109

3 at grade 10 and 1 at grade 14, together with unknown weight at grade 16, must give grade 12. Difference 48-44=4; grade difference 4; unknown weight 1. Final (30+14+16)/(3+1+1)=12.

## LIL-110

Two grades L<H, target T between them. Take chosen multiplier k: lower-grade weight k(H-T), higher-grade weight k(T-L). Then their grade products sum to T times their total mass. This directly reflects the prescribed difference procedure, not a modern replacement. The following example LIL-111 (context, not counted in target coverage) takes grades 10 and 16, target 12, giving weights 4 and 2 at k=1. Other scales 8 and 4 or 2 and 1 also work. Positive weights require strictly intermediate target; endpoints handled separately, not in this profile. Commentary local 71, p.70.

## Audit result

Sixteen target slots reviewed, numerical examples computed where supported, new native module with proportional distribution, commodity bundle, gem valuation, grade calculation and inverse routines. Three potential electronic numeric issues (99,100,102) remain as evidence-specific entries. No independent linguistic proofreading, manuscript transcription or complete root-text transcriptions asserted. Cross-text search and expanded commentary acquisition remain open. All new symbols and proofs are explanatory reconstructions. See coordinator for exact test coverage.
