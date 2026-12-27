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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint for Californianaturals providing product and order data.
  name: GraphQL API
  slug: graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/californianaturals/llms/californianaturals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/californianaturals-llms.txt
- group: agent
  href: https://artifacts.apis.io/californianaturals/well-known/californianaturals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/californianaturals-well-known.yml
- group: other
  href: https://artifacts.apis.io/californianaturals/hosts/californianaturals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/californianaturals-hosts.yml
- group: other
  href: https://artifacts.apis.io/californianaturals/vendors/californianaturals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/californianaturals-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thecalifornianaturals.com/pages/privacy-policy-terms-of-use
- group: auth
  href: https://artifacts.apis.io/californianaturals/security/californianaturals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/californianaturals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thecalifornianaturals.com
- group: other
  href: https://artifacts.apis.io/californianaturals/privacy/californianaturals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/californianaturals-privacy-policy.yml
created: '2026-10-06'
description: California Naturals (Californianaturals) is a women‑founded, California‑based personal care brand offering clean, naturally derived hair, body, and skincare products. Their lineup includes shampoos, conditioners, body washes, and bundles, all formulated without sulfates, parabens, silicones, and packaged in PCR‑plastic bottles. The company emphasizes eco‑conscious ingredients, cruelty‑free certification, and affordable pricing, shipping free on orders over $40.
image: https://thecalifornianaturals.com//thecalifornianaturals.com/cdn/shop/files/CaliforniaNaturals_Logo_FlowerMotif-01_6.png?v=1741048807&width=1200
layout: provider
modified: '2026-10-06'
name: Californianaturals
nav: Providers
network: true
overview: Californianaturals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Care, Clean Beauty, Women Founded, and California.
random_paper: 2
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/californianaturals/californianaturals-2026-11-03T123027.png
security:
- kind: domain-security
  name: Californianaturals Domain Security
  slug: californianaturals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: californianaturals
tags:
- Company
- Personal Care
- Clean Beauty
- Women Founded
- California
website: https://thecalifornianaturals.com
---
