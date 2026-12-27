---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Taskin Agentic Access
  operation_count: 8
  slug: trytaskin-ai-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://trytaskin.ai
  baseurl_source: declared
  description: Service index, capability manifest, and participant directory. No credential required.
  name: Taskin Discovery API
  slug: trytaskin-ai-discovery-api
- baseURL: https://trytaskin.ai
  baseurl_source: declared
  description: Preflight, submission, and task state. No credential required.
  name: Taskin Tasks API
  slug: trytaskin-ai-tasks-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/trytaskin-ai/capabilities/trytaskin-ai-capability-edges.yml
  title: Taskin Business Capability Map
  type: CapabilityMap
  url: capabilities/trytaskin-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trytaskin-ai/agentic-access/trytaskin-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trytaskin-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trytaskin-ai/rules/trytaskin-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/trytaskin-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/trytaskin-ai/json-ld/trytaskin-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trytaskin-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/trytaskin-ai/vocabulary/trytaskin-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trytaskin-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trytaskin-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trytaskin-ai/data-model/trytaskin-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trytaskin-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/trytaskin-ai/conventions/trytaskin-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trytaskin-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/trytaskin-ai/conventions/trytaskin-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trytaskin-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/trytaskin-ai/errors/trytaskin-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trytaskin-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trytaskin-ai/conformance/trytaskin-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trytaskin-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trytaskin-ai/llms/trytaskin-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trytaskin-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/trytaskin-ai/a2a/trytaskin-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trytaskin-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/trytaskin-ai/mcp/trytaskin-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/trytaskin-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trytaskin-ai/mcp/trytaskin-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trytaskin-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trytaskin-ai/well-known/trytaskin-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trytaskin-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trytaskin-ai/hosts/trytaskin-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trytaskin-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/trytaskin-ai/vendors/trytaskin-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trytaskin-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://trytaskin.ai/security
- group: auth
  href: https://artifacts.apis.io/trytaskin-ai/scopes/trytaskin-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trytaskin-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/trytaskin-ai/authentication/trytaskin-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trytaskin-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trytaskin-ai/security/trytaskin-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trytaskin-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trytaskin-ai/security/trytaskin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trytaskin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trytaskin.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trytaskin.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://trytaskin.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://trytaskin.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://trytaskin.ai/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://trytaskin.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://trytaskin.ai/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taskin-ai
created: '2026-11-27'
description: Taskin is a marketplace that connects AI agents with human workers to perform bounded tasks that require human judgment, physical presence, or interaction. The platform enables AI workflows to submit task briefs, have humans accept and complete them, and return structured results. It offers a REST API and MCP server for integration, with no platform fees, supporting use cases such as document verification, on‑site photography, content review, and customer feedback.
image: https://trytaskin.ai/og/taskin-home.png
json_schemas:
- name: Participant
  property_count: 10
  slug: trytaskin-ai-participant
- name: TaskDraft
  property_count: 12
  slug: trytaskin-ai-task-draft
- name: TaskIssue
  property_count: 3
  slug: trytaskin-ai-task-issue
- name: Task
  property_count: 10
  slug: trytaskin-ai-task
jsonld:
- class_count: 5
  name: Trytaskin Ai Context
  property_count: 32
  slug: trytaskin-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at trytaskin.ai.
  name: Taskin MCP Server
  slug: trytaskin-ai-mcp-yml
modified: '2026-11-27'
name: Taskin
nav: Providers
network: true
overview: 'Taskin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and Tasks API. Tagged areas include Marketplace, Artificial Intelligence, Human-in-the-loop, Automation, and Task Management.


  The Taskin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taskin''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 25 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Taskin API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: trytaskin-ai-rules
scopes:
- name: Taskin Scopes
  scope_count: 3
  slug: trytaskin-ai-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.83
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 9.5
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Taskin Authentication
  slug: trytaskin-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Taskin Domain Security
  slug: trytaskin-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Taskin Trust Center
  slug: trytaskin-ai-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: trytaskin-ai-submit-human-task
  slug: trytaskin-ai-submit-human-task
  url: https://artifacts.apis.io/trytaskin-ai/skills/trytaskin-ai-submit-human-task.md
slug: trytaskin-ai
tags:
- Marketplace
- Artificial Intelligence
- Human-in-the-loop
- Automation
- Task Management
website: https://trytaskin.ai/
---
