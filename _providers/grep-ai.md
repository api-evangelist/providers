---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 16
  name: Grep AI Agentic Access
  operation_count: 154
  slug: grep-ai-agentic-access
  summary_line: 154 operations · 80 acting · 16 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The Agent-to-Agent API from Grep AI, for agent-to-agent.
  name: Grep AI Agent To Agent API
  slug: grep-ai-agent-to-agent-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The AgentRun observations API from Grep AI, for agentrun observations.
  name: Grep AI AgentRun observations API
  slug: grep-ai-agentrun-observations-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The AgentRun onboarding API from Grep AI, for agentrun onboarding.
  name: Grep AI AgentRun onboarding API
  slug: grep-ai-agentrun-onboarding-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The Agents API from Grep AI, for agents.
  name: Grep AI Agents API
  slug: grep-ai-agents-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The API Keys API from Grep AI, for api keys.
  name: Grep AI API Keys API
  slug: grep-ai-api-keys-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The Attachments API from Grep AI, for attachments.
  name: Grep AI Attachments API
  slug: grep-ai-attachments-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The Batch schedules API from Grep AI, for batch schedules.
  name: Grep AI Batch schedules API
  slug: grep-ai-batch-schedules-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The Batches API from Grep AI, for batches.
  name: Grep AI Batches API
  slug: grep-ai-batches-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The Billing API from Grep AI, for billing.
  name: Grep AI Billing API
  slug: grep-ai-billing-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The Campaigns API from Grep AI, for campaigns.
  name: Grep AI Campaigns API
  slug: grep-ai-campaigns-api
- baseURL: https://api.grep.ai
  baseurl_source: declared
  description: The Runs API from Grep AI, for runs.
  name: Grep AI Runs API
  slug: grep-ai-runs-api
artifact_total: 47
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://api.grep.ai/mcp
- group: agent
  href: https://artifacts.apis.io/grep-ai/agentic-access/grep-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grep-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/grep-ai/plans/grep-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grep-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grep-ai/rules/grep-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/grep-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/grep-ai/json-ld/grep-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grep-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/grep-ai/vocabulary/grep-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grep-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grep-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grep-ai/data-model/grep-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grep-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/grep-ai/changelog/grep-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/grep-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/grep-ai/conventions/grep-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/grep-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/grep-ai/conventions/grep-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/grep-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/grep-ai/lifecycle/grep-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/grep-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/grep-ai/lifecycle/grep-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grep-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/grep-ai/errors/grep-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grep-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grep-ai/conformance/grep-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grep-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/grep-ai/overlays/grep-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/grep-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/grep-ai/llms/grep-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grep-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/grep-ai/a2a/grep-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/grep-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/grep-ai/mcp/grep-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/grep-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/grep-ai/well-known/grep-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grep-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/grep-ai/hosts/grep-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grep-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/grep-ai/integrations/grep-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/grep-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/grep-ai/vendors/grep-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grep-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://grep.ai/agents/topic/security
- group: company
  title: ''
  type: Newsroom
  url: https://grep.ai/agents/for/media
- group: auth
  href: https://artifacts.apis.io/grep-ai/scopes/grep-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/grep-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/grep-ai/authentication/grep-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grep-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/grep-ai/security/grep-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grep-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grep.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://grep.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://grep.ai/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://grep.ai/developers/api/v2
- group: start
  title: ''
  type: GettingStarted
  url: https://grep.ai/developers/api/quickstart
- group: build
  title: ''
  type: SDKs
  url: https://grep.ai/developers/sdks
- group: agent
  title: ''
  type: MCPServer
  url: https://grep.ai/developers/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://grep.ai/llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://grep.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.grep.ai
- group: operate
  title: ''
  type: Support
  url: https://support.grep.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.grep.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.grep.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://grep.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.grep.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grep.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grep.ai/privacy
- group: company
  title: ''
  type: About
  url: https://grep.ai/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parcha-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parcha-ai
created: '2026-12-16'
description: Grep AI (GREP AI), built by Parcha Labs, Inc., is a Y Combinator-backed platform for creating custom AI agents that automate repetitive, high-stakes knowledge work such as compliance, business verification, due diligence and research. Agents can be run on demand, on a schedule, in batches or as a workforce, and are available to developers through a REST API, Python and TypeScript SDKs, an MCP server, agent skills and A2A. The company began as Parcha in 2023, focused on compliance and business verification, before opening Grep to broader teams in December 2025.
image: https://grep.ai/api/media/file/grep-ai-og-v2.png
json_schemas:
- name: CreateCampaignRequest
  property_count: 20
  slug: grep-ai-create-campaign-request
- name: CreateExpertV2Request
  property_count: 38
  slug: grep-ai-create-expert-v2-request
- name: ExpertDetailV2Response
  property_count: 49
  slug: grep-ai-expert-detail-v2-response
- name: ResearchJobCreate
  property_count: 17
  slug: grep-ai-research-job-create
- name: ResearchJobDetail
  property_count: 32
  slug: grep-ai-research-job-detail
- name: UpdateExpertV2Request
  property_count: 38
  slug: grep-ai-update-expert-v2-request
jsonld:
- class_count: 120
  name: Grep Ai Context
  property_count: 426
  slug: grep-ai-context
layout: provider
mcp_servers:
- description: ''
  name: Grep AI MCP Server
  slug: mcp
- description: ''
  name: Grep AI MCP Server
  slug: mcp-2
modified: '2026-12-16'
name: Grep AI
nav: Providers
network: true
overview: 'Grep AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent To Agent API, AgentRun observations API, AgentRun onboarding API, and 8 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and Compliance.


  The Grep AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Grep AI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 41 more developer resources.'
plans:
- name: Grep AI Plans Pricing
  plan_count: 4
  slug: grep-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Grep AI Rate Limits
  slug: grep-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Grep AI API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 17
  slug: grep-ai-rules
scopes:
- name: Grep AI Scopes
  scope_count: 6
  slug: grep-ai-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.3
      facet: regulatory
      mean: 15.1
      score: 37.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 63.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.37
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.8
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 71.7
    developer_ergonomics: 64.5
    discoverability: 86.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Grep AI Authentication
  slug: grep-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Grep AI Domain Security
  slug: grep-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 20
skills:
- name: grep-agentify
  slug: grep-agentify
- name: grep-agents
  slug: grep-agents
- name: grep-build-app
  slug: grep-build-app
- name: grep-build-slidedeck
  slug: grep-build-slidedeck
- name: grep-build-spreadsheet
  slug: grep-build-spreadsheet
- name: grep-continue
  slug: grep-continue
- name: grep-domain-expert
  slug: grep-domain-expert
- name: grep-login
  slug: grep-login
- name: grep-mcp
  slug: grep-mcp
- name: grep-optimize
  slug: grep-optimize
- name: grep-plan
  slug: grep-plan
- name: grep-platform
  slug: grep-platform
- name: grep-research-workflow
  slug: grep-research-workflow
- name: grep-skill-creator
  slug: grep-skill-creator
- name: grep-status
  slug: grep-status
- name: grep-upgrade
  slug: grep-upgrade
- name: grep-with-context
  slug: grep-with-context
- name: quick-research
  slug: quick-research
- name: research
  slug: research
- name: ultra-research
  slug: ultra-research
slug: grep-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- Compliance
- Due Diligence
- MCP
- Y Combinator
website: https://grep.ai
---
