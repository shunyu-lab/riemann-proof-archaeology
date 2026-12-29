import pathlib, re, hashlib, json

ROOT = pathlib.Path(__file__).resolve().parents[1]
MS = ROOT / "manuscript"
OUT = MS / "riemann_proof_archaeology_full_draft.md"

parts = [
    ("# 第一部分　导论与证明总览", [
        "part_i/chapter_00_preface.md",
        "part_i/chapter_01_problem_and_results.md",
        "part_i/chapter_02_architecture.md",
    ]),
    ("# 第二部分　解析预备", [
        "part_ii/chapter_03_analytic_conventions.md",
        "part_ii/chapter_04_mellin_laplace_windows.md",
        "part_ii/chapter_05_landau_preliminaries.md",
    ]),
    ("# 第三部分　自守—Galois 输入与文献接口", [
        "part_iii/chapter_06_automorphic_galois.md",
        "part_iii/chapter_07_theta_literature.md",
        "part_iii/chapter_08_vwin_hostexw.md",
        "part_iii/chapter_09_zero_free_all.md",
    ]),
    ("# 第四部分　窗口账单与 core_gm", [
        "part_iv/chapter_10_eAtH.md",
        "part_iv/chapter_11_core_at_h.md",
        "part_iv/chapter_12_size_estimate.md",
        "part_iv/chapter_13_core_gm.md",
    ]),
    ("# 第五部分　极点排除", [
        "part_v/chapter_14_pole_data_construction.md",
        "part_v/chapter_15_window_hyp_u.md",
        "part_v/chapter_16_landau_pole_exclusion.md",
        "part_v/chapter_17_zero_free_interface.md",
    ]),
    ("# 第六部分　Dirichlet 特征的推广", [
        "part_vi/chapter_18_euler_factors.md",
        "part_vi/chapter_19_every_character.md",
    ]),
    ("# 第七部分　临界带与最终论证", [
        "part_vii/chapter_20_functional_equation.md",
        "part_vii/chapter_21_final_theorem.md",
    ]),
]

appendices = [
    "appendices/appendix_a_parameters.md",
    "appendices/appendix_b_estimates.md",
    "appendices/appendix_c_external.md",
    "appendices/appendix_d_source_map.md",
    "appendices/appendix_e_verification.md",
    "appendices/appendix_f_glossary.md",
]

def read(rel):
    p = MS / rel
    text = p.read_text(encoding="utf-8")
    text = text.replace("\r\n", "\n").strip("\n")
    if not text:
        raise SystemExit(f"empty: {p}")
    return text

blocks = [read("front_matter.md")]
chapter_count = 0
for heading, files in parts:
    blocks.append(heading)
    for rel in files:
        text = read(rel)
        if not re.match(r"# 第 [0-9]+ 章", text):
            raise SystemExit(f"bad chapter heading: {rel}: {text.splitlines()[0]}")
        chapter_count += 1
        blocks.append(text)
blocks.append("# 附录")
appendix_count = 0
for rel in appendices:
    text = read(rel)
    if not re.match(r"# 附录 [A-F]", text):
        raise SystemExit(f"bad appendix heading: {rel}: {text.splitlines()[0]}")
    appendix_count += 1
    blocks.append(text)

full = "\n\n".join(blocks) + "\n"
OUT.write_text(full, encoding="utf-8", newline="\n")
data = full.encode("utf-8")
print(json.dumps({
    "path": str(OUT),
    "chapters": chapter_count,
    "appendices": appendix_count,
    "chars": len(full),
    "bytes": len(data),
    "sha256": hashlib.sha256(data).hexdigest(),
    "lines": full.count("\n"),
}, ensure_ascii=False, indent=2))
