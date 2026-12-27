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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Instamojo Agentic Access
  operation_count: 10
  slug: instamojo-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.instamojo.com/v2/
  baseurl_source: declared
  description: OAuth2 token generation for API access
  name: Instamojo Authentication API
  slug: instamojo-authentication-api
- baseURL: https://api.instamojo.com/v2/
  baseurl_source: declared
  description: Create and manage orders
  name: Instamojo Orders API
  slug: instamojo-orders-api
- baseURL: https://api.instamojo.com/v2/
  baseurl_source: declared
  description: Create and manage payment requests
  name: Instamojo Payment Requests API
  slug: instamojo-payment-requests-api
- baseURL: https://api.instamojo.com/v2/
  baseurl_source: declared
  description: Retrieve payment details
  name: Instamojo Payments API
  slug: instamojo-payments-api
- baseURL: https://api.instamojo.com/v2/
  baseurl_source: declared
  description: Create and retrieve refunds
  name: Instamojo Refunds API
  slug: instamojo-refunds-api
artifact_total: 23
collections:
- collection_type: open
  name: Instamojo Payments Authentication API
  slug: open-instamojo-authentication-api
- collection_type: open
  name: Instamojo Payments Authentication Orders API
  slug: open-instamojo-orders-api
- collection_type: open
  name: Instamojo Payments Authentication Payment Requests API
  slug: open-instamojo-payment-requests-api
- collection_type: open
  name: Instamojo Authentication Payments API
  slug: open-instamojo-payments-api
- collection_type: open
  name: Instamojo Payments Authentication Refunds API
  slug: open-instamojo-refunds-api
common:
- group: other
  href: https://artifacts.apis.io/instamojo/capabilities/instamojo-capability-edges.yml
  title: Instamojo Business Capability Map
  type: CapabilityMap
  url: capabilities/instamojo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/instamojo/agentic-access/instamojo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instamojo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/instamojo/security/instamojo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instamojo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/instamojo/authentication/instamojo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instamojo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.instamojo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.instamojo.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Instamojo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instamojo
- group: company
  title: ''
  type: Blog
  url: https://www.instamojo.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instamojo.com/pricing/
- group: other
  title: ''
  type: X
  url: https://twitter.com/instamojo
- group: commercial
  href: https://artifacts.apis.io/instamojo/plans/instamojo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instamojo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/instamojo/rate-limits/instamojo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instamojo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/instamojo/finops/instamojo-finops.yml
  title: ''
  type: FinOps
  url: finops/instamojo-finops.yml
created: '2026-06-13'
description: Indian digital payments and e-commerce platform with a REST API for payment requests, refunds, store products, order management, and mobile payment links. Trusted by over 1.2 million Indian small businesses.
examples:
- key_count: 4
  name: Create Payment Request
  slug: create-payment-request
- key_count: 4
  name: Create Refund
  slug: create-refund
- key_count: 4
  name: Generate Access Token
  slug: generate-access-token
finops:
- has_sources: false
  method: generated
  name: Instamojo Finops
  primary_unit: ''
  service_category: ''
  slug: instamojo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instamojo.png
json_schemas:
- name: Instamojo Payment Request
  property_count: 16
  slug: payment-request
- name: Instamojo Refund
  property_count: 8
  slug: refund
jsonld:
- class_count: 1
  name: Instamojo Context
  property_count: 29
  slug: instamojo-context
layout: provider
modified: '2026-06-13'
name: Instamojo
nav: Providers
network: true
overview: 'Instamojo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Orders API, Payment Requests API, and 2 more. Tagged areas include Payments, E-Commerce, India, Payment Gateway, and Payment Links.


  The Instamojo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Instamojo''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Instamojo Plans Pricing
  plan_count: 8
  slug: instamojo-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Instamojo Rate Limits
  slug: instamojo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Instamojo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: instamojo-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.67
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 63.7
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instamojo/instamojo-2026-06-20T183413.png
security:
- kind: authentication
  name: Instamojo Authentication
  slug: instamojo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Instamojo Domain Security
  slug: instamojo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instamojo
tags:
- Payments
- E-Commerce
- India
- Payment Gateway
- Payment Links
- Refunds
- Order
website: https://www.instamojo.com/
---
