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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/blackcart/security/blackcart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackcart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blackcart.co
- group: docs
  title: ''
  type: APIReference
  url: https://blackcart.stoplight.io/docs/blackcart-api
- group: docs
  title: ''
  type: Documentation
  url: https://blackcart.stoplight.io/docs/blackcart-api
- group: other
  title: ''
  type: Shopify
  url: https://apps.shopify.com/blackcart
created: '2026-07-17'
description: Blackcart is a Try Before You Buy (TBYB) platform for ecommerce merchants that lets online shoppers order products, receive them at home, and pay only for what they keep during a trial window. The platform pairs a proprietary fraud and AI order-decisioning engine with storefront integrations for Shopify, Magento, WooCommerce, BigCommerce, Salesforce Commerce Cloud, WordPress, and custom storefronts, and charges merchants a revenue share on kept items rather than upfront or integration fees. Founded circa 2019 and backed by a 2021 US$8.8M Series A (investors include 500 Global), Blackcart exposed a Beta REST API (order cancellation, refunds, product/store endpoints) documented on Stoplight. As of this enrichment pass its primary domains (blackcart.com and its *.blackcart.com subdomains) return Fastly "unknown domain" errors and blackcart.co serves only a JavaScript redirect shell, indicating the public product and developer surface is offline or the company has wound down.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blackcart.png
layout: provider
modified: '2026-07-18'
name: Blackcart
nav: Providers
network: true
overview: 'Blackcart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Try Before You Buy, E-Commerce, Retail, and Payments.


  Blackcart''s developer surface includes API reference, documentation, and 3 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blackcart/blackcart-2026-07-25T203254.png
security:
- kind: domain-security
  name: Blackcart Domain Security
  slug: blackcart-domain-security
  summary_line: no transport/DNS hardening detected
slug: blackcart
tags:
- Company
- Try Before You Buy
- E-Commerce
- Retail
- Payments
- Shopify
- Fraud Prevention
- Order Management
website: https://blackcart.co
---
