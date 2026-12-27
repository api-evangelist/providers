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
  type: Website
  url: https://unigridbattery.com/
- group: company
  title: ''
  type: News
  url: https://unigridbattery.com/news/
- group: operate
  title: ''
  type: Contact
  url: https://unigridbattery.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unigrid-inc
- group: auth
  href: https://artifacts.apis.io/unigrid/security/unigrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unigrid-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/unigrid/llms/unigrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unigrid-llms.txt
created: '2026-07-17'
description: UNIGRID Inc. is a San Diego-based sodium-ion battery company founded in 2021 out of UC San Diego Ph.D. research by Dr. Darren H. S. Tan and Dr. Erik A. Wu. Its sodium chromium oxide (NCO) chemistry and alloy anode technology deliver fire-safe, fully passive batteries rated for 30,000+ cycles and -40C to 60C operation, sold as 12V starter batteries (Na+ Fleet), BMS-less rack modules (Na+ Module), residential energy storage (Na+ Casa), and DC rack systems for commercial, industrial, and data center use (Na+ Cleo). Cells are UN38.3 and UL 9540A certified. Backed by Transition VC, Ritz Venture Capital, Union Square Ventures, and Foothill Ventures via an oversubscribed $12M Series A (2024); shipped its first sodium-ion residential batteries in July 2026. UNIGRID publishes no public API or developer program.
image: https://unigridbattery.com/wp-content/uploads/2026/07/Safety.svg
layout: provider
modified: '2026-07-21'
name: Unigrid
nav: Providers
network: true
overview: 'Unigrid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Batteries, Sodium-Ion, Energy Storage, and Energy.


  Unigrid''s developer surface includes product news and 5 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 6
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unigrid/unigrid-2026-09-02T164906.png
security:
- kind: domain-security
  name: Unigrid Domain Security
  slug: unigrid-domain-security
  summary_line: TLSv1.3
slug: unigrid
tags:
- Company
- Batteries
- Sodium-Ion
- Energy Storage
- Energy
- Hardware
- Data Center
website: https://unigridbattery.com/
---
