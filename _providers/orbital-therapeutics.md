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
  href: https://artifacts.apis.io/orbital-therapeutics/security/orbital-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbital-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orbitaltx.com/
- group: operate
  title: BMS to Acquire Orbital Therapeutics
  type: PressRelease
  url: https://news.bms.com/news/details/2025/Bristol-Myers-Squibb-Strengthens-and-Diversifies-Cell-Therapy-Portfolio-with-Acquisition-of-Orbital-Therapeutics/default.aspx
created: '2026-07-17'
description: Orbital Therapeutics was a Cambridge, Massachusetts biotechnology company developing next-generation RNA medicines, combining circular and linear RNA, targeted delivery, and AI-guided design across immunomodulation, in vivo CAR-T cell therapy, next-generation vaccines, and protein therapeutics. Its lead program, OTX-201, targeted autoimmune disease through B-cell depletion. Founded out of Beam Therapeutics and backed by ARCH Venture Partners, a16z Bio + Health, and Newpath Partners, the company raised a $270M Series A in 2023. In October 2025 Bristol Myers Squibb agreed to acquire Orbital Therapeutics for $1.5 billion; orbitaltx.com now redirects to bms.com. As a therapeutics developer, Orbital publishes no public developer platform, API, or machine-readable API surface, so this record is an identity-only profile in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orbital-therapeutics.png
layout: provider
modified: '2026-07-20'
name: Orbital Therapeutics
nav: Providers
network: true
overview: Orbital Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, RNA Medicines, and Cell Therapy.
random_paper: 11
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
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
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orbital-therapeutics/orbital-therapeutics-2026-08-07T190850.png
security:
- kind: domain-security
  name: Orbital Therapeutics Domain Security
  slug: orbital-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orbital-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- RNA Medicines
- Cell Therapy
- Life Sciences
- CAR-T
- Vaccines
website: https://www.orbitaltx.com/
---
