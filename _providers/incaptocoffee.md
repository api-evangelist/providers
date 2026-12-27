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
- description: GraphQL API providing access to Incaptocoffee e‑commerce data.
  name: Incaptocoffee GraphQL API
  slug: incaptocoffee-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/incaptocoffee/llms/incaptocoffee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incaptocoffee-llms.txt
- group: agent
  href: https://artifacts.apis.io/incaptocoffee/well-known/incaptocoffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/incaptocoffee-well-known.yml
- group: other
  href: https://artifacts.apis.io/incaptocoffee/hosts/incaptocoffee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incaptocoffee-hosts.yml
- group: other
  href: https://artifacts.apis.io/incaptocoffee/vendors/incaptocoffee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/incaptocoffee-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://incapto.com/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Incapto
- group: auth
  href: https://artifacts.apis.io/incaptocoffee/security/incaptocoffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incaptocoffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incapto.com
created: '2026-12-04'
description: Incaptocoffee is a specialty coffee retailer offering freshly roasted beans, coffee machines, and accessories through its online store. The company focuses on high-quality sourcing, sustainable practices, and a subscription service for regular coffee deliveries. It provides a range of products for both consumers and businesses, including gift sets and coffee brewing equipment.
image: http://incapto.com/cdn/shop/files/portada-shopify-1.png?crop=center&height=630&v=1770894938&width=1200
layout: provider
modified: '2026-12-04'
name: Incaptocoffee
nav: Providers
network: true
overview: Incaptocoffee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Retail, E-Commerce, and Subscription.
random_paper: 6
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incaptocoffee/incaptocoffee-2026-12-08T220303.png
security:
- kind: domain-security
  name: Incaptocoffee Domain Security
  slug: incaptocoffee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: incaptocoffee
tags:
- Company
- Coffee
- Retail
- E-Commerce
- Subscription
website: https://incapto.com
---
