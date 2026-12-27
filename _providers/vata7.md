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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/vata7/llms/vata7-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vata7-llms.txt
- group: agent
  href: https://artifacts.apis.io/vata7/well-known/vata7-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vata7-well-known.yml
- group: other
  href: https://artifacts.apis.io/vata7/hosts/vata7-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vata7-hosts.yml
- group: other
  href: https://artifacts.apis.io/vata7/vendors/vata7-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vata7-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.vata7.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.vata7.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://shop.vata7.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://shop.vata7.com/account/login
- group: auth
  href: https://artifacts.apis.io/vata7/security/vata7-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vata7-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vata7.com
coverage:
  checked: '2026-12-25'
  detail: Provider's site offers only a GraphQL endpoint that belongs to Shopify, not VATA7, and no OpenAPI or other specs were found.
  evidence:
  - status: 200
    url: https://vata7.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: 'VATA7 is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://shop.vata7.com/cdn/shop/files/WhatsApp_Image_2024-03-12_at_11.44.05_AM-removebg-preview_bb9e5f08-0f42-4e8b-aa7b-f8ed0bd2c39b_1200x1200.png?v=1710227269
layout: provider
modified: '2026-12-24'
name: VATA7
nav: Providers
network: true
overview: VATA7 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Helmets and LED Gear.
random_paper: 3
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VATA7 Domain Security
  slug: vata7-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vata7
tags:
- Smart Helmets
- LED Gear
website: https://vata7.com
---
