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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.abliteratedai.dev/v1
  baseurl_source: declared
  description: 'AbliteratedAI API as documented publicly: 2 operations (POST /v1/chat/completions, GET /v1/models). Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own doc'
  name: AbliteratedAI Chat Completions API
  slug: abliteratedai-dev-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/abliteratedai-dev/capabilities/abliteratedai-dev-capability-edges.yml
  title: AbliteratedAI Business Capability Map
  type: CapabilityMap
  url: capabilities/abliteratedai-dev-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/abliteratedai-dev/rate-limits/abliteratedai-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abliteratedai-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abliteratedai-dev/plans/abliteratedai-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abliteratedai-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/abliteratedai-dev/rules/abliteratedai-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/abliteratedai-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/abliteratedai-dev/json-ld/abliteratedai-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abliteratedai-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/abliteratedai-dev/vocabulary/abliteratedai-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abliteratedai-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/abliteratedai-dev/data-model/abliteratedai-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abliteratedai-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/abliteratedai-dev/conventions/abliteratedai-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/abliteratedai-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/abliteratedai-dev/conventions/abliteratedai-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abliteratedai-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/abliteratedai-dev/authentication/abliteratedai-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abliteratedai-dev-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://abliteratedai.dev/status
- group: design
  href: https://artifacts.apis.io/abliteratedai-dev/lifecycle/abliteratedai-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abliteratedai-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/abliteratedai-dev/errors/abliteratedai-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abliteratedai-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abliteratedai-dev/conformance/abliteratedai-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abliteratedai-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/abliteratedai-dev/hosts/abliteratedai-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abliteratedai-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/abliteratedai-dev/vendors/abliteratedai-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abliteratedai-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/abliteratedai-dev/security/abliteratedai-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abliteratedai-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abliteratedai.dev
- group: docs
  title: ''
  type: Documentation
  url: https://abliteratedai.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://abliteratedai.dev/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://abliteratedai.dev/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://abliteratedai.dev/docs/chat-completions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abliteratedai.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abliteratedai.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Groundtruth-Data
- group: operate
  title: ''
  type: Support
  url: mailto:support@abliteratedai.dev
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://abliteratedai.dev/api/mcp
  - status: 403
    url: https://api.abliteratedai.dev/api/mcp
  - status: 200
    url: https://abliteratedai.dev
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: AbliteratedAI provides hosted access to large open‑weight AI models via an OpenAI‑compatible chat completion API. The platform offers transparent prepaid billing, project controls, and a Python starter kit on GitHub. It aims to deliver high‑performance inference for developers seeking open‑weight alternatives, with clear documentation and a focus on responsible AI deployment.
image: https://abliteratedai.dev/og.png
json_schemas:
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: abliteratedai-dev-post-v1-chat-completions-request
jsonld:
- class_count: 3
  name: Abliteratedai Dev Context
  property_count: 5
  slug: abliteratedai-dev-context
layout: provider
modified: '2026-11-19'
name: AbliteratedAI
nav: Providers
network: true
overview: 'AbliteratedAI is listed with 1 API on the [APIs.io](https://apis.io/) network: Chat Completions API. Tagged areas include Company, Artificial Intelligence, OpenAI-Compatible, Chat Completions, and Open-Weight.


  The AbliteratedAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AbliteratedAI''s developer surface includes authentication, documentation, pricing, getting-started guide, API reference, support, and 20 more developer resources.'
plans:
- name: AbliteratedAI Plans Pricing
  plan_count: 6
  slug: abliteratedai-dev-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: AbliteratedAI Rate Limits
  slug: abliteratedai-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: AbliteratedAI API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: abliteratedai-dev-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 27.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.4
  coverage:
    artifact_dirs: 23
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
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
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abliteratedai-dev/abliteratedai-dev-2026-12-08T090820.png
security:
- kind: authentication
  name: AbliteratedAI Authentication
  slug: abliteratedai-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AbliteratedAI Domain Security
  slug: abliteratedai-dev-domain-security
  summary_line: TLSv1.3
slug: abliteratedai-dev
tags:
- Company
- Artificial Intelligence
- OpenAI-Compatible
- Chat Completions
- Open-Weight
website: https://abliteratedai.dev
---
