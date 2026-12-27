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
  href: https://artifacts.apis.io/eco2grow/security/eco2grow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eco2grow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eco2grow.com/
- group: company
  title: ''
  type: Blog
  url: https://www.eco2grow.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eco2grow.com/legal/datenschutz
- group: other
  href: https://artifacts.apis.io/eco2grow/privacy/eco2grow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eco2grow-privacy-policy.yml
created: '2026-07-17'
description: ECO2GROW is a German renewable-energy procurement company serving mid-sized businesses. It builds an individually optimized electricity procurement mix that combines Power Purchase Agreements (PPAs) sourced directly from German solar and wind farms with spot-market and forward contracts, giving companies enterprise-level pricing, long-term fixed rates, and traceable green power. The service automates the optimization of a company's procurement strategy and reduces the complexity and transaction costs of closing a PPA, helping industrial and mid-market buyers lower CO2 emissions through verifiable renewable sourcing. ECO2GROW is a Techstars portfolio company. As a B2B energy procurement and advisory business it operates a marketing/consulting web presence and does not currently publish a public developer API, SDKs, or technical documentation.
image: https://cdn.prod.website-files.com/66963b251048cd1bad4e0559/66c474d1eadded62b835f71f_Home%20Page%20Open%20Graph.png
layout: provider
modified: '2026-07-19'
name: ECO2GROW
nav: Providers
network: true
overview: 'ECO2GROW is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewable Energy, Sustainability, and Power Purchase Agreement.


  ECO2GROW''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
  coverage:
    artifact_dirs: 5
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
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eco2grow/eco2grow-2026-10-11T185205.png
security:
- kind: domain-security
  name: ECO2GROW Domain Security
  slug: eco2grow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eco2grow
tags:
- Company
- Energy
- Renewable Energy
- Sustainability
- Power Purchase Agreement
- Energy Procurement
- Climate
website: https://eco2grow.com/
---
