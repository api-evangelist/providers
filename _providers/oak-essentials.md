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
- description: API reference listed at https://oakessentials.com/api (no OpenAPI or other machine-readable contract discovered).
  name: Oak Essentials API
  slug: oak-essentials-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/oak-essentials/llms/oak-essentials-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oak-essentials-llms.txt
- group: agent
  href: https://artifacts.apis.io/oak-essentials/well-known/oak-essentials-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oak-essentials-well-known.yml
- group: other
  href: https://artifacts.apis.io/oak-essentials/hosts/oak-essentials-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oak-essentials-hosts.yml
- group: other
  href: https://artifacts.apis.io/oak-essentials/vendors/oak-essentials-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oak-essentials-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oakessentials.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oakessentials.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://oakessentials.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/oak-essentials/security/oak-essentials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oak-essentials-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oakessentials.com/
created: '2026-12-17'
description: Oak Essentials is a clean skincare brand founded in 2021 by Jenni Kayne. The company offers a curated collection of deeply hydrating, naturally effective formulas designed for long‑term skin health. Their products emphasize simple, high‑quality ingredients and aim to support the skin’s natural aging process while providing luxurious textures and subtle scents. Oak Essentials operates an online store with free shipping on orders over $50 and a rewards program, and it provides detailed brand storytelling through its About page and blog.
image: http://oakessentials.com/cdn/shop/files/logo_on_site.jpg?v=1769700941
layout: provider
modified: '2026-12-17'
name: Oak Essentials
nav: Providers
network: true
overview: Oak Essentials is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Clean Beauty, E-Commerce, and Wellness.
random_paper: 3
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 10.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oak Essentials Domain Security
  slug: oak-essentials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oak-essentials
tags:
- Company
- Skincare
- Clean Beauty
- E-Commerce
- Wellness
website: https://oakessentials.com/
---
