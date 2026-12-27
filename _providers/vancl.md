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
- group: company
  title: ''
  type: Website
  url: https://vancl.com
- group: operate
  title: ''
  type: Support
  url: https://www.vancl.com/contact.html
- group: agent
  href: https://artifacts.apis.io/vancl/well-known/vancl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vancl-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vancl/llms/vancl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vancl-llms.txt
- group: auth
  href: https://artifacts.apis.io/vancl/security/vancl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vancl-domain-security.yml
created: '2026-07-17'
description: VANCL (凡客诚品) is a Chinese direct-to-consumer online apparel brand founded in October 2007 that sells its own-brand men's wear, women's wear, shoes, children's clothing, and home goods through vancl.com and official storefronts on Tmall, JD.com, Douyin, and Youzan. Once China's leading independent B2C fashion retailer, VANCL publishes no public API or developer platform today — its legacy open-platform hosts (open.vancl.com, api.vancl.com) no longer respond. Surfaced as a Qiming Venture Partners portfolio company in the API Evangelist network.
image: https://www.vancl.com/img/logo.png
layout: provider
modified: '2026-07-21'
name: VANCL
nav: Providers
network: true
overview: 'VANCL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Apparel, Fashion, and Retail.


  VANCL''s developer surface includes support and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vancl/vancl-2026-10-11T131610.png
security:
- kind: domain-security
  name: VANCL Domain Security
  slug: vancl-domain-security
  summary_line: no transport/DNS hardening detected
slug: vancl
tags:
- Company
- E-Commerce
- Apparel
- Fashion
- Retail
- China
website: https://vancl.com
---
