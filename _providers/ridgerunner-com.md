---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ridgerunner-com/plans/ridgerunner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ridgerunner-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ridgerunner-com/llms/ridgerunner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ridgerunner-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ridgerunner-com/hosts/ridgerunner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ridgerunner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ridgerunner-com/vendors/ridgerunner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ridgerunner-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ridgerunner.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ridgerunner.com/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://ridgerunner.com/sell/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://ridgerunner.com/en/shop/hunting/archery/releases
- group: auth
  href: https://artifacts.apis.io/ridgerunner-com/security/ridgerunner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ridgerunner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ridgerunner.com/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite the presence of documentation pages.
  evidence:
  - status: 404
    url: https://ridgerunner.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Ridgerunner is an online retailer specializing in fishing, hunting, camping, and outdoor gear. The platform offers a wide range of products including clothing, footwear, equipment, and accessories for outdoor enthusiasts. It provides a fast setup for sellers, full control over listings, and delivers worldwide. The site features categories such as camping, fishing, hunting, tactical gear, and more, aiming to connect outdoor enthusiasts with quality gear and brands.
image: https://ridgerunner.com/brand/og-default.png?v=further
layout: provider
modified: '2026-11-23'
name: Ridgerunner
nav: Providers
network: true
overview: 'Ridgerunner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Outdoor, Retail, E-Commerce, Gear, and Camping.


  Ridgerunner''s developer surface includes pricing, changelog, and 8 more developer resources.'
plans:
- name: Ridgerunner Plans Pricing
  plan_count: 12
  slug: ridgerunner-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ridgerunner Domain Security
  slug: ridgerunner-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ridgerunner-com
tags:
- Outdoor
- Retail
- E-Commerce
- Gear
- Camping
- Hunting
website: https://ridgerunner.com/
---
