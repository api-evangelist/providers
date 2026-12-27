---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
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
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Billieio Agentic Access
  operation_count: 18
  slug: billieio-agentic-access
  summary_line: 18 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: API reference for Billie payment integration
  name: Billie API
  slug: billie-api
- baseURL: https://paella-sandbox.billie.io/api/v2
  baseurl_source: spec
  description: This API uses OAuth 2.0 for secure authentication. Different keys are used for the `sandbox` and `production` environments. Both systems operate completely independent, however both show largely the s
  name: Billieio Authentication API
  slug: billieio-authentication-api
- baseURL: https://paella-sandbox.billie.io/api/v2
  baseurl_source: spec
  conformant_ops: 0
  description: The Back-end Order Creation API from Billieio — 2 operation(s) for back-end order creation.
  name: Billieio Back-end Order Creation API
  slug: billieio-back-end-order-creation-api
- baseURL: https://paella-sandbox.billie.io/api/v2
  baseurl_source: spec
  description: The Captures API from Billieio — 5 operation(s) for captures.
  name: Billieio Captures API
  slug: billieio-captures-api
- baseURL: https://paella-sandbox.billie.io/api/v2
  baseurl_source: spec
  description: '## To integrate the Billie checkout widget, the following steps are required: 1. Add the Billie checkout widget bundle to your checkout page 2. Provide config data _(with the `session_id` from the ser'
  name: Billieio Front-end Order Creation API
  slug: billieio-front-end-order-creation-api
- baseURL: https://paella-sandbox.billie.io/api/v2
  baseurl_source: spec
  description: The Order Management API from Billieio — 2 operation(s) for order management.
  name: Billieio Order Management API
  slug: billieio-order-management-api
artifact_total: 23
asyncapis:
- description: ''
  name: Billieio Webhooks
  slug: billieio-webhooks
common:
- group: other
  href: https://artifacts.apis.io/billieio/capabilities/billieio-capability-edges.yml
  title: Billieio Business Capability Map
  type: CapabilityMap
  url: capabilities/billieio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/billieio/agentic-access/billieio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/billieio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/billieio/rules/billieio-rules.yml
  title: ''
  type: Spectral
  url: rules/billieio-rules.yml
- group: design
  href: https://artifacts.apis.io/billieio/json-ld/billieio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/billieio-context.jsonld
- group: design
  href: https://artifacts.apis.io/billieio/vocabulary/billieio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/billieio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/billieio/data-model/billieio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/billieio-data-model.yml
- group: design
  href: https://artifacts.apis.io/billieio/errors/billieio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/billieio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/billieio/conformance/billieio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billieio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/billieio/scopes/billieio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/billieio-scopes.yml
- group: auth
  href: https://artifacts.apis.io/billieio/well-known/billieio-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/billieio-www-security.txt
- group: other
  href: https://artifacts.apis.io/billieio/vendors/billieio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/billieio-vendors.yml
- group: design
  href: https://artifacts.apis.io/billieio/asyncapi/billieio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/billieio-webhooks.yml
- group: auth
  title: ''
  type: Security
  url: https://billie.io/coordinated-vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/billieio/authentication/billieio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/billieio-authentication.yml
- group: agent
  href: https://artifacts.apis.io/billieio/llms/billieio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billieio-llms.txt
- group: auth
  href: https://artifacts.apis.io/billieio/well-known/billieio-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/billieio-status-security.txt
- group: auth
  href: https://artifacts.apis.io/billieio/well-known/billieio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/billieio-security.txt
- group: agent
  href: https://artifacts.apis.io/billieio/well-known/billieio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/billieio-well-known.yml
- group: other
  href: https://artifacts.apis.io/billieio/hosts/billieio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/billieio-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.billie.io/s/?language=en_US
- group: operate
  title: ''
  type: StatusPage
  url: https://status.billie.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.billie.io/reference
- group: docs
  title: ''
  type: Documentation
  url: https://docs.billie.io/
- group: auth
  href: https://artifacts.apis.io/billieio/security/billieio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/billieio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/billieio/security/billieio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billieio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.billie.io
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docs.billie.io/mcp
  - status: 401
    url: https://help.billie.io/mcp/v1
  - status: 403
    url: https://equityzen.com/company/billieio
  reason: partner-login
  state: gated
created: '2026-09-28'
description: Billie is a fintech platform that provides B2B payment solutions, enabling businesses to buy now and pay later, invoice financing, and flexible checkout options. It serves over 1.3 million buyers and 9,000 merchants across Europe, processing billions in transaction volume. The service includes integration via APIs for order creation, payment processing, and refunds, with support for multiple payment methods and partner integrations.
json_schemas:
- name: Order Creation Request
  property_count: 9
  slug: billieio-create-order-request
- name: Get Invoice Response
  property_count: 13
  slug: billieio-get-invoice-response
- name: Hpp Checkout Session Create Request
  property_count: 11
  slug: billieio-hpp-checkout-session-ecommerce
- name: Hpp Checkout Session Create Request
  property_count: 11
  slug: billieio-hpp-checkout-session-instore
- name: Hpp Checkout Session Create Request
  property_count: 11
  slug: billieio-hpp-checkout-session-telesales
- name: Request OAuth Token
  property_count: 3
  slug: billieio-oauth-client-credentials-grant-request-body-params
- name: Request Oauth Token Response
  property_count: 3
  slug: billieio-oauth-token-response-body
- name: Order Entity
  property_count: 13
  slug: billieio-order
- name: UUID
  property_count: 0
  slug: billieio-uuid
jsonld:
- class_count: 34
  name: Billieio Context
  property_count: 106
  slug: billieio-context
layout: provider
modified: '2026-09-28'
name: Billieio
nav: Providers
network: true
overview: 'Billieio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Back-end Order Creation API, Captures API, and 3 more. Tagged areas include Fintech, Payments, B2B, and Europe.


  The Billieio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Billieio''s developer surface includes authentication, support, API reference, documentation, and 22 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Billieio API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 1
  slug: billieio-rules
scopes:
- name: Billieio Scopes
  scope_count: 1
  slug: billieio-scopes
  summary_line: 1 scope · password
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 19.5
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.33
  coverage:
    artifact_dirs: 26
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 29.1
    discoverability: 62.5
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/billieio/billieio-2026-10-11T102211.png
security:
- kind: authentication
  name: Billieio Authentication
  slug: billieio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Billieio Domain Security
  slug: billieio-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Billieio Vulnerability Disclosure
  slug: billieio-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: billieio
tags:
- Fintech
- Payments
- B2B
- Europe
website: https://www.billie.io
---
