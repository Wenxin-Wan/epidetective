# Brief D4: what protects workers, per job

Read first: `research/workplace/BRIEF-RESEARCH.md` (rules, network), `research/workplace/schemas.md`
(format "D4", one file per job), `research/workplace/panel/round1/decisions.md` (decisions 4, 5,
13, 14: tasks are the unit; employer duties first; masks note; questions framing; no brands).

For each job in your batch, read its D3 file `research/workplace/d3-links/<job-id>.json` (tasks
with ids, links, products) and write `research/workplace/d4-controls/<job-id>.json`:
- `top3`: the three measures that matter most in this job, employer duties first, each with
  its hierarchy level and a source.
- `items`: one per task (preferred) or per agent where the measure is agent-wide, with the
  hierarchy of controls: eliminate/substitute, engineering (extraction at source, wet
  methods, enclosure, ventilation), administrative (change how the work is done, rotation,
  cleaning, hygiene, training, exposure monitoring, health surveillance), PPE last (with the
  note that respirators need the right type, fitting and training; a dust mask does not stop
  vapours). Short plain sentences, en + zh (worker register).
- `substitution_examples`: real, sourced examples (e.g. water-based paints, low-silica or
  silica-free materials, closed spray booths), never brands.
- `link_outs`: official guidance per jurisdiction where it exists: EU-OSHA (and the Roadmap on
  Carcinogens factsheets), HSE COSHH essentials (UK, as good practice), NIOSH and OSHA (US),
  China's national guidance (国家卫健委 / 职业卫生 standards), INRS (link only).
- `rights`: one plain sentence per jurisdiction on the employer's legal duty, with the legal
  reference: EU Directive 2004/37/EC (substitution where technically possible, closed system,
  exposure as low as technically possible, information and training, health surveillance);
  US OSH Act general duty clause and the relevant OSHA standard; China 职业病防治法 (employer
  duties; cite articles only if read).
- `sources`.

Write summaries in your own words; do not copy guidance text. Mark `verified` honestly.
Batch report: `research/workplace/d4-controls/summary-<batch>.md`. Do not commit.
