---
access_model:
  confidence: high
  label: Custom / business relationship — no public plans or pricing published
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - https://developer.fleet.bp.com/DE/apis
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The bp API Marketplace is a white-labelled RapidAPI Enterprise Hub developer portal for BP's digital APIs. It provides API discovery, a testing playground, documentation, usage monitoring, error and l
  name: BP API Marketplace
  slug: bp-api-marketplace
- baseURL: https://api.fleet.bp.com/authentication/v1.0/
  baseurl_source: declared
  description: The Cards API from BP — 1 operation(s) for cards.
  name: BP Cards API
  phrasing_intents:
  - id: getCards
    intent: List cards modified in a date range
    question: Which cards were created or changed between two dates?
  phrasing_ops: 1
  slug: bp-cards-api
- baseURL: https://api.fleet.bp.com/authentication/v1.0/
  baseurl_source: declared
  description: The Fueling API from BP — 2 operation(s) for fueling.
  name: BP Fueling API
  phrasing_intents:
  - id: postFueling
    intent: Start a fueling transaction
    question: How do I start a fueling transaction at a pump?
  - id: getFueling
    intent: Get a fueling transaction
    question: How do I look up a fueling transaction by its transaction ID?
  - id: putFuelingCancel
    intent: Cancel a fueling transaction
    question: How do I cancel a fueling transaction?
  phrasing_ops: 3
  slug: bp-fueling-api
- baseURL: https://api.fleet.bp.com/authentication/v1.0/
  baseurl_source: declared
  description: The OpenApiInvoices API from BP — 1 operation(s) for openapiinvoices.
  name: BP Open API Invoices API
  phrasing_intents:
  - id: getInvoices
    intent: List invoices
    question: Which invoices have been issued to a given authority?
  phrasing_ops: 1
  slug: bp-openapiinvoices-api
- baseURL: https://api.fleet.bp.com/authentication/v1.0/
  baseurl_source: declared
  description: The OpenApiTransactions API from BP — 1 operation(s) for openapitransactions.
  name: BP Open API Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List transactions
    question: Which transactions were processed by a given authority?
  phrasing_ops: 1
  slug: bp-openapitransactions-api
- baseURL: https://api.fleet.bp.com/authentication/v1.0/
  baseurl_source: declared
  description: The SiteDiscovery API from BP — 2 operation(s) for sitediscovery.
  name: BP Site Discovery API
  phrasing_intents:
  - id: getSites
    intent: Find gas stations within a radius
    question: Which gas stations are within a radius of my location?
  - id: getSitesBySiteId
    intent: Get a gas station by ID
    question: How do I look up one fuel site by its ID?
  phrasing_ops: 2
  slug: bp-sitediscovery-api
- baseURL: https://api.fleet.bp.com/authentication/v1.0/
  baseurl_source: declared
  description: The Token API from BP — 1 operation(s) for token.
  name: BP Token API
  phrasing_intents:
  - id: postToken
    intent: Create a token for a client
    question: How do I get a token to call the API for my client?
  phrasing_ops: 1
  slug: bp-token-api
- baseURL: https://api.fleet.bp.com/authentication/v1.0/
  baseurl_source: declared
  description: The Health Check API from BP — 1 operation(s) for health check.
  name: BP Health Check API
  phrasing_intents:
  - id: getHealthCheck
    intent: Check the service health
    question: Is the Pay@Pump service up?
  phrasing_ops: 1
  slug: bp-health-check-api
- baseURL: https://api.fleet.bp.com/authentication/v1.0/
  baseurl_source: declared
  description: The Payment Method API from BP — 1 operation(s) for payment method.
  name: BP Payment Method API
  phrasing_intents:
  - id: postPaymentMethod
    intent: Add a payment method
    question: How do I save a card or bank account for a customer?
  - id: deletePaymentMethod
    intent: Remove a payment method
    question: How do I remove a card or bank account from a customer?
  phrasing_ops: 2
  slug: bp-payment-method-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/bp/overlays/bp-fleet-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bp-fleet-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bp/overlays/bp-fleet-card-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bp-fleet-card-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bp/overlays/bp-fleet-invoice-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bp-fleet-invoice-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bp/overlays/bp-fleet-transaction-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bp-fleet-transaction-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bp/overlays/bp-fleet-retail-site-information-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bp-fleet-retail-site-information-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bp/overlays/bp-fleet-aral-appconnect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bp-fleet-aral-appconnect-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bp/security/bp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bp-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bp
- group: company
  title: ''
  type: Website
  url: https://www.bp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bp.com/hub
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.bp.com/en/global/corporate/investors.html
- group: other
  title: ''
  type: Sustainability
  url: https://www.bp.com/en/global/corporate/sustainability.html
- group: start
  title: ''
  type: Portal
  url: https://developer.fleet.bp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.fleet.bp.com/DE/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fleet.bp.com/DE/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bp.com/bp%20API%20Marketplace%20User%20Guide.pdf
