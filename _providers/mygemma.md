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
- description: GraphQL API providing access to Mygemma marketplace data.
  name: Mygemma GraphQL API
  slug: mygemma-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mygemma/llms/mygemma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mygemma-llms.txt
- group: agent
  href: https://artifacts.apis.io/mygemma/well-known/mygemma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mygemma-well-known.yml
- group: other
  href: https://artifacts.apis.io/mygemma/hosts/mygemma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mygemma-hosts.yml
- group: other
  href: https://artifacts.apis.io/mygemma/vendors/mygemma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mygemma-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mygemma.com/pages/terms
- group: company
  title: ''
  type: Newsroom
  url: https://mygemma.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://mygemma.com/account/login
- group: auth
  href: https://artifacts.apis.io/mygemma/security/mygemma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mygemma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mygemma.com/
created: '2026-12-16'
description: myGemma is an online marketplace that enables users to buy and sell luxury jewelry, handbags, watches, and accessories. The platform offers services such as white‑glove consignment, trade‑in, and a rewards program, while emphasizing authenticity guarantees and sustainability initiatives like tree planting. It provides detailed product collections, shipping and return policies, and customer support contacts, positioning itself as a trusted secondary‑market dealer with a New York City secondhand dealer license.
image: https://cdn.shopify.com/s/files/1/0133/9195/3977/files/logo-mygem-social.jpg?v=1762790219
layout: provider
modified: '2026-12-16'
name: Mygemma
nav: Providers
network: true
overview: Mygemma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Luxury, Jewelry, and E-Commerce.
random_paper: 29
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mygemma Domain Security
  slug: mygemma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mygemma
tags:
- Company
- Marketplace
- Luxury
- Jewelry
- E-Commerce
website: https://mygemma.com/
---
