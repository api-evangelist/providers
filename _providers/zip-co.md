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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Zip Global Merchant API provides checkout, charge, capture, refund, and cancellation operations for merchants integrating Zip BNPL payments into their online storefront. It uses Bearer token authe
  name: Zip Global Merchant API
  slug: zip-global-merchant-api
- description: The Zip US Gateway API enables North American merchants to authorize, capture, refund, void, and confirm orders. It uses HMAC-SHA256 signature authentication via the X-QP-Signature header and supports
  name: Zip US Gateway API
  slug: zip-us-gateway-api
- description: The Zip New Zealand In-Store API enables point-of-sale merchants to create, commit, cancel, rollback, and query orders in physical retail environments. It uses Bearer token authentication derived from
  name: Zip NZ In-Store API
  slug: zip-nz-in-store-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/zip-co/security/zip-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zip-co-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.zip.co
- group: company
  title: ''
  type: Website
  url: https://zip.co
- group: start
  title: ''
  type: MerchantPortal
  url: https://merchant.us.zip.co
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zipMoney
- group: build
  title: ''
  type: SDKs
  url: https://github.com/zipMoney
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/zip-co/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/zip-co/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/zip-co/refs/heads/main/finops/finops.yml
- group: auth
  title: ''
  type: Security
  url: https://zip.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zip.co/au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zip.co/au/terms
- group: operate
  title: ''
  type: Help
  url: https://help.zip.co
- group: company
  title: ''
  type: Blog
  url: https://zip.co/au/blog
- group: operate
  title: ''
  type: Status
  url: https://status.zip.co
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zip-co
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/zipmoney
- group: other
  href: https://artifacts.apis.io/zip-co/privacy/zip-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zip-co-privacy-policy.yml
created: '2026-06-13'
description: Zip is a global BNPL (Buy Now Pay Later) and digital wallet platform that enables merchants to offer flexible payment plans to consumers at checkout. Zip provides REST APIs for checkout integration, order creation, payment capture, refunds, voids, merchant management, disputes, and consumer payment plan verification. The platform supports in-store, online, and ecommerce plugin integrations across Australia, New Zealand, the United States, Canada, and other markets.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zip-co.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: Zip
nav: Providers
network: true
overview: 'Zip is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Global Merchant API, and 2 more. Tagged areas include Buy Now Pay Later, Digital Wallet, Payments, Fintech, and Checkout.


  The Zip catalog on APIs.io includes 1 JSON-LD context.


  Zip''s developer surface includes developer portal, engineering blog, status page, and 15 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 34
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 32.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 36.5
    developer_ergonomics: 47.7
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 32.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zip-co/zip-co-2026-06-20T201915.png
security:
- kind: domain-security
  name: Zip Domain Security
  slug: zip-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zip-co
tags:
- Buy Now Pay Later
- Digital Wallet
- Payments
- Fintech
- Checkout
- Merchant Services
- Australia
website: https://zip.co
---
