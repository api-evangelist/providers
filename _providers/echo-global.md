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
  band: agent-aware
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Echo Global Logistics Agentic Access
  operation_count: 14
  slug: echo-global-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 3
apis:
- baseURL: https://api.echo.com
  baseurl_source: declared
  description: GET and POST to shipment documents endpoints.
  name: Echo Global Logistics Documents API
  slug: echo-global-documents-api
- baseURL: https://api.echo.com
  baseurl_source: declared
  conformant_ops: 1
  description: The health API from Echo Global Logistics — 1 operation(s) for health.
  name: Echo Global Logistics Health API
  slug: echo-global-health-api
- baseURL: https://api.echo.com
  baseurl_source: declared
  description: GET to ping endpoints.
  name: Echo Global Logistics Ping API
  slug: echo-global-ping-api
- baseURL: https://api.echo.com
  baseurl_source: declared
  description: GET and POST to query shipment details endpoints.
  name: Echo Global Logistics Query API
  slug: echo-global-query-api
- baseURL: https://api.echo.com
  baseurl_source: declared
  description: Used for creating and retrieving quotes.
  name: Echo Global Logistics Quotes API
  slug: echo-global-quotes-api
- baseURL: https://api.echo.com
  baseurl_source: declared
  description: GET and POST to shipment rates endpoints.
  name: Echo Global Logistics Rates API
  slug: echo-global-rates-api
- baseURL: https://api.echo.com
  baseurl_source: declared
  description: GET and POST to shipment endpoints.
  name: Echo Global Logistics Shipments API
  slug: echo-global-shipments-api
- baseURL: https://api.echo.com
  baseurl_source: declared
  description: Obtaining and using tokens
  name: Echo Global Logistics Token API
  slug: echo-global-token-api
- description: Echo supports system-to-system EDI integration alongside its REST APIs via the EchoSync platform, enabling shippers, carriers, third parties, and TMS software to exchange transactional data with Echo'
  name: Echo EDI Integration
  slug: edi
- description: OAuth 2.0 authorization endpoint that issues bearer tokens consumed by the EchoSync Customer API and Carrier API. Existing partners request credentials via their Echo sales representative or info@echo
  name: EchoSync Authorizer API
  slug: authorizer-api
- description: Shipper-facing REST API providing rapid access to competitive truckload quotes and rates 24/7/365, load creation, tracking, and document retrieval. Authentication uses OAuth 2.0 bearer tokens issued b
  name: EchoSync Customer API
  slug: customer-api
- description: 'Carrier-facing REST API enabling carriers to view available truck loads in real time, place offers, and book loads using Echo''s Book It Now feature. Authentication uses OAuth 2.0 bearer tokens issued '
  name: EchoSync Carrier API
  slug: carrier-api
- description: TMS partner integration API providing seamless load creation (Truckload, LTL, and Partial), LTL freight rating, real-time tracking, and document retrieval. Aimed at third-party TMS platforms and manag
  name: EchoSync Partner-Connect API
  slug: partner-connect-api
artifact_total: 37
collections:
- collection_type: open
  name: Echo Authorizer documents API
  slug: open-echo-global-documents-api
- collection_type: open
  name: Echo Authorizer documents health API
  slug: open-echo-global-health-api
- collection_type: open
  name: Echo Authorizer documents ping API
  slug: open-echo-global-ping-api
- collection_type: open
  name: Echo Authorizer documents query API
  slug: open-echo-global-query-api
- collection_type: open
  name: Echo Authorizer documents quotes API
  slug: open-echo-global-quotes-api
- collection_type: open
  name: Echo Authorizer documents rates API
  slug: open-echo-global-rates-api
- collection_type: open
  name: Echo Authorizer documents shipments API
  slug: open-echo-global-shipments-api
- collection_type: open
  name: Echo Authorizer documents token API
  slug: open-echo-global-token-api
