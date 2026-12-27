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
  - rate-limits
  - security
  trial: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Slashy Agentic Access
  operation_count: 14
  slug: slashy-agentic-access
  summary_line: 14 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.slashy.com
  baseurl_source: declared
  description: The calling key.
  name: Slashy Account API
  slug: slashy-account-api
- baseURL: https://api.slashy.com
  baseurl_source: declared
  description: Team response-time analytics.
  name: Slashy Analytics API
  slug: slashy-analytics-api
- baseURL: https://api.slashy.com
  baseurl_source: declared
  description: Members' primary calendars.
  name: Slashy Calendar API
  slug: slashy-calendar-api
- baseURL: https://api.slashy.com
  baseurl_source: declared
  description: Members and inboxes the key can read, and the org chart that decides who reads whose mail.
  name: Slashy Directory API
  slug: slashy-directory-api
- baseURL: https://api.slashy.com
  baseurl_source: declared
  description: Bulk Parquet files of the key's mail, for loading into a warehouse.
  name: Slashy Exports API
  slug: slashy-exports-api
- baseURL: https://api.slashy.com
  baseurl_source: declared
  description: Threads, messages and search. Metadata by default; content with `mail.content.read`.
  name: Slashy Mail API
  slug: slashy-mail-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/slashy/agentic-access/slashy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slashy-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/slashy/rate-limits/slashy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slashy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/slashy/plans/slashy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slashy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slashy/rules/slashy-rules.yml
  title: ''
  type: Spectral
  url: rules/slashy-rules.yml
- group: design
  href: https://artifacts.apis.io/slashy/json-ld/slashy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slashy-context.jsonld
- group: design
  href: https://artifacts.apis.io/slashy/vocabulary/slashy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slashy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/slashy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slashy/data-model/slashy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slashy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/slashy/changelog/slashy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slashy-changelog.yml
- group: design
  href: https://artifacts.apis.io/slashy/conventions/slashy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slashy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/slashy/scopes/slashy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/slashy-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.slashy.com
- group: design
  href: https://artifacts.apis.io/slashy/lifecycle/slashy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slashy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/slashy/errors/slashy-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/slashy-error-codes.yml
- group: design
  href: https://artifacts.apis.io/slashy/errors/slashy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slashy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slashy/conformance/slashy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slashy-conformance.yml
- group: other
  href: https://artifacts.apis.io/slashy/overlays/slashy-enterprise-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slashy-enterprise-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/slashy/llms/slashy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slashy-llms.txt
- group: other
  href: https://artifacts.apis.io/slashy/a2a/slashy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/slashy-a2a.yml
- group: build
  href: https://artifacts.apis.io/slashy/mcp/slashy-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/slashy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/slashy/mcp/slashy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slashy-mcp.yml
- group: auth
  href: https://artifacts.apis.io/slashy/well-known/slashy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slashy-security.txt
- group: agent
  href: https://artifacts.apis.io/slashy/well-known/slashy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slashy-well-known.yml
- group: other
  href: https://artifacts.apis.io/slashy/hosts/slashy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slashy-hosts.yml
- group: build
  href: https://artifacts.apis.io/slashy/integrations/slashy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/slashy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/slashy/vendors/slashy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slashy-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.slashy.com/getting-started/signing-in
- group: auth
  href: https://artifacts.apis.io/slashy/authentication/slashy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slashy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.slashy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.slashy.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.slashy.com/
- group: operate
  title: ''
  type: Support
  url: https://www.slashy.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.slashy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.slashy.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.slashy.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slashy.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slashy.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.slashy.com/security
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.slashy.com/dpa
- group: company
  title: ''
  type: About
  url: https://www.slashy.com/about
- group: other
  title: ''
  type: Enterprise
  url: https://www.slashy.com/enterprise
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://help.slashy.com/features/integrations/mcp
- group: company
  title: ''
  type: Twitter
  url: https://x.com/slashyemail
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/slashy-email/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@slashymail
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/slashy.ai/
- group: auth
  href: https://artifacts.apis.io/slashy/security/slashy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slashy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slashy/security/slashy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slashy-domain-security.yml
created: '2026-12-23'
description: Slashy (Slashy, Inc., a Y Combinator-backed company) builds an AI-powered intelligent inbox for founders and growing teams. It drafts email replies in the user's voice, schedules meetings, manages multiple inboxes and calendars, runs automations and reminders, and handles follow-ups, with access via desktop, mobile, iMessage, Slack and voice. Slashy also offers a hosted Slashy MCP server that brings the inbox into AI tools such as Claude, Cursor and Codex, and an Enterprise plan with SSO, SCIM and SOC 2 Type II security controls.
image: https://www.slashy.com/og-image.jpg
json_schemas:
- name: ExportRequest
  property_count: 2
  slug: slashy-export-request
- name: Export
  property_count: 12
  slug: slashy-export
- name: Me
  property_count: 3
  slug: slashy-me
- name: OrgChartMember
  property_count: 6
  slug: slashy-org-chart-member
- name: TeamAnalytics
  property_count: 9
  slug: slashy-team-analytics
- name: Thread
  property_count: 12
  slug: slashy-thread
jsonld:
- class_count: 39
  name: Slashy Context
  property_count: 122
  slug: slashy-context
layout: provider
mcp_servers:
- description: Slashy's hosted remote MCP server, giving MCP clients (Claude, ChatGPT, Cursor, Codex, Notion, Grok and others) access to a user's Slashy email, calendar, tasks, reminders, automations, research, meet
  name: Slashy MCP
  slug: slashy-mcp
modified: '2026-12-23'
name: Slashy
nav: Providers
network: true
overview: 'Slashy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Analytics API, Calendar API, and 3 more. Tagged areas include Company, Email, Artificial Intelligence, Productivity, and Calendar.


  The Slashy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slashy''s developer surface includes changelog, getting-started guide, authentication, documentation, support, engineering blog, pricing, and 41 more developer resources.'
plans:
- name: Slashy Plans Pricing
  plan_count: 2
  slug: slashy-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 7
  name: Slashy Rate Limits
  slug: slashy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Slashy API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: slashy-rules
scopes:
- name: Slashy Scopes
  scope_count: 6
  slug: slashy-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 15.1
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.57
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 81.1
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 66.7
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
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Slashy Authentication
  slug: slashy-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Slashy Domain Security
  slug: slashy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Slashy Vulnerability Disclosure
  slug: slashy-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: slashy-export-team-mail
  slug: slashy-export-team-mail
  url: https://artifacts.apis.io/slashy/skills/slashy-export-team-mail.md
- name: slashy-manage-org-chart
  slug: slashy-manage-org-chart
  url: https://artifacts.apis.io/slashy/skills/slashy-manage-org-chart.md
- name: slashy-read-team-mail
  slug: slashy-read-team-mail
  url: https://artifacts.apis.io/slashy/skills/slashy-read-team-mail.md
- name: slashy-team-calendar-analytics
  slug: slashy-team-calendar-analytics
  url: https://artifacts.apis.io/slashy/skills/slashy-team-calendar-analytics.md
slug: slashy
tags:
- Company
- Email
- Artificial Intelligence
- Productivity
- Calendar
- Scheduling
- MCP
- Y Combinator
website: https://www.slashy.com/
---
