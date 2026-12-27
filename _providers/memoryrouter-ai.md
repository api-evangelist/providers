---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for MemoryRouter providing endpoints to manage AI memory resources. Documentation is at the API Reference page.
  name: MemoryRouter API
  slug: memoryrouter-api
- baseURL: https://api.memoryrouter.ai
  baseurl_source: declared
  description: 'MemoryRouter API as documented publicly: 23 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MemoryRouter API
  slug: memoryrouter-ai-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/memoryrouter-ai/plans/memoryrouter-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memoryrouter-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/memoryrouter-ai/rules/memoryrouter-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/memoryrouter-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/memoryrouter-ai/json-ld/memoryrouter-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memoryrouter-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/memoryrouter-ai/vocabulary/memoryrouter-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memoryrouter-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/memoryrouter-ai/data-model/memoryrouter-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memoryrouter-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/memoryrouter-ai/cli/memoryrouter-ai-cli.yml
  title: ''
  type: CLI
  url: cli/memoryrouter-ai-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://memoryrouter.ai/security
- group: auth
  href: https://artifacts.apis.io/memoryrouter-ai/authentication/memoryrouter-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memoryrouter-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/memoryrouter-ai/conformance/memoryrouter-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memoryrouter-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memoryrouter-ai/llms/memoryrouter-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memoryrouter-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/memoryrouter-ai/hosts/memoryrouter-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memoryrouter-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/memoryrouter-ai/vendors/memoryrouter-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memoryrouter-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://memoryrouter.ai/support
- group: auth
  title: ''
  type: Security
  url: https://memoryrouter.ai/security
- group: start
  title: ''
  type: Login
  url: https://app.memoryrouter.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.memoryrouter.ai/quickstart
- group: auth
  href: https://artifacts.apis.io/memoryrouter-ai/security/memoryrouter-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/memoryrouter-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/memoryrouter-ai/security/memoryrouter-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/memoryrouter-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/memoryrouter-ai/security/memoryrouter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memoryrouter-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memoryrouter.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.memoryrouter.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.memoryrouter.ai/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://memoryrouter.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://memoryrouter.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memoryrouter.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memoryrouter.ai/privacy
coverage:
  checked: '2026-11-18'
  detail: GraphQL endpoint https://app.memoryrouter.ai/api/graphql returns 401, indicating API requires authentication.
  evidence:
  - status: 401
    url: https://app.memoryrouter.ai/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-18'
description: MemoryRouter provides a shared memory layer for AI applications, enabling multiple large language models like ChatGPT, Claude, and others to access a unified context. Users can start a free trial, integrate via APIs, and manage memory across platforms. The service offers enterprise features, pricing plans, and documentation for developers, emphasizing privacy and security.
image: https://memoryrouter.ai/opengraph-image.png
json_schemas:
- name: PostV1MemoryDateSearchRequest
  property_count: 4
  slug: memoryrouter-ai-post-v1-memory-date-search-request
- name: PostV1MemoryInspectRequest
  property_count: 7
  slug: memoryrouter-ai-post-v1-memory-inspect-request
- name: PostV1MemoryInspectResponse
  property_count: 6
  slug: memoryrouter-ai-post-v1-memory-inspect-response
- name: PostV1MemorySearchResponse
  property_count: 8
  slug: memoryrouter-ai-post-v1-memory-search-response
- name: PostV1MemoryUploadResponse
  property_count: 5
  slug: memoryrouter-ai-post-v1-memory-upload-response
- name: PostV1ModelsModelGeneratecontentRequest
  property_count: 4
  slug: memoryrouter-ai-post-v1-models-model-generatecontent-request
jsonld:
- class_count: 36
  name: Memoryrouter Ai Context
  property_count: 55
  slug: memoryrouter-ai-context
layout: provider
modified: '2026-11-18'
name: MemoryRouter
nav: Providers
network: true
overview: 'MemoryRouter is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Integration, Platform, and Developers.


  The MemoryRouter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MemoryRouter''s developer surface includes CLI, authentication, support, getting-started guide, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: MemoryRouter Plans Pricing
  plan_count: 1
  slug: memoryrouter-ai-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: MemoryRouter API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 5
  slug: memoryrouter-ai-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 43.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.37
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    conformance: first-party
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
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memoryrouter-ai/memoryrouter-ai-2026-12-08T230722.png
security:
- kind: authentication
  name: MemoryRouter Authentication
  slug: memoryrouter-ai-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: MemoryRouter Domain Security
  slug: memoryrouter-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: MemoryRouter Vulnerability Disclosure
  slug: memoryrouter-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: MemoryRouter Trust Center
  slug: memoryrouter-ai-trust-center
  summary_line: HIPAA, GDPR
slug: memoryrouter-ai
tags:
- Artificial Intelligence
- Memory
- Integration
- Platform
- Developers
website: https://memoryrouter.ai/
---
