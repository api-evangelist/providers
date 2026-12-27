---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing warehouse programs, inventory, fulfillment orders, and supply chain operations across Flexe's distributed network of warehouse operators in North America. Supports integration vi
  name: Flexe API
  slug: flexe-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://flexe.com/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://flexe.com/articles/feed/
- group: auth
  href: https://artifacts.apis.io/flexe/security/flexe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flexe.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer-sandbox.flexe.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/flexe-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flexe
- group: company
  title: ''
  type: Blog
  url: https://www.flexe.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flexe.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://www.flexe.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/flexe
- group: commercial
  href: https://artifacts.apis.io/flexe/plans/flexe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flexe/rate-limits/flexe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flexe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flexe/finops/flexe-finops.yml
  title: ''
  type: FinOps
  url: finops/flexe-finops.yml
created: '2026-06-13'
description: Flexe provides on-demand warehousing and logistics infrastructure for the world's leading retailers and brands. Its REST APIs enable integration with a network of 800+ warehouse operators across North America to manage warehouse programs, inventory, fulfillment orders, and supply chain flexibility across distributed fulfillment nodes via a single technology platform supporting API, EDI, and XML integrations.
finops:
- has_sources: false
  method: generated
  name: Flexe Finops
  primary_unit: ''
  service_category: ''
  slug: flexe-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flexe.png
jsonld:
- class_count: 11
  name: Flexe Context
  property_count: 16
  slug: flexe-context
layout: provider
modified: '2026-10-06'
name: Flexe
nav: Providers
network: true
overview: 'Flexe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Warehousing, Logistics, Fulfillment, Supply Chain, and Inventory.


  The Flexe catalog on APIs.io includes 1 JSON-LD context.


  Flexe''s developer surface includes engineering blog, documentation, pricing, and 11 more developer resources.'
plans:
- name: Flexe Plans Pricing
  plan_count: 1
  slug: flexe-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Flexe Rate Limits
  slug: flexe-rate-limits
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 19.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flexe/flexe-2026-06-20T181406.png
security:
- kind: domain-security
  name: Flexe Domain Security
  slug: flexe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flexe
tags:
- Warehousing
- Logistics
- Fulfillment
- Supply Chain
- Inventory
- On-Demand
website: https://www.flexe.com
---
