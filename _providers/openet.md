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
  href: https://artifacts.apis.io/openet/security/openet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openet-domain-security.yml
- group: other
  title: Amdocs
  type: ParentCompany
  url: https://apis.io/providers/amdocs/
- group: company
  title: ''
  type: Website
  url: https://openet.com/
- group: other
  title: Amdocs Monetization
  type: Successor
  url: https://www.amdocs.com/products-services/monetization
created: '2026-07-17'
description: Openet was an Irish telecommunications software company (headquartered in Dublin) that built real-time business support systems (BSS) for mobile network operators, including online charging systems, real-time policy and charging control, digital business platforms, and data management for 4G/5G monetization. Openet was acquired by Amdocs in 2020 and its brand and products were absorbed into the Amdocs monetization portfolio; the openet.com domain now redirects to the Amdocs monetization product pages. There is no independent Openet developer portal, public API, or first-party SDK surface remaining. This profile was surfaced as a portfolio-graph lead from balderton-capital and processed by the enrichment pipeline, which confirmed the acquisition/redirect and found no live API artifacts to harvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openet.png
layout: provider
modified: '2026-07-20'
name: Openet
nav: Providers
network: true
overview: Openet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, BSS, Monetization, and Charging.
random_paper: 11
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.3
  coverage:
    artifact_dirs: 2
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
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 2.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Openet Domain Security
  slug: openet-domain-security
  summary_line: DMARC
slug: openet
tags:
- Company
- Telecommunications
- BSS
- Monetization
- Charging
- Policy Management
- 5G
- Acquired
website: https://openet.com/
---
