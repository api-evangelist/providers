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
api_count: 1
apis:
- description: Engage3 provides a data‑driven pricing intelligence platform with a developer portal but no publicly available machine‑readable API contract.
  name: Engage3 API
  slug: engage3-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/engage3/hosts/engage3-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engage3-hosts.yml
- group: other
  href: https://artifacts.apis.io/engage3/vendors/engage3-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engage3-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.engage3.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.engage3.com/privacy-policy-2/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.engage3.com/2018/01/pricing-news-engage3/
- group: company
  title: ''
  type: Newsroom
  url: https://www.engage3.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.engage3.com/blog/
- group: auth
  href: https://artifacts.apis.io/engage3/security/engage3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engage3-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.engage3.com/
coverage:
  checked: '2026-12-01'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.engage3.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Engage3 provides a data-driven pricing intelligence platform for retailers and brands, delivering real‑time competitive price monitoring, price‑image optimization, and market insights across multiple channels. Their solutions combine AI‑powered analytics with a hyperlocal API marketplace, helping clients increase revenue, improve pricing strategies, and stay ahead of market trends.
image: https://www.engage3.com/wp-content/uploads/2022/10/social_banner.png
layout: provider
modified: '2026-12-01'
name: Engage3
nav: Providers
network: true
overview: 'Engage3 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Pricing, Artificial Intelligence, and Market Intelligence.


  Engage3''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Engage3 Domain Security
  slug: engage3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: engage3
tags:
- Company
- Retail
- Pricing
- Artificial Intelligence
- Market Intelligence
website: https://www.engage3.com/
---
