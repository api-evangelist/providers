---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
- acting_count: 9
  human_in_the_loop: 0
  name: MyFatoorah Agentic Access
  operation_count: 14
  slug: myfatoorah-agentic-access
  summary_line: 14 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.myfatoorah.com/v2
  baseurl_source: declared
  description: Create invoices and payment links.
  name: MyFatoorah Invoicing API
  slug: myfatoorah-invoicing-api
- baseURL: https://api.myfatoorah.com/v2
  baseurl_source: declared
  description: Inquire on invoice and transaction status.
  name: MyFatoorah Payment Status API
  slug: myfatoorah-payment-status-api
- baseURL: https://api.myfatoorah.com/v2
  baseurl_source: declared
  description: Discover payment methods and execute payments against a gateway.
  name: MyFatoorah Payments API
  slug: myfatoorah-payments-api
- baseURL: https://api.myfatoorah.com/v2
  baseurl_source: declared
  description: Recurring card payment management.
  name: MyFatoorah Recurring API
  slug: myfatoorah-recurring-api
- baseURL: https://api.myfatoorah.com/v2
  baseurl_source: declared
  description: Full and partial refunds.
  name: MyFatoorah Refunds API
  slug: myfatoorah-refunds-api
- baseURL: https://api.myfatoorah.com/v2
  baseurl_source: declared
  description: Embedded card-entry sessions and saved-card tokens.
  name: MyFatoorah Sessions API
  slug: myfatoorah-sessions-api
- baseURL: https://api.myfatoorah.com/v2
  baseurl_source: declared
  description: Shipping lookups, charges, and pickups.
  name: MyFatoorah Shipping API
  slug: myfatoorah-shipping-api
- baseURL: https://api.myfatoorah.com/v2
  baseurl_source: declared
  description: Marketplace supplier onboarding and split settlement.
  name: MyFatoorah Suppliers API
  slug: myfatoorah-suppliers-api
- baseURL: https://api.myfatoorah.com/v2
  baseurl_source: declared
  description: Retrieve webhook events triggered by MyFatoorah.
  name: MyFatoorah Webhooks API
  slug: myfatoorah-webhooks-api
artifact_total: 26
collections:
- collection_type: open
  name: MyFatoorah Invoicing API
  slug: open-myfatoorah-invoicing-api
- collection_type: open
  name: MyFatoorah Invoicing Payment Status API
  slug: open-myfatoorah-payment-status-api
- collection_type: open
  name: MyFatoorah Invoicing Payments API
  slug: open-myfatoorah-payments-api
- collection_type: open
  name: MyFatoorah Invoicing Recurring API
  slug: open-myfatoorah-recurring-api
- collection_type: open
  name: MyFatoorah Invoicing Refunds API
  slug: open-myfatoorah-refunds-api
- collection_type: open
  name: MyFatoorah Invoicing Sessions API
  slug: open-myfatoorah-sessions-api
- collection_type: open
  name: MyFatoorah Invoicing Shipping API
  slug: open-myfatoorah-shipping-api
- collection_type: open
  name: MyFatoorah Invoicing Suppliers API
  slug: open-myfatoorah-suppliers-api
- collection_type: open
  name: MyFatoorah Invoicing Webhooks API
  slug: open-myfatoorah-webhooks-api
- collection_type: open
  name: MyFatoorah API
  slug: open-myfatoorah
common:
- group: other
  href: https://artifacts.apis.io/myfatoorah/capabilities/myfatoorah-capability-edges.yml
  title: MyFatoorah Business Capability Map
  type: CapabilityMap
  url: capabilities/myfatoorah-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/myfatoorah/agentic-access/myfatoorah-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myfatoorah-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/myfatoorah/security/myfatoorah-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myfatoorah-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/myfatoorah/authentication/myfatoorah-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myfatoorah-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MyFatoorahHub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/myfatoorah
- group: company
  title: ''
  type: Website
  url: https://myfatoorah.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.myfatoorah.com/
- group: commercial
  href: https://artifacts.apis.io/myfatoorah/plans/myfatoorah-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myfatoorah-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/myfatoorah/rate-limits/myfatoorah-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/myfatoorah-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/myfatoorah/finops/myfatoorah-finops.yml
  title: ''
  type: FinOps
  url: finops/myfatoorah-finops.yml
created: '2026-07-12'
description: MyFatoorah is a Kuwait-based online payment gateway and invoicing platform serving merchants across the GCC and wider MENA region (Kuwait, Saudi Arabia, UAE, Qatar, Egypt, Bahrain, Oman, and Jordan). Its REST API lets businesses create invoices and payment links, execute and direct-charge card payments, run embedded checkout sessions, issue refunds, manage recurring payments, onboard marketplace suppliers, calculate shipping, and receive webhook notifications. MyFatoorah aggregates regional and international payment methods including KNET, mada, Benefit, Meeza, OmanNet, Visa, Mastercard, American Express, Apple Pay, Google Pay, and STC Pay. The API is region-scoped - a shared test host plus per-country live hosts - and authenticated with a Bearer API token.
finops:
- has_sources: true
  method: generated
  name: MyFatoorah Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: myfatoorah-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/myfatoorah.png
layout: provider
modified: '2026-07-12'
name: MyFatoorah
nav: Providers
network: true
overview: 'MyFatoorah publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Invoicing API, Payment Status API, Payments API, and 6 more. Tagged areas include Payments, Payment Gateway, Kuwait, GCC, and MENA.


  The MyFatoorah catalog on APIs.io includes 1 Spectral governance ruleset.


  MyFatoorah''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: MyFatoorah Plans Pricing
  plan_count: 3
  slug: myfatoorah-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: MyFatoorah Rate Limits
  slug: myfatoorah-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: MyFatoorah API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 1
  slug: myfatoorah-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kuwait
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/myfatoorah/myfatoorah-2026-08-07T184520.png
security:
- kind: authentication
  name: MyFatoorah Authentication
  slug: myfatoorah-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MyFatoorah Domain Security
  slug: myfatoorah-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myfatoorah
tags:
- Payments
- Payment Gateway
- Kuwait
- GCC
- MENA
- KNET
- mada
- Invoices
- Cards
- Fintech
website: https://myfatoorah.com/
---
