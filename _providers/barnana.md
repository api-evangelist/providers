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
- description: GraphQL API for Barnana offering product and order data.
  name: Barnana GraphQL API
  slug: barnana-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/barnana/llms/barnana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/barnana-llms.txt
- group: agent
  href: https://artifacts.apis.io/barnana/well-known/barnana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/barnana-well-known.yml
- group: other
  href: https://artifacts.apis.io/barnana/hosts/barnana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/barnana-hosts.yml
- group: other
  href: https://artifacts.apis.io/barnana/vendors/barnana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/barnana-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://barnana.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://barnana.com/blogs/press
- group: company
  title: ''
  type: Blog
  url: https://barnana.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/barnana/security/barnana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barnana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://barnana.com
- group: other
  href: https://artifacts.apis.io/barnana/privacy/barnana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barnana-privacy-policy.yml
created: '2026-09-27'
description: Barnana is a snack food company that creates plant‑based, organic banana, plantain, and cassava chips and bites. Founded with a mission to reduce food waste, the brand sources imperfect bananas and turns them into tasty, sustainably‑packaged snacks. Their product line includes organic plantain chips, cassava chips, banana bites, and seasonal flavors, sold online and in retail stores across the United States.
image: http://barnana.com/cdn/shop/files/WEB-barnana---regenerative-pink-salt-Upscaled_eb511714-ef7a-4cda-9f41-94bc5da5dddb.jpg?v=1769208583
layout: provider
modified: '2026-09-27'
name: Barnana
nav: Providers
network: true
overview: 'Barnana is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Snack Food, Sustainable, Organic, Plant-Based, and Retail.


  Barnana''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/barnana/barnana-2026-10-11T101557.png
security:
- kind: domain-security
  name: Barnana Domain Security
  slug: barnana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: barnana
tags:
- Snack Food
- Sustainable
- Organic
- Plant-Based
- Retail
website: https://barnana.com
---
