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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sandbox-api.infinityapp.in
  baseurl_source: declared
  description: Infinity API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Infinity API
  slug: infinity-api
artifact_total: 13
asyncapis:
- description: ''
  name: Infinity Webhooks
  slug: infinity-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/infinity/rate-limits/infinity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infinity-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/infinity/rules/infinity-rules.yml
  title: ''
  type: Spectral
  url: rules/infinity-rules.yml
- group: design
  href: https://artifacts.apis.io/infinity/json-ld/infinity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infinity-context.jsonld
- group: design
  href: https://artifacts.apis.io/infinity/vocabulary/infinity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infinity-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infinity/asyncapi/infinity-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/infinity-webhooks.yml
- group: design
  href: https://artifacts.apis.io/infinity/data-model/infinity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infinity-data-model.yml
- group: operate
  href: https://artifacts.apis.io/infinity/changelog/infinity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infinity-changelog.yml
- group: design
  href: https://artifacts.apis.io/infinity/conventions/infinity-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/infinity-conventions.yml
- group: design
  href: https://artifacts.apis.io/infinity/conventions/infinity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infinity-conventions.yml
- group: auth
  href: https://artifacts.apis.io/infinity/authentication/infinity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infinity-authentication.yml
- group: design
  href: https://artifacts.apis.io/infinity/conformance/infinity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinity-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infinity/llms/infinity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinity-llms.txt
- group: other
  href: https://artifacts.apis.io/infinity/a2a/infinity-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/infinity-a2a.yml
- group: agent
  href: https://artifacts.apis.io/infinity/well-known/infinity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infinity-well-known.yml
- group: other
  href: https://artifacts.apis.io/infinity/hosts/infinity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infinity-hosts.yml
- group: other
  href: https://artifacts.apis.io/infinity/vendors/infinity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infinity-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.infinityapp.in/guides/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.infinityapp.in/api-reference/account/get-your-account
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InfinityApp
- group: auth
  href: https://artifacts.apis.io/infinity/security/infinity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infinityapp.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.infinityapp.in/
- group: docs
  title: ''
  type: Documentation
  url: https://www.infinityapp.in/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.infinityapp.in/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infinityapp.in/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infinityapp.in/terms-and-condition
- group: operate
  title: ''
  type: Support
  url: https://www.infinityapp.in/quicklinks
created: '2026-12-17'
description: Infinity is a fintech platform that enables freelancers and startups to receive international payments with zero FX markup, fast settlement, and multi‑currency accounts. Backed by Y‑Combinator, it offers global accounts, transparent pricing, and compliance tools, serving over 160 currencies and thousands of customers worldwide.
image: https://framerusercontent.com/images/I7spAirFEt1q041LvtkakjGpLT8.svg
json_schemas:
- name: GetEventsIdResponse
  property_count: 6
  slug: infinity-get-events-id-response
- name: GetPayerResponse
  property_count: 8
  slug: infinity-get-payer-response
- name: GetWebhookEndpointsIdResponse
  property_count: 8
  slug: infinity-get-webhook-endpoints-id-response
- name: GetWebhookEndpointsResponse
  property_count: 8
  slug: infinity-get-webhook-endpoints-response
- name: PostPayeePayeeidBankAccountRequest
  property_count: 7
  slug: infinity-post-payee-payeeid-bank-account-request
- name: PostWebhookEndpointsIdResponse
  property_count: 8
  slug: infinity-post-webhook-endpoints-id-response
jsonld:
- class_count: 20
  name: Infinity Context
  property_count: 44
  slug: infinity-context
layout: provider
modified: '2026-12-17'
name: Infinity
nav: Providers
network: true
overview: 'Infinity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, International, Freelancers, and Startups.


  The Infinity catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Infinity''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, engineering blog, support, and 20 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 1
  name: Infinity Rate Limits
  slug: infinity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Infinity API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: infinity-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 19.5
      score: 18.6
      weight: 0.15
    base: 38.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.81
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 38.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Infinity Authentication
  slug: infinity-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Infinity Domain Security
  slug: infinity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infinity
tags:
- Fintech
- Payments
- International
- Freelancers
- Startups
- Company
website: https://www.infinityapp.in/
---
