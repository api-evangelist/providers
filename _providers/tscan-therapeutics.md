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
- group: auth
  href: https://artifacts.apis.io/tscan-therapeutics/security/tscan-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tscan-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tscan.com
created: '2026-07-17'
description: 'TScan Therapeutics (Nasdaq: TCRX) is a clinical-stage biopharmaceutical company based in Waltham, Massachusetts developing T-cell receptor engineered T-cell (TCR-T) therapies for the treatment of patients with cancer. The company uses a high-throughput, genome-wide target-discovery platform to identify the TCRs and antigen targets that drive T-cell recognition of tumors, building a multiplexed library of TCR-T candidates (ImmunoBank) for both hematologic malignancies and solid tumors. Lead programs TSC-100 and TSC-101 target minor histocompatibility antigens to prevent disease relapse after allogeneic hematopoietic cell transplant. As a therapeutics company it exposes no public developer API surface; this profile captures its identity and probed domain-security posture for the API Evangelist network. Backed by Bessemer Venture Partners and GV.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tscan-therapeutics.png
layout: provider
modified: '2026-07-21'
name: TScan Therapeutics
nav: Providers
network: true
overview: TScan Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biopharmaceutical, Immunotherapy, and Cell Therapy.
random_paper: 39
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tscan-therapeutics/tscan-therapeutics-2026-09-02T164448.png
security:
- kind: domain-security
  name: TScan Therapeutics Domain Security
  slug: tscan-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tscan-therapeutics
tags:
- Company
- Biotechnology
- Biopharmaceutical
- Immunotherapy
- Cell Therapy
- Oncology
- TCR-T
- Clinical Stage
- Life Sciences
website: https://www.tscan.com
---
