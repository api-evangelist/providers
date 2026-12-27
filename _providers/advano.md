---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/advano/security/advano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advano-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.advano.io/
- group: company
  title: ''
  type: Blog
  url: https://www.advano.io/news
- group: operate
  title: ''
  type: Support
  url: https://www.advano.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.advano.io/site/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.advano.io/site/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.advano.io/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/advano
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/advanotech
created: '2026-07-17'
description: Advano is a New Orleans, Louisiana battery-materials company that develops silicon-based anode materials for lithium-ion batteries. Spun out of Tulane University in 2016 and backed by 25+ patents, its flagship REALSi silicon-carbon composite is engineered as a drop-in replacement for graphite anodes, delivering up to 9x the energy density of graphite for electric vehicles, consumer electronics, defense, and grid energy storage. Advano's process avoids hazardous silane gas, uses abundant metallurgical-grade silicon, and runs on existing manufacturing equipment. The company operates a pilot plant in New Orleans East and is scaling toward 3,000 tons of REALSi in 2026 and 20,000 tons by 2030. This is a physical deep-tech manufacturer with no public API or developer platform; it is catalogued in the API Evangelist network as a VC portfolio company profile.
image: https://www.advano.io/images/favicon/apple-touch-icon.png
layout: provider
modified: '2026-07-17'
name: Advano
nav: Providers
network: true
overview: 'Advano is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery Materials, Silicon Anode, Lithium-Ion Batteries, and Electric Vehicles.


  Advano''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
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
screenshot: https://apis.io/screenshots/advano/advano-2026-07-25T181706.png
security:
- kind: domain-security
  name: Advano Domain Security
  slug: advano-domain-security
  summary_line: DMARC
slug: advano
tags:
- Company
- Battery Materials
- Silicon Anode
- Lithium-Ion Batteries
- Electric Vehicles
- Energy Storage
- Deep Tech
- Advanced Manufacturing
website: https://www.advano.io/
---
