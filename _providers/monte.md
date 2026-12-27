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
    cli: quarter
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://trymonte.ai
  baseurl_source: declared
  description: Monte API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Monte API
  slug: monte-api
artifact_total: 8
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trymonte.ai/quickstart
- group: design
  href: https://artifacts.apis.io/monte/rules/monte-rules.yml
  title: ''
  type: Spectral
  url: rules/monte-rules.yml
- group: design
  href: https://artifacts.apis.io/monte/json-ld/monte-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/monte-context.jsonld
- group: design
  href: https://artifacts.apis.io/monte/vocabulary/monte-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monte-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/monte/data-model/monte-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monte-data-model.yml
- group: build
  href: https://artifacts.apis.io/monte/cli/monte-cli.yml
  title: ''
  type: CLI
  url: cli/monte-cli.yml
- group: auth
  href: https://artifacts.apis.io/monte/authentication/monte-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monte-authentication.yml
- group: design
  href: https://artifacts.apis.io/monte/conformance/monte-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monte-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monte/llms/monte-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monte-llms.txt
- group: other
  href: https://artifacts.apis.io/monte/a2a/monte-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/monte-a2a.yml
- group: agent
  href: https://artifacts.apis.io/monte/well-known/monte-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monte-well-known.yml
- group: other
  href: https://artifacts.apis.io/monte/hosts/monte-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/monte-hosts.yml
- group: other
  href: https://artifacts.apis.io/monte/vendors/monte-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/monte-vendors.yml
- group: auth
  href: https://artifacts.apis.io/monte/security/monte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monte-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trymonte.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trymonte.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trymonte.ai
- group: operate
  title: ''
  type: Support
  url: https://trymonte.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://trymonte.ai/writing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/monte-ai
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/monte/workspace/monte-api
created: '2026-12-22'
description: Monte provides specialized open-weight AI models that are post‑trained to outperform the frontier on specific work tasks. Users can deploy these models in their own cloud environments or use Monte’s hosted service, with continuous improvement driven by production data. The platform emphasizes transparency, ease of integration, and robust performance for enterprise and developer use cases, offering APIs for model inference, management, and monitoring.
image: https://trymonte.ai/monte-og.png
json_schemas:
- name: GetV1ModelsResponse
  property_count: 2
  slug: monte-get-v1-models-response
- name: PostV1ChatCompletionsRequest
  property_count: 16
  slug: monte-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 5
  slug: monte-post-v1-chat-completions-response
jsonld:
- class_count: 3
  name: Monte Context
  property_count: 20
  slug: monte-context
layout: provider
modified: '2026-12-22'
name: Monte
nav: Providers
network: true
overview: 'Monte is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Models, and Cloud.


  The Monte catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Monte''s developer surface includes getting-started guide, CLI, authentication, documentation, API reference, support, engineering blog, and 14 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Monte API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: monte-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 29.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 4.8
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
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Monte Authentication
  slug: monte-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Monte Domain Security
  slug: monte-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monte
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Models
- Cloud
website: https://trymonte.ai
---
