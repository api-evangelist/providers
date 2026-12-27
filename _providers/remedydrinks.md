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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint providing schema for Remedy Drinks data.
  name: Remedy Drinks GraphQL API
  slug: remedy-drinks-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/remedydrinks/llms/remedydrinks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remedydrinks-llms.txt
- group: agent
  href: https://artifacts.apis.io/remedydrinks/well-known/remedydrinks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remedydrinks-well-known.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.remedydrinks.com/blogs/news
- group: other
  href: https://artifacts.apis.io/remedydrinks/hosts/remedydrinks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remedydrinks-hosts.yml
- group: other
  href: https://artifacts.apis.io/remedydrinks/vendors/remedydrinks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remedydrinks-vendors.yml
- group: auth
  href: https://artifacts.apis.io/remedydrinks/security/remedydrinks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remedydrinks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.remedydrinks.com
created: '2026-12-20'
description: Remedy Drinks is an Australian beverage company that produces and sells a range of fermented kombucha drinks, soft drinks, and ginger beers. Their online storefront offers subscription options, a variety of flavors such as Festive Batch, Green Apple & Jasmine, and Sodaly soft drinks. The site provides a blog, news, and a privacy policy, but no public API documentation is currently available.
layout: provider
modified: '2026-12-20'
name: Remedy Drinks
nav: Providers
network: true
overview: Remedy Drinks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Kombucha, E-Commerce, and Australia.
random_paper: 17
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remedy Drinks Domain Security
  slug: remedydrinks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: remedydrinks
tags:
- Company
- Beverages
- Kombucha
- E-Commerce
- Australia
website: https://www.remedydrinks.com
---
