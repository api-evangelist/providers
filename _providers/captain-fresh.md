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
  href: https://artifacts.apis.io/captain-fresh/security/captain-fresh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captain-fresh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.captainfresh.in/
- group: operate
  title: Contact Us
  type: Support
  url: https://www.captainfresh.in/contact-us
- group: company
  title: ''
  type: About
  url: https://www.captainfresh.in/about-us
created: '2026-07-17'
description: Captain Fresh is a Bangalore, India based B2B technology company building sustainable seafood and animal-protein supply chains worldwide, connecting fishermen, farmers, processors and retailers through a technology-enabled sourcing, cold-chain and distribution marketplace. Backed by Accel and Prosus Ventures, the company operates across India and international markets. It is tracked in the API Evangelist network as a consumer / supply-chain company profile; no public developer API, documentation, or developer portal was found during enrichment (a marketing website only).
image: https://www.captainfresh.in/favicon.png
layout: provider
modified: '2026-07-18'
name: Captain Fresh
nav: Providers
network: true
overview: 'Captain Fresh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Seafood, Supply Chain, and Marketplace.


  Captain Fresh''s developer surface includes support and 3 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.8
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
screenshot: https://apis.io/screenshots/captain-fresh/captain-fresh-2026-07-25T204440.png
security:
- kind: domain-security
  name: Captain Fresh Domain Security
  slug: captain-fresh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: captain-fresh
tags:
- Company
- Consumer
- Seafood
- Supply Chain
- Marketplace
- B2B
- Food
- Logistics
- India
website: https://www.captainfresh.in/
---
