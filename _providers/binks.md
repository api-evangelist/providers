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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Binks GraphQL API providing store data via Shopify GraphQL.
  name: GraphQL API
  slug: graphql-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/binks/security/binks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbinks.com/
- group: company
  title: ''
  type: Blog
  url: https://getbinks.com/blogs/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.getbinks.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbinks.com/pages/terms-conditions
coverage:
  checked: '2026-12-13'
  detail: GraphQL endpoint requires POST queries, preventing contract discovery without authentication.
  evidence:
  - status: 200
    url: https://getbinks.com/api/graphql
  reason: auth-required
  state: gated
created: '2026-12-10'
description: Binks is an online fashion retailer specializing in ready‑made blouses, sarees, lehengas and other Indian‑inspired apparel. The brand offers tailor‑free, stretchable garments with built‑in support, free worldwide shipping, and a focus on comfort and style. It operates a Shopify‑based storefront at getbinks.com and a separate shop subdomain, providing a range of collections and detailed policy pages.
layout: provider
modified: '2026-12-10'
name: Binks
nav: Providers
network: true
overview: 'Binks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Binks'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 9.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.83
  coverage:
    artifact_dirs: 3
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Binks Domain Security
  slug: binks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: binks
tags:
- Company
website: https://getbinks.com/
---
