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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/tastien/hosts/tastien-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tastien-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tastien/security/tastien-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tastien-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tasiting.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.tasiting.com/company.html
- group: company
  title: ''
  type: Careers
  url: https://www.tasiting.com/recruit.html
created: '2026-12-24'
description: Tastien (塔斯汀) is a Chinese fast-food restaurant chain founded in 2012 and headquartered in Fuzhou, Fujian, operated by Fuzhou Tasiting Catering Management Co., Ltd. It specializes in Chinese-style burgers made with hand-rolled, freshly baked flatbreads and fillings inspired by local dishes, and grows largely through a franchise store network. Its official site (tasiting.com) covers the brand, products, franchising and recruiting; no public developer API is published there.
image: https://www.tasiting.com/templates/6681a45b/image/logo.webp
layout: provider
modified: '2026-12-24'
name: Tastien
nav: Providers
network: true
overview: Tastien is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Fast Food, Food Service, and Franchising.
plans:
- name: Tastien Plans Pricing
  plan_count: 0
  slug: tastien-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Tastien Rate Limits
  slug: tastien-rate-limits
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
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
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tastien Domain Security
  slug: tastien-domain-security
  summary_line: TLSv1.3
slug: tastien
tags:
- Company
- Restaurant
- Fast Food
- Food Service
- Franchising
- China
website: https://www.tasiting.com/
---
