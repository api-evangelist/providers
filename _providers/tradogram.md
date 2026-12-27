---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Tradogram REST API enables two-way data synchronization between Tradogram and external systems. It provides programmatic access to core procurement modules including purchase orders, requisitions,
  name: Tradogram API
  slug: tradogram-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/tradogram/security/tradogram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradogram-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tradogram.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.tradogram.com/software/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradogram
- group: company
  title: ''
  type: Blog
  url: https://www.tradogram.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tradogram.com/pricing
- group: other
  title: ''
  type: X
  url: https://twitter.com/tradogram
- group: commercial
  href: https://artifacts.apis.io/tradogram/plans/tradogram-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradogram-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tradogram/rate-limits/tradogram-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tradogram-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tradogram/finops/tradogram-finops.yml
  title: ''
  type: FinOps
  url: finops/tradogram-finops.yml
- group: company
  href: https://artifacts.apis.io/tradogram/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/tradogram/json-ld/tradogram-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/tradogram-context.jsonld
created: '2026-06-13'
description: Tradogram is a cloud-based procurement management platform that provides businesses with comprehensive tools to control costs and automate procure-to-pay workflows. The platform enables organizations to manage purchase orders, supplier catalogs, budgets, contracts, and accounts payable through a unified interface. Tradogram exposes a RESTful API at https://api.tradogram.com/v1.0.2 that allows developers to build two-way integrations between Tradogram and external ERP, accounting, or business systems. The API uses API key authentication obtained from the Tradogram dashboard and supports operations across requisitions, purchase orders, sourcing, receiving, invoicing, contracts, and inventory. Tradogram serves small to mid-market teams and enterprises across industries including education, healthcare, and technology seeking structured spend visibility and approval routing without heavyweight ERP complexity.
finops:
- has_sources: false
  method: generated
  name: Tradogram Finops
  primary_unit: ''
  service_category: ''
  slug: tradogram-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tradogram.png
jsonld:
- class_count: 24
  name: Tradogram Context
  property_count: 0
  slug: tradogram-context
layout: provider
modified: '2026-06-13'
name: Tradogram
nav: Providers
network: true
overview: 'Tradogram is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, Purchase Orders, Supplier Management, Spend Management, and Contracts.


  The Tradogram catalog on APIs.io includes 1 JSON-LD context.


  Tradogram''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Tradogram Plans Pricing
  plan_count: 4
  slug: tradogram-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Tradogram Rate Limits
  slug: tradogram-rate-limits
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 23.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 21.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tradogram/tradogram-2026-06-20T195531.png
security:
- kind: domain-security
  name: Tradogram Domain Security
  slug: tradogram-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradogram
tags:
- Procurement
- Purchase Orders
- Supplier Management
- Spend Management
- Contracts
- Budgets
- Accounts Payable
- Sourcing
- Inventory
- Procure-to-Pay
website: https://www.tradogram.com
---
