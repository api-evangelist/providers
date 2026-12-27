---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: false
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://runrl.com/api/v1
  baseurl_source: declared
  description: 'REST API that exposes every feature of the RunRL product UI: create and control reinforcement-learning training runs, manage prompt, reward-function, environment and SFT files, register MCP tools, dep'
  name: RunRL REST API
  slug: runrl-rest-api
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/runrl/rate-limits/runrl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runrl-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/runrl/rules/runrl-rules.yml
  title: ''
  type: Spectral
  url: rules/runrl-rules.yml
- group: design
  href: https://artifacts.apis.io/runrl/json-ld/runrl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runrl-context.jsonld
- group: design
  href: https://artifacts.apis.io/runrl/vocabulary/runrl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runrl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runrl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runrl/data-model/runrl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runrl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/runrl/changelog/runrl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runrl-changelog.yml
- group: design
  href: https://artifacts.apis.io/runrl/conventions/runrl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runrl-conventions.yml
- group: auth
  href: https://artifacts.apis.io/runrl/authentication/runrl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runrl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runrl/scopes/runrl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/runrl-scopes.yml
- group: design
  href: https://artifacts.apis.io/runrl/lifecycle/runrl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runrl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/runrl/errors/runrl-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/runrl-error-codes.yml
- group: design
  href: https://artifacts.apis.io/runrl/conformance/runrl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runrl-conformance.yml
- group: other
  href: https://artifacts.apis.io/runrl/hosts/runrl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/runrl-hosts.yml
- group: build
  href: https://artifacts.apis.io/runrl/integrations/runrl-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/runrl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/runrl/vendors/runrl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/runrl-vendors.yml
- group: build
  href: https://artifacts.apis.io/runrl/packages/runrl-packages.yml
  title: ''
  type: SDKs
  url: packages/runrl-packages.yml
- group: build
  href: https://artifacts.apis.io/runrl/packages/runrl-packages.yml
  title: ''
  type: Packages
  url: packages/runrl-packages.yml
- group: auth
  href: https://artifacts.apis.io/runrl/security/runrl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runrl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runrl.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runrl.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runrl.com/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runrl.com/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.runrl.com/changelog
- group: start
  title: ''
  type: Login
  url: https://app.runrl.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runrl
- group: build
  title: ''
  type: SDK
  url: https://github.com/runrl/runrl-python
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/runrl/runrl-python
created: '2026-12-23'
description: RunRL is a Y Combinator-backed platform for training large language models with reinforcement learning on arbitrary prompt and reward files. Users pick a base model such as Qwen3, upload JSONL prompt files and a Python reward function or environment class, optionally attach remote MCP tools for multi-turn agent training, and launch RL runs (with optional SFT warmups and LoRA), then deploy trained checkpoints. The REST API and official Python SDK expose runs, files, tools, deployments, validation, shared configurations and search. The runrl.com homepage now presents the team as The Aligned Model Lab.
json_schemas:
- name: GetSearchResponse
  property_count: 3
  slug: runrl-get-search-response
- name: GetSharedConfigurationsUuidDataResponse
  property_count: 1
  slug: runrl-get-shared-configurations-uuid-data-response
- name: PostApiV1RunsRequest
  property_count: 10
  slug: runrl-post-api-v1-runs-request
- name: PostKeysRequest
  property_count: 3
  slug: runrl-post-keys-request
- name: PostToolsRequest
  property_count: 2
  slug: runrl-post-tools-request
- name: PutToolsIdRequest
  property_count: 3
  slug: runrl-put-tools-id-request
jsonld:
- class_count: 24
  name: Runrl Context
  property_count: 26
  slug: runrl-context
layout: provider
modified: '2026-12-23'
name: RunRL
nav: Providers
network: true
overview: 'RunRL is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Reinforcement Learning, and LLM Training.


  The RunRL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RunRL''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, SDKs, and 22 more developer resources.'
plans:
- name: RunRL Plans Pricing
  plan_count: 0
  slug: runrl-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: RunRL Rate Limits
  slug: runrl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: RunRL API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: runrl-rules
scopes:
- name: RunRL Scopes
  scope_count: 3
  slug: runrl-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 32.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.61
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.3
    discoverability: 62.5
    operational_transparency: 38.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RunRL Authentication
  slug: runrl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RunRL Domain Security
  slug: runrl-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: runrl-cancel-run
  slug: runrl-cancel-run
  url: https://artifacts.apis.io/runrl/skills/runrl-cancel-run.md
- name: runrl-deploy-trained-model
  slug: runrl-deploy-trained-model
  url: https://artifacts.apis.io/runrl/skills/runrl-deploy-trained-model.md
- name: runrl-launch-rl-training-run
  slug: runrl-launch-rl-training-run
  url: https://artifacts.apis.io/runrl/skills/runrl-launch-rl-training-run.md
- name: runrl-register-mcp-tool
  slug: runrl-register-mcp-tool
  url: https://artifacts.apis.io/runrl/skills/runrl-register-mcp-tool.md
slug: runrl
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Reinforcement Learning
- LLM Training
- Fine-Tuning
- MCP
website: https://runrl.com
---
