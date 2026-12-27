---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 1
  name: Quotewise Agentic Access
  operation_count: 129
  slug: quotewise-io-agentic-access
  summary_line: 129 operations · 77 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: The Assertions API from Quotewise — 3 operation(s) for assertions.
  name: Quotewise Assertions API
  slug: quotewise-io-assertions-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: Authentication and user validation
  name: Quotewise Auth API
  slug: quotewise-io-auth-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: Collection management with intelligent recommendations
  name: Quotewise Collections API
  slug: quotewise-io-collections-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: Moderator curation actions — permission-scoped, dry-run-capable, audited
  name: Quotewise Curation API
  slug: quotewise-io-curation-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: The errors API from Quotewise — 1 operation(s) for errors.
  name: Quotewise Errors API
  slug: quotewise-io-errors-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: The Moderation API from Quotewise — 3 operation(s) for moderation.
  name: Quotewise Moderation API
  slug: quotewise-io-moderation-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: Originator discovery with biographical data
  name: Quotewise Originators API
  slug: quotewise-io-originators-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: The Quote Relations API from Quotewise — 5 operation(s) for quote relations.
  name: Quotewise Quote Relations API
  slug: quotewise-io-quote-relations-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: Quote operations with semantic intelligence
  name: Quotewise Quotes API
  slug: quotewise-io-quotes-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: The relations API from Quotewise — 1 operation(s) for relations.
  name: Quotewise Relations API
  slug: quotewise-io-relations-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: The Subscription API from Quotewise — 1 operation(s) for subscription.
  name: Quotewise Subscription API
  slug: quotewise-io-subscription-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: The tags API from Quotewise — 2 operation(s) for tags.
  name: Quotewise Tags API
  slug: quotewise-io-tags-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: The tokens API from Quotewise — 3 operation(s) for tokens.
  name: Quotewise Tokens API
  slug: quotewise-io-tokens-api
- baseURL: https://api.quotewise.io
  baseurl_source: declared
  description: The User API from Quotewise — 1 operation(s) for user.
  name: Quotewise User API
  slug: quotewise-io-user-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/quotewise-io/capabilities/quotewise-io-capability-edges.yml
  title: Quotewise Business Capability Map
  type: CapabilityMap
  url: capabilities/quotewise-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quotewise-io/agentic-access/quotewise-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quotewise-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/quotewise-io/plans/quotewise-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quotewise-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quotewise-io/rules/quotewise-io-rules.yml
  title: ''
  type: Spectral
  url: rules/quotewise-io-rules.yml
- group: design
  href: https://artifacts.apis.io/quotewise-io/json-ld/quotewise-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quotewise-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/quotewise-io/vocabulary/quotewise-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quotewise-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quotewise-io/data-model/quotewise-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quotewise-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/quotewise-io/conventions/quotewise-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/quotewise-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/quotewise-io/conventions/quotewise-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quotewise-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/quotewise-io/security/quotewise-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/quotewise-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/quotewise-io/errors/quotewise-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quotewise-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quotewise-io/conformance/quotewise-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quotewise-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quotewise-io/llms/quotewise-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quotewise-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/quotewise-io/well-known/quotewise-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quotewise-io-security.txt
- group: auth
  href: https://artifacts.apis.io/quotewise-io/well-known/quotewise-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quotewise-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/quotewise-io/well-known/quotewise-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quotewise-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/quotewise-io/hosts/quotewise-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quotewise-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/quotewise-io/vendors/quotewise-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quotewise-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://quotewise.io/about/trust/
- group: start
  title: ''
  type: Login
  url: https://quotewise.io/accounts/login/
- group: auth
  href: https://artifacts.apis.io/quotewise-io/authentication/quotewise-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quotewise-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quotewise-io/security/quotewise-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quotewise-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quotewise-io/security/quotewise-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quotewise-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quotewise.io/
- group: docs
  title: ''
  type: Documentation
  url: https://quotewise.io/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://api.quotewise.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://quotewise.io/developers/get-started/free/
- group: operate
  title: ''
  type: Support
  url: https://quotewise.io/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quotewiseio
- group: commercial
  title: ''
  type: Pricing
  url: https://quotewise.io/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quotewise.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quotewise.io/privacy/
created: '2026-11-22'
description: Quotewise is a semantic quote search platform that uses vector embeddings to find quotes by meaning across a collection of over 800,000 quotes from more than 45,000 originators. It emphasizes transparent sourcing, providing QuoteSightings that link each quote back to its original source, addressing AI‑generated misinformation. The service offers subscription plans, API access, and integrations with AI assistants, aiming to preserve authentic human wisdom in the age of large language models.
image: https://d204c3srckk4j3.cloudfront.net/brand/web/og-1200x360.d57d9ffeb158.png
json_schemas:
- name: AssertionResponseRequest
  property_count: 5
  slug: quotewise-io-assertion-response-request
- name: AssertionResponse
  property_count: 9
  slug: quotewise-io-assertion-response
- name: CurationOriginator
  property_count: 31
  slug: quotewise-io-curation-originator
- name: CurationQuoteCreateRequest
  property_count: 29
  slug: quotewise-io-curation-quote-create-request
- name: CurationSource
  property_count: 22
  slug: quotewise-io-curation-source
- name: OriginatorDetail
  property_count: 28
  slug: quotewise-io-originator-detail
jsonld:
- class_count: 120
  name: Quotewise Io Context
  property_count: 363
  slug: quotewise-io-context
layout: provider
modified: '2026-11-22'
name: Quotewise
nav: Providers
network: true
overview: 'Quotewise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Assertions API, Auth API, Collections API, and 11 more. Tagged areas include Quote Search, Semantic Search, Artificial Intelligence, OpenAPI, and Data Platform.


  The Quotewise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quotewise''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 26 more developer resources.'
plans:
- name: Quotewise Plans Pricing
  plan_count: 6
  slug: quotewise-io-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Quotewise API Rules
  rule_count: 66
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 10
  slug: quotewise-io-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 53.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Quotewise Authentication
  slug: quotewise-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Quotewise Domain Security
  slug: quotewise-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quotewise Vulnerability Disclosure
  slug: quotewise-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: quotewise-io
tags:
- Quote Search
- Semantic Search
- Artificial Intelligence
- OpenAPI
- Data Platform
website: https://quotewise.io/
---
