import { Fragment, useState } from "react";
import {
  Download,
  ChevronDown,
  ChevronRight,
  Check,
  Copy,
  FileArchive,
  ShieldCheck,
  Layers,
} from "lucide-react";

interface FockStep {
  nmax: number;
  pH: number;
  trE: number;
  trS: number;
  delta: number | null;
  hwExact: number;
  hwMarkov: number;
}

interface T3ConfigRow {
  id: string;
  varied: "baseline" | "N" | "Lambda" | "s";
  N: number;
  Lambda: number;
  s: number;
  srcAL: number;
  srcNU: number;
  srcF: number;
  srcQCBHalf: number;
  srcPH: number;
  srcNmax: number;
  srcQuadBound: number;
  srcQuadObs: number;
  bestAL: number;
  bestMag: number;
  bestPhase: number;
  bestNU: number;
  bestF: number;
  bestQCBHalf: number;
  bestPH: number;
  bestNmax: number;
  bestQuadBound: number;
  bestQuadObs: number;
  relImpPct: number;
  absImp: number;
  status: string;
  basin: "Low-aL asymmetric" | "Mid-aL near-balanced";
  fockSrc: FockStep[];
  fockBest: FockStep[];
}

const ARCHIVE_META = {
  filename: "G_T3.zip",
  sizeBytes: 45893,
  fileCount: 9,
  sha256: "f8c71d8a87c7abd67676cbb8f7db3736f47480c6c0e58eaf10aad326bf21942f",
  targetDir: "reviews/robustness/G_gemini/t3/",
  files: [
    { name: "G_T3_REPORT.md", bytes: 28552, desc: "Protocol-compliant report (10 sections + YAML actions)" },
    { name: "G_T3_ROBUSTNESS.py", bytes: 56500, desc: "Standalone reproducible computation script" },
    { name: "G_T3_PARAMS.json", bytes: 2178, desc: "Frozen parameter manifest & verifier tolerances" },
    { name: "G_T3_RESULTS.csv", bytes: 6699, desc: "Headline 7-configuration results table (49 columns)" },
    { name: "G_T3_SCREEN_SUMMARY.csv", bytes: 2624, desc: "Refined finalists, interiority flags & wrapped 1D profiles" },
    { name: "G_T3_FOCK_CONVERGENCE.csv", bytes: 16902, desc: "Full 56-row exact-projection Fock convergence history" },
    { name: "G_T3_QUADRATURE_CHECK.csv", bytes: 2558, desc: "14-row 2x quadrature & 50-digit mpmath FvG bounds" },
    { name: "G_T3_SUMMARY.json", bytes: 15029, desc: "Machine-readable JSON summary & Step 0 controls" },
    { name: "G_T3_ENVIRONMENT.md", bytes: 2198, desc: "Runtime environment, rerun command & SHA-256 manifest" },
  ],
};

