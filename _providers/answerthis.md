---
access_model:
  confidence: high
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
  - scopes
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: AnswerThis Agentic Access
  operation_count: 71
  slug: answerthis-agentic-access
  summary_line: 71 operations · 30 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol server that lets Claude, ChatGPT, Codex, Cursor and other MCP clients search papers, read and save library papers, create and edit Writer drafts, and run systematic revie
  name: AnswerThis MCP
  slug: answerthis-mcp
- baseURL: https://api.answerthis.io/v1
  baseurl_source: declared
  description: Manage API keys and view their usage. These endpoints are used by the AnswerThis web app and require a signed-in session; they do not accept API keys.
  name: AnswerThis API keys API
  slug: answerthis-api-keys-api
- baseURL: https://api.answerthis.io/v1
  baseurl_source: declared
  description: Import papers by identifier or metadata, upload PDFs and input files, and retrieve parsed content.
  name: AnswerThis Papers and uploads API
  slug: answerthis-papers-and-uploads-api
- baseURL: https://api.answerthis.io/v1
  baseurl_source: declared
  description: Request a durable refresh of a saved research profile, inspect its status and compare retained observations.
  name: AnswerThis Research refreshes API
  slug: answerthis-research-refreshes-api
- baseURL: https://api.answerthis.io/v1
  baseurl_source: declared
  description: Track, inspect and cancel the work started by review commands.
  name: AnswerThis Review executions API
  slug: answerthis-review-executions-api
- baseURL: https://api.answerthis.io/v1
  baseurl_source: declared
  description: 'Create and manage persistent systematic reviews: edit their inputs, run searches and advance each stage.'
  name: AnswerThis Reviews API
  slug: answerthis-reviews-api
- baseURL: https://api.answerthis.io/v1
  baseurl_source: declared
  description: Screen papers against eligibility criteria or extract structured data from them as standalone jobs, then retrieve and export the results.
  name: AnswerThis Screening and extraction jobs API
  slug: answerthis-screening-and-extraction-jobs-api
- baseURL: https://api.answerthis.io/v1
  baseurl_source: declared
  description: Record final screening decisions, and create and compare immutable screening snapshots.
  name: AnswerThis Screening decisions and snapshots API
  slug: answerthis-screening-decisions-and-snapshots-api
- baseURL: https://api.answerthis.io/v1
  baseurl_source: declared
  description: Retrieve the account's billing period, API call allowance and credit balance.
  name: AnswerThis Usage API
  slug: answerthis-usage-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/answerthis/capabilities/answerthis-capability-edges.yml
  title: AnswerThis Business Capability Map
  type: CapabilityMap
  url: capabilities/answerthis-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/answerthis/agentic-access/answerthis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/answerthis-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/answerthis/plans/answerthis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/answerthis-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/answerthis/rules/answerthis-rules.yml
  title: ''
  type: Spectral
  url: rules/answerthis-rules.yml
- group: design
  href: https://artifacts.apis.io/answerthis/json-ld/answerthis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/answerthis-context.jsonld
- group: design
  href: https://artifacts.apis.io/answerthis/vocabulary/answerthis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/answerthis-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/answerthis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/answerthis/data-model/answerthis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/answerthis-data-model.yml
- group: design
  href: https://artifacts.apis.io/answerthis/conventions/answerthis-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/answerthis-conventions.yml
- group: design
  href: https://artifacts.apis.io/answerthis/conventions/answerthis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/answerthis-conventions.yml
- group: start
  href: https://artifacts.apis.io/answerthis/sandbox/answerthis-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/answerthis-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/answerthis/scopes/answerthis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/answerthis-scopes.yml
- group: design
  href: https://artifacts.apis.io/answerthis/lifecycle/answerthis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/answerthis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/answerthis/errors/answerthis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/answerthis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/answerthis/conformance/answerthis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/answerthis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/answerthis/llms/answerthis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/answerthis-llms.txt
- group: build
  href: https://artifacts.apis.io/answerthis/mcp/answerthis-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/answerthis-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/answerthis/mcp/answerthis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/answerthis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/answerthis/well-known/answerthis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/answerthis-well-known.yml
