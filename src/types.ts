export interface Assumption {
  id: string;
  assumption: string;
  type: string;
  status: 'Established' | 'Verified' | 'Provisionally accepted' | 'Unverified' | 'Rejected';
  risk: string;
  plannedTest: string;
}

export interface Claim {
  id: string;
  claim: string;
  status: 'Source claim' | 'Verified result' | 'Hypothesis' | 'Conjecture' | 'Interpretation' | 'Speculative' | 'Rejected';
  evidence: string;
  publicationUse: string;
}

export interface RoadmapStage {
  stage: number;
  name: string;
  intuition: string;
  tasks: string[];
}

export interface SimulationParams {
  r: number;        // Distance from event horizon in Schwarzschild radii (r/r_s)
  mass: number;     // Black hole mass in solar masses (M_sun)
  omega: number;    // Field mode frequency (omega)
  squeezing: number;// Entanglement / squeezing parameter (r_sq)
  cutoff: number;   // Fock-space truncation cutoff
  time: number;     // Interaction/measurement time
  energy: number;   // Detector energy constraint / gap
}