const T3_ROWS: T3ConfigRow[] = [
  {
    id: "BASE_N6_L050_s3",
    varied: "baseline",
    N: 6,
    Lambda: 0.5,
    s: 3,
    srcAL: 38.701623,
    srcNU: 0.477699,
    srcF: 0.191240,
    srcQCBHalf: 0.173550,
    srcPH: 0.10100547,
    srcNmax: 3000,
    srcQuadBound: 1.61e-7,
    srcQuadObs: 3.08e-9,
    bestAL: 4.790247,
    bestMag: 1.812871,
    bestPhase: 2.632575,
    bestNU: 0.052234,
    bestF: 0.141713,
    bestQCBHalf: 0.137153,
    bestPH: 0.07812486,
    bestNmax: 3000,
    bestQuadBound: 8.01e-8,
    bestQuadObs: 9.92e-9,
    relImpPct: 22.65,
    absImp: 0.022881,
    status: "STRICTLY_INTERIOR",
    basin: "Low-aL asymmetric",
    fockSrc: [
      { nmax: 1000, pH: 0.1010057630, trE: 0.99999921, trS: 0.99999960, delta: null, hwExact: 7.60e-4, hwMarkov: 5.52e-3 },
      { nmax: 1600, pH: 0.1010054656, trE: 1.00000000, trS: 1.00000000, delta: 2.97e-7, hwExact: 1.56e-5, hwMarkov: 1.43e-4 },
      { nmax: 2200, pH: 0.1010054655, trE: 1.00000000, trS: 1.00000000, delta: 1.34e-10, hwExact: 3.38e-7, hwMarkov: 3.62e-6 },
      { nmax: 3000, pH: 0.1010054655, trE: 1.00000000, trS: 1.00000000, delta: 6.94e-14, hwExact: 0.0, hwMarkov: 2.71e-8 },
    ],
    fockBest: [
      { nmax: 1000, pH: 0.0781250680, trE: 0.99999918, trS: 1.00000000, delta: null, hwExact: 4.75e-4, hwMarkov: 3.45e-3 },
      { nmax: 1600, pH: 0.0781248628, trE: 1.00000000, trS: 1.00000000, delta: 2.05e-7, hwExact: 1.07e-5, hwMarkov: 9.67e-5 },
      { nmax: 2200, pH: 0.0781248626, trE: 1.00000000, trS: 1.00000000, delta: 1.12e-10, hwExact: 2.77e-7, hwMarkov: 2.72e-6 },
      { nmax: 3000, pH: 0.0781248626, trE: 1.00000000, trS: 1.00000000, delta: 6.58e-14, hwExact: 4.74e-8, hwMarkov: 2.28e-8 },
    ],
  },
  {
    id: "VAR_N4_L050_s3",
    varied: "N",
    N: 4,
    Lambda: 0.5,
    s: 3,
    srcAL: 34.476525,
    srcNU: 0.648604,
    srcF: 0.190461,
    srcQCBHalf: 0.172953,
    srcPH: 0.10061839,
    srcNmax: 3000,
    srcQuadBound: 1.93e-6,
    srcQuadObs: 2.27e-7,
    bestAL: 11.487931,
    bestMag: 1.202002,
    bestPhase: 0.248099,
    bestNU: 0.213574,
    bestF: 0.140452,
    bestQCBHalf: 0.136242,
    bestPH: 0.07757390,
    bestNmax: 3000,
    bestQuadBound: 2.68e-6,
    bestQuadObs: 2.17e-7,
    relImpPct: 22.90,
    absImp: 0.023044,
    status: "STRICTLY_INTERIOR",
    basin: "Mid-aL near-balanced",
    fockSrc: [
      { nmax: 1000, pH: 0.1006191991, trE: 0.99999986, trS: 0.99999690, delta: null, hwExact: 1.07e-3, hwMarkov: 7.44e-3 },
      { nmax: 1600, pH: 0.1006183876, trE: 1.00000000, trS: 1.00000000, delta: 8.11e-7, hwExact: 3.06e-5, hwMarkov: 2.66e-4 },
      { nmax: 2200, pH: 0.1006183868, trE: 1.00000000, trS: 1.00000000, delta: 7.88e-10, hwExact: 9.63e-7, hwMarkov: 9.69e-6 },
      { nmax: 3000, pH: 0.1006183868, trE: 1.00000000, trS: 1.00000000, delta: 8.46e-13, hwExact: 4.21e-8, hwMarkov: 1.19e-7 },
    ],
    fockBest: [
      { nmax: 1000, pH: 0.0775741756, trE: 0.99999920, trS: 0.99999969, delta: null, hwExact: 7.25e-4, hwMarkov: 5.28e-3 },
      { nmax: 1600, pH: 0.0775738982, trE: 1.00000000, trS: 1.00000000, delta: 2.77e-7, hwExact: 1.48e-5, hwMarkov: 1.35e-4 },
      { nmax: 2200, pH: 0.0775738981, trE: 1.00000000, trS: 1.00000000, delta: 1.27e-10, hwExact: 3.22e-7, hwMarkov: 3.44e-6 },
      { nmax: 3000, pH: 0.0775738981, trE: 1.00000000, trS: 1.00000000, delta: 6.79e-14, hwExact: 1.29e-8, hwMarkov: 2.60e-8 },
    ],
  },
  {
    id: "VAR_N8_L050_s3",
    varied: "N",
    N: 8,
    Lambda: 0.5,
    s: 3,
    srcAL: 42.125801,
    srcNU: 0.389534,
    srcF: 0.189361,
    srcQCBHalf: 0.172264,
    srcPH: 0.10017991,
    srcNmax: 3000,
    srcQuadBound: 1.60e-7,
    srcQuadObs: 4.17e-9,
    bestAL: 5.782097,
    bestMag: 1.665212,
    bestPhase: 2.902128,
    bestNU: 0.047883,
    bestF: 0.136667,
    bestQCBHalf: 0.133321,
    bestPH: 0.07578099,
    bestNmax: 3000,
    bestQuadBound: 9.88e-8,
    bestQuadObs: 1.06e-8,
    relImpPct: 24.36,
    absImp: 0.024399,
    status: "STRICTLY_INTERIOR",
    basin: "Low-aL asymmetric",
    fockSrc: [
      { nmax: 1000, pH: 0.1001803519, trE: 0.99999835, trS: 0.99999988, delta: null, hwExact: 8.19e-4, hwMarkov: 5.84e-3 },
      { nmax: 1600, pH: 0.1001799075, trE: 1.00000000, trS: 1.00000000, delta: 4.44e-7, hwExact: 2.05e-5, hwMarkov: 1.82e-4 },
      { nmax: 2200, pH: 0.1001799072, trE: 1.00000000, trS: 1.00000000, delta: 3.44e-10, hwExact: 5.46e-7, hwMarkov: 5.90e-6 },
      { nmax: 3000, pH: 0.1001799072, trE: 1.00000000, trS: 1.00000000, delta: 2.99e-13, hwExact: 0.0, hwMarkov: 6.27e-8 },
    ],
    fockBest: [
      { nmax: 1000, pH: 0.0757812893, trE: 0.99999879, trS: 1.00000000, delta: null, hwExact: 5.76e-4, hwMarkov: 4.12e-3 },
      { nmax: 1600, pH: 0.0757809868, trE: 1.00000000, trS: 1.00000000, delta: 3.02e-7, hwExact: 1.45e-5, hwMarkov: 1.29e-4 },
      { nmax: 2200, pH: 0.0757809866, trE: 1.00000000, trS: 1.00000000, delta: 2.07e-10, hwExact: 3.91e-7, hwMarkov: 4.07e-6 },
      { nmax: 3000, pH: 0.0757809866, trE: 1.00000000, trS: 1.00000000, delta: 1.52e-13, hwExact: 2.58e-8, hwMarkov: 3.96e-8 },
    ],
  },
  {
    id: "VAR_N6_L025_s3",
    varied: "Lambda",
    N: 6,
    Lambda: 0.25,
    s: 3,
    srcAL: 30.607837,
    srcNU: 0.752542,
    srcF: 0.226181,
    srcQCBHalf: 0.196988,
    srcPH: 0.11631410,
    srcNmax: 3000,
    srcQuadBound: 1.92e-7,
    srcQuadObs: 5.71e-10,
    bestAL: 4.255064,
    bestMag: 1.933211,
    bestPhase: 2.835334,
    bestNU: 0.107378,
    bestF: 0.144725,
    bestQCBHalf: 0.139457,
    bestPH: 0.07954275,
    bestNmax: 3000,
    bestQuadBound: 1.56e-7,
    bestQuadObs: 9.94e-9,
    relImpPct: 31.61,
    absImp: 0.036771,
    status: "STRICTLY_INTERIOR",
    basin: "Low-aL asymmetric",
    fockSrc: [
      { nmax: 1000, pH: 0.1163144873, trE: 0.99999919, trS: 0.99999926, delta: null, hwExact: 8.78e-4, hwMarkov: 6.32e-3 },
      { nmax: 1600, pH: 0.1163141012, trE: 1.00000000, trS: 1.00000000, delta: 3.86e-7, hwExact: 1.92e-5, hwMarkov: 1.74e-4 },
      { nmax: 2200, pH: 0.1163141010, trE: 1.00000000, trS: 1.00000000, delta: 1.85e-10, hwExact: 4.36e-7, hwMarkov: 4.62e-6 },
      { nmax: 3000, pH: 0.1163141010, trE: 1.00000000, trS: 1.00000000, delta: 9.70e-14, hwExact: 2.36e-8, hwMarkov: 3.58e-8 },
    ],
    fockBest: [
      { nmax: 1000, pH: 0.0795428418, trE: 0.99999964, trS: 0.99999999, delta: null, hwExact: 3.38e-4, hwMarkov: 2.55e-3 },
      { nmax: 1600, pH: 0.0795427494, trE: 1.00000000, trS: 1.00000000, delta: 9.24e-8, hwExact: 5.75e-6, hwMarkov: 5.39e-5 },
      { nmax: 2200, pH: 0.0795427494, trE: 1.00000000, trS: 1.00000000, delta: 3.12e-11, hwExact: 1.13e-7, hwMarkov: 1.18e-6 },
      { nmax: 3000, pH: 0.0795427494, trE: 1.00000000, trS: 1.00000000, delta: 1.15e-14, hwExact: 0.0, hwMarkov: 7.17e-9 },
    ],
  },
  {
    id: "VAR_N6_L100_s3",
    varied: "Lambda",
    N: 6,
    Lambda: 1.0,
    s: 3,
    srcAL: 49.745017,
    srcNU: 0.305493,
    srcF: 0.165353,
    srcQCBHalf: 0.155096,
    srcPH: 0.08928263,
    srcNmax: 3000,
    srcQuadBound: 1.31e-7,
    srcQuadObs: 5.43e-9,
    bestAL: 18.551055,
    bestMag: 1.147989,
    bestPhase: 0.139676,
    bestNU: 0.107310,
    bestF: 0.133397,
    bestQCBHalf: 0.130821,
    bestPH: 0.07425942,
    bestNmax: 3000,
    bestQuadBound: 1.06e-7,
    bestQuadObs: 9.32e-9,
    relImpPct: 16.83,
    absImp: 0.015023,
    status: "STRICTLY_INTERIOR",
    basin: "Mid-aL near-balanced",
    fockSrc: [
      { nmax: 1000, pH: 0.0892828966, trE: 0.99999915, trS: 0.99999979, delta: null, hwExact: 6.90e-4, hwMarkov: 5.04e-3 },
      { nmax: 1600, pH: 0.0892826318, trE: 1.00000000, trS: 1.00000000, delta: 2.65e-7, hwExact: 1.41e-5, hwMarkov: 1.29e-4 },
      { nmax: 2200, pH: 0.0892826316, trE: 1.00000000, trS: 1.00000000, delta: 1.28e-10, hwExact: 3.07e-7, hwMarkov: 3.32e-6 },
      { nmax: 3000, pH: 0.0892826316, trE: 1.00000000, trS: 1.00000000, delta: 7.29e-14, hwExact: 0.0, hwMarkov: 2.60e-8 },
    ],
    fockBest: [
      { nmax: 1000, pH: 0.0742599042, trE: 0.99999810, trS: 0.99999996, delta: null, hwExact: 7.88e-4, hwMarkov: 5.58e-3 },
      { nmax: 1600, pH: 0.0742594208, trE: 1.00000000, trS: 1.00000000, delta: 4.83e-7, hwExact: 2.13e-5, hwMarkov: 1.88e-4 },
      { nmax: 2200, pH: 0.0742594204, trE: 1.00000000, trS: 1.00000000, delta: 4.22e-10, hwExact: 6.33e-7, hwMarkov: 6.56e-6 },
      { nmax: 3000, pH: 0.0742594204, trE: 1.00000000, trS: 1.00000000, delta: 4.02e-13, hwExact: 0.0, hwMarkov: 7.52e-8 },
    ],
  },
  {
    id: "VAR_N6_L050_s2",
    varied: "s",
    N: 6,
    Lambda: 0.5,
    s: 2,
    srcAL: 22.482583,
    srcNU: 0.274922,
    srcF: 0.419286,
    srcQCBHalf: 0.301418,
    srcPH: 0.19164614,
    srcNmax: 800,
    srcQuadBound: 1.27e-7,
    srcQuadObs: 1.15e-8,
    bestAL: 4.741507,
    bestMag: 1.800837,
    bestPhase: 2.666955,
    bestNU: 0.051444,
    bestF: 0.373402,
    bestQCBHalf: 0.277239,
    bestPH: 0.17247376,
    bestNmax: 800,
    bestQuadBound: 8.32e-8,
    bestQuadObs: 1.89e-8,
    relImpPct: 10.00,
    absImp: 0.019172,
    status: "STRICTLY_INTERIOR",
    basin: "Low-aL asymmetric",
    fockSrc: [
      { nmax: 150, pH: 0.1916463070, trE: 0.99999940, trS: 0.99999993, delta: null, hwExact: 5.16e-4, hwMarkov: 3.76e-3 },
      { nmax: 300, pH: 0.1916461395, trE: 1.00000000, trS: 1.00000000, delta: 1.67e-7, hwExact: 7.29e-7, hwMarkov: 7.37e-6 },
      { nmax: 500, pH: 0.1916461395, trE: 1.00000000, trS: 1.00000000, delta: 4.52e-13, hwExact: 7.45e-9, hwMarkov: 2.00e-9 },
      { nmax: 800, pH: 0.1916461395, trE: 1.00000000, trS: 1.00000000, delta: 0.0, hwExact: 1.05e-8, hwMarkov: 9.17e-15 },
    ],
    fockBest: [
      { nmax: 150, pH: 0.1724738247, trE: 0.99999972, trS: 1.00000000, delta: null, hwExact: 2.74e-4, hwMarkov: 2.03e-3 },
      { nmax: 300, pH: 0.1724737551, trE: 1.00000000, trS: 1.00000000, delta: 6.96e-8, hwExact: 3.15e-7, hwMarkov: 3.25e-6 },
      { nmax: 500, pH: 0.1724737551, trE: 1.00000000, trS: 1.00000000, delta: 9.93e-14, hwExact: 0.0, hwMarkov: 5.82e-10 },
      { nmax: 800, pH: 0.1724737551, trE: 1.00000000, trS: 1.00000000, delta: 0.0, hwExact: 0.0, hwMarkov: 1.30e-15 },
    ],
  },
  {
    id: "VAR_N6_L050_s4",
    varied: "s",
    N: 6,
    Lambda: 0.5,
    s: 4,
    srcAL: 71.897074,
    srcNU: 0.882656,
    srcF: 0.089593,
    srcQCBHalf: 0.094933,
    srcPH: 0.05284312,
    srcNmax: 10000,
    srcQuadBound: 2.02e-7,
    srcQuadObs: 2.58e-9,
    bestAL: 4.800022,
    bestMag: 1.813358,
    bestPhase: 2.625376,
    bestNU: 0.052378,
    bestF: 0.052343,
    bestQCBHalf: 0.060335,
    bestPH: 0.03292122,
    bestNmax: 10000,
    bestQuadBound: 9.62e-8,
    bestQuadObs: 3.94e-9,
    relImpPct: 37.70,
    absImp: 0.019922,
    status: "STRICTLY_INTERIOR",
    basin: "Low-aL asymmetric",
    fockSrc: [
      { nmax: 4000, pH: 0.0529775041, trE: 0.99979488, trS: 0.99966757, delta: null, hwExact: 1.63e-2, hwMarkov: 8.75e-2 },
      { nmax: 6000, pH: 0.0528467660, trE: 0.99999456, trS: 0.99999084, delta: 1.31e-4, hwExact: 2.68e-3, hwMarkov: 1.76e-2 },
      { nmax: 8000, pH: 0.0528432190, trE: 0.99999985, trS: 0.99999973, delta: 3.55e-6, hwExact: 4.53e-4, hwMarkov: 3.43e-3 },
      { nmax: 10000, pH: 0.0528431173, trE: 1.00000000, trS: 0.99999999, delta: 1.02e-7, hwExact: 7.79e-5, hwMarkov: 6.58e-4 },
    ],
    fockBest: [
      { nmax: 4000, pH: 0.0329951174, trE: 0.99971909, trS: 0.99998526, delta: null, hwExact: 1.03e-2, hwMarkov: 5.68e-2 },
      { nmax: 6000, pH: 0.0329233940, trE: 0.99999135, trS: 0.99999993, delta: 7.17e-5, hwExact: 1.61e-3, hwMarkov: 1.06e-2 },
      { nmax: 8000, pH: 0.0329212837, trE: 0.99999972, trS: 1.00000000, delta: 2.11e-6, hwExact: 2.74e-4, hwMarkov: 2.07e-3 },
      { nmax: 10000, pH: 0.0329212160, trE: 0.99999999, trS: 1.00000000, delta: 6.77e-8, hwExact: 4.90e-5, hwMarkov: 4.11e-4 },
    ],
  },
];