- group: other
  href: https://artifacts.apis.io/answerthis/hosts/answerthis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/answerthis-hosts.yml
- group: build
  href: https://artifacts.apis.io/answerthis/integrations/answerthis-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/answerthis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/answerthis/vendors/answerthis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/answerthis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/answerthis/authentication/answerthis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/answerthis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/answerthis/security/answerthis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/answerthis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://answerthis.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.answerthis.io/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://app.answerthis.io/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.answerthis.io/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://answerthis.io/guide/steps-to-use-answerthis-through-mcp
- group: company
  title: ''
  type: Blog
  url: https://answerthis.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://answerthis.io/our-pricing
- group: start
  title: ''
  type: Login
  url: https://app.answerthis.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.answerthis.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://answerthis.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://answerthis.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://answerthis.io/contact-us
created: '2026-12-09'
description: AnswerThis is an AI research platform for finding academic papers, exploring research questions and writing with citations, with literature reviews, agent-led systematic reviews and meta-analysis for academic and life-sciences teams. Developers reach it through the AnswerThis REST API at api.answerthis.io/v1 (screening, extraction and persistent systematic reviews, keyed with atk_live_/atk_test_ bearer keys) and a remote MCP server at api.answerthis.io/mcp that connects Claude, ChatGPT, Codex and Cursor to paper search, the user library and Writer drafts. Backed by Y Combinator.
image: https://framerusercontent.com/images/k1P2Yg1bkUNkBFNkSukOOKkkvg.jpg
json_schemas:
- name: ApiKeyUsage
  property_count: 14
  slug: answerthis-api-key-usage
- name: EditSession
  property_count: 7
  slug: answerthis-edit-session
- name: ExecutionResult
  property_count: 21
  slug: answerthis-execution-result
- name: JobItem
  property_count: 13
  slug: answerthis-job-item
- name: RefreshDetail
  property_count: 20
  slug: answerthis-refresh-detail
- name: ResumeStep
  property_count: 6
  slug: answerthis-resume-step
jsonld:
- class_count: 120
  name: Answerthis Context
  property_count: 257
  slug: answerthis-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.answerthis.io over streamable HTTP requiring OAuth; 68 tools listed.
  name: AnswerThis MCP
  slug: answerthis-mcp
modified: '2026-12-09'
name: AnswerThis
nav: Providers
network: true
overview: 'AnswerThis publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including API keys API, Papers and uploads API, Research refreshes API, and 6 more. Tagged areas include Company, Research, Academic Research, Artificial Intelligence, and Literature Review.


  The AnswerThis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnswerThis'' developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: AnswerThis Plans Pricing
  plan_count: 4
  slug: answerthis-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: AnswerThis Rate Limits
  slug: answerthis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: AnswerThis API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 9
  slug: answerthis-rules
scopes:
- name: AnswerThis Scopes
  scope_count: 13
  slug: answerthis-scopes
  summary_line: 13 scopes
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 18.4
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.54
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AnswerThis Authentication
  slug: answerthis-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: AnswerThis Domain Security
  slug: answerthis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: answerthis-create-and-populate-review
  slug: answerthis-create-and-populate-review
  url: https://artifacts.apis.io/answerthis/skills/answerthis-create-and-populate-review.md
- name: answerthis-research-refresh-workflow
  slug: answerthis-research-refresh-workflow
  url: https://artifacts.apis.io/answerthis/skills/answerthis-research-refresh-workflow.md
- name: answerthis-screening-decisions-and-snapshots
  slug: answerthis-screening-decisions-and-snapshots
  url: https://artifacts.apis.io/answerthis/skills/answerthis-screening-decisions-and-snapshots.md
- name: answerthis-upload-paper
  slug: answerthis-upload-paper
  url: https://artifacts.apis.io/answerthis/skills/answerthis-upload-paper.md
slug: answerthis
tags:
- Company
- Research
- Academic Research
- Artificial Intelligence
- Literature Review
- Systematic Review
- Citations
- MCP
website: https://answerthis.io/
---
