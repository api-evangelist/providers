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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cellcentric-com/well-known/cellcentric-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cellcentric-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cellcentric-com/hosts/cellcentric-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellcentric-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cellcentric-com/vendors/cellcentric-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cellcentric-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.cellcentric.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.cellcentric.com/team/
- group: auth
  href: https://artifacts.apis.io/cellcentric-com/security/cellcentric-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellcentric-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cellcentric.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://cellcentric.com
  reason: no-developer-program
  state: none
created: '2026-12-12'
description: CellCentric is a biotechnology company focused on developing inobrodib, an oral, first‑in‑class small‑molecule inhibitor of the p300/CBP epigenetic target. The company aims to treat multiple myeloma and other cancers, leveraging novel mechanisms to address complex disease pathways. Their platform integrates advanced drug discovery with clinical development to bring innovative therapies to patients.
layout: provider
modified: '2026-12-12'
name: CellCentric
nav: Providers
network: true
overview: CellCentric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Oncology, Drug Discovery, Small Molecule, and Clinical Development.
random_paper: 4
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.98
      facet: regulatory
      mean: 12.1
      score: 5.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CellCentric Domain Security
  slug: cellcentric-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cellcentric-com
tags:
- Biotechnology
- Oncology
- Drug Discovery
- Small Molecule
- Clinical Development
website: https://cellcentric.com
---