- group: operate
  title: ''
  type: Support
  url: https://developer.fleet.bp.com/DE/support
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.fleet.bp.com/DE/api-status
- group: start
  title: ''
  type: Login
  url: https://api.developer.bp.com/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bp.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bp.com/en/global/privacy/global-products-and-services-notices.html
- group: auth
  title: ''
  type: Security
  url: https://bp.responsibledisclosure.com/hc/en-us
- group: auth
  href: https://artifacts.apis.io/bp/security/bp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bp-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/bp/well-known/bp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bp-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bp/authentication/bp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bp/scopes/bp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bp-scopes.yml
- group: design
  href: https://artifacts.apis.io/bp/errors/bp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bp/conventions/bp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bp-conventions.yml
- group: design
  href: https://artifacts.apis.io/bp/lifecycle/bp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bp/conformance/bp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bp-conformance.yml
- group: start
  href: https://artifacts.apis.io/bp/sandbox/bp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bp-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bp/data-model/bp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bp-data-model.yml
- group: build
  href: https://artifacts.apis.io/bp/packages/bp-packages.yml
  title: ''
  type: Packages
  url: packages/bp-packages.yml
- group: agent
  href: https://artifacts.apis.io/bp/llms/bp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bp-llms.txt
- group: agent
  href: https://artifacts.apis.io/bp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bp/plans/bp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bp/rate-limits/bp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bp/finops/bp-finops.yml
  title: ''
  type: FinOps
  url: finops/bp-finops.yml
- group: agent
  href: https://artifacts.apis.io/bp/mcp/bp-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bp-mcp.yml
- group: other
  href: https://artifacts.apis.io/bp/raml/bp-anypoint-statistics-service.raml
  title: ''
  type: RAML
  url: raml/bp-anypoint-statistics-service.raml
- group: commercial
  href: https://artifacts.apis.io/bp/terms/bp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bp/privacy/bp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bp/eligibility/bp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bp/data-license/bp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bp-data-license.yml
created: '2025-03-01'
description: BP (British Petroleum) is one of the world's largest integrated energy companies, operating in over 70 countries across oil and gas exploration, production, refining, distribution, marketing, petrochemicals, power generation and renewable energy. BP runs two distinct public API surfaces. The bp Open Fleet Developer Portal (developer.fleet.bp.com) publishes six machine-readable OpenAPI 3.0.1 contracts covering fleet-card management, invoicing, fuel transactions, retail site information and Aral AppConnect pay-at-pump authorization, secured with OAuth2 client credentials against api.fleet.bp.com and a matching sandbox. The bp API Marketplace (developer.bp.com) is a white-labelled RapidAPI Enterprise Hub whose catalogue sits behind a login. Access to both is aimed at existing B2B fleet and mobility customers rather than public self-serve signup.
finops:
- has_sources: true
  method: derived
  name: BP Finops
  primary_unit: ''
  service_category: ''
  slug: bp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bp.png
layout: provider
modified: '2026-09-04'
name: BP
nav: Providers
network: true
overview: 'BP publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Cards API, Fueling API, Open API Invoices API, and 6 more. Tagged areas include Energy, Oil, Gas, Renewables, and Developer Platform.


  The BP catalog on APIs.io includes 1 Spectral governance ruleset.


  BP''s developer surface includes developer portal, API reference, getting-started guide, documentation, support, authentication, sandbox, and 38 more developer resources.'
plans:
- name: BP Plans Pricing
  plan_count: 0
  slug: bp-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 6
  name: BP Rate Limits
  slug: bp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: BP API Rules
  rule_count: 45
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 7
  slug: bp-rules
scopes:
- name: BP Scopes
  scope_count: 6
  slug: bp-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.06
      facet: regulatory
      mean: 13.2
      score: 40.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.96
  coverage:
    artifact_dirs: 36
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 41.5
    developer_ergonomics: 52.9
    discoverability: 69.6
    operational_transparency: 57.1
  previous_composite: 49.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 40.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bp/bp-2026-07-25T203719.png
security:
- kind: authentication
  name: BP Authentication
  slug: bp-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BP Domain Security
  slug: bp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BP Vulnerability Disclosure
  slug: bp-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: bp-fleet-authenticate
  slug: bp-fleet-authenticate
  url: https://artifacts.apis.io/bp/skills/bp-fleet-authenticate.md
- name: bp-fleet-fuel-at-pump
  slug: bp-fleet-fuel-at-pump
  url: https://artifacts.apis.io/bp/skills/bp-fleet-fuel-at-pump.md
- name: bp-fleet-reconcile-fleet-spend
  slug: bp-fleet-reconcile-fleet-spend
  url: https://artifacts.apis.io/bp/skills/bp-fleet-reconcile-fleet-spend.md
slug: bp
tags:
- Energy
- Oil
- Gas
- Renewables
- Developer Platform
- Fleet Management
- Fuel Cards
- Mobility
- Retail Fuel
- EV Charging
- Oil and Gas
website: https://www.bp.com
---
