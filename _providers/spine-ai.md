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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Spine AI Agentic Access
  operation_count: 5
  slug: spine-ai-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.getspine.ai
  baseurl_source: declared
  description: Inspect the generated canvas DAG and task tree.
  name: Spine AI Canvas API
  slug: spine-ai-canvas-api
- baseURL: https://api.getspine.ai
  baseurl_source: declared
  description: Create and poll canvas runs.
  name: Spine AI Runs API
  slug: spine-ai-runs-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/spine-ai/agentic-access/spine-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spine-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/spine-ai/plans/spine-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spine-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spine-ai/rules/spine-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/spine-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/spine-ai/json-ld/spine-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spine-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/spine-ai/vocabulary/spine-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spine-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spine-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spine-ai/data-model/spine-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spine-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/spine-ai/conventions/spine-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spine-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/spine-ai/lifecycle/spine-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spine-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spine-ai/errors/spine-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spine-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spine-ai/conformance/spine-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spine-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/spine-ai/overlays/spine-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spine-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spine-ai/llms/spine-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spine-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/spine-ai/a2a/spine-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/spine-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/spine-ai/well-known/spine-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spine-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/spine-ai/hosts/spine-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spine-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/spine-ai/integrations/spine-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spine-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spine-ai/vendors/spine-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spine-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/spine-ai/packages/spine-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/spine-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/spine-ai/packages/spine-ai-packages.yml
  title: ''
  type: Packages
  url: packages/spine-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/spine-ai/authentication/spine-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spine-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spine-ai/security/spine-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spine-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getspine.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.getspine.ai/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getspine.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getspine.ai/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getspine.ai/api-reference/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.getspine.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getspine.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spine-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getspine.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getspine.ai/
- group: start
  title: ''
  type: Login
  url: https://app.getspine.ai/sign-in
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.getspine.ai/llms.txt
created: '2026-12-23'
description: Spine AI (getspine.ai) is a Y Combinator-backed company building an agentic platform that runs parallel AI agents across hundreds of models to conduct deep research, produce client-ready deliverables (slides, docs, spreadsheets, reports) and automate work. Its products include Canvas for cloud-based multi-agent work and Medley for local-first agent orchestration, and the Spine API lets developers start asynchronous agent runs via REST, poll or receive webhook callbacks, and download the resulting deliverables, with Python and TypeScript SDKs.
image: https://www.getspine.ai/og/spine-home.jpg
json_schemas:
- name: CreateRunRequest
  property_count: 6
  slug: spine-ai-create-run-request
- name: CreateRunResponse
  property_count: 2
  slug: spine-ai-create-run-response
- name: GetCanvasDagResponse
  property_count: 2
  slug: spine-ai-get-canvas-dag-response
- name: GetRunResponse
  property_count: 2
  slug: spine-ai-get-run-response
- name: GetTaskResponse
  property_count: 2
  slug: spine-ai-get-task-response
- name: GetTasksResponse
  property_count: 2
  slug: spine-ai-get-tasks-response
jsonld:
- class_count: 20
  name: Spine Ai Context
  property_count: 41
  slug: spine-ai-context
layout: provider
modified: '2026-12-23'
name: Spine AI
nav: Providers
network: true
overview: 'Spine AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Canvas API and Runs API. Tagged areas include Company, Artificial Intelligence, AI Agents, Multi-Agent Systems, and Deep Research.


  The Spine AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spine AI''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Spine AI Plans Pricing
  plan_count: 4
  slug: spine-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Spine AI Rate Limits
  slug: spine-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Spine AI API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: spine-ai-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.96
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 84.4
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spine AI Authentication
  slug: spine-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Spine AI Domain Security
  slug: spine-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: spine-ai-inspect-canvas
  slug: spine-ai-inspect-canvas
  url: https://artifacts.apis.io/spine-ai/skills/spine-ai-inspect-canvas.md
- name: spine-ai-research-deliverable-run
  slug: spine-ai-research-deliverable-run
  url: https://artifacts.apis.io/spine-ai/skills/spine-ai-research-deliverable-run.md
slug: spine-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Multi-Agent Systems
- Deep Research
- Workflow Automation
- Document Generation
website: https://www.getspine.ai
---
