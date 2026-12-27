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
- description: API reference discovered at Malbon Golf website.
  name: Malbon Golf API
  slug: malbon-golf-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/malbon-golf/llms/malbon-golf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/malbon-golf-llms.txt
- group: agent
  href: https://artifacts.apis.io/malbon-golf/well-known/malbon-golf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/malbon-golf-well-known.yml
- group: company
  title: ''
  type: Newsroom
  url: https://malbon.com/blogs/news
- group: other
  href: https://artifacts.apis.io/malbon-golf/hosts/malbon-golf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/malbon-golf-hosts.yml
- group: other
  href: https://artifacts.apis.io/malbon-golf/vendors/malbon-golf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/malbon-golf-vendors.yml
- group: auth
  href: https://artifacts.apis.io/malbon-golf/security/malbon-golf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malbon-golf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://malbongolf.com
coverage:
  checked: '2026-12-15'
  detail: The company website redirects to malbon.com, a retail site with no API documentation.
  evidence:
  - status: 200
    url: https://malbon.com
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: Malbon Golf is a retail golf apparel and accessories brand operating an online store at malbongolf.com. The site offers clothing, bags, clubs and membership programs for golfers. No public API documentation or developer portal is provided, and the website redirects to a retail storefront without API endpoints.
image: http://malbon.com/cdn/shop/files/site_preview_1.jpg?v=1745445468
layout: provider
modified: '2026-12-15'
name: Malbon Golf
nav: Providers
network: true
overview: Malbon Golf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Footwear, Accessories, Bags, Membership, and Community.
random_paper: 22
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 7.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.66
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Malbon Golf Domain Security
  slug: malbon-golf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: malbon-golf
tags:
- Footwear
- Accessories
- Bags
- Membership
- Community
website: https://malbongolf.com
---
