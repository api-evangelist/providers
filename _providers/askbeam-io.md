---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Beam Agentic Access
  operation_count: 19
  slug: askbeam-io-agentic-access
  summary_line: 19 operations · 12 acting
api_count: 1
apis:
- description: Beam's remote Model Context Protocol server, added to Claude, ChatGPT, Claude Code or Cursor as a custom connector. Users sign in with their Beam account over OAuth (or use a workspace API key) and ca
  name: Beam MCP Server
  slug: beam-mcp-server
- baseURL: https://askbeam.io
  baseurl_source: declared
  description: The Agents API from Beam, for agents.
  name: Beam Agents API
  slug: askbeam-io-agents-api
- baseURL: https://askbeam.io
  baseurl_source: declared
  description: The Chat API from Beam, for chat.
  name: Beam Chat API
  slug: askbeam-io-chat-api
- baseURL: https://askbeam.io
  baseurl_source: declared
  description: The Embeddings API from Beam, for embeddings.
  name: Beam Embeddings API
  slug: askbeam-io-embeddings-api
- baseURL: https://askbeam.io
  baseurl_source: declared
  description: The Knowledge API from Beam, for knowledge.
  name: Beam Knowledge API
  slug: askbeam-io-knowledge-api
- baseURL: https://askbeam.io
  baseurl_source: declared
  description: The Me API from Beam, for me.
  name: Beam Me API
  slug: askbeam-io-me-api
- baseURL: https://askbeam.io
  baseurl_source: declared
  description: The Skills API from Beam, for skills.
  name: Beam Skills API
  slug: askbeam-io-skills-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/askbeam-io/mcp/askbeam-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/askbeam-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/askbeam-io/agentic-access/askbeam-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/askbeam-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/askbeam-io/rate-limits/askbeam-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/askbeam-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/askbeam-io/plans/askbeam-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askbeam-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/askbeam-io/rules/askbeam-io-rules.yml
  title: ''
  type: Spectral
  url: rules/askbeam-io-rules.yml
- group: design
  href: https://artifacts.apis.io/askbeam-io/json-ld/askbeam-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/askbeam-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/askbeam-io/vocabulary/askbeam-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/askbeam-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/askbeam-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/askbeam-io/data-model/askbeam-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/askbeam-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/askbeam-io/changelog/askbeam-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/askbeam-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/askbeam-io/conventions/askbeam-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/askbeam-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/askbeam-io/conventions/askbeam-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/askbeam-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/askbeam-io/lifecycle/askbeam-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/askbeam-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/askbeam-io/errors/askbeam-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/askbeam-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/askbeam-io/conformance/askbeam-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/askbeam-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/askbeam-io/overlays/askbeam-io-beam-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/askbeam-io-beam-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/askbeam-io/llms/askbeam-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askbeam-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/askbeam-io/well-known/askbeam-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askbeam-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/askbeam-io/hosts/askbeam-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/askbeam-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/askbeam-io/integrations/askbeam-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/askbeam-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/askbeam-io/authentication/askbeam-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/askbeam-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/askbeam-io/security/askbeam-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askbeam-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askbeam.io/
- group: docs
  title: ''
  type: Documentation
  url: https://askbeam.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://askbeam.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://askbeam.io/docs
- group: start
  title: ''
  type: SignUp
  url: https://askbeam.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://askbeam.io/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://askbeam.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://askbeam.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://askbeam.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askbeam.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askbeam.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://askbeam.io/security
- group: operate
  title: ''
  type: Support
  url: https://askbeam.io/contact
- group: build
  title: ''
  type: Integrations
  url: https://askbeam.io/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://askbeam.io/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://askbeam.io/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://askbeam.io/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://askbeam.io/privacy
created: '2026-12-24'
description: Beam (Beam SAS, askbeam.io) is a European AI workspace for teams, hosted on AWS in France, that combines model-agnostic chat across OpenAI, Anthropic, Google and Mistral models, company knowledge search with citations, meeting notes, projects, custom agents, apps and approval-gated workflows. Developers reach it through a public REST API (agents, chat completions, embeddings, knowledge query and skills) authenticated with scoped workspace API keys, through a remote MCP server at askbeam.io/mcp secured with OAuth, and through Agent-to-Agent (A2A) JSON-RPC endpoints for every workspace agent. An Enterprise plan offers self-hosting with Docker Compose.
image: https://askbeam.io/og/en
json_schemas:
- name: Body_v1_import_skill_v1_skills_import_post
  property_count: 4
  slug: askbeam-io-body-v1-import-skill-v1-skills-import-post
- name: V1ChatCompletionsRequest
  property_count: 6
  slug: askbeam-io-v1-chat-completions-request
- name: V1CreateAgentRequest
  property_count: 4
  slug: askbeam-io-v1-create-agent-request
- name: V1KnowledgeQueryRequest
  property_count: 3
  slug: askbeam-io-v1-knowledge-query-request
- name: V1SkillCreateRequest
  property_count: 6
  slug: askbeam-io-v1-skill-create-request
- name: V1SkillUpdateRequest
  property_count: 6
  slug: askbeam-io-v1-skill-update-request
jsonld:
- class_count: 14
  name: Askbeam Io Context
  property_count: 30
  slug: askbeam-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at askbeam.io requiring OAuth.
  name: Beam MCP Server
  slug: beam
modified: '2026-12-24'
name: Beam
nav: Providers
network: true
overview: 'Beam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agents API, Chat API, Embeddings API, and 4 more. Tagged areas include Artificial Intelligence, AI Agents, Chat, Knowledge Management, and MCP.


  The Beam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Beam''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 33 more developer resources.'
plans:
- name: Beam Plans Pricing
  plan_count: 3
  slug: askbeam-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Beam Rate Limits
  slug: askbeam-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Beam API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: askbeam-io-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.84
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.1
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Beam Authentication
  slug: askbeam-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Beam Domain Security
  slug: askbeam-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: grounded-answer-from-knowledge
  slug: askbeam-io-grounded-answer-from-knowledge
  url: https://artifacts.apis.io/askbeam-io/skills/askbeam-io-grounded-answer-from-knowledge.md
- name: manage-agent-skills
  slug: askbeam-io-manage-agent-skills
  url: https://artifacts.apis.io/askbeam-io/skills/askbeam-io-manage-agent-skills.md
- name: message-a-workspace-agent
  slug: askbeam-io-message-a-workspace-agent
  url: https://artifacts.apis.io/askbeam-io/skills/askbeam-io-message-a-workspace-agent.md
slug: askbeam-io
tags:
- Artificial Intelligence
- AI Agents
- Chat
- Knowledge Management
- MCP
- Workflows
- Embeddings
- Enterprise Search
website: https://askbeam.io/
---
