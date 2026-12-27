---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Tango Card Agentic Access
  operation_count: 46
  slug: tango-card-agentic-access
  summary_line: 46 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Manage customer accounts and balances
  name: Tango Card Accounts API
  slug: tango-card-accounts-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Reward brand category information
  name: Tango Card Brand Categories API
  slug: tango-card-brand-categories-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Reward catalog access
  name: Tango Card Catalog API
  slug: tango-card-catalog-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Choice product management
  name: Tango Card Choice Products API
  slug: tango-card-choice-products-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Supported reward countries
  name: Tango Card Countries & Currencies API
  slug: tango-card-countries-currencies-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Credential type definitions
  name: Tango Card Credential Types API
  slug: tango-card-credential-types-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Manage platform customers
  name: Tango Card Customers API
  slug: tango-card-customers-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Email and digital template management
  name: Tango Card Digital Templates API
  slug: tango-card-digital-templates-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Currency exchange rates
  name: Tango Card Exchange Rates API
  slug: tango-card-exchange-rates-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Credit card deposits, registrations, and fund transfers
  name: Tango Card Fund Management API
  slug: tango-card-fund-management-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Order line item management and actions
  name: Tango Card Line Items API
  slug: tango-card-line-items-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Account low balance alert configuration
  name: Tango Card Low Balance Alerts API
  slug: tango-card-low-balance-alerts-api
- baseURL: https://api.tangocard.com/raas/v2
  baseurl_source: declared
  description: Reward order creation and management
  name: Tango Card Orders API
  slug: tango-card-orders-api
artifact_total: 42
collections:
- collection_type: open
  name: Tango RaaS Accounts API
  slug: open-tango-card-accounts-api
- collection_type: open
  name: Tango RaaS Accounts Brand Categories API
  slug: open-tango-card-brand-categories-api
- collection_type: open
  name: Tango RaaS Accounts Catalog API
  slug: open-tango-card-catalog-api
- collection_type: open
  name: Tango RaaS Accounts Choice Products API
  slug: open-tango-card-choice-products-api
- collection_type: open
  name: Tango RaaS Accounts Countries & Currencies API
  slug: open-tango-card-countries-currencies-api
- collection_type: open
  name: Tango RaaS Accounts Credential Types API
  slug: open-tango-card-credential-types-api
- collection_type: open
  name: Tango RaaS Accounts Customers API
  slug: open-tango-card-customers-api
- collection_type: open
  name: Tango RaaS Accounts Digital Templates API
  slug: open-tango-card-digital-templates-api
- collection_type: open
  name: Tango RaaS Accounts Exchange Rates API
  slug: open-tango-card-exchange-rates-api
- collection_type: open
  name: Tango RaaS Accounts Fund Management API
  slug: open-tango-card-fund-management-api
- collection_type: open
  name: Tango RaaS Accounts Line Items API
  slug: open-tango-card-line-items-api
- collection_type: open
  name: Tango RaaS Accounts Low Balance Alerts API
  slug: open-tango-card-low-balance-alerts-api
- collection_type: open
  name: Tango RaaS Accounts Orders API
  slug: open-tango-card-orders-api
common:
- group: agent
  href: https://artifacts.apis.io/tango-card/agentic-access/tango-card-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tango-card-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tango-card/security/tango-card-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tango-card-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tango-card/authentication/tango-card-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tango-card-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tango-card/scopes/tango-card-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tango-card-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.tangocard.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tangocard.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/tangocard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tango-card-inc
- group: company
  title: ''
  type: Blog
  url: https://www.tangocard.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tangocard.com/solutions/raas-api
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tango.us/
- group: other
  title: ''
  type: X
  url: https://x.com/tangocard
- group: commercial
  href: https://artifacts.apis.io/tango-card/plans/tango-card-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tango-card-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tango-card/rate-limits/tango-card-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tango-card-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tango-card/finops/tango-card-finops.yml
  title: ''
  type: FinOps
  url: finops/tango-card-finops.yml
created: '2026-06-13'
description: Tango Card is a digital rewards and gift card distribution platform providing a REST API (Rewards as a Service, RaaS) for sending gift cards, managing reward orders, tracking delivery, and accessing a global catalog of 3,100+ reward options including e-gift cards, prepaid cards, and charitable donations.
examples:
- key_count: 13
  name: Catalog Item Example
  slug: catalog-item-example
- key_count: 3
  name: Create Account Request
  slug: create-account-request
- key_count: 2
  name: Create Customer Request
  slug: create-customer-request
- key_count: 9
  name: Create Order Request
  slug: create-order-request
- key_count: 13
  name: Create Order Response
  slug: create-order-response
finops:
- has_sources: false
  method: generated
  name: Tango Card Finops
  primary_unit: ''
  service_category: ''
  slug: tango-card-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tango-card.png
json_schemas:
- name: Tango RaaS Catalog Item
  property_count: 13
  slug: tango-raas-catalog-item
- name: Tango RaaS Order
  property_count: 13
  slug: tango-raas-order
jsonld:
- class_count: 11
  name: Tango Raas Context
  property_count: 34
  slug: tango-raas-context
layout: provider
modified: '2026-06-13'
name: Tango Card
nav: Providers
network: true
overview: 'Tango Card publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Brand Categories API, Catalog API, and 10 more. Tagged areas include Gift Cards, Rewards, Incentives, Digital Rewards, and Prepaid Cards.


  The Tango Card catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tango Card''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Tango Card Plans Pricing
  plan_count: 1
  slug: tango-card-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Tango Card Rate Limits
  slug: tango-card-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tango Card — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tango-card-jsonschema-spectral-rules
scopes:
- name: Tango Card Scopes
  scope_count: 1
  slug: tango-card-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 19.5
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 59.4
    developer_ergonomics: 26.7
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tango-card/tango-card-2026-06-20T194915.png
security:
- kind: authentication
  name: Tango Card Authentication
  slug: tango-card-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Tango Card Domain Security
  slug: tango-card-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tango-card
tags:
- Gift Cards
- Rewards
- Incentives
- Digital Rewards
- Prepaid Cards
- Payments
- Loyalty
- Loyalty & Incentives
website: https://www.tangocard.com
---
