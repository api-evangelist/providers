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
  href: https://artifacts.apis.io/mitra-chem/security/mitra-chem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mitra-chem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mitrachem.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mitrachem.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mitrachem.com/privacy-policy-cookie-notice
- group: operate
  title: ''
  type: Contact
  url: mailto:info@mitrachem.com
- group: company
  title: ''
  type: Careers
  url: https://www.mitrachem.com/join-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mitrachem/
- group: agent
  href: https://artifacts.apis.io/mitra-chem/llms/mitra-chem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mitra-chem-llms.txt
- group: other
  href: https://artifacts.apis.io/mitra-chem/privacy/mitra-chem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mitra-chem-privacy-policy.yml
coverage:
  checked: '2026-08-25'
  detail: Mitra Chem manufactures physical lithium iron phosphate cathode active material; the "AI Platform" it markets is internal tooling for its own foundry, and www.mitrachem.com serves only seven marketing pages with no developer, docs or login surface at all.
  evidence:
  - status: 404
    url: https://www.mitrachem.com/openapi.json
  - status: 404
    url: https://www.mitrachem.com/.well-known/agent-card.json
  - status: 0
    url: https://api.mitrachem.com/
  - status: 200
    url: https://www.mitrachem.com/platform
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: Mitra Chem is an AI-enabled innovator and manufacturer of battery and critical materials for energy, AI infrastructure and defense applications, founded in 2021 and headquartered in Mountain View, California. Its first commercial product is iron-based lithium iron phosphate (LFP) and lithium manganese iron phosphate (LMFP) cathode active material produced for Western battery cell makers and energy-storage OEMs as a non-China supply source. The company operates The Foundry, an instrumented shared pilot manufacturing facility spanning wet chemistry, hydrometallurgy, particle sizing, drying and heat treatment, and runs an internal full-stack AI platform of physics-based models, digital twins and engineering co-pilots used to compress materials scale-up cost and timelines. The AI platform is internal tooling for Mitra Chem's own manufacturing operations; it is not sold or exposed as a software product, and the company publishes no public API, developer portal, SDK or machine-readable
  interface.
image: https://www.mitrachem.com/assets/og-image.png
layout: provider
modified: '2026-08-25'
name: Mitra Chem
nav: Providers
network: true
overview: 'Mitra Chem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery Materials, Advanced Manufacturing, Energy Storage, and Chemicals.


  Mitra Chem''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mitra-chem/mitra-chem-2026-10-11T191432.png
security:
- kind: domain-security
  name: Mitra Chem Domain Security
  slug: mitra-chem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mitra-chem
tags:
- Company
- Battery Materials
- Advanced Manufacturing
- Energy Storage
- Chemicals
- Electric Vehicles
- Critical Minerals
- Artificial Intelligence
website: https://www.mitrachem.com/
---
