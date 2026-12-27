---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Peppr Agentic Access
  operation_count: 19
  slug: peppr-ai-agentic-access
  summary_line: 19 operations · 3 acting
api_count: 1
apis:
- baseURL: https://caspr-copilot-prod.usepeppr.ai/api
  baseurl_source: declared
  description: Post-call classification of every detected customer question.
  name: Peppr Call Analysis API
  slug: peppr-ai-call-analysis-api
- baseURL: https://caspr-copilot-prod.usepeppr.ai/api
  baseurl_source: declared
  description: Structured summaries and action items generated from the transcript.
  name: Peppr Call Notes API
  slug: peppr-ai-call-notes-api
- baseURL: https://caspr-copilot-prod.usepeppr.ai/api
  baseurl_source: declared
  description: Aggregated analytics across sessions.
  name: Peppr Dashboard API
  slug: peppr-ai-dashboard-api
- baseURL: https://caspr-copilot-prod.usepeppr.ai/api
  baseurl_source: declared
  description: Connected data sources and semantic search.
  name: Peppr Knowledge Base API
  slug: peppr-ai-knowledge-base-api
- baseURL: https://caspr-copilot-prod.usepeppr.ai/api
  baseurl_source: declared
  description: Curated battle cards maintained by sales leadership.
  name: Peppr QA Pairs API
  slug: peppr-ai-qa-pairs-api
- baseURL: https://caspr-copilot-prod.usepeppr.ai/api
  baseurl_source: declared
  description: Call sessions — the top-level container for transcripts, threads, analysis, and notes.
  name: Peppr Sessions API
  slug: peppr-ai-sessions-api
- baseURL: https://caspr-copilot-prod.usepeppr.ai/api
  baseurl_source: declared
  description: Health checks and metadata.
  name: Peppr System API
  slug: peppr-ai-system-api
- baseURL: https://caspr-copilot-prod.usepeppr.ai/api
  baseurl_source: declared
  description: Raw transcript lines for sessions.
  name: Peppr Transcripts API
  slug: peppr-ai-transcripts-api
artifact_total: 26
common:
- group: build
  href: https://artifacts.apis.io/peppr-ai/mcp/peppr-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/peppr-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/peppr-ai/mcp/peppr-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peppr-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peppr-ai/agentic-access/peppr-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peppr-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/peppr-ai/rules/peppr-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/peppr-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/peppr-ai/json-ld/peppr-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peppr-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/peppr-ai/vocabulary/peppr-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peppr-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peppr-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peppr-ai/data-model/peppr-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peppr-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/peppr-ai/changelog/peppr-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/peppr-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/peppr-ai/conventions/peppr-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peppr-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/peppr-ai/lifecycle/peppr-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/peppr-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/peppr-ai/errors/peppr-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peppr-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peppr-ai/conformance/peppr-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peppr-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peppr-ai/llms/peppr-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peppr-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/peppr-ai/a2a/peppr-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/peppr-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/peppr-ai/well-known/peppr-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peppr-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/peppr-ai/hosts/peppr-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peppr-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/peppr-ai/integrations/peppr-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/peppr-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/peppr-ai/vendors/peppr-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peppr-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peppr-ai/authentication/peppr-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peppr-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peppr-ai/security/peppr-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peppr-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usepeppr.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usepeppr.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usepeppr.ai/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.usepeppr.ai/changelog
- group: operate
  title: ''
  type: Support
  url: https://docs.usepeppr.ai/support
- group: start
  title: ''
  type: Login
  url: https://app.usepeppr.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.usepeppr.ai/admin/plans-and-billing
- group: build
  title: ''
  type: Integrations
  url: https://www.usepeppr.ai/integrations
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usepeppr.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usepeppr.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peppr-ai
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.usepeppr.ai/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.usepeppr.ai/privacy
created: '2026-12-23'
description: Peppr (Peppr AI, Inc., San Francisco; backed by Y Combinator) makes Caspr, a live AI copilot for sales calls. It captures call audio on the rep's own computer, detects prospect questions in real time and surfaces answers from the team's knowledge base, tracks playbook coverage live, and after the call produces notes, question classification, coaching feedback and knowledge gaps. The Caspr REST API exposes sessions, transcripts, post-call analysis, call notes, battle-card QA pairs, knowledge-base connectors and dashboard analytics behind a bearer API key.
json_schemas:
- name: CallAnalysisEvent
  property_count: 21
  slug: peppr-ai-call-analysis-event
- name: CallAnalysis
  property_count: 14
  slug: peppr-ai-call-analysis
- name: Connector
  property_count: 13
  slug: peppr-ai-connector
- name: DashboardAnalytics
  property_count: 4
  slug: peppr-ai-dashboard-analytics
- name: QAPair
  property_count: 12
  slug: peppr-ai-qapair
- name: QARecommendation
  property_count: 11
  slug: peppr-ai-qarecommendation
jsonld:
- class_count: 20
  name: Peppr Ai Context
  property_count: 103
  slug: peppr-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.usepeppr.ai; 3 tools listed.
  name: Caspr Docs MCP
  slug: caspr-docs-mcp
modified: '2026-12-23'
name: Peppr
nav: Providers
network: true
overview: 'Peppr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Call Analysis API, Call Notes API, Dashboard API, and 5 more. Tagged areas include AI Copilot, Call Analytics, Sales Enablement, Conversation Intelligence, and Knowledge Management.


  The Peppr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Peppr''s developer surface includes changelog, authentication, documentation, getting-started guide, support, pricing, and 28 more developer resources.'
plans:
- name: Peppr Plans Pricing
  plan_count: 0
  slug: peppr-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Peppr Rate Limits
  slug: peppr-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Peppr API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 7
  slug: peppr-ai-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.13
  coverage:
    artifact_dirs: 27
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 82.8
    developer_ergonomics: 39.0
    discoverability: 71.7
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Peppr Authentication
  slug: peppr-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Peppr Domain Security
  slug: peppr-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: peppr-ai-close-knowledge-gaps
  slug: peppr-ai-close-knowledge-gaps
  url: https://artifacts.apis.io/peppr-ai/skills/peppr-ai-close-knowledge-gaps.md
- name: peppr-ai-create-and-manage-qa-pairs
  slug: peppr-ai-create-and-manage-qa-pairs
  url: https://artifacts.apis.io/peppr-ai/skills/peppr-ai-create-and-manage-qa-pairs.md
- name: pepprai
  slug: peppr-ai-pepprai
  url: https://artifacts.apis.io/peppr-ai/skills/peppr-ai-pepprai.md
- name: peppr-ai-review-a-call
  slug: peppr-ai-review-a-call
  url: https://artifacts.apis.io/peppr-ai/skills/peppr-ai-review-a-call.md
slug: peppr-ai
tags:
- AI Copilot
- Call Analytics
- Sales Enablement
- Conversation Intelligence
- Knowledge Management
- Sales Coaching
- Integration
website: https://www.usepeppr.ai/
---
