---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Geidea Agentic Access
  operation_count: 10
  slug: geidea-agentic-access
  summary_line: 10 operations · 8 acting
api_count: 1
apis:
- description: Programmatically create, update, fetch, delete, and send (by email or SMS) shareable payment links so customers can pay without a full storefront integration. Available for Egypt and the UAE. Exact re
  name: Geidea Pay by Link API
  slug: geidea-pay-by-link-api
- description: Create, update, fetch, delete, and send payment invoices (KSA) that customers settle through a Geidea-hosted payment page. Exact request paths are documented in the Geidea API reference; endpoint sche
  name: Geidea Pay by Invoice API
  slug: geidea-pay-by-invoice-api
- baseURL: https://api.merchant.geidea.net
  baseurl_source: declared
  description: Create a payment session for the hosted Geidea Checkout page.
  name: Geidea Checkout API
  slug: geidea-checkout-api
- baseURL: https://api.merchant.geidea.net
  baseurl_source: declared
  description: Server-to-server 3-D Secure authentication and card payment.
  name: Geidea Direct API
  slug: geidea-direct-api-api
- baseURL: https://api.merchant.geidea.net
  baseurl_source: declared
  description: Retrieve stored instrument tokens for cards on file.
  name: Geidea Tokenization API
  slug: geidea-tokenization-api
- baseURL: https://api.merchant.geidea.net
  baseurl_source: declared
  description: Capture, void, refund, cancel, and fetch transactions and orders.
  name: Geidea Transaction Management API
  slug: geidea-transaction-management-api
artifact_total: 18
collections:
- collection_type: open
  name: Geidea Payment Gateway Checkout API
  slug: open-geidea-checkout-api
- collection_type: open
  name: Geidea Payment Gateway Checkout Direct API API
  slug: open-geidea-direct-api-api
- collection_type: open
  name: Geidea Payment Gateway Checkout Tokenization API
  slug: open-geidea-tokenization-api
- collection_type: open
  name: Geidea Payment Gateway Checkout Transaction Management API
  slug: open-geidea-transaction-management-api
- collection_type: open
  name: Geidea Payment Gateway API
  slug: open-geidea
common:
- group: other
  href: https://artifacts.apis.io/geidea/capabilities/geidea-capability-edges.yml
  title: Geidea Business Capability Map
  type: CapabilityMap
  url: capabilities/geidea-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/geidea/agentic-access/geidea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geidea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/geidea/security/geidea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geidea-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/geidea/authentication/geidea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geidea-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GeideaSolutions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/geidea
- group: company
  title: ''
  type: Website
  url: https://www.geidea.net
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geidea.net
- group: commercial
  href: https://artifacts.apis.io/geidea/plans/geidea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geidea-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/geidea/rate-limits/geidea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geidea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/geidea/finops/geidea-finops.yml
  title: ''
  type: FinOps
  url: finops/geidea-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://geidea.net/merchants/en/about-us/news-room.html
created: '2026-07-12'
description: Geidea is a Saudi-headquartered fintech and payments platform serving merchants across the MENA region (Saudi Arabia, Egypt, and the UAE). Its Payment Gateway lets merchants accept card and wallet payments through a hosted Geidea Checkout (HPP) page or a server-to-server Direct API for PCI-DSS-compliant merchants, covering the full transaction lifecycle - create session, 3-D Secure authentication, pay, capture, void, refund, cancel, tokenization, Pay by Link, and Pay by Invoice - with support for mada, Visa, Mastercard, Apple Pay, Google Pay, Meeza QR, and BNPL. Payments are authenticated with a merchant public key and API password over HTTP Basic auth plus an HMAC request signature, and results are delivered back to merchants via webhook (callback) notifications.
finops:
- has_sources: true
  method: generated
  name: Geidea Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: geidea-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geidea.png
layout: provider
modified: '2026-09-16'
name: Geidea
nav: Providers
network: true
overview: 'Geidea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Checkout API, Direct API, Tokenization API, and 3 more. Tagged areas include Payments, Payment Gateway, Saudi Arabia, Egypt, and MENA.


  The Geidea catalog on APIs.io includes 1 Spectral governance ruleset.


  Geidea''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Geidea Plans Pricing
  plan_count: 2
  slug: geidea-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Geidea Rate Limits
  slug: geidea-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Geidea API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: geidea-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.8
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - middle-east
    - north-africa
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geidea/geidea-2026-07-25T215522.png
security:
- kind: authentication
  name: Geidea Authentication
  slug: geidea-authentication
  summary_line: http/signature · 2 schemes
- kind: domain-security
  name: Geidea Domain Security
  slug: geidea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geidea
tags:
- Payments
- Payment Gateway
- Saudi Arabia
- Egypt
- MENA
- mada
- Cards
- Point-of-Sale
- Checkout
- Fintech
website: https://www.geidea.net
---
