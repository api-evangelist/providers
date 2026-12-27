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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Orquesta Agentic Access
  operation_count: 31
  slug: getorquesta-com-agentic-access
  summary_line: 31 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://getorquesta.com
  baseurl_source: declared
  description: 'Who may ask whom inside an organization, as code: export a declarative document, edit it, plan (a diff that changes nothing) and apply. Needs an org API key (`oak_`) with the opt-in scopes `mesh:read`'
  name: Orquesta Agent Mesh API
  slug: getorquesta-com-agent-mesh-api
- baseURL: https://getorquesta.com
  baseurl_source: declared
  description: Registered agent installations and their online status.
  name: Orquesta Agents API
  slug: getorquesta-com-agents-api
- baseURL: https://getorquesta.com
  baseurl_source: declared
  description: OpenAI-compatible chat completions proxy with smart per-prompt model routing.
  name: Orquesta Batuta LLM API
  slug: getorquesta-com-batuta-llm-api
- baseURL: https://getorquesta.com
  baseurl_source: declared
  description: Execution logs emitted by agents during a prompt run.
  name: Orquesta Logs API
  slug: getorquesta-com-logs-api
- baseURL: https://getorquesta.com
  baseurl_source: declared
  description: Projects in your organization.
  name: Orquesta Projects API
  slug: getorquesta-com-projects-api
- baseURL: https://getorquesta.com
  baseurl_source: declared
  description: Prompt execution records (one per CLI/agent/dashboard run).
  name: Orquesta Prompts API
  slug: getorquesta-com-prompts-api
- baseURL: https://getorquesta.com
  baseurl_source: declared
  description: Members of the organization (or of the token's project, for agent tokens).
  name: Orquesta Users API
  slug: getorquesta-com-users-api
- baseURL: https://getorquesta.com
  baseurl_source: declared
  description: Named streams of work inside a project (branch, directory, purpose), each bound to one agent.
  name: Orquesta Workstreams API
  slug: getorquesta-com-workstreams-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/getorquesta-com/capabilities/getorquesta-com-capability-edges.yml
  title: Orquesta Business Capability Map
  type: CapabilityMap
  url: capabilities/getorquesta-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getorquesta-com/agentic-access/getorquesta-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getorquesta-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getorquesta-com/plans/getorquesta-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getorquesta-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getorquesta-com/rules/getorquesta-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getorquesta-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getorquesta-com/json-ld/getorquesta-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getorquesta-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getorquesta-com/vocabulary/getorquesta-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getorquesta-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getorquesta-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getorquesta-com/data-model/getorquesta-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getorquesta-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/getorquesta-com/cli/getorquesta-com-cli.yml
  title: ''
  type: CLI
  url: cli/getorquesta-com-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getorquesta.com/trust
- group: design
  href: https://artifacts.apis.io/getorquesta-com/errors/getorquesta-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getorquesta-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getorquesta-com/conformance/getorquesta-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getorquesta-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getorquesta-com/llms/getorquesta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getorquesta-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getorquesta-com/well-known/getorquesta-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getorquesta-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getorquesta-com/hosts/getorquesta-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getorquesta-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getorquesta.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getorquesta.com/privacy
- group: start
  title: ''
  type: Login
  url: https://getorquesta.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Getorquesta
- group: docs
  title: ''
  type: Documentation
  url: https://getorquesta.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Getorquesta/orquesta-terminal/releases/download/v0.1.41/Orquesta.Terminal_0.1.41_x64-setup.exe
- group: company
  title: ''
  type: Blog
  url: https://getorquesta.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://getorquesta.com/docs#getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://getorquesta.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/getorquesta-com/authentication/getorquesta-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getorquesta-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getorquesta-com/security/getorquesta-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getorquesta-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getorquesta-com/security/getorquesta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getorquesta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getorquesta.com/
created: '2026-11-10'
description: Orquesta provides an autonomous business platform that enables teams to build self‑running companies with AI‑driven agents. The platform offers a mesh of autonomous agents that collaborate, hand off work, and execute tasks across product, control, and team functions. Users can self‑host or use cloud services, integrate with popular tools, and customize workflows via a robust API and CLI. Orquesta aims to streamline operations, reduce manual overhead, and empower organizations to scale efficiently with AI assistance.
image: https://getorquesta.com/opengraph-image.png?opengraph-image.06q3n6k_gk09t.png
json_schemas:
- name: Agent
  property_count: 7
  slug: getorquesta-com-agent
- name: ChatCompletionRequest
  property_count: 7
  slug: getorquesta-com-chat-completion-request
- name: LogEntry
  property_count: 9
  slug: getorquesta-com-log-entry
- name: MeshDocument
  property_count: 8
  slug: getorquesta-com-mesh-document
- name: Project
  property_count: 12
  slug: getorquesta-com-project
- name: PromptListItem
  property_count: 27
  slug: getorquesta-com-prompt-list-item
- name: User
  property_count: 5
  slug: getorquesta-com-user
- name: WorkstreamInput
  property_count: 10
  slug: getorquesta-com-workstream-input
- name: WorkstreamProposal
  property_count: 19
  slug: getorquesta-com-workstream-proposal
jsonld:
- class_count: 18
  name: Getorquesta Com Context
  property_count: 108
  slug: getorquesta-com-context
layout: provider
modified: '2026-11-10'
name: Orquesta
nav: Providers
network: true
overview: 'Orquesta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent Mesh API, Agents API, Batuta LLM API, and 5 more. Tagged areas include Artificial Intelligence, Automation, Business, Platform, and Orchestrator.


  The Orquesta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Orquesta''s developer surface includes CLI, documentation, changelog, engineering blog, getting-started guide, API reference, authentication, and 21 more developer resources.'
plans:
- name: Orquesta Plans Pricing
  plan_count: 2
  slug: getorquesta-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Orquesta API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 7
  slug: getorquesta-com-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getorquesta-com/getorquesta-com-2026-12-08T212137.png
security:
- kind: authentication
  name: Orquesta Authentication
  slug: getorquesta-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Orquesta Domain Security
  slug: getorquesta-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Orquesta Trust Center
  slug: getorquesta-com-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 5
skills:
- name: getorquesta-com-chat-completion
  slug: getorquesta-com-chat-completion
  url: https://artifacts.apis.io/getorquesta-com/skills/getorquesta-com-chat-completion.md
- name: getorquesta-com-create-and-retrieve-workstream
  slug: getorquesta-com-create-and-retrieve-workstream
  url: https://artifacts.apis.io/getorquesta-com/skills/getorquesta-com-create-and-retrieve-workstream.md
- name: getorquesta-com-create-project-agent-token
  slug: getorquesta-com-create-project-agent-token
  url: https://artifacts.apis.io/getorquesta-com/skills/getorquesta-com-create-project-agent-token.md
- name: getorquesta-com-export-plan-apply-mesh
  slug: getorquesta-com-export-plan-apply-mesh
  url: https://artifacts.apis.io/getorquesta-com/skills/getorquesta-com-export-plan-apply-mesh.md
- name: getorquesta-com-submit-prompt
  slug: getorquesta-com-submit-prompt
  url: https://artifacts.apis.io/getorquesta-com/skills/getorquesta-com-submit-prompt.md
slug: getorquesta-com
tags:
- Artificial Intelligence
- Automation
- Business
- Platform
- Orchestrator
website: https://getorquesta.com/
---
