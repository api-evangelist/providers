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
  - rate-limits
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: PlanSend Agentic Access
  operation_count: 15
  slug: plansend-io-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://plansend.io/api/v1
  baseurl_source: declared
  description: The Channels API from PlanSend, for channels.
  name: PlanSend Channels API
  slug: plansend-io-channels-api
- baseURL: https://plansend.io/api/v1
  baseurl_source: declared
  description: The Jobs API from PlanSend, for jobs.
  name: PlanSend Jobs API
  slug: plansend-io-jobs-api
- baseURL: https://plansend.io/api/v1
  baseurl_source: declared
  description: The Media API from PlanSend, for media.
  name: PlanSend Media API
  slug: plansend-io-media-api
- baseURL: https://plansend.io/api/v1
  baseurl_source: declared
  description: The Metrics API from PlanSend, for metrics.
  name: PlanSend Metrics API
  slug: plansend-io-metrics-api
- baseURL: https://plansend.io/api/v1
  baseurl_source: declared
  description: The PlanSend REST API API from PlanSend, for plansend rest api.
  name: PlanSend PlanSend REST API
  slug: plansend-io-plansend-rest-api-api
- baseURL: https://plansend.io/api/v1
  baseurl_source: declared
  description: The Posts API from PlanSend, for posts.
  name: PlanSend Posts API
  slug: plansend-io-posts-api
- baseURL: https://plansend.io/api/v1
  baseurl_source: declared
  description: The Workspaces API from PlanSend, for workspaces.
  name: PlanSend Workspaces API
  slug: plansend-io-workspaces-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/plansend-io/agentic-access/plansend-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plansend-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/plansend-io/rate-limits/plansend-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plansend-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plansend-io/plans/plansend-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plansend-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plansend-io/rules/plansend-io-rules.yml
  title: ''
  type: Spectral
  url: rules/plansend-io-rules.yml
- group: design
  href: https://artifacts.apis.io/plansend-io/json-ld/plansend-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plansend-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/plansend-io/vocabulary/plansend-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plansend-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plansend-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plansend-io/data-model/plansend-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plansend-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/plansend-io/cli/plansend-io-cli.yml
  title: ''
  type: CLI
  url: cli/plansend-io-cli.yml
- group: design
  href: https://artifacts.apis.io/plansend-io/conventions/plansend-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plansend-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://plansend.io/security
- group: design
  href: https://artifacts.apis.io/plansend-io/lifecycle/plansend-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plansend-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plansend-io/errors/plansend-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plansend-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plansend-io/conformance/plansend-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plansend-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/plansend-io/overlays/plansend-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plansend-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/plansend-io/llms/plansend-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plansend-io-llms.txt
- group: build
  href: https://artifacts.apis.io/plansend-io/mcp/plansend-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/plansend-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plansend-io/mcp/plansend-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plansend-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plansend-io/well-known/plansend-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plansend-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/plansend-io/hosts/plansend-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plansend-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/plansend-io/integrations/plansend-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plansend-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/plansend-io/packages/plansend-io-packages.yml
  title: ''
  type: SDKs
  url: packages/plansend-io-packages.yml
- group: build
  href: https://artifacts.apis.io/plansend-io/packages/plansend-io-packages.yml
  title: ''
  type: Packages
  url: packages/plansend-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/plansend-io/authentication/plansend-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plansend-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plansend-io/scopes/plansend-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plansend-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/plansend-io/security/plansend-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plansend-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plansend-io/security/plansend-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plansend-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plansend-io/security/plansend-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plansend-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plansend.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plansend.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://plansend.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://plansend.io/developers#endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://plansend.io/help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://plansend.io/help
- group: commercial
  title: ''
  type: Pricing
  url: https://plansend.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://plansend.io/login
- group: start
  title: ''
  type: Login
  url: https://plansend.io/login
- group: auth
  title: ''
  type: Security
  url: https://plansend.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plansend.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plansend.io/privacy
created: '2026-12-25'
description: PlanSend is an approval-first social media scheduler for agencies, freelancers, teams and AI agents, operated by ULA SOFT LTD (London, UK). It lets users share no-login client review links so clients can approve posts or request changes, schedules and publishes across multiple social networks, and exposes the same workflow to automation through a remote MCP server, a CLI, a SKILL.md agent skill, webhooks and a REST API under https://plansend.io/api/v1, with integrations for Claude Code, ChatGPT, Cursor, Codex and n8n.
image: https://plansend.io/images/og-plansend.png
json_schemas:
- name: ApiIndex
  property_count: 8
  slug: plansend-io-api-index
- name: Channel
  property_count: 5
  slug: plansend-io-channel
- name: Job
  property_count: 8
  slug: plansend-io-job
- name: MediaItem
  property_count: 5
  slug: plansend-io-media-item
- name: Post
  property_count: 6
  slug: plansend-io-post
- name: Workspace
  property_count: 4
  slug: plansend-io-workspace
jsonld:
- class_count: 7
  name: Plansend Io Context
  property_count: 29
  slug: plansend-io-context
layout: provider
mcp_servers:
- description: Approval-first social media scheduling MCP server for AI agents (24 tools across 10 networks).
  name: PlanSend MCP Server
  slug: plansend-mcp-server
modified: '2026-12-25'
name: PlanSend
nav: Providers
network: true
overview: 'PlanSend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Channels API, Jobs API, Media API, and 4 more. Tagged areas include Company, Social Media, Scheduling, Content Approval, and Marketing Agencies.


  The PlanSend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PlanSend''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, pricing, and 33 more developer resources.'
plans:
- name: PlanSend Plans Pricing
  plan_count: 5
  slug: plansend-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: PlanSend Rate Limits
  slug: plansend-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: PlanSend API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 4
  slug: plansend-io-rules
scopes:
- name: PlanSend Scopes
  scope_count: 4
  slug: plansend-io-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.72
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 76.2
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 38.1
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
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PlanSend Authentication
  slug: plansend-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: PlanSend Domain Security
  slug: plansend-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PlanSend Vulnerability Disclosure
  slug: plansend-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PlanSend Trust Center
  slug: plansend-io-trust-center
  summary_line: PCI DSS
skill_count: 3
skills:
- name: draft-and-request-approval
  slug: plansend-io-draft-and-request-approval
  url: https://artifacts.apis.io/plansend-io/skills/plansend-io-draft-and-request-approval.md
- name: review-publishing-performance
  slug: plansend-io-review-publishing-performance
  url: https://artifacts.apis.io/plansend-io/skills/plansend-io-review-publishing-performance.md
- name: revise-and-schedule-approved-post
  slug: plansend-io-revise-and-schedule-approved-post
  url: https://artifacts.apis.io/plansend-io/skills/plansend-io-revise-and-schedule-approved-post.md
slug: plansend-io
tags:
- Company
- Social Media
- Scheduling
- Content Approval
- Marketing Agencies
- MCP
- AI Agents
- Publishing
website: https://plansend.io/
---
