---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified API providing access to OpenAI, Claude, Gemini, DeepSeek and other models via a single endpoint.
  name: Store API
  slug: store-api
- description: 'store-api-com API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-31); not the provider''s own document.'
  name: store-api-com API
  slug: store-api-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/store-api-com/capabilities/store-api-com-capability-edges.yml
  title: store-api-com Business Capability Map
  type: CapabilityMap
  url: capabilities/store-api-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/store-api-com/rules/store-api-com-rules.yml
  title: ''
  type: Spectral
  url: rules/store-api-com-rules.yml
- group: design
  href: https://artifacts.apis.io/store-api-com/json-ld/store-api-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/store-api-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/store-api-com/vocabulary/store-api-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/store-api-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/store-api-com/data-model/store-api-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/store-api-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/store-api-com/authentication/store-api-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/store-api-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/store-api-com/errors/store-api-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/store-api-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/store-api-com/conformance/store-api-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/store-api-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/store-api-com/llms/store-api-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/store-api-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/store-api-com/mcp/store-api-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/store-api-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/store-api-com/hosts/store-api-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/store-api-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://store-api.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://store-api.com/playground
- group: auth
  href: https://artifacts.apis.io/store-api-com/security/store-api-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/store-api-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://store-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://store-api.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://store-api.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://store-api.com/docs
- group: operate
  title: ''
  type: Support
  url: https://store-api.com/contacts
- group: company
  title: ''
  type: Blog
  url: https://store-api.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://store-api.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://store-api.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://store-api.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://store-api.com/#plans
- group: commercial
  href: https://artifacts.apis.io/store-api-com/terms/store-api-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/store-api-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/store-api-com/privacy/store-api-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/store-api-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/store-api-com/eligibility/store-api-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/store-api-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/store-api-com/data-license/store-api-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/store-api-com-data-license.yml
created: '2026-10-31'
description: Store API (store-api.com) provides a unified API key for accessing OpenAI, Claude, Gemini, and DeepSeek models from within Russia. It offers fast token‑based activation, Russian‑card payments, no VPN requirement, and transparent pricing. The service includes documentation, a playground, and support tailored for Russian developers and businesses. By aggregating multiple large‑language‑model providers, Store API simplifies integration, handling authentication, request routing, and billing in a single endpoint, enabling developers to build AI‑powered applications quickly and cost‑effectively.
image: https://store-api.com/icon.svg
json_schemas:
- name: GetV1ModelsResponse
  property_count: 1
  slug: store-api-com-get-v1-models-response
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: store-api-com-post-v1-chat-completions-request
- name: PostV1ImagesGenerationsRequest
  property_count: 3
  slug: store-api-com-post-v1-images-generations-request
- name: PostV1ImagesGenerationsResponse
  property_count: 2
  slug: store-api-com-post-v1-images-generations-response
jsonld:
- class_count: 4
  name: Store Api Com Context
  property_count: 6
  slug: store-api-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at store-api.com requiring an API key.
  name: store-api-com MCP Server
  slug: store-api-com-mcp-yml
modified: '2026-10-31'
name: store-api-com
nav: Providers
network: true
overview: 'store-api-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, OpenAI, and Claude.


  The store-api-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  store-api-com''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, engineering blog, and 21 more developer resources.'
plans:
- name: store-api-com Plans Pricing
  plan_count: 0
  slug: store-api-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: store-api-com Rate Limits
  slug: store-api-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: store-api-com API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: store-api-com-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 19.5
      score: 16.0
      weight: 0.15
    base: 36.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.88
  coverage:
    artifact_dirs: 36
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 53.5
    discoverability: 66.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/store-api-com/store-api-com-2026-11-03T143841.png
security:
- kind: authentication
  name: store-api-com Authentication
  slug: store-api-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: store-api-com Domain Security
  slug: store-api-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: store-api-com
tags:
- Company
- Artificial Intelligence
- Machine Learning
- OpenAI
- Claude
- Gemini
- Russia
- Payments
website: https://store-api.com/
---
