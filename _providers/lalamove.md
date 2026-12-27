---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Lalamove Delivery API (v3) is a REST API for on-demand and scheduled courier delivery. Partners request a quotation for a route of stops, place an order against that quotation, retrieve order and '
  name: Lalamove Delivery API
  slug: lalamove-delivery-api
- baseURL: https://rest.sandbox.lalamove.com
  baseurl_source: declared
  description: Lalamove API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Lalamove API
  slug: lalamove-api
artifact_total: 16
asyncapis:
- description: ''
  name: Lalamove Delivery Webhooks
  slug: lalamove-delivery-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/lalamove/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/lalamove/rate-limits/lalamove-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lalamove-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lalamove/rules/lalamove-rules.yml
  title: ''
  type: Spectral
  url: rules/lalamove-rules.yml
- group: design
  href: https://artifacts.apis.io/lalamove/json-ld/lalamove-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lalamove-context.jsonld
- group: design
  href: https://artifacts.apis.io/lalamove/vocabulary/lalamove-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lalamove-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/lalamove/lifecycle/lalamove-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lalamove-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/lalamove/hosts/lalamove-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lalamove-hosts.yml
- group: build
  href: https://artifacts.apis.io/lalamove/integrations/lalamove-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lalamove-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lalamove/vendors/lalamove-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lalamove-vendors.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/downloads/
- group: agent
  href: https://artifacts.apis.io/lalamove/mcp/lalamove-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lalamove-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://lalamove.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.lalamove.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lalamove.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.lalamove.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lalamove.com/
- group: start
  title: ''
  type: SignUp
  url: https://partnerportal.lalamove.com/
- group: operate
  title: ''
  type: Support
  url: mailto:partner.support@lalamove.com
- group: company
  title: ''
  type: Blog
  url: https://www.lalamove.com/en-hk/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lalamove
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lalamove.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lalamove.com/en-hk/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lalamove.com/en-hk/privacy-policy
- group: build
  href: https://artifacts.apis.io/lalamove/packages/lalamove-packages.yml
  title: ''
  type: Packages
  url: packages/lalamove-packages.yml
- group: build
  href: https://artifacts.apis.io/lalamove/packages/lalamove-packages.yml
  title: ''
  type: SDKs
  url: packages/lalamove-packages.yml
- group: auth
  href: https://artifacts.apis.io/lalamove/authentication/lalamove-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lalamove-authentication.yml
- group: design
  href: https://artifacts.apis.io/lalamove/conventions/lalamove-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lalamove-conventions.yml
- group: design
  href: https://artifacts.apis.io/lalamove/errors/lalamove-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lalamove-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lalamove/lifecycle/lalamove-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lalamove-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lalamove/changelog/lalamove-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lalamove-changelog.yml
- group: start
  href: https://artifacts.apis.io/lalamove/sandbox/lalamove-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lalamove-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lalamove/conformance/lalamove-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lalamove-conformance.yml
- group: design
  href: https://artifacts.apis.io/lalamove/data-model/lalamove-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lalamove-data-model.yml
- group: design
  href: https://artifacts.apis.io/lalamove/asyncapi/lalamove-delivery-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lalamove-delivery-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/lalamove/security/lalamove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lalamove-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lalamove/terms/lalamove-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lalamove-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lalamove/privacy/lalamove-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lalamove-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lalamove/eligibility/lalamove-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lalamove-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lalamove/ai-preferences/lalamove-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lalamove-ai-preferences.yml
coverage:
  checked: '2026-12-12'
  detail: Lalamove API reference pages are HTML only with no OpenAPI/Swagger JSON/YAML links.
  evidence:
  - status: 200
    url: https://developers.lalamove.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Lalamove is a Hong Kong-founded on-demand logistics and same-day delivery platform operating across Asia and Latin America, matching businesses and consumers with a fleet of motorcycle, car, van and truck drivers. Its Delivery API (v3) lets partners programmatically request quotations, place and edit delivery orders, track assigned drivers in real time, add priority fees, and receive order lifecycle webhooks. The REST API is authenticated with HMAC SHA256 request signing, is segmented by market via a UN/LOCODE `Market` header, and is available in eleven markets including Hong Kong SAR, Singapore, Malaysia, Thailand, Philippines, Indonesia, Vietnam, Taiwan, Japan, Mexico and Brazil. Lalamove publishes a sandbox environment, a Node.js SDK, multi-language code examples, and a public status page.
image: https://avatars.githubusercontent.com/u/20277126?v=4
json_schemas:
- name: GetV3OrdersIdResponse
  property_count: 7
  slug: lalamove-get-v3-orders-id-response
- name: GetV3OrdersOrderidDriversDriveridResponse
  property_count: 5
  slug: lalamove-get-v3-orders-orderid-drivers-driverid-response
- name: PatchV3OrdersOrderidResponse
  property_count: 3
  slug: lalamove-patch-v3-orders-orderid-response
- name: PostV3OrdersResponse
  property_count: 9
  slug: lalamove-post-v3-orders-response
- name: PostV3QuotationsRequest
  property_count: 5
  slug: lalamove-post-v3-quotations-request
- name: PostV3QuotationsResponse
  property_count: 3
  slug: lalamove-post-v3-quotations-response
jsonld:
- class_count: 12
  name: Lalamove Context
  property_count: 22
  slug: lalamove-context
layout: provider
modified: '2026-07-19'
name: Lalamove
nav: Providers
network: true
overview: 'Lalamove is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Logistics, Delivery, and Last Mile Delivery.


  The Lalamove catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lalamove''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 32 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 4
  name: Lalamove Rate Limits
  slug: lalamove-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Lalamove API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: lalamove-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 50.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.06
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 80.7
    discoverability: 73.2
    operational_transparency: 76.2
  previous_composite: 51.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lalamove/lalamove-2026-07-25T224438.png
security:
- kind: authentication
  name: Lalamove Authentication
  slug: lalamove-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lalamove Domain Security
  slug: lalamove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: lalamove-book-delivery
  slug: lalamove-book-delivery
  url: https://artifacts.apis.io/lalamove/skills/lalamove-book-delivery.md
- name: lalamove-track-delivery
  slug: lalamove-track-delivery
  url: https://artifacts.apis.io/lalamove/skills/lalamove-track-delivery.md
slug: lalamove
tags:
- Company
- Technology
- Logistics
- Delivery
- Last Mile Delivery
- Couriers
- Transportation
- On-Demand
- Fleet Management
- Shipping
website: https://lalamove.com
---
