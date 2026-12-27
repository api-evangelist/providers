---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Christian Background Checks Partner API Agentic Access
  operation_count: 29
  slug: cbgc-io-agentic-access
  summary_line: 29 operations · 16 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://dev.partners.cbgc.io
  baseurl_source: declared
  description: Check that your API key works.
  name: Christian Background Checks Partner API Account API
  slug: cbgc-io-account-api
- baseURL: https://dev.partners.cbgc.io
  baseurl_source: declared
  description: Order (one at a time or in batches), track, cancel and look up background checks for a client's applicants.
  name: Christian Background Checks Partner API Checks API
  slug: cbgc-io-checks-api
- baseURL: https://dev.partners.cbgc.io
  baseurl_source: declared
  description: Your customers (churches). Each one is a client under your account, addressed by our `clientId` or your own `externalClientId`.
  name: Christian Background Checks Partner API Clients API
  slug: cbgc-io-clients-api
- baseURL: https://dev.partners.cbgc.io
  baseurl_source: declared
  description: 'The hosted connect page: a church enters its own details and billing on a page we host, so you never see card data or passwords.'
  name: Christian Background Checks Partner API Connect API
  slug: cbgc-io-connect-api
- baseURL: https://dev.partners.cbgc.io
  baseurl_source: declared
  description: The product levels (1 to 6) you can order, and their base prices.
  name: Christian Background Checks Partner API Products API
  slug: cbgc-io-products-api
- baseURL: https://dev.partners.cbgc.io
  baseurl_source: declared
  description: Your webhook URL, the return URLs the connect page may send a browser back to, and your webhook signing secret.
  name: Christian Background Checks Partner API Settings API
  slug: cbgc-io-settings-api
artifact_total: 23
asyncapis:
- description: ''
  name: Cbgc Io Webhooks
  slug: cbgc-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/cbgc-io/agentic-access/cbgc-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cbgc-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cbgc-io/rate-limits/cbgc-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cbgc-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cbgc-io/plans/cbgc-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cbgc-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/rules/cbgc-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cbgc-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/json-ld/cbgc-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cbgc-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cbgc-io/vocabulary/cbgc-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cbgc-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cbgc-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/asyncapi/cbgc-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cbgc-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/data-model/cbgc-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cbgc-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/components/cbgc-io-components.yml
  title: ''
  type: Components
  url: components/cbgc-io-components.yml
- group: operate
  href: https://artifacts.apis.io/cbgc-io/changelog/cbgc-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cbgc-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/conventions/cbgc-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cbgc-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/conventions/cbgc-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cbgc-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/cbgc-io/sandbox/cbgc-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cbgc-io-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/cbgc-io/lifecycle/cbgc-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cbgc-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/lifecycle/cbgc-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cbgc-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/errors/cbgc-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cbgc-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cbgc-io/conformance/cbgc-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cbgc-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cbgc-io/overlays/cbgc-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cbgc-io-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cbgc-io/hosts/cbgc-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cbgc-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cbgc-io/integrations/cbgc-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cbgc-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cbgc-io/vendors/cbgc-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cbgc-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cbgc-io/authentication/cbgc-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cbgc-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cbgc-io/security/cbgc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cbgc-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://christianbackgroundchecks.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partners.cbgc.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://partners.cbgc.io/docs/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://partners.cbgc.io/docs/guide
- group: docs
  title: ''
  type: APIReference
  url: https://partners.cbgc.io/docs/reference
- group: docs
  title: ''
  type: InteractiveReference
  url: https://partners.cbgc.io/scalar/
- group: design
  title: ''
  type: Errors
  url: https://partners.cbgc.io/docs/errors
- group: operate
  title: ''
  type: ChangeLog
  url: https://partners.cbgc.io/docs/changelog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://partners.cbgc.io/llms.txt
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/60196321/2sBYHaQHM3
- group: commercial
  title: ''
  type: Pricing
  url: https://pushpay.christianbackgroundchecks.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pushpay.christianbackgroundchecks.com/join
- group: operate
  title: ''
  type: Support
  url: https://christianbackgroundchecks.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://christianbackgroundchecks.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://christianbackgroundchecks.com/privacy-policy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@DatasourceBackgroundChecks
created: '2026-12-24'
description: The Christian Background Checks Partner API (documented as the Datasource Background Check Partner API) lets church-management platforms and other partners order and track volunteer and staff background checks for the churches, camps and organizations they serve. Partners connect a client once through a hosted connect page or the API, order checks by applicant name and email, and receive signed webhooks as checks progress; the applicant supplies personal details and consent directly, so partners never handle SSNs or dates of birth. Christian Background Checks is a Consumer Reporting Agency brand of Datasource Background Screening (datasourcecorp.com), alongside Camp Background Checks and Datasource Background Checks. The API is REST + JSON with API-key auth, separate test and production environments, an OpenAPI 3.1 contract, llms.txt and an MCP server for AI coding agents.
image: https://pushpay.christianbackgroundchecks.com/images/logo.png
json_schemas:
- name: CancelCheckResponse
  property_count: 15
  slug: cbgc-io-cancel-check-response
- name: CheckResponse
  property_count: 14
  slug: cbgc-io-check-response
- name: CreateClientRequest
  property_count: 21
  slug: cbgc-io-create-client-request
- name: CreateClientResponse
  property_count: 9
  slug: cbgc-io-create-client-response
- name: CreateOrderRequest
  property_count: 10
  slug: cbgc-io-create-order-request
- name: ProductResponse
  property_count: 7
  slug: cbgc-io-product-response
jsonld:
- class_count: 42
  name: Cbgc Io Context
  property_count: 103
  slug: cbgc-io-context
layout: provider
modified: '2026-12-24'
name: Christian Background Checks Partner API
nav: Providers
network: true
overview: 'Christian Background Checks Partner API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Checks API, Clients API, and 3 more. Tagged areas include Background Checks, Screening, Churches, Ministry, and Volunteer Management.


  The Christian Background Checks Partner API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Christian Background Checks Partner API''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, pricing, and 33 more developer resources.'
plans:
- name: Christian Background Checks Partner API Plans Pricing
  plan_count: 5
  slug: cbgc-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Christian Background Checks Partner API Rate Limits
  slug: cbgc-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Christian Background Checks Partner API API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 5
  slug: cbgc-io-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.02
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 81.8
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Christian Background Checks Partner API Authentication
  slug: cbgc-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Christian Background Checks Partner API Domain Security
  slug: cbgc-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: connect-a-church
  slug: cbgc-io-connect-a-church
  url: https://artifacts.apis.io/cbgc-io/skills/cbgc-io-connect-a-church.md
- name: order-a-background-check
  slug: cbgc-io-order-a-background-check
  url: https://artifacts.apis.io/cbgc-io/skills/cbgc-io-order-a-background-check.md
- name: reconcile-checks-and-webhooks
  slug: cbgc-io-reconcile-checks-and-webhooks
  url: https://artifacts.apis.io/cbgc-io/skills/cbgc-io-reconcile-checks-and-webhooks.md
slug: cbgc-io
tags:
- Background Checks
- Screening
- Churches
- Ministry
- Volunteer Management
- Compliance
- Webhook
- MCP
website: https://christianbackgroundchecks.com/
---
