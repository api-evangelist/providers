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
  href: https://artifacts.apis.io/hess-corporation/security/hess-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hess-corporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hess.com
- group: other
  title: ''
  type: Parent Company
  url: https://www.chevron.com
- group: other
  title: ''
  type: AcquisitionAnnouncement
  url: https://www.chevron.com/newsroom/2025/q3/chevron-completes-acquisition-of-hess-corporation-creating-a-premier-energy-company
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hess-corporation
- group: company
  title: ''
  type: Newsroom
  url: https://www.hess.com/newsroom
- group: company
  title: ''
  type: Investors
  url: https://www.hess.com/investors
- group: other
  title: ''
  type: Sustainability
  url: https://www.hess.com/sustainability
created: '2026-05-22'
description: Hess Corporation was an independent global energy company engaged in the exploration, development, production, transportation, purchase, and sale of crude oil, natural gas liquids, and natural gas. Its core operations centered on onshore unconventional production in the Bakken Shale of North Dakota and a major offshore position in the Stabroek Block in Guyana, with additional interests in the Gulf of Mexico, Canada, and Southeast Asia. Chevron Corporation completed its $53 billion all-stock acquisition of Hess on July 18, 2025, after a regulatory and arbitration delay that included a Federal Trade Commission consent order barring former CEO John B. Hess from serving on Chevron's board and a parallel ExxonMobil/CNOOC arbitration over Guyana right-of-first-refusal claims. Hess is now a wholly-owned subsidiary of Chevron, and the ONE GUYANA FPSO at Stabroek has come online to produce approximately 250,000 barrels of oil per day. Hess Corporation has never offered public developer
  APIs; its technology integrations were handled through enterprise partner systems and joint-venture operator portals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hess-corporation.png
layout: provider
modified: '2026-05-22'
name: Hess
nav: Providers
network: true
overview: Hess is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bakken, Crude Oil, Deepwater, Energy, and Exploration and Production.
random_paper: 0
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.31
  coverage:
    artifact_dirs: 3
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - guyana
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hess-corporation/hess-corporation-2026-06-20T182655.png
security:
- kind: domain-security
  name: Hess Domain Security
  slug: hess-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hess-corporation
tags:
- Bakken
- Crude Oil
- Deepwater
- Energy
- Exploration and Production
- Guyana
- Natural Gas
- Oil and Gas
- Stabroek Block
- Upstream
- Fortune 500
website: https://www.hess.com
---
