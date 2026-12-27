---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 23.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.usecoal.xyz
  baseurl_source: declared
  description: Coal API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Coal API
  slug: usecoal-xyz-api
artifact_total: 14
asyncapis:
- description: ''
  name: Usecoal Xyz Webhooks
  slug: usecoal-xyz-webhooks
common:
- group: other
  href: https://artifacts.apis.io/usecoal-xyz/capabilities/usecoal-xyz-capability-edges.yml
  title: Coal Business Capability Map
  type: CapabilityMap
  url: capabilities/usecoal-xyz-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/usecoal-xyz/rate-limits/usecoal-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usecoal-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usecoal-xyz/plans/usecoal-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usecoal-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usecoal-xyz/rules/usecoal-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/usecoal-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/usecoal-xyz/json-ld/usecoal-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usecoal-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/usecoal-xyz/vocabulary/usecoal-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usecoal-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usecoal-xyz/asyncapi/usecoal-xyz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/usecoal-xyz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/usecoal-xyz/data-model/usecoal-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usecoal-xyz-data-model.yml
- group: auth
  href: https://artifacts.apis.io/usecoal-xyz/authentication/usecoal-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usecoal-xyz-authentication.yml
- group: operate
  href: https://artifacts.apis.io/usecoal-xyz/lifecycle/usecoal-xyz-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/usecoal-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usecoal-xyz/lifecycle/usecoal-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usecoal-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usecoal-xyz/conformance/usecoal-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usecoal-xyz-conformance.yml
- group: other
  href: https://artifacts.apis.io/usecoal-xyz/hosts/usecoal-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usecoal-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/usecoal-xyz/vendors/usecoal-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usecoal-xyz-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.usecoal.xyz/console
- group: start
  title: ''
  type: Login
  url: https://www.usecoal.xyz/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.usecoal.xyz/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/usecoal-xyz/security/usecoal-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usecoal-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usecoal.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://www.usecoal.xyz/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.usecoal.xyz/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usecoal.xyz/docs/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usecoal.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usecoal.xyz/terms
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are served as a JavaScript single-page app, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://www.usecoal.xyz/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Coal provides programmable commerce solutions enabling businesses and AI agents to accept payments in crypto and fiat. It offers payment links, paywalls, subscription management, and API bundles that route funds directly to a wallet without custodial risk. The platform supports ERC‑20 tokens on Base, integrates with MoonPay for card payments, and supplies webhooks for real‑time transaction handling. Coal aims to simplify checkout experiences for both human users and autonomous agents, delivering fast settlement and flexible token routing.
json_schemas:
- name: GetApiConsoleProductsResponse
  property_count: 7
  slug: usecoal-xyz-get-api-console-products-response
- name: GetApiConsoleWebhooksResponse
  property_count: 6
  slug: usecoal-xyz-get-api-console-webhooks-response
- name: GetApiPaywallsIdVerifyResponse
  property_count: 3
  slug: usecoal-xyz-get-api-paywalls-id-verify-response
- name: PostApiConsoleCheckoutsIdCaptureResponse
  property_count: 4
  slug: usecoal-xyz-post-api-console-checkouts-id-capture-response
- name: PutApiConsoleProductsIdResponse
  property_count: 4
  slug: usecoal-xyz-put-api-console-products-id-response
- name: PutApiConsoleSplitsIdRequest
  property_count: 3
  slug: usecoal-xyz-put-api-console-splits-id-request
jsonld:
- class_count: 21
  name: Usecoal Xyz Context
  property_count: 32
  slug: usecoal-xyz-context
layout: provider
modified: '2026-11-27'
name: Coal
nav: Providers
network: true
overview: 'Coal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Cryptocurrency, Paywalls, Subscription, and Revenue Splits.


  The Coal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Coal''s developer surface includes authentication, sandbox, getting-started guide, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: Coal Plans Pricing
  plan_count: 3
  slug: usecoal-xyz-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 8
  name: Coal Rate Limits
  slug: usecoal-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Coal API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: usecoal-xyz-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 44.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.3
  coverage:
    artifact_dirs: 22
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 46.5
    discoverability: 62.5
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coal Authentication
  slug: usecoal-xyz-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Coal Domain Security
  slug: usecoal-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usecoal-xyz
tags:
- Payments
- Cryptocurrency
- Paywalls
- Subscription
- Revenue Splits
- Non-custodial
website: https://www.usecoal.xyz/
---
