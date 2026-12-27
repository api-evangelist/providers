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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.doanything.dev
  baseurl_source: declared
  description: DoAnything API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: DoAnything API
  slug: doanything-dev-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/doanything-dev/rate-limits/doanything-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doanything-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doanything-dev/plans/doanything-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doanything-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/doanything-dev/rules/doanything-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/doanything-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/doanything-dev/json-ld/doanything-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doanything-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/doanything-dev/vocabulary/doanything-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doanything-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/doanything-dev/data-model/doanything-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doanything-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/doanything-dev/authentication/doanything-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doanything-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/doanything-dev/conformance/doanything-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doanything-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/doanything-dev/hosts/doanything-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doanything-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/doanything-dev/vendors/doanything-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doanything-dev-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://doanything.dev/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://doanything.dev/status
- group: start
  title: ''
  type: Sandbox
  url: https://doanything.dev/console
- group: start
  title: ''
  type: Login
  url: https://doanything.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://doanything.dev/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/doanything-dev/security/doanything-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doanything-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doanything.dev
- group: docs
  title: ''
  type: Documentation
  url: https://doanything.dev/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doanything.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doanything.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://doanything.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://doanything.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://doanything.dev/console/support
coverage:
  checked: '2026-12-15'
  detail: Documentation is HTML only and provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://doanything.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: DoAnything provides an open-weight LLM API platform that offers abliterated models, allowing users to run advanced language models without proprietary constraints. The service emphasizes transparent pricing, token‑based billing, and streaming responses, supporting popular SDKs like OpenAI, Anthropic, and custom clients. Documentation includes quickstart guides, model catalogs, tutorials, and tools such as a cost calculator. DoAnything aims to enable developers to integrate powerful AI capabilities while maintaining control over model weights and usage.
image: https://doanything.dev/og-default.png
json_schemas:
- name: GetV1ModelsResponse
  property_count: 2
  slug: doanything-dev-get-v1-models-response
- name: PostV1ChatCompletionsRequest
  property_count: 3
  slug: doanything-dev-post-v1-chat-completions-request
- name: PostV1MessagesRequest
  property_count: 11
  slug: doanything-dev-post-v1-messages-request
- name: PostV1MessagesResponse
  property_count: 1
  slug: doanything-dev-post-v1-messages-response
- name: PostV1ResponsesRequest
  property_count: 9
  slug: doanything-dev-post-v1-responses-request
- name: PostV1ResponsesResponse
  property_count: 1
  slug: doanything-dev-post-v1-responses-response
jsonld:
- class_count: 6
  name: Doanything Dev Context
  property_count: 22
  slug: doanything-dev-context
layout: provider
modified: '2026-12-15'
name: DoAnything
nav: Providers
network: true
overview: 'DoAnything is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LLM, Open-Weight, Artificial Intelligence, and Streaming.


  The DoAnything catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DoAnything''s developer surface includes authentication, sandbox, getting-started guide, documentation, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: DoAnything Plans Pricing
  plan_count: 4
  slug: doanything-dev-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: DoAnything Rate Limits
  slug: doanything-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: DoAnything API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: doanything-dev-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 43.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DoAnything Authentication
  slug: doanything-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DoAnything Domain Security
  slug: doanything-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: doanything-dev
tags:
- Company
- LLM
- Open-Weight
- Artificial Intelligence
- Streaming
website: https://doanything.dev
---
