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
  - rate-limits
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
  score: 26.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Strike financial services, providing accounts, balances, payments, and more.
  name: Strike API
  slug: strike-api-2
- baseURL: https://api.strike.me
  baseurl_source: declared
  description: Strike API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Strike API
  slug: strike-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/strike/rate-limits/strike-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/strike-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/strike/rules/strike-rules.yml
  title: ''
  type: Spectral
  url: rules/strike-rules.yml
- group: design
  href: https://artifacts.apis.io/strike/json-ld/strike-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/strike-context.jsonld
- group: design
  href: https://artifacts.apis.io/strike/vocabulary/strike-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/strike-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/strike/data-model/strike-data-model.yml
  title: ''
  type: DataModel
  url: data-model/strike-data-model.yml
- group: design
  href: https://artifacts.apis.io/strike/conventions/strike-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/strike-conventions.yml
- group: design
  href: https://artifacts.apis.io/strike/conventions/strike-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strike-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.strike.me/
- group: auth
  href: https://artifacts.apis.io/strike/authentication/strike-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strike-authentication.yml
- group: design
  href: https://artifacts.apis.io/strike/conformance/strike-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strike-conformance.yml
- group: agent
  href: https://artifacts.apis.io/strike/llms/strike-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strike-llms.txt
- group: agent
  href: https://artifacts.apis.io/strike/well-known/strike-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strike-well-known.yml
- group: other
  href: https://artifacts.apis.io/strike/hosts/strike-hosts.yml
  title: ''
  type: Hosts
  url: hosts/strike-hosts.yml
- group: other
  href: https://artifacts.apis.io/strike/vendors/strike-vendors.yml
  title: ''
  type: Vendors
  url: vendors/strike-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strike.me/legal/tos/
- group: operate
  title: ''
  type: Support
  url: https://strike.me/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.strike.me
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.strike.me/privacy
- group: start
  title: ''
  type: Login
  url: https://dashboard.strike.me/login
- group: company
  title: ''
  type: Blog
  url: https://strike.me/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.strike.me/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.strike.me/llms.txt
- group: auth
  href: https://artifacts.apis.io/strike/security/strike-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/strike-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/strike/security/strike-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strike-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strike.me
coverage:
  checked: '2026-12-18'
  detail: Documentation is HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://docs.strike.me/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Strike is a Bitcoin financial services platform founded in 2019, offering buying, selling, borrowing, holding, and payments with Bitcoin. It serves individuals, businesses, and institutions across over 100 countries, providing direct deposit, interest on cash, and bill‑pay features, all backed by licensing and compliance.
image: https://strike.me/og.png
json_schemas:
- name: GetV1DepositsDepositidResponse
  property_count: 15
  slug: strike-get-v1-deposits-depositid-response
- name: GetV1PayoutsPayoutidResponse
  property_count: 16
  slug: strike-get-v1-payouts-payoutid-response
- name: PostV1DepositsResponse
  property_count: 15
  slug: strike-post-v1-deposits-response
- name: PostV1InvoicesRequest
  property_count: 5
  slug: strike-post-v1-invoices-request
- name: PostV1InvoicesResponse
  property_count: 19
  slug: strike-post-v1-invoices-response
- name: PostV1PayoutsRequest
  property_count: 5
  slug: strike-post-v1-payouts-request
jsonld:
- class_count: 14
  name: Strike Context
  property_count: 43
  slug: strike-context
layout: provider
modified: '2026-12-17'
name: Strike
nav: Providers
network: true
overview: 'Strike is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Financial Services, Payments, and Lending.


  The Strike catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Strike''s developer surface includes authentication, support, engineering blog, documentation, API reference, and 20 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 12
  name: Strike Rate Limits
  slug: strike-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Strike API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: strike-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    base: 38.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.44
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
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
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Strike Authentication
  slug: strike-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Strike Domain Security
  slug: strike-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Strike Trust Center
  slug: strike-trust-center
  summary_line: SOC 2
slug: strike
tags:
- Company
- Bitcoin
- Financial Services
- Payments
- Lending
website: https://strike.me
---
