---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    auth_clarity: bearer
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Core REST API for the Mercado Libre marketplace covering items, categories, search, orders, questions, messages, users, sites, currencies, and shipping. Auth via OAuth 2.0 (authorization code).
  name: Mercado Libre Platform API
  slug: platform
- description: Mercado Pago payments REST API for checkout, payments, subscriptions, refunds, chargebacks, and merchant accounts across Latin America. OAuth 2.0 + access token authentication.
  name: Mercado Pago API
  slug: mercado-pago
- description: Mercado Envios shipping APIs covering shipment creation, tracking, labels, pickup, and logistics integrations for sellers.
  name: Mercado Envios API
  slug: shipping
artifact_total: 7
common:
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: auth
  href: https://artifacts.apis.io/mercado-libre/security/mercado-libre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercado-libre-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mercadolibre
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mercadolibre
- group: company
  title: ''
  type: Website
  url: https://www.mercadolibre.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mercadolibre.com/
- group: commercial
  href: https://artifacts.apis.io/mercado-libre/plans/mercado-libre-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mercado-libre-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mercado-libre/rate-limits/mercado-libre-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mercado-libre-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mercado-libre/finops/mercado-libre-finops.yml
  title: ''
  type: FinOps
  url: finops/mercado-libre-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.mercadolibre.com/llms.txt
created: '2026-05-08'
description: Mercado Libre is the largest e-commerce marketplace in Latin America with adjacent fintech (Mercado Pago), logistics (Mercado Envios), and ads businesses. The developer platform exposes REST APIs for items, orders, shipments, users, payments, and seller tooling.
finops:
- has_sources: true
  method: generated
  name: Mercado Libre Finops
  primary_unit: ''
  service_category: E-Commerce
  slug: mercado-libre-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mercado-libre.png
layout: provider
modified: '2026-05-08'
name: Mercado Libre
nav: Providers
network: true
overview: Mercado Libre is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, Latin America, Payments, and Mercado Pago.
plans:
- name: Mercado Libre Plans Pricing
  plan_count: 2
  slug: mercado-libre-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Mercado Libre Rate Limits
  slug: mercado-libre-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 14.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 78.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mercado-libre/mercado-libre-2026-06-20T185150.png
security:
- kind: domain-security
  name: Mercado Libre Domain Security
  slug: mercado-libre-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mercado-libre
tags:
- E-Commerce
- Marketplace
- Latin America
- Payments
- Mercado Pago
- Logistics
- Shipping
website: https://www.mercadolibre.com/
---
