---
access_model:
  confidence: low
  label: Enterprise (free trial) · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing customer information and usage records within the PriceOps pricing infrastructure platform. Supports retrieval of subscribed customers and their active plans, posting usage recor
  name: PriceOps API
  slug: priceops-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/priceops/security/priceops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/priceops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.priceops.net
- group: docs
  title: ''
  type: Documentation
  url: https://docs.priceops.net/documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/priceops
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/priceops
- group: company
  title: ''
  type: Blog
  url: https://www.priceops.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.priceops.net/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.priceops.net
- group: other
  title: ''
  type: X
  url: https://x.com/priceops
- group: commercial
  href: https://artifacts.apis.io/priceops/plans/priceops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/priceops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/priceops/rate-limits/priceops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/priceops-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/priceops/finops/priceops-finops.yml
  title: ''
  type: FinOps
  url: finops/priceops-finops.yml
created: '2026-06-13'
description: PriceOps is a pricing and packaging infrastructure platform for SaaS companies that enables simulation of pricing strategies, design of packaging tiers, and launch of pricing pages within minutes. The platform provides REST APIs for managing customer information, usage records, pricing plans, entitlements, and monetization rules, along with integrations for payment gateways such as Stripe.
finops:
- has_sources: false
  method: generated
  name: PriceOps Finops
  primary_unit: ''
  service_category: ''
  slug: priceops-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/priceops.png
layout: provider
modified: '2026-06-13'
name: PriceOps
nav: Providers
network: true
overview: 'PriceOps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pricing, Packaging, Software-as-a-Service, Monetization, and Plans.


  PriceOps'' developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: PriceOps Plans Pricing
  plan_count: 1
  slug: priceops-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: PriceOps Rate Limits
  slug: priceops-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 21.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/priceops/priceops-2026-06-20T192101.png
security:
- kind: domain-security
  name: PriceOps Domain Security
  slug: priceops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: priceops
tags:
- Pricing
- Packaging
- Software-as-a-Service
- Monetization
- Plans
- Entitlements
- Usage Billing
- Stripe Integration
- Price Optimization
- Revenue Analytics
website: https://www.priceops.net
---
