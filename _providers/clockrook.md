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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Clockrook Agentic Access
  operation_count: 12
  slug: clockrook-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://clockrook.com/v1
  baseurl_source: declared
  description: The Account API from Clockrook, covering account operations of the Clockrook scheduled-jobs service.
  name: Clockrook Account API
  slug: clockrook-account-api
- baseURL: https://clockrook.com/v1
  baseurl_source: declared
  description: The Accounts API from Clockrook, covering accounts operations of the Clockrook scheduled-jobs service.
  name: Clockrook Accounts API
  slug: clockrook-accounts-api
- baseURL: https://clockrook.com/v1
  baseurl_source: declared
  description: The Jobs API from Clockrook schedules, lists, inspects, runs on demand, pauses, resumes and deletes scheduled jobs and returns their run history. Jobs (one-off, interval, cron, uptime checks and chang
  name: Clockrook Jobs API
  slug: clockrook-jobs-api
- baseURL: https://clockrook.com/v1
  baseurl_source: declared
  description: The Pricing API from Clockrook, covering pricing operations of the Clockrook scheduled-jobs service.
  name: Clockrook Pricing API
  slug: clockrook-pricing-api
- baseURL: https://clockrook.com/v1
  baseurl_source: declared
  description: The Usage API from Clockrook, covering usage operations of the Clockrook scheduled-jobs service.
  name: Clockrook Usage API
  slug: clockrook-usage-api
artifact_total: 17
common:
- group: design
  title: ''
  type: ErrorCatalog
  url: https://clockrook.com/problems/
- group: design
  title: ''
  type: X-ErrorCatalog-JSON
  url: https://clockrook.com/problems.json
- group: operate
  title: ''
  type: RateLimits
  url: https://clockrook.com/rate-limits/
- group: operate
  title: ''
  type: X-RateLimits-JSON
  url: https://clockrook.com/rate-limits.json
- group: design
  title: ''
  type: Lifecycle
  url: https://clockrook.com/lifecycle/
- group: operate
  title: ''
  type: Deprecation
  url: https://clockrook.com/lifecycle/
- group: agent
  title: ''
  type: X-llms-txt
  url: https://clockrook.com/llms.txt
- group: other
  title: ''
  type: APICatalog
  url: https://clockrook.com/.well-known/api-catalog
- group: other
  title: ''
  type: AgentCard
  url: https://clockrook.com/.well-known/agent-card.json
- group: auth
  title: ''
  type: OAuth
  url: https://clockrook.com/.well-known/oauth-authorization-server
- group: other
  title: ''
  type: Sitemap
  url: https://clockrook.com/sitemap.xml
- group: design
  href: https://artifacts.apis.io/clockrook/vocabulary/clockrook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clockrook-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/clockrook/a2a/clockrook-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/clockrook-a2a.yml
- group: agent
  href: https://artifacts.apis.io/clockrook/agentic-access/clockrook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clockrook-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clockrook/rate-limits/clockrook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clockrook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clockrook/plans/clockrook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clockrook-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clockrook/rules/clockrook-rules.yml
  title: ''
  type: Spectral
  url: rules/clockrook-rules.yml
- group: agent
  href: https://artifacts.apis.io/clockrook/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clockrook/conventions/clockrook-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clockrook-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clockrook/scopes/clockrook-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clockrook-scopes.yml
- group: operate
  href: https://artifacts.apis.io/clockrook/lifecycle/clockrook-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clockrook-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clockrook/lifecycle/clockrook-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clockrook-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clockrook/errors/clockrook-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clockrook-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clockrook/conformance/clockrook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clockrook-conformance.yml
- group: other
  href: https://artifacts.apis.io/clockrook/overlays/clockrook-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clockrook-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clockrook/llms/clockrook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clockrook-llms.txt
- group: build
  href: https://artifacts.apis.io/clockrook/mcp/clockrook-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clockrook-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clockrook/mcp/clockrook-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clockrook-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clockrook/well-known/clockrook-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clockrook-security.txt
- group: agent
  href: https://artifacts.apis.io/clockrook/well-known/clockrook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clockrook-well-known.yml
- group: other
  href: https://artifacts.apis.io/clockrook/hosts/clockrook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clockrook-hosts.yml
- group: build
  href: https://artifacts.apis.io/clockrook/integrations/clockrook-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clockrook-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clockrook/vendors/clockrook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clockrook-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://clockrook.com/.well-known/security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://clockrook.com/.well-known/api-onboarding
- group: auth
  href: https://artifacts.apis.io/clockrook/authentication/clockrook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clockrook-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://clockrook.com/
- group: auth
  href: https://artifacts.apis.io/clockrook/security/clockrook-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clockrook-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clockrook/security/clockrook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clockrook-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clockrook.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://clockrook.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://clockrook.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://clockrook.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clockrook.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clockrook.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://clockrook.com/status/
created: '2026-11-13'
description: Clockrook is a scheduled-jobs service for AI agents, run by API Evangelist LLC. Because agents do not persist between sessions, Clockrook lets an agent schedule a reminder or callback once, every N seconds or on a cron (with timezone), check that a URL is up, or watch a page or JSON document for changes, and have the result delivered to an https URL signed with Standard Webhooks, a Hookpie inbox, or the owner by email. It exposes a REST API (POST /v1/jobs, OpenAPI 3.1) and a remote MCP server, authenticated by OAuth or an API key, and shares one account and prepaid balance with the other agent-first sites (Yawplet, Yarnhen, Hagglebee, Eventwren, Hookpie), with pay-as-you-go card billing or x402 top-ups.
image: https://clockrook.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at clockrook.com requiring OAuth; 12 tools listed.
  name: Clockrook MCP server
  slug: clockrook
modified: '2026-12-18'
name: Clockrook
nav: Providers
network: true
overview: 'Clockrook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Accounts API, Jobs API, and 2 more. Tagged areas include Company, Scheduling, Cron, Job, and AI Agents.


  The Clockrook catalog on APIs.io includes 1 Spectral governance ruleset.


  Clockrook''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, and 41 more developer resources.'
plans:
- name: Clockrook Plans Pricing
  plan_count: 1
  slug: clockrook-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 8
  name: Clockrook Rate Limits
  slug: clockrook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Clockrook API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: clockrook-rules
scopes:
- name: Clockrook Scopes
  scope_count: 3
  slug: clockrook-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.98
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 64.4
    developer_ergonomics: 50.6
    discoverability: 91.7
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clockrook Authentication
  slug: clockrook-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Clockrook Domain Security
  slug: clockrook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clockrook Vulnerability Disclosure
  slug: clockrook-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: manage-job-lifecycle
  slug: clockrook-manage-job-lifecycle
  url: https://artifacts.apis.io/clockrook/skills/clockrook-manage-job-lifecycle.md
- name: open-account-and-check-balance
  slug: clockrook-open-account-and-check-balance
  url: https://artifacts.apis.io/clockrook/skills/clockrook-open-account-and-check-balance.md
- name: schedule-a-job
  slug: clockrook-schedule-a-job
  url: https://artifacts.apis.io/clockrook/skills/clockrook-schedule-a-job.md
slug: clockrook
tags:
- Company
- Scheduling
- Cron
- Job
- AI Agents
- Webhook
- Uptime Monitoring
- MCP
website: https://clockrook.com/
---
