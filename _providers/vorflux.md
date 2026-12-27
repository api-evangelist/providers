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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://us1.vorflux.com/api/v1
  baseurl_source: declared
  description: 'Create and manage Vorflux agent sessions over REST: send and stream messages, answer decisions, approve plans, read artifacts, sub-sessions and usage, manage session groups, list Autobots, run asynchr'
  name: Vorflux REST API
  slug: vorflux-rest-api
- description: Hosted remote MCP server (Streamable HTTP) that lets Claude Code, Codex, Cursor or any MCP client start and follow Vorflux cloud sessions, answer their questions, approve plans and manage Autobots, us
  name: Vorflux MCP Server
  slug: vorflux-mcp-server
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/vorflux/integrations/vorflux-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vorflux-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/vorflux/rate-limits/vorflux-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vorflux-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vorflux/plans/vorflux-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vorflux-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vorflux/rules/vorflux-rules.yml
  title: ''
  type: Spectral
  url: rules/vorflux-rules.yml
- group: design
  href: https://artifacts.apis.io/vorflux/json-ld/vorflux-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vorflux-context.jsonld
- group: design
  href: https://artifacts.apis.io/vorflux/vocabulary/vorflux-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vorflux-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vorflux/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vorflux/data-model/vorflux-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vorflux-data-model.yml
- group: build
  href: https://artifacts.apis.io/vorflux/cli/vorflux-cli.yml
  title: ''
  type: CLI
  url: cli/vorflux-cli.yml
- group: design
  href: https://artifacts.apis.io/vorflux/conventions/vorflux-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vorflux-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.vorflux.com/
- group: auth
  href: https://artifacts.apis.io/vorflux/authentication/vorflux-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vorflux-authentication.yml
- group: design
  href: https://artifacts.apis.io/vorflux/errors/vorflux-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vorflux-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vorflux/conformance/vorflux-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vorflux-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vorflux/llms/vorflux-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vorflux-llms.txt
- group: build
  href: https://artifacts.apis.io/vorflux/mcp/vorflux-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vorflux-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vorflux/mcp/vorflux-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vorflux-mcp.yml
- group: other
  href: https://artifacts.apis.io/vorflux/hosts/vorflux-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vorflux-hosts.yml
- group: other
  href: https://artifacts.apis.io/vorflux/vendors/vorflux-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vorflux-vendors.yml
- group: build
  href: https://artifacts.apis.io/vorflux/packages/vorflux-packages.yml
  title: ''
  type: SDKs
  url: packages/vorflux-packages.yml
- group: build
  href: https://artifacts.apis.io/vorflux/packages/vorflux-packages.yml
  title: ''
  type: Packages
  url: packages/vorflux-packages.yml
- group: auth
  href: https://artifacts.apis.io/vorflux/security/vorflux-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vorflux-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vorflux/security/vorflux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vorflux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vorflux.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vorflux.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://vorflux.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://vorflux.com/docs/api/sessions
- group: commercial
  title: ''
  type: Pricing
  url: https://vorflux.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://vorflux.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vorflux.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vorflux.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://us1.vorflux.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vorflux-eng
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vorflux.com/privacy-policy/
- group: other
  title: ''
  type: DataResidency
  url: https://vorflux.com/privacy-policy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://vorflux.com/privacy-policy/
created: '2026-12-24'
description: Vorflux (Vorflux, Inc.) is a cloud AI software engineering platform. AutoBots are always-on AI coworkers that live in Slack and take ongoing responsibilities, and agent sessions plan, build, test and open pull requests, each on its own dedicated cloud machine. Developers drive it from a REST API (sessions, session groups, Autobots, batch prompts and Claude subscription settings) authenticated with vfx_sk_ Bearer keys, a hosted remote MCP server for Claude Code, Codex and Cursor, and an ACP bridge binary for Zed and other editors. Machine hours and model tokens are paid from prepaid credits.
image: https://vorflux.com/branding/og-image.png
json_schemas:
- name: GetApiV1AutobotsAutobotidSessionsResponse
  property_count: 8
  slug: vorflux-get-api-v1-autobots-autobotid-sessions-response
- name: GetApiV1AutobotsResponse
  property_count: 17
  slug: vorflux-get-api-v1-autobots-response
- name: GetApiV1ModelsResponse
  property_count: 15
  slug: vorflux-get-api-v1-models-response
- name: GetApiV1SessionsSessionidResponse
  property_count: 13
  slug: vorflux-get-api-v1-sessions-sessionid-response
- name: GetApiV1SessionsSessionidUsageResponse
  property_count: 21
  slug: vorflux-get-api-v1-sessions-sessionid-usage-response
- name: PostV1ApikeysResponse
  property_count: 7
  slug: vorflux-post-v1-apikeys-response
jsonld:
- class_count: 53
  name: Vorflux Context
  property_count: 122
  slug: vorflux-context
layout: provider
mcp_servers:
- description: Vorflux is a remote MCP server (Streamable HTTP) that lets Claude Code, Codex, Cursor or any MCP client hand a task to a Vorflux cloud session, check its progress, answer its questions, and get the pu
  name: Vorflux MCP Server
  slug: vorflux-mcp-server
modified: '2026-12-24'
name: Vorflux
nav: Providers
network: true
overview: 'Vorflux is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, AI Agents, Software Engineering, Developer Tools, and Code Review.


  The Vorflux catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vorflux''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, pricing, support, and 29 more developer resources.'
plans:
- name: Vorflux Plans Pricing
  plan_count: 3
  slug: vorflux-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Vorflux Rate Limits
  slug: vorflux-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Vorflux API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: vorflux-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 48.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.17
  coverage:
    artifact_dirs: 24
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vorflux Authentication
  slug: vorflux-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vorflux Domain Security
  slug: vorflux-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vorflux Trust Center
  slug: vorflux-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: vorflux-batch-prompt
  slug: vorflux-batch-prompt
  url: https://artifacts.apis.io/vorflux/skills/vorflux-batch-prompt.md
- name: vorflux-create-session-from-models
  slug: vorflux-create-session-from-models
  url: https://artifacts.apis.io/vorflux/skills/vorflux-create-session-from-models.md
- name: vorflux-plan-and-approve
  slug: vorflux-plan-and-approve
  url: https://artifacts.apis.io/vorflux/skills/vorflux-plan-and-approve.md
slug: vorflux
tags:
- Company
- AI Agents
- Software Engineering
- Developer Tools
- Code Review
- Pull Requests
- MCP
- Automation
website: https://vorflux.com/
---
