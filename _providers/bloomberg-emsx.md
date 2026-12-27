---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Bloomberg EMSX Agentic Access
  operation_count: 19
  slug: bloomberg-emsx-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- description: 'BLPAPI request/response and subscription services (//blp/emapisvc, //blp/emapisvc_beta) for buy-side and sell-side order and route management: CreateOrder, RouteEx, ModifyOrder, CancelRouteEx, DeleteO'
  name: Bloomberg EMSX API
  slug: bloomberg-emsx-api
- baseURL: https://api.bloomberg.com/emsxapi/v1
  baseurl_source: declared
  description: Query available brokers and broker strategies
  name: Bloomberg EMSX Brokers API
  slug: bloomberg-emsx-brokers-api
- baseURL: https://api.bloomberg.com/emsxapi/v1
  baseurl_source: declared
  description: Retrieve available order and route fields
  name: Bloomberg EMSX Field Lists API
  slug: bloomberg-emsx-field-lists-api
- baseURL: https://api.bloomberg.com/emsxapi/v1
  baseurl_source: declared
  description: Query and monitor trade executions and fills
  name: Bloomberg EMSX Fills API
  slug: bloomberg-emsx-fills-api
- baseURL: https://api.bloomberg.com/emsxapi/v1
  baseurl_source: declared
  description: Create, modify, delete, and query trading orders
  name: Bloomberg EMSX Orders API
  slug: bloomberg-emsx-orders-api
- baseURL: https://api.bloomberg.com/emsxapi/v1
  baseurl_source: declared
  description: Create, modify, delete, and manage order routes to brokers
  name: Bloomberg EMSX Routes API
  slug: bloomberg-emsx-routes-api
- baseURL: https://api.bloomberg.com/emsxapi/v1
  baseurl_source: declared
  description: Manage EMSX trading teams
  name: Bloomberg EMSX Teams API
  slug: bloomberg-emsx-teams-api
artifact_total: 26
collections:
- collection_type: open
  name: Bloomberg EMSX Trading Brokers API
  slug: open-bloomberg-emsx-brokers-api
- collection_type: open
  name: Bloomberg EMSX Trading Brokers Field Lists API
  slug: open-bloomberg-emsx-field-lists-api
- collection_type: open
  name: Bloomberg EMSX Trading Brokers Fills API
  slug: open-bloomberg-emsx-fills-api
- collection_type: open
  name: Bloomberg EMSX Trading Brokers Orders API
  slug: open-bloomberg-emsx-orders-api
- collection_type: open
  name: Bloomberg EMSX Trading Brokers Routes API
  slug: open-bloomberg-emsx-routes-api
- collection_type: open
  name: Bloomberg EMSX Trading Brokers Teams API
  slug: open-bloomberg-emsx-teams-api
- collection_type: open
  name: Bloomberg EMSX Trading API
  slug: open-bloomberg-emsx-trading
common:
- group: design
  href: https://artifacts.apis.io/bloomberg-emsx/conventions/bloomberg-emsx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bloomberg-emsx-conventions.yml
- group: start
  href: https://artifacts.apis.io/bloomberg-emsx/sandbox/bloomberg-emsx-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bloomberg-emsx-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/bloomberg-emsx/lifecycle/bloomberg-emsx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bloomberg-emsx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-emsx/errors/bloomberg-emsx-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bloomberg-emsx-error-codes.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-emsx/well-known/bloomberg-emsx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-emsx-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-emsx/well-known/bloomberg-emsx-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-emsx-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-emsx/well-known/bloomberg-emsx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-emsx-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-emsx/hosts/bloomberg-emsx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-emsx-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-emsx/vendors/bloomberg-emsx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-emsx-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-emsx/plans/bloomberg-emsx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-emsx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-emsx/rate-limits/bloomberg-emsx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-emsx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-emsx/finops/bloomberg-emsx-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-emsx-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  href: https://artifacts.apis.io/bloomberg-emsx/capabilities/bloomberg-emsx-capability-edges.yml
  title: Bloomberg EMSX Business Capability Map
  type: CapabilityMap
  url: capabilities/bloomberg-emsx-capability-edges.yml
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-emsx/security/bloomberg-emsx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-emsx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-emsx/security/bloomberg-emsx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-emsx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-emsx/authentication/bloomberg-emsx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomberg-emsx-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://emsx-api-doc.readthedocs.io/en/latest/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-emsx/terms/bloomberg-emsx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-emsx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-emsx/eligibility/bloomberg-emsx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-emsx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-emsx/ai-preferences/bloomberg-emsx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-emsx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-emsx/data-license/bloomberg-emsx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-emsx-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: EMSX API is a BLPAPI service (//blp/emapisvc) documented only as the human-readable EMSX API Programmers Guide on readthedocs; there is no HTTP surface or published schema, and the previously catalogued api.bloomberg.com/emsxapi/v1 REST contract was not Bloomberg's and was removed.
  evidence:
  - status: 200
    url: https://emsx-api-doc.readthedocs.io/en/latest/programmable/description.html
  - status: 404
    url: https://emsx-api-doc.readthedocs.io/llms.txt
  - status: 403
    url: https://api.bloomberg.com/emsxapi/v1
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-01'
description: Bloomberg EMSX API is the programmable interface to Bloomberg's Execution Management System (EMSX<GO>). It is a Bloomberg API 3.0 (BLPAPI) event-driven service, //blp/emapisvc in production and //blp/emapisvc_beta for testing, available as a desktop API through the Terminal's BBCOMM and as a server-side API, with request/response services for creating, routing, modifying and cancelling orders and subscriptions for order and route updates. It is not an HTTP/REST API.
finops:
- has_sources: false
  method: generated
  name: Bloomberg EMSX Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-emsx-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-emsx.png
json_schemas:
- name: Bloomberg EMSX Fill
  property_count: 17
  slug: bloomberg-emsx-fill
- name: Bloomberg EMSX Order
  property_count: 23
  slug: bloomberg-emsx-order
- name: Bloomberg EMSX Route
  property_count: 24
  slug: bloomberg-emsx-route
jsonld:
- class_count: 0
  name: Bloomberg Emsx Context
  property_count: 6
  slug: bloomberg-emsx-context
layout: provider
modified: '2026-11-25'
name: Bloomberg EMSX
nav: Providers
network: true
overview: 'Bloomberg EMSX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Brokers API, Field Lists API, Fills API, and 4 more. Tagged areas include Bloomberg, Execution Management, Financial Services, Order Management, and Trading.


  The Bloomberg EMSX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bloomberg EMSX''s developer surface includes sandbox, authentication, developer portal, documentation, support, and 23 more developer resources.'
plans:
- name: Bloomberg EMSX Plans Pricing
  plan_count: 3
  slug: bloomberg-emsx-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Bloomberg EMSX Rate Limits
  slug: bloomberg-emsx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bloomberg EMSX — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bloomberg-emsx-jsonschema-spectral-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.49
  coverage:
    artifact_dirs: 29
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 65.2
    developer_ergonomics: 60.5
    discoverability: 67.9
    operational_transparency: 21.4
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bloomberg-emsx/bloomberg-emsx-2026-07-25T203400.png
security:
- kind: authentication
  name: Bloomberg EMSX Authentication
  slug: bloomberg-emsx-authentication
  summary_line: bloomberg-session · 2 schemes
- kind: domain-security
  name: Bloomberg EMSX Domain Security
  slug: bloomberg-emsx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg EMSX Vulnerability Disclosure
  slug: bloomberg-emsx-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-emsx
tags:
- Bloomberg
- Execution Management
- Financial Services
- Order Management
- Trading
website: https://bloomberg.com
---