function fmtExp(v: number | null): string {
  if (v === null) return "—";
  if (v === 0) return "0.00e+0";
  return v.toExponential(2);
}

export default function T3RobustnessView() {
  const [filter, setFilter] = useState<"all" | "N" | "Lambda" | "s">("all");
  const [expandedId, setExpandedId] = useState<string | null>("BASE_N6_L050_s3");
  const [copiedSha, setCopiedSha] = useState(false);

  const visibleRows = T3_ROWS.filter(
    (r) => filter === "all" || r.varied === "baseline" || r.varied === filter
  );

  const handleCopySha = () => {
    navigator.clipboard?.writeText(ARCHIVE_META.sha256);
    setCopiedSha(true);
    setTimeout(() => setCopiedSha(false), 1800);
  };

  return (
    <div className="flex flex-col gap-6">
      {/* Header & Archive Download Banner */}
      <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-6 flex flex-col lg:flex-row lg:items-center justify-between gap-5">
        <div className="flex flex-col gap-2 max-w-2xl">
          <div className="flex items-center gap-2 text-xs font-mono text-cyan-400">
            <FileArchive className="h-4 w-4" />
            <span>TASK T3 · REVIEWER G (PRODUCER) · GOOGLE GEMINI · 2026-12-17</span>
          </div>
          <h2 className="text-xl font-bold text-white tracking-tight">
            Robustness in (N, Λ, s) — Two-Sector Helstrom Discrimination
          </h2>
          <p className="text-xs text-slate-400 leading-relaxed">
            Independent exact-projection Fock &amp; periodic wrapped-phase screen across all 7 configurations
            specified in <span className="font-mono text-slate-300">reviews/TASK_BOARD.md</span>.
            All winning points are designated strictly as <span className="text-slate-200">best screened candidates</span> within{" "}
            <span className="font-mono text-slate-300">[2, 60] × [0.5, 2.6] × [-π, π)</span>.
          </p>
        </div>

        <div className="flex flex-col items-stretch sm:items-end gap-2.5 shrink-0">
          <a
            id="download-g-t3-zip"
            href="/G_T3.zip"
            download="G_T3.zip"
            className="inline-flex items-center justify-center gap-2.5 px-5 py-3 rounded-lg bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-semibold text-sm transition-colors shadow-lg shadow-cyan-950/50"
          >
            <Download className="h-4 w-4" />
            Download G_T3.zip (44.8 KB)
          </a>
          <div className="flex items-center gap-2 text-[11px] font-mono text-slate-400">
            <span>SHA-256: {ARCHIVE_META.sha256.slice(0, 14)}…{ARCHIVE_META.sha256.slice(-8)}</span>
            <button
              type="button"
              onClick={handleCopySha}
              className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 transition-colors cursor-pointer"
              title="Copy full SHA-256 checksum"
            >
              {copiedSha ? <Check className="h-3 w-3 text-emerald-400" /> : <Copy className="h-3 w-3" />}
              {copiedSha ? "Copied" : "Copy"}
            </button>
          </div>
        </div>
      </div>

      {/* Three Key Findings Strip */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="bg-slate-900/40 border border-slate-800/80 rounded-xl p-4">
          <div className="text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1">
            Relative p_H Improvement
          </div>
          <div className="text-2xl font-mono font-bold text-cyan-300">10.00% – 37.70%</div>
          <p className="text-xs text-slate-400 mt-1">
            Persists across all 7 (N, Λ, s) configurations; baseline = 22.65%, peaking at 37.70% (s = 4) and 31.61% (Λ = 0.25).
          </p>
        </div>

        <div className="bg-slate-900/40 border border-slate-800/80 rounded-xl p-4">
          <div className="text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1">
            Baseline Control Verification
          </div>
          <div className="text-2xl font-mono font-bold text-emerald-300">Δp_H ≤ 2.9×10⁻⁹</div>
          <p className="text-xs text-slate-400 mt-1">
            Reproduces O2b2 SRC (0.10100547) and L1 (0.07812501); Bargmann vs padded expm agrees to 3.4×10⁻¹⁵.
          </p>
        </div>

        <div className="bg-slate-900/40 border border-slate-800/80 rounded-xl p-4">
          <div className="text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1">
            Domain Interiority &amp; Basins
          </div>
          <div className="text-2xl font-mono font-bold text-white">7 / 7 Strictly Interior</div>
          <p className="text-xs text-slate-400 mt-1">
            Zero box-edge hits. Low-aL asymmetric basin wins 5/7 configs; mid-aL near-balanced basin wins at N = 4 and Λ = 1.0.
          </p>
        </div>
      </div>

      {/* Main 7-Configuration Interactive Table */}
      <div className="bg-slate-900/40 border border-slate-800 rounded-xl overflow-hidden">
        <div className="px-5 py-4 border-b border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <h3 className="text-sm font-semibold text-white flex items-center gap-2">
              <Layers className="h-4 w-4 text-cyan-400" />
              Seven-Configuration Direct Truncated-Fock Results
            </h3>
            <p className="text-xs text-slate-400 mt-0.5">
              Click any configuration row to inspect its 4-step Fock convergence sequence and 2× quadrature shift diagnostics.
            </p>
          </div>
          <div className="flex items-center gap-1.5">
            {(["all", "N", "Lambda", "s"] as const).map((key) => (
              <button
                key={key}
                type="button"
                onClick={() => setFilter(key)}
                className={`px-2.5 py-1 rounded text-xs font-medium transition-colors cursor-pointer ${
                  filter === key
                    ? "bg-cyan-950 text-cyan-300 border border-cyan-800/70"
                    : "text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 border border-transparent"
                }`}
              >
                {key === "all" ? "All (7)" : key === "Lambda" ? "Λ Sweep" : `${key} Sweep`}
              </button>
            ))}
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-xs">
            <thead>
              <tr className="border-b border-slate-800 bg-slate-950/60 text-slate-400 font-semibold">
                <th className="py-3 px-4">Config (N, Λ, s)</th>
                <th className="py-3 px-3">Source aL</th>
                <th className="py-3 px-3">p_H (Source)</th>
                <th className="py-3 px-3">Best Screened (aL, mag, phase)</th>
                <th className="py-3 px-3">p_H (Best)</th>
                <th className="py-3 px-3">Improvement</th>
                <th className="py-3 px-3">Basin &amp; Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/70">
              {visibleRows.map((row) => {
                const isOpen = expandedId === row.id;
                return (
                  <Fragment key={row.id}>
                    <tr
                      onClick={() => setExpandedId(isOpen ? null : row.id)}
                      className={`cursor-pointer transition-colors ${
                        isOpen ? "bg-slate-800/50" : "hover:bg-slate-800/30"
                      }`}
                    >
                      <td className="py-3 px-4 font-mono">
                        <div className="flex items-center gap-2">
                          {isOpen ? (
                            <ChevronDown className="h-3.5 w-3.5 text-cyan-400 shrink-0" />
                          ) : (
                            <ChevronRight className="h-3.5 w-3.5 text-slate-500 shrink-0" />
                          )}
                          <div>
                            <div className="text-white font-semibold">{row.id}</div>
                            <div className="text-[11px] text-slate-400">
                              N={row.N}, Λ={row.Lambda}, s={row.s}
                            </div>
                          </div>
                        </div>
                      </td>
                      <td className="py-3 px-3 font-mono text-slate-300">{row.srcAL.toFixed(3)}</td>
                      <td className="py-3 px-3 font-mono text-slate-200">{row.srcPH.toFixed(6)}</td>
                      <td className="py-3 px-3 font-mono text-cyan-200">
                        ({row.bestAL.toFixed(3)}, {row.bestMag.toFixed(3)}, {row.bestPhase >= 0 ? "+" : ""}
                        {row.bestPhase.toFixed(3)})
                      </td>
                      <td className="py-3 px-3 font-mono font-semibold text-white">
                        {row.bestPH.toFixed(6)}
                      </td>
                      <td className="py-3 px-3 font-mono font-bold text-emerald-400">
                        {row.relImpPct.toFixed(2)}%
                      </td>
                      <td className="py-3 px-3">
                        <div className="text-slate-200 font-medium">{row.basin}</div>
                        <div className="text-[10px] font-mono text-emerald-400/90">{row.status}</div>
                      </td>
                    </tr>

                    {isOpen && (
                      <tr key={`${row.id}-diag`} className="bg-slate-950/70">
                        <td colSpan={7} className="p-4">
                          <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
                            {/* Source Fock Convergence */}
                            <div className="border border-slate-800 rounded-lg p-3.5 bg-slate-900/40">
                              <div className="flex items-center justify-between mb-2">
                                <span className="text-xs font-semibold text-slate-200">
                                  Source Working Point (n_U = {row.srcNU.toFixed(4)}, F = {row.srcF.toFixed(6)}, QCB/2 = {row.srcQCBHalf.toFixed(6)})
                                </span>
                              </div>
                              <table className="w-full text-[11px] font-mono text-slate-300">
                                <thead>
                                  <tr className="text-slate-500 border-b border-slate-800">
                                    <th className="py-1 text-left">n_max</th>
                                    <th className="py-1 text-left">p_H</th>
                                    <th className="py-1 text-left">|Δp_H|</th>
                                    <th className="py-1 text-left">Tr(E, S)</th>
                                    <th className="py-1 text-left">Markov HW</th>
                                  </tr>
                                </thead>
                                <tbody>
                                  {row.fockSrc.map((st) => (
                                    <tr key={st.nmax} className="border-b border-slate-900/80">
                                      <td className="py-1">{st.nmax}</td>
                                      <td className="py-1 text-white">{st.pH.toFixed(8)}</td>
                                      <td className="py-1 text-cyan-300">{fmtExp(st.delta)}</td>
                                      <td className="py-1">{st.trE.toFixed(8)}, {st.trS.toFixed(8)}</td>
                                      <td className="py-1 text-slate-400">{fmtExp(st.hwMarkov)}</td>
                                    </tr>
                                  ))}
                                </tbody>
                              </table>
                              <div className="mt-2 pt-2 border-t border-slate-800 text-[11px] font-mono text-slate-400">
                                2× Quadrature check: obs |Δp_H| = {fmtExp(row.srcQuadObs)} (50-digit FvG bound ≤ {fmtExp(row.srcQuadBound)})
                              </div>
                            </div>

                            {/* Best Screened Candidate Fock Convergence */}
                            <div className="border border-slate-800 rounded-lg p-3.5 bg-slate-900/40">
                              <div className="flex items-center justify-between mb-2">
                                <span className="text-xs font-semibold text-cyan-300">
                                  Best Screened Candidate (n_U = {row.bestNU.toFixed(4)}, F = {row.bestF.toFixed(6)}, QCB/2 = {row.bestQCBHalf.toFixed(6)})
                                </span>
                              </div>
                              <table className="w-full text-[11px] font-mono text-slate-300">
                                <thead>
                                  <tr className="text-slate-500 border-b border-slate-800">
                                    <th className="py-1 text-left">n_max</th>
                                    <th className="py-1 text-left">p_H</th>
                                    <th className="py-1 text-left">|Δp_H|</th>
                                    <th className="py-1 text-left">Tr(E, S)</th>
                                    <th className="py-1 text-left">Markov HW</th>
                                  </tr>
                                </thead>
                                <tbody>
                                  {row.fockBest.map((st) => (
                                    <tr key={st.nmax} className="border-b border-slate-900/80">
                                      <td className="py-1">{st.nmax}</td>
                                      <td className="py-1 text-white">{st.pH.toFixed(8)}</td>
                                      <td className="py-1 text-cyan-300">{fmtExp(st.delta)}</td>
                                      <td className="py-1">{st.trE.toFixed(8)}, {st.trS.toFixed(8)}</td>
                                      <td className="py-1 text-slate-400">{fmtExp(st.hwMarkov)}</td>
                                    </tr>
                                  ))}
                                </tbody>
                              </table>
                              <div className="mt-2 pt-2 border-t border-slate-800 text-[11px] font-mono text-slate-400">
                                2× Quadrature check: obs |Δp_H| = {fmtExp(row.bestQuadObs)} (50-digit FvG bound ≤ {fmtExp(row.bestQuadBound)})
                              </div>
                            </div>
                          </div>
                        </td>
                      </tr>
                    )}
                  </Fragment>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>

      {/* Archive Contents Manifest */}
      <div className="bg-slate-900/40 border border-slate-800 rounded-xl p-5">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-3">
          <h3 className="text-sm font-semibold text-white flex items-center gap-2">
            <ShieldCheck className="h-4 w-4 text-emerald-400" />
            Contents of G_T3.zip ({ARCHIVE_META.fileCount} files in {ARCHIVE_META.targetDir})
          </h3>
          <span className="text-[11px] font-mono text-slate-400">
            Ready for Reviewer K verification · unpack at repository root
          </span>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-2.5">
          {ARCHIVE_META.files.map((f) => (
            <div
              key={f.name}
              className="border border-slate-800/80 bg-slate-950/60 rounded-lg px-3 py-2.5 flex flex-col gap-0.5"
            >
              <div className="flex items-center justify-between gap-2">
                <span className="text-xs font-mono text-cyan-300 truncate">{f.name}</span>
                <span className="text-[10px] font-mono text-slate-500 shrink-0">
                  {(f.bytes / 1024).toFixed(1)} KB
                </span>
              </div>
              <p className="text-[11px] text-slate-400 leading-snug">{f.desc}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
