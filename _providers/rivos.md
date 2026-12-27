---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://rivosinc.com/blog/
- group: auth
  href: https://artifacts.apis.io/rivos/security/rivos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rivos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rivosinc.com
- group: company
  title: ''
  type: Press
  url: https://www.theregister.com/2024/04/17/riscv_ai_startup_rivos_funded/
- group: company
  title: ''
  type: Press
  url: https://waldencatalyst.com/blog/rivos-raises-more-than-usd250-million-to-tap-ai-boom
- group: company
  title: ''
  type: Press
  url: https://www.startuphub.ai/ai-news/funding-round/2025/rivos-secures-up-to-500m-for-advanced-ai-chip-development
- group: company
  title: ''
  type: Press
  url: https://techstartups.com/2025/08/13/ai-chip-startup-rivos-seeks-up-to-500-million-in-funding-to-take-on-nvidia/
- group: company
  title: ''
  type: AcquisitionNews
  url: https://www.nextplatform.com/compute/2025/10/02/meta-buys-rivos-to-accelerate-compute-engine-engineering/1642477
- group: company
  title: ''
  type: AcquisitionNews
  url: https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-reportedly-buying-risc-v-ai-gpu-firm-rivos-acquisition-to-bolster-dev-team-and-possibly-replace-nvidia-internally
- group: company
  title: ''
  type: AcquisitionNews
  url: https://www.datacenterdynamics.com/en/news/meta-acquires-risc-v-chip-startup-rivos-report/
- group: other
  title: ''
  type: Analysis
  url: https://www.hpcwire.com/2025/10/08/what-metas-purchase-of-rivos-says-about-risc-v/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rivos-inc
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/rivos
- group: agent
  title: ''
  type: LlmsText
  url: https://rivosinc.com/llms.txt
created: '2026-05-23'
description: Rivos is a Santa Clara-based silicon startup founded in 2021 that designs data-center class GPUs and AI accelerators around the open RISC-V instruction set architecture, fabricated on TSMC's 3nm process. The company is also developing a CUDA-to-RISC-V translation layer to ease migration of Nvidia-based AI workloads onto its silicon. Rivos raised a 250 million dollar Series A in 2024 led by Matrix Capital Management with Walden Catalyst and Dell Capital Partners, followed by additional rounds bringing total funding above 370 million dollars at a valuation north of 2 billion dollars. In October 2025 Meta announced an agreement to acquire Rivos to bolster its in-house custom silicon program. The company has operated in near-stealth mode and currently exposes no public website content, SDKs, or APIs, so this profile is intentionally an empty apis list with external press and acquisition references.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rivos.png
layout: provider
modified: '2026-10-06'
name: Rivos
nav: Providers
network: true
overview: 'Rivos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Hardware, RISC-V, GPU, Accelerator, and Silicon.


  Rivos'' developer surface includes engineering blog and 13 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.24
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rivos/rivos-2026-06-20T193135.png
security:
- kind: domain-security
  name: Rivos Domain Security
  slug: rivos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rivos
tags:
- AI Hardware
- RISC-V
- GPU
- Accelerator
- Silicon
- Stealth
- Data Center
- Acquired
website: https://rivosinc.com
---
