---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 173
  human_in_the_loop: 2
  name: RunLocal Agentic Access
  operation_count: 386
  slug: runlocal-ai-agentic-access
  summary_line: 386 operations · 173 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: A remote Model Context Protocol endpoint for chat apps, protected by OAuth 2.0 against the auth.runlocal.ai authorization server, as declared by its OAuth protected-resource metadata.
  name: RunLocal MCP Server
  slug: runlocal-mcp-server
- baseURL: https://warmhearted-akita-551.eu-west-1.convex.site
  baseurl_source: declared
  description: For a customer's agent to call.
  name: RunLocal Customer API
  slug: runlocal-ai-customer-api
- baseURL: https://warmhearted-akita-551.eu-west-1.convex.site
  baseurl_source: declared
  description: 'RunLocal''s publishing tools call these, to place results in a workspace. A customer''s agent does not call them: it reads the results through the customer routes.'
  name: RunLocal Tooling API
  slug: runlocal-ai-tooling-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/runlocal-ai/mcp/runlocal-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/runlocal-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/runlocal-ai/agentic-access/runlocal-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runlocal-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/runlocal-ai/rate-limits/runlocal-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runlocal-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/runlocal-ai/rules/runlocal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/runlocal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/runlocal-ai/json-ld/runlocal-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runlocal-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/runlocal-ai/vocabulary/runlocal-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runlocal-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runlocal-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runlocal-ai/data-model/runlocal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runlocal-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/runlocal-ai/cli/runlocal-ai-cli.yml
  title: ''
  type: CLI
  url: cli/runlocal-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/runlocal-ai/conventions/runlocal-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/runlocal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/runlocal-ai/conventions/runlocal-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runlocal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/runlocal-ai/lifecycle/runlocal-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runlocal-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/runlocal-ai/errors/runlocal-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/runlocal-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/runlocal-ai/errors/runlocal-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runlocal-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runlocal-ai/conformance/runlocal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runlocal-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runlocal-ai/llms/runlocal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runlocal-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/runlocal-ai/well-known/runlocal-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runlocal-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/runlocal-ai/hosts/runlocal-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/runlocal-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/runlocal-ai/integrations/runlocal-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/runlocal-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/runlocal-ai/vendors/runlocal-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/runlocal-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/runlocal-ai/packages/runlocal-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/runlocal-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/runlocal-ai/packages/runlocal-ai-packages.yml
  title: ''
  type: Packages
  url: packages/runlocal-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/runlocal-ai/authentication/runlocal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runlocal-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.runlocal.ai
- group: auth
  href: https://artifacts.apis.io/runlocal-ai/security/runlocal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runlocal-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.runlocal.ai/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neuralize-ai
- group: start
  title: ''
  type: Login
  url: https://www.runlocal.ai/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/runlocalai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.runlocal.ai/api/mcp
  - status: 200
    url: https://runlocal.ai
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'RunLocal (runlocal.ai, Y Combinator-backed; GitHub org neuralize-ai) builds agentic tooling for Physical AI on the edge: it learns how AI workloads run on real edge devices (NVIDIA Orin and Thor, Raspberry Pi, with Qualcomm, NXP and Ambarella silicon named), keeps a Device Twin of each platform, and ports and optimizes a customer''s model stack on its own device pool. Customers and their coding agents submit a Request Package (model structure, ops, shapes and data types, not trained weights) through the RunLocal HTTP API, follow jobs, and pull optimized results and reports. Access is invite-only, through API keys or an OAuth device sign-in, with an rlx CLI, a published agent skill, and an OAuth-protected remote MCP server for chat apps.'
image: https://www.runlocal.ai/og.png
json_schemas:
- name: BillingSummary
  property_count: 13
  slug: runlocal-ai-billing-summary
- name: PageSave
  property_count: 9
  slug: runlocal-ai-page-save
- name: PageWithSave
  property_count: 7
  slug: runlocal-ai-page-with-save
- name: ServiceRequest
  property_count: 40
  slug: runlocal-ai-service-request
- name: TablePresentationsList
  property_count: 1
  slug: runlocal-ai-table-presentations-list
- name: TablesSubmitted
  property_count: 2
  slug: runlocal-ai-tables-submitted
jsonld:
- class_count: 120
  name: Runlocal Ai Context
  property_count: 290
  slug: runlocal-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.runlocal.ai requiring OAuth.
  name: RunLocal MCP Server
  slug: runlocal-mcp-server
modified: '2026-12-23'
name: RunLocal
nav: Providers
network: true
overview: 'RunLocal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Customer API, Tooling API, and 1 more. Tagged areas include Company, Edge AI, Physical AI, Model Optimization, and Machine Learning.


  The RunLocal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RunLocal''s developer surface includes CLI, authentication, documentation, and 26 more developer resources.'
plans:
- name: RunLocal Plans Pricing
  plan_count: 0
  slug: runlocal-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: RunLocal Rate Limits
  slug: runlocal-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: RunLocal API Rules
  rule_count: 60
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 21
  slug: runlocal-ai-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 42.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.8
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: RunLocal Authentication
  slug: runlocal-ai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: RunLocal Domain Security
  slug: runlocal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: runlocal
  slug: runlocal-ai-runlocal
  url: https://artifacts.apis.io/runlocal-ai/skills/runlocal-ai-runlocal.md
- name: runlocal-submit-and-follow-a-job
  slug: runlocal-ai-submit-and-follow-a-job
  url: https://artifacts.apis.io/runlocal-ai/skills/runlocal-ai-submit-and-follow-a-job.md
slug: runlocal-ai
tags:
- Company
- Edge AI
- Physical AI
- Model Optimization
- Machine Learning
- AI Agents
- MCP
- Developer Tools
website: https://www.runlocal.ai
---
