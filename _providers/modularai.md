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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Modular inference API providing chat completion and other model endpoints.
  name: Modular API
  slug: modular-api
- baseURL: https://api.modular.com
  baseurl_source: declared
  description: Modular API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Modular API
  slug: modularai-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/modularai/rules/modularai-rules.yml
  title: ''
  type: Spectral
  url: rules/modularai-rules.yml
- group: design
  href: https://artifacts.apis.io/modularai/json-ld/modularai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/modularai-context.jsonld
- group: design
  href: https://artifacts.apis.io/modularai/vocabulary/modularai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modularai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/modularai/data-model/modularai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modularai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/modularai/changelog/modularai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modularai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.modular.com/
- group: auth
  href: https://artifacts.apis.io/modularai/authentication/modularai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modularai-authentication.yml
- group: design
  href: https://artifacts.apis.io/modularai/conformance/modularai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modularai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/modularai/llms/modularai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modularai-llms.txt
- group: other
  href: https://artifacts.apis.io/modularai/a2a/modularai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/modularai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/modularai/well-known/modularai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modularai-well-known.yml
- group: other
  href: https://artifacts.apis.io/modularai/hosts/modularai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modularai-hosts.yml
- group: other
  href: https://artifacts.apis.io/modularai/vendors/modularai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modularai-vendors.yml
- group: build
  href: https://artifacts.apis.io/modularai/packages/modularai-packages.yml
  title: ''
  type: SDKs
  url: packages/modularai-packages.yml
- group: build
  href: https://artifacts.apis.io/modularai/packages/modularai-packages.yml
  title: ''
  type: Packages
  url: packages/modularai-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modular.com/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.modular.com/categories/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.modular.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://console.modular.com/signup
- group: auth
  href: https://artifacts.apis.io/modularai/security/modularai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/modularai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/modularai/security/modularai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modularai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.modular.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.modular.com
- group: docs
  title: ''
  type: APIReference
  url: https://www.modular.com/inference/shared-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://www.modular.com/request-demo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.modular.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.modular.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/modular
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modular.com/legal/terms
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.modular.com/mcp
  - status: 401
    url: https://api.modular.com/mcp
  - status: 403
    url: https://handbook.modular.com/mcp
  - status: 200
    url: https://www.modular.com
  - status: 403
    url: https://equityzen.com/company/modularai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Modular is a leading AI platform offering inference services, custom model deployment, and a suite of tools for developers and enterprises. It provides shared and dedicated endpoints, supports a variety of model types, and emphasizes performance, scalability, and ease of integration. The company focuses on advancing AI accessibility through open-source contributions, comprehensive documentation, and community engagement.
image: https://cdn.prod.website-files.com/68c9c3107effc2ea46e1a81f/6ac4176657f48e164efe2588_OGI-2026-min.jpg
json_schemas:
- name: GetV1Response
  property_count: 2
  slug: modularai-get-v1-response
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: modularai-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 2
  slug: modularai-post-v1-chat-completions-response
- name: PostV1Request
  property_count: 4
  slug: modularai-post-v1-request
- name: PostV1Response
  property_count: 2
  slug: modularai-post-v1-response
- name: PostV1ResponsesRequest
  property_count: 3
  slug: modularai-post-v1-responses-request
jsonld:
- class_count: 6
  name: Modularai Context
  property_count: 10
  slug: modularai-context
layout: provider
modified: '2026-12-16'
name: Modular
nav: Providers
network: true
overview: 'Modular is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Inference, AI Infrastructure, GPU, Cloud, and Model Serving.


  The Modular catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Modular''s developer surface includes changelog, authentication, signup flow, documentation, API reference, getting-started guide, pricing, and 22 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Modular API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: modularai-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 40.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.4
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 58.1
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Modular Authentication
  slug: modularai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Modular Domain Security
  slug: modularai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Modular Trust Center
  slug: modularai-trust-center
  summary_line: SOC 2
slug: modularai
tags:
- Inference
- AI Infrastructure
- GPU
- Cloud
- Model Serving
- Heterogeneous Compute
- LLM
- AI Agents
website: https://www.modular.com
---
