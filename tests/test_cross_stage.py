"""Cross-stage witnesses using the old inputs and a different arithmetic path."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_cross_stage as chain
import audit_book_wz as wz
import audit_saturation as cap
import audit_external_error_transport as transport


def saved(stem):
    return chain.load(stem+"_results")


class Early(unittest.TestCase):
    def test_electron_base_and_analytic_fourth_coordinate(self):
        with localcontext() as ctx:
            ctx.prec = 78
            profiles = saved("n0_electron")["profiles"]
            self.assertEqual(len(profiles), 3)
            for r in profiles:
                s = r["selection"]
                self.assertEqual(s["integers"], [3,3,2,1])
                a,b,c = map(D,r["selection_coefficients"])
                rest = D(s["W"])-27*a-9*b-2*c
                self.assertLess(abs(rest-(-D(1)/3).exp()), D("1e-72"))
                self.assertLess(abs(D(s["XIV_minus_XXVI_at_zero"])-((D(1)/3).exp()-rest)),D("1e-72"))

    def test_all_64_cells_and_complementary_couplings(self):
        historical = saved("historical_n0")
        cells = historical["cells"]
        self.assertEqual(sorted(r["mask"] for r in cells), list(range(64)))
        self.assertEqual(cells[0]["mass_kg"], saved("n0_electron")["profiles"][0]["mass_kg"])
        with localcontext() as ctx:
            ctx.prec = 75
            pi = D(chain.load("early_foundations")["pi"][0])
            d = (1+5/pi**4)**D("-.25")
            eta = (1+4/pi**4)**D("-.25")
            for r in cells:
                v = set(r["changed_axes"])
                xi, alpha = D(r["xi"]), D(r["alpha"])
                power = 1 if "a3_first_power" in v else 3
                root = xi*d if "a3_root_factor" in v else (xi*d).sqrt()
                s = d.sqrt()
                a3 = 1-(xi/d)**3*(1+s)**power*alpha/3-2*root*((1-s)/(1+s))**2/D(1).exp()
                self.assertLess(abs(a3-D(r["alpha3"])),D("1e-52"))
                plus, minus = D(r["mass_plus"]), D(r["mass_minus"])
                self.assertLess(abs((1+plus)*eta-(1+minus)),D("1e-52"))
                g = 72*(1+s)+56/d+12*a3+4
                mass = D(r["mu_kg"])*(g*plus+(plus-minus)*D(r["L_reduced"])+4*minus)
                self.assertLess(abs(mass/D(r["mass_kg"])-1),D("1e-51"))
                self.assertEqual(r["occupations"], [0]*4)

    def test_scaled_backward_difference_is_not_a_fractional_shift(self):
        # A quadratic makes the distinction visible even as a tends to zero.
        for a in [F(1,2),F(1,10**9)]:
            scaled = a*(2**2-1**2)
            shifted = 2**2-(2-a)**2
            self.assertEqual(shifted-scaled, a*(1-a))
            self.assertNotEqual(shifted,scaled)
        self.assertEqual(sum(j*j-(j-1)**2 for j in range(3,8)), 7**2-2**2)

    def test_constraint_on_the_four_potentials(self):
        for i in range(21):
            s = F(i,20)
            u = (1+s)/2
            self.assertEqual((u*u,(2*u-1)**2,4*(1-u)**2),((1+s)**2/4,s*s,(1-s)**2))
            self.assertGreaterEqual(u,F(1,2))
            self.assertLess(F(1,3)*u,F(1,2))

    def test_muon_and_book_selection_without_logarithms(self):
        with localcontext() as ctx:
            ctx.prec = 70
            muon = saved("muon_selection")["profiles"]
            book = saved("book_pseudosinglet")["profiles"]
            self.assertEqual((len(muon),len(book)),(12,2))
            for r in muon+book:
                original = r.get("pure_numbers", r)
                pi = D(original["pi"])
                e = D(original["e_base"] if r in muon else original["e"])
                a = D(r["alpha"])
                eta = D(r["eta"])
                left = r.get("a16_reading") not in (None,"denominator_product")
                correction = a*(1+6*a/pi)*(eta if left else 1/eta)/5
                self.assertLess(abs((pi*e)**2*(1+correction)-D(r["A16"])),D("1e-65"))
                residual = D(r["W"])
                for c,p,n in zip(r["coefficients"],(3,2,1),r["integers"][:3],strict=True):
                    self.assertTrue(D(c)*n**p <= residual < D(c)*(n+1)**p)
                    residual -= D(c)*n**p
                self.assertLess(abs(residual-D(r["W4"])),D("1e-64"))
                j = r["integers"][3]
                self.assertTrue((-D(j+1)/3).exp() < residual < (-D(j)/3).exp())
                self.assertGreater(D(r["equation_residual"]),0)
                self.assertEqual(r["integers"],[14,9,13,7] if r in book else [14,9,3,int(left)])

    def test_two_gates_and_saturation(self):
        # Weak (107a) at u=14, v=9. G3(13)=91 > v² even with d=0.
        self.assertEqual(sum(range(1,14))-9**2,10)
        for t in cap.build_report():
            self.assertGreater(t["R_identity"].lo,0)
            if t["kind"] == "saturated_counterfactual":
                self.assertEqual(t["integers"],[14,10,1,0])
                self.assertGreater(t["R_direct"].lo,F(94,100))
                self.assertLess(t["R_direct"].hi,F(95,100))
            else:
                self.assertEqual(t["integers"],[14,9,13,7])

    def test_joint_external_shift_cancels_and_xi_is_conditional(self):
        for n in (0,3,14):
            weights = transport.raw_weights(n,3,F(7,5))
            self.assertEqual(sum(weights.values()),0)
        a,b = 1,1
        for _ in range(45):
            a,b = b,a+b
        self.assertEqual(abs(b*b-a*b-a*a),1)
        self.assertLess(abs(F(b,a)**2-F(b,a)-1),F(1,10**17))

    def test_polynomial_expansion_112_on_the_25_rows(self):
        # Separate the four coordinates before assigning any coefficients.
        for row in saved("book_mass_scale")["rows"]:
            Q = [3,3,2,1] if row["k"] == 1 else [24,31,34,15]
            n = [z-q for z,q in zip(row["x"],Q,strict=True)]
            def poly(z):
                a,b,c,d = z
                return [(a*(a+1))**2,b*(b+1)*(2*b+1),c*(c+1),4*d]
            mixed = [v-k-f for v,k,f in zip(poly(row["x"]),poly(Q),poly(n),strict=True)]
            a,b,c,_ = n
            u,v,w,_ = Q
            self.assertEqual(mixed,[2*a*u*(1+3*(a+u+a*u)+2*(a*a+u*u)),
                                    6*b*v*(1+b+v),2*c*w,0])


class Historical(unittest.TestCase):
    def test_17_constants_and_electron_print_boxes(self):
        r = saved("h015_electron")
        entries = saved("historical_constants")["rows"]
        self.assertEqual(len(entries),17)
        for row in entries+[dict(printed=r["comparison"]["printed"],reconstructed=r["result"]["mass_MeV"])]:
            center = D(row["printed"].replace("Q","E"))
            half = D(10)**center.as_tuple().exponent/2
            self.assertLessEqual(abs(D(row["reconstructed"])-center),half)

    def test_mass_and_conversion_ratios_telescope(self):
        d = saved("electron_versions")
        self.assertEqual(saved("h015_electron")["result"]["mass_MeV"], d["H015"]["mass_MeV"])
        direct = F(d["H010"]["mass_MeV"])/F(d["H015"]["mass_MeV"])
        ratios = math.prod(F(v["ratio"]) for v in d["factors"].values())
        self.assertLess(abs(direct-ratios),F("2e-15"))
        self.assertLess(abs(direct-F(d["totals"]["MeV_ratio"])),F("2e-15"))
        a,b = map(F,saved("alpha_literal_origin")["printed_inverses"])
        self.assertGreater(1/a**2+1/b**2,1)

    def test_archive_pages_match(self):
        fs = chain.load("fs_archive_inventory")["pages"]
        desy = chain.load("desy_collection_sources")
        self.assertEqual(len(fs),127)
        self.assertEqual(len(set(x["url"] for x in fs)),127)
        self.assertEqual([(x["page"],x["url"]) for x in fs],[(x["page"],x["url"]) for x in desy["pages"]])
        self.assertEqual(len(desy["h015_typescript_correspondence"]),5)

    def test_xi_charge_sequence(self):
        affected = []
        for r in saved("xi_integer")["rows"]:
            k,p,q,h = [r["state"][t] for t in ("K","PG","QG","KAPPA")]
            pair = p*(p-1)//2
            cs = F(2*(k+h-1),k*(1+h))*(p*(-1)**(q*(h+pair))+q*(-1)**(q*(q*(k-1)+pair)))
            charges = [(j*(1-h*q*(2-k))+cs+k-1-(1+h)*q*(2-k))/2 for j in range(p,-p-1,-2)]
            self.assertEqual(charges,r["source_table"]["IQX"])
            if charges != r["listing_integer"]["IQX"]:
                affected.append(r["multiplet"])
                self.assertEqual(r["listing_integer"]["IQX"],[1,0])
                self.assertEqual(charges,[0,-1])
        self.assertEqual(affected,[9])

    def test_two_neutrino_relations(self):
        d = saved("neutrino_table")["table_eV"]
        center, beta, target = [D(F(d[t]).numerator)/F(d[t]).denominator for t in ("e_field","beta","pi")]
        for n in (1,2):
            # Combined half-width 0.001 eV, as both weights are positive and sum to 1.
            calc = beta+n*(center-beta)/(3+2*D(5).sqrt())
            self.assertEqual(abs(calc-target) <= D("0.001"), n==2)
        r = saved("neutrino_field_bridge")
        self.assertEqual([F(v["port_hypothetical_empty_ratio_minus1"]) for v in r["synthetic_rows"]],[5,14])

    def test_four_fixed_wz_orders(self):
        results = wz.calculate(70)
        for profile in results["profiles"].values():
            intervals = []
            for r in profile["rows"]:
                t = r["resonance"]
                ratio = F(t["shape"])+F(t["phi"])
                mass = F(r["printed_mass_MeV"])
                intervals.append([(mass+h)*4000/ratio for h in (-F(1,200),F(1,200))])
            self.assertEqual(len(intervals),4)
            self.assertGreater(max(t[0] for t in intervals),min(t[1] for t in intervals))


class Later(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = chain.calculate()
        cls.runs = cls.report["comparison"]
        cls.cases = {t["profile"]:t["rows"] for t in cls.runs["cases"]}

    def test_artifact(self):
        self.assertEqual(self.report,chain.load("cross_stage"))

    def test_print_resolution_and_omissions(self):
        out = self.report["masses"]
        self.assertEqual(out["counts"], {"all":23,"some":2})
        self.assertEqual([r["id"] for r in out["rows"] if r["overlap"]=="some"],["eta","p"])
        self.assertGreater(F(out["rows"][0]["error_eV"][1]),50)
        self.assertEqual(len({t["id"] for t in out["rows"]}),25)

    def test_spacing_and_structural_boundaries(self):
        total = sum(len(v["rows"]) for v in saved("neutral_spacing")["half_unit"]["families"].values())
        self.assertEqual(total,58)
        gap = self.report["gap"]
        self.assertEqual(gap["excluded_inclusive"],[163388,164835])
        self.assertEqual(gap["target"],163536)
        self.assertEqual(gap["reachable_edges"],saved("eta_114")["spin"]["neutral_m_gap"])
        # Explicit witnesses for both attainable endpoints under weak bounds.
        self.assertEqual((27*28//2)**2+sum(i*i for i in range(39))+sum(range(54))+53,163387)
        self.assertEqual(sum(i**3 for i in range(29)),164836)

    def test_sector_resets_and_eta_grid(self):
        r = saved("eta_107a")["profiles"]["printed_inverses"]["cases"]
        self.assertEqual([v["N"] for v in r],[9,36,130,307,317])
        for v in r:
            x,y = v["selected"],v["reset"]["after"]
            self.assertEqual(y["m"],x["m"]+1)
            self.assertGreater(F(y["residual_108"][0]),F(x["residual_108"][1]))
        self.assertEqual(len(saved("meson_stars")["pairs"]),9)
        self.assertEqual(sum(r["points"] for r in self.report["eta"].values()),14919)
        self.assertEqual(self.report["eta"]["printed_inverses"]["positive_triples"],284)

    def test_eta_prime_and_early_rounding(self):
        result = saved("eta_prime")
        for edition in result["editions"].values():
            p = edition["profiles"]
            for name in ("printed","table_N3"):
                r = next(v for v in p[name]["checks"] if v["N"]==144)
                self.assertEqual(F(r["K_B"]),28)
            a = F(p["formula"]["parameters"]["alpha_plus"])
            v = chain.load("early_foundations")["rounding"]
            early = next(t for t in v if t["quantity"]=="mass_alpha_plus")
            self.assertLess(abs(a-F(early["final_only"])),F("5e-9"))
        self.assertFalse(result["step_half"]["overlap"])

    def test_order_and_lifetime_recounts(self):
        self.assertEqual(self.report["order"]["matches"],["OMEGA_-","XI_0"])
        self.assertEqual(len(self.report["order"]["rows"]),21)
        self.assertEqual(self.report["lifetimes"],{"rows":18,"within_three":{"0.75":17,"1.0":16}})

    def test_no_new_masses_hidden_in_181_rows(self):
        t = self.report["lineage"]
        self.assertEqual(t["charges_changed"],61)
        self.assertEqual(t["counts"],dict(rows=181,tuples=335,tuples_9=102,found=150,found_9=79,
                                          limit=22,limit_9=11,eta_reassigned=3))
        self.assertEqual({r["name"] for r in t["records"] if r["eta_reassigned"]},
                         {"ω(783)","Φ(1019)","ω(1675)"})
        self.assertFalse(chain.overlap([0,1,True],[1,2,True]))

    def test_delta_versions_remain_separate(self):
        old = chain.load("slope_intervals")["groups"]["DELTA_++"]
        new = saved("eta_product")["manuscripts"]["series"]
        changed = [a["order"] for a,b in zip(old,new,strict=True) if a["target_MeV"]!=b["target_MeV"]]
        self.assertEqual(changed,[134,137])
        self.assertEqual(chain.load("delta_slope")["hits_if_tenth"]["typescripts"],[44,71])
        self.assertEqual(self.runs["filtered"]["orders"],[44,48,124,211])
        self.assertTrue(self.runs["filtered"]["median_inside"])
        self.assertEqual([r["N"] for r in self.runs["delta"] if not r["failed"] and not r["hit"]],[302])
        self.assertEqual(sum(r["hit"] for r in self.runs["delta"]),11)

    def test_two_counts_and_two_coefficient_choices(self):
        for key in ["fixed","forward"]:
            for a,b in zip(self.cases["fraction_"+key],self.cases["printed_"+key],strict=True):
                for col in ("hit","failed","x"):
                    self.assertEqual(a[col],b[col])
                self.assertLess(abs(F(a["error_eV"]["previous"])-F(b["error_eV"]["previous"])),F("1.37"))
        for k,r in self.runs["totals"].items():
            for case in ("previous","filtered"):
                self.assertEqual(r[case],dict(window=21,with_9=14) if k.endswith("fixed")
                                 else dict(window=6,with_9=5))

    def test_no_stored_alternative_rescues_eight_rows(self):
        candidates = {(r["family"],r["N"]):r["candidates"] for r in self.report["lineage"]["records"]}
        failed = [r for r in self.cases["fraction_fixed"] if r["failed"]]
        self.assertEqual(len(failed),8)
        for r in failed:
            options = candidates[r["family"],r["N"]]
            self.assertTrue(options and all(item["failed"] for item in options))
        witness = next(r for r in failed if r["family"]=="KAPPA_0" and r["N"]==98)
        self.assertEqual(witness["failed"],["9b"])
        self.assertEqual(witness["x"],[26,44,26,1])
        self.assertGreater(sum(i*i for i in range(45)),26**3)

    def test_inclusive_half_step_and_bad_inputs(self):
        r = dict(target=F(1),per_step=F(1),dk=F(1,2))
        self.assertTrue(chain.fits(r,F(1)+F(1,20000)))
        self.assertFalse(chain.fits(r,F(1)+F(1,19999)))
        with self.assertRaises(ValueError):
            chain.Inputs().failed("eta",[1,0,1,-1])
        with self.assertRaises(ValueError):
            chain.scale([dict(r,N=1),dict(r,N=2,target=F(2))])

    def test_exact_exhaustion_and_uniqueness(self):
        rows = self.runs["exhaustive"]
        self.assertEqual(len(rows),22)
        self.assertEqual(sum(bool(t["matches"]) for t in rows),14)
        for t,r in zip(rows,self.cases["fraction_fixed"],strict=True):
            self.assertEqual((t["family"],t["N"]),(r["family"],r["N"]))
            self.assertEqual(t["matches"], [] if r["failed"] else [r["x"]])

    def test_98_no_solution_by_integer_mass_sums(self):
        # Independent neutral calculation. A single integer m lies in the
        # print box. K_B=25 forces d=w-25 and hence G3+d = w(w+3)/2-25.
        scale = F(self.runs["previous"]["median_keV"])/1000
        n5 = F("1.15773470")
        lo,hi = [F(x)/scale+n5/4 for x in ("1420.22125","1420.22135")]
        self.assertEqual((math.ceil(lo),math.floor(hi)),(152923,152923))
        matches = []
        # G1(28) alone is too large. For u<=27, G2(39)>27^3.
        self.assertGreater((28*29//2)**2,152923)
        self.assertGreater(sum(j*j for j in range(40)),27**3)
        for u in range(28):
            for v in range(39):
                g2 = sum(j*j for j in range(v+1))
                if g2 > u**3:
                    continue
                rest = 152923-(u*(u+1)//2)**2-g2+25
                if rest <= 0:
                    continue
                root = math.isqrt(8*rest+9)
                if root**2 != 8*rest+9:
                    continue
                w = (root-3)//2
                if w>=25 and w*(w+1)//2<=v*v:
                    matches.append((u,v,w,w-25))
        self.assertEqual(matches,[])
