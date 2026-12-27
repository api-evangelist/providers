---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Flipkart Marketplace Seller API (v3) lets sellers and integration partners manage listings, orders, shipments, returns, and reports on the Flipkart marketplace programmatically. It is a REST API h
  name: Flipkart Marketplace Seller API
  slug: flipkart-marketplace-seller-api
artifact_total: 6
asyncapis:
- description: ''
  name: Flipkart Notifications Webhooks
  slug: flipkart-notifications-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/flipkart/security/flipkart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipkart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flipkart.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://seller.flipkart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://seller.flipkart.com/api-docs/FMSAPI.html
- group: docs
  title: ''
  type: APIReference
  url: https://seller.flipkart.com/api-docs/FMSAPI.html
- group: operate
  title: ''
  type: Support
  url: https://seller.flipkart.com/index.html#help/gstin
- group: start
  title: ''
  type: SignUp
  url: https://seller.flipkart.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flipkart.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flipkart.com/pages/privacypolicy
- group: auth
  href: https://artifacts.apis.io/flipkart/authentication/flipkart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flipkart-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flipkart/scopes/flipkart-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flipkart-scopes.yml
- group: design
  href: https://artifacts.apis.io/flipkart/conventions/flipkart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flipkart-conventions.yml
- group: design
  href: https://artifacts.apis.io/flipkart/lifecycle/flipkart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flipkart-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/flipkart/security/flipkart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipkart-domain-security.yml
- group: design
  href: https://artifacts.apis.io/flipkart/asyncapi/flipkart-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flipkart-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/flipkart/mcp/flipkart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flipkart-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flipkart/llms/flipkart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flipkart-llms.txt
- group: commercial
  href: https://artifacts.apis.io/flipkart/terms/flipkart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flipkart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flipkart/privacy/flipkart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flipkart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flipkart/eligibility/flipkart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flipkart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flipkart/ai-preferences/flipkart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flipkart-ai-preferences.yml
created: '2026-07-17'
description: 'Flipkart is one of India''s largest e-commerce marketplaces, headquartered in Bengaluru and majority-owned by Walmart. For third-party developers and sellers it publishes the Flipkart Marketplace Seller API (v3), an OAuth 2.0 protected REST API hosted at api.flipkart.net that covers listing management, order and shipment management, returns, and report generation, plus an Order Management Notification (webhook) service for order events. Flipkart also runs an affiliate program with its own tooling. This profile captures Flipkart''s public developer surface: the seller API, its OAuth authentication and scopes, conventions, lifecycle, and domain security posture.'
image: https://logo.clearbit.com/flipkart.com
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 5 tools listed. A candidate, not confirmed as published by the provider.
  name: Flipkart MCP Server
  slug: flipkart
modified: '2026-07-19'
name: Flipkart
nav: Providers
network: true
overview: 'Flipkart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Marketplace, and Retail.


  The Flipkart catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Flipkart''s developer surface includes documentation, API reference, support, signup flow, authentication, and 16 more developer resources.'
random_paper: 21
scopes:
- name: Flipkart Scopes
  scope_count: 2
  slug: flipkart-scopes
  summary_line: 2 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 34.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 36.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flipkart/flipkart-2026-07-25T214803.png
security:
- kind: authentication
  name: Flipkart Authentication
  slug: flipkart-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Flipkart Domain Security
  slug: flipkart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flipkart
tags:
- Company
- Consumer
- E-Commerce
- Marketplace
- Retail
- Sellers
- Order
- Fulfillment
- India
- OAuth
- Authentication
website: https://www.flipkart.com/
---