common:
- group: other
  href: https://artifacts.apis.io/echo-global/capabilities/echo-global-capability-edges.yml
  title: Echo Global Logistics Business Capability Map
  type: CapabilityMap
  url: capabilities/echo-global-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/echo-global/agentic-access/echo-global-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/echo-global-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/echo-global/security/echo-global-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/echo-global-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/echo-global/security/echo-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echo-global-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/echo-global/authentication/echo-global-authentication.yml
  title: ''
  type: Authentication
  url: authentication/echo-global-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.echo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.echo.com/technology/integrations/echosync/documentation/
- group: company
  title: ''
  type: Blog
  url: https://www.echo.com/resources/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/echo-global-logistics
- group: other
  title: ''
  type: X
  url: https://x.com/echologistics
- group: commercial
  title: ''
  type: Pricing
  url: https://www.echo.com/shippers/get-a-quote/
- group: commercial
  href: https://artifacts.apis.io/echo-global/plans/echo-global-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/echo-global-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/echo-global/rate-limits/echo-global-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/echo-global-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/echo-global/finops/echo-global-finops.yml
  title: ''
  type: FinOps
  url: finops/echo-global-finops.yml
- group: start
  title: ''
  type: Portal
  url: https://www.echo.com/technology/integrations/echosync/
- group: docs
  title: ''
  type: APIReference
  url: https://app.swaggerhub.com/organizations/EchoGlobalLogistics
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EchoGlobalLogistics
created: '2026-06-13'
description: Tech-enabled freight brokerage with REST APIs for shipping quotes, booking LTL and FTL shipments, tracking deliveries, and managing carrier relationships. The EchoSync API suite includes the Partner-Connect API for load creation and LTL rating, the Customer API for truckload quoting, the Carrier API for digital freight marketplace access, and an Authorizer API for OAuth 2.0 token management.
examples:
- key_count: 4
  name: Create Ltl Shipment
  slug: create-ltl-shipment
- key_count: 4
  name: Create Truckload Quote
  slug: create-truckload-quote
- key_count: 5
  name: Get Oauth Token
  slug: get-oauth-token
- key_count: 4
  name: Search Available Loads
  slug: search-available-loads
finops:
- has_sources: false
  method: generated
  name: Echo Global Logistics Finops
  primary_unit: ''
  service_category: ''
  slug: echo-global-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/echo-global.png
json_schemas:
- name: Load
  property_count: 9
  slug: load
- name: Quote
  property_count: 11
  slug: quote
- name: Shipment
  property_count: 10
  slug: shipment
jsonld:
- class_count: 16
  name: Echo Global Context
  property_count: 0
  slug: echo-global
layout: provider
modified: '2026-06-13'
name: Echo Global Logistics
nav: Providers
network: true
overview: 'Echo Global Logistics publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Documents API, Health API, Ping API, and 10 more. Tagged areas include Freight, Logistics, Shipping, LTL, and Truckload.


  The Echo Global Logistics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Echo Global Logistics'' developer surface includes authentication, documentation, engineering blog, pricing, developer portal, API reference, and 11 more developer resources.'
plans:
- name: Echo Global Logistics Plans Pricing
  plan_count: 3
  slug: echo-global-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Echo Global Logistics Rate Limits
  slug: echo-global-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Echo Global Logistics — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: echo-global-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.61
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 60.2
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 21.4
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/echo-global/echo-global-2026-06-20T180419.png
security:
- kind: authentication
  name: Echo Global Logistics Authentication
  slug: echo-global-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Echo Global Logistics Domain Security
  slug: echo-global-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Echo Global Logistics Vulnerability Disclosure
  slug: echo-global-vulnerability-disclosure
  summary_line: no policy recorded
slug: echo-global
tags:
- Freight
- Logistics
- Shipping
- LTL
- Truckload
- Freight Brokerage
- Transportation
- Supply Chain
website: https://www.echo.com/
---
