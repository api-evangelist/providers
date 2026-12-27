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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: TrainLoop Agentic Access
  operation_count: 23
  slug: trainloop-agentic-access
  summary_line: 23 operations · 7 acting
api_count: 2
apis:
- description: 'Remote MCP server that TrainLoop publishes for Claude Code, Codex and other agents: benchmark, pipeline, scoring, failure-analysis, eval pull-request, trajectory and team-setup tools, signed in with a'
  name: TrainLoop MCP Server
  slug: trainloop-mcp
- baseURL: https://api.trainloop.ai
  baseurl_source: declared
  description: The public-api API from TrainLoop, for public-api.
  name: TrainLoop Public API
  slug: trainloop-public-api-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/trainloop/agentic-access/trainloop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trainloop-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trainloop/rules/trainloop-rules.yml
  title: ''
  type: Spectral
  url: rules/trainloop-rules.yml
- group: design
  href: https://artifacts.apis.io/trainloop/json-ld/trainloop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trainloop-context.jsonld
- group: design
  href: https://artifacts.apis.io/trainloop/vocabulary/trainloop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trainloop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trainloop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trainloop/data-model/trainloop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trainloop-data-model.yml
- group: build
  href: https://artifacts.apis.io/trainloop/cli/trainloop-cli.yml
  title: ''
  type: CLI
  url: cli/trainloop-cli.yml
- group: design
  href: https://artifacts.apis.io/trainloop/conventions/trainloop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trainloop-conventions.yml
- group: design
  href: https://artifacts.apis.io/trainloop/conventions/trainloop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trainloop-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trainloop/authentication/trainloop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trainloop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trainloop/scopes/trainloop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trainloop-scopes.yml
- group: design
  href: https://artifacts.apis.io/trainloop/lifecycle/trainloop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trainloop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trainloop/errors/trainloop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trainloop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trainloop/conformance/trainloop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trainloop-conformance.yml
- group: other
  href: https://artifacts.apis.io/trainloop/overlays/trainloop-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trainloop-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/trainloop/mcp/trainloop-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trainloop-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trainloop/mcp/trainloop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trainloop-mcp.yml
- group: other
  href: https://artifacts.apis.io/trainloop/hosts/trainloop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trainloop-hosts.yml
- group: build
  href: https://artifacts.apis.io/trainloop/integrations/trainloop-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trainloop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trainloop/vendors/trainloop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trainloop-vendors.yml
- group: build
  href: https://artifacts.apis.io/trainloop/packages/trainloop-packages.yml
  title: ''
  type: SDKs
  url: packages/trainloop-packages.yml
- group: build
  href: https://artifacts.apis.io/trainloop/packages/trainloop-packages.yml
  title: ''
  type: Packages
  url: packages/trainloop-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.trainloop.ai/
- group: company
  title: ''
  type: Website
  url: https://www.trainloop.ai/
- group: auth
  href: https://artifacts.apis.io/trainloop/security/trainloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainloop-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.trainloop.ai/v1/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TrainLoop
- group: company
  title: ''
  type: Blog
  url: https://www.trainloop.ai/research
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trainloop.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://api.trainloop.ai/
- group: company
  title: ''
  type: Careers
  url: https://www.trainloop.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trainloopai/
- group: other
  title: ''
  type: X
  url: https://x.com/trainloop_ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.trainloop.ai/privacy
created: '2026-12-24'
description: 'TrainLoop (TrainLoop, Inc., Y Combinator) builds training infrastructure for long-horizon agents: post-training and reinforcement-learning systems that pharma, biotech, banking and logistics enterprises use to train specialized models on their most important tasks. Its platform exposes a public REST API for pipelines, batches, models, traces, reviews, evals and billing spend, plus a remote MCP server and published agent skills for Claude Code and Codex.'
image: https://framerusercontent.com/images/XRXKHQ1p8CO7o4RHPeow0i1wO4.png
json_schemas:
- name: EvalGroupListing
  property_count: 8
  slug: trainloop-eval-group-listing
- name: EvalGroupUpsert
  property_count: 7
  slug: trainloop-eval-group-upsert
- name: EvalRunIngest
  property_count: 22
  slug: trainloop-eval-run-ingest-input
- name: EvalRunSummary
  property_count: 17
  slug: trainloop-eval-run-summary
- name: EvalTaskUpsert
  property_count: 9
  slug: trainloop-eval-task-upsert
- name: TraceDocument
  property_count: 35
  slug: trainloop-trace-document
jsonld:
- class_count: 53
  name: Trainloop Context
  property_count: 218
  slug: trainloop-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.trainloop.ai over streamable HTTP requiring OAuth; 28 tools listed.
  name: TrainLoop MCP Server
  slug: trainloop-mcp-server
modified: '2026-12-24'
name: TrainLoop
nav: Providers
network: true
overview: 'TrainLoop publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Public API, and 1 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Model Training, and Evaluation.


  The TrainLoop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TrainLoop''s developer surface includes CLI, authentication, documentation, API reference, engineering blog, and 29 more developer resources.'
plans:
- name: TrainLoop Plans Pricing
  plan_count: 0
  slug: trainloop-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: TrainLoop Rate Limits
  slug: trainloop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: TrainLoop API Rules
  rule_count: 50
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 10
  slug: trainloop-rules
scopes:
- name: TrainLoop Scopes
  scope_count: 3
  slug: trainloop-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 42.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.29
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 53.5
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: TrainLoop Authentication
  slug: trainloop-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TrainLoop Domain Security
  slug: trainloop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: trainloop-after-the-merge
  slug: trainloop-after-the-merge
  url: https://artifacts.apis.io/trainloop/skills/trainloop-after-the-merge.md
- name: bad-run-to-test
  slug: trainloop-bad-run-to-test
  url: https://artifacts.apis.io/trainloop/skills/trainloop-bad-run-to-test.md
- name: benchmark-loop
  slug: trainloop-benchmark-loop
  url: https://artifacts.apis.io/trainloop/skills/trainloop-benchmark-loop.md
- name: save-a-chat
  slug: trainloop-save-a-chat
  url: https://artifacts.apis.io/trainloop/skills/trainloop-save-a-chat.md
- name: set-up-a-team
  slug: trainloop-set-up-a-team
  url: https://artifacts.apis.io/trainloop/skills/trainloop-set-up-a-team.md
- name: trainloop-why-did-my-model-get-worse
  slug: trainloop-why-did-my-model-get-worse
  url: https://artifacts.apis.io/trainloop/skills/trainloop-why-did-my-model-get-worse.md
slug: trainloop
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Model Training
- Evaluation
- Reinforcement Learning
- MCP
website: https://www.trainloop.ai/
---
