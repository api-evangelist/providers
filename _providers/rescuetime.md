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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://www.rescuetime.com/api/resource
  baseurl_source: declared
  description: 'RESTful API for managing RescueTime resources: users, accounts and organizations, offline time entries and timelines, focus sessions and zones, projects, tasks, clients and project time, calendar even'
  name: RescueTime Resource API
  slug: resource-api
- baseURL: https://www.rescuetime.com/anapi
  baseurl_source: declared
  description: 'Query API for historical RescueTime activity data and productivity metrics: the analytic data pivot, daily summary feed, alerts feed, daily highlights feed and post, focus session trigger and feeds, a'
  name: RescueTime Analytic Data API
  slug: analytic-data-api
- description: Remote Model Context Protocol server (Streamable HTTP) that lets AI assistants read recent activity, time rollups, timesheet reports, projects, tasks and clients and current focus state, and, with OAu
  name: RescueTime MCP Server
  slug: mcp-server
artifact_total: 26
common:
- group: other
  title: ''
  type: Leadership
  url: https://www.rescuetime.com/features/focus/team
- group: build
  href: https://artifacts.apis.io/rescuetime/integrations/rescuetime-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rescuetime-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/rescuetime/rate-limits/rescuetime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rescuetime-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rescuetime/plans/rescuetime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rescuetime-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rescuetime/rules/rescuetime-rules.yml
  title: ''
  type: Spectral
  url: rules/rescuetime-rules.yml
- group: design
  href: https://artifacts.apis.io/rescuetime/json-ld/rescuetime-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rescuetime-context.jsonld
- group: design
  href: https://artifacts.apis.io/rescuetime/vocabulary/rescuetime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rescuetime-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rescuetime/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rescuetime/data-model/rescuetime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rescuetime-data-model.yml
- group: design
  href: https://artifacts.apis.io/rescuetime/conventions/rescuetime-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rescuetime-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rescuetime.com/security
- group: auth
  href: https://artifacts.apis.io/rescuetime/authentication/rescuetime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rescuetime-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rescuetime/scopes/rescuetime-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rescuetime-scopes.yml
- group: design
  href: https://artifacts.apis.io/rescuetime/lifecycle/rescuetime-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rescuetime-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rescuetime/conformance/rescuetime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rescuetime-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rescuetime/llms/rescuetime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rescuetime-llms.txt
- group: build
  href: https://artifacts.apis.io/rescuetime/mcp/rescuetime-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rescuetime-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rescuetime/mcp/rescuetime-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rescuetime-mcp.yml
- group: auth
  href: https://artifacts.apis.io/rescuetime/well-known/rescuetime-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rescuetime-security.txt
- group: auth
  href: https://artifacts.apis.io/rescuetime/well-known/rescuetime-rescuetime-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rescuetime-rescuetime-security.txt
- group: auth
  href: https://artifacts.apis.io/rescuetime/well-known/rescuetime-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rescuetime-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/rescuetime/well-known/rescuetime-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rescuetime-api-security.txt
- group: agent
  href: https://artifacts.apis.io/rescuetime/well-known/rescuetime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rescuetime-well-known.yml
- group: other
  href: https://artifacts.apis.io/rescuetime/hosts/rescuetime-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rescuetime-hosts.yml
- group: other
  href: https://artifacts.apis.io/rescuetime/vendors/rescuetime-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rescuetime-vendors.yml
- group: build
  href: https://artifacts.apis.io/rescuetime/packages/rescuetime-packages.yml
  title: ''
  type: SDKs
  url: packages/rescuetime-packages.yml
- group: build
  href: https://artifacts.apis.io/rescuetime/packages/rescuetime-packages.yml
  title: ''
  type: Packages
  url: packages/rescuetime-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.rescuetime.com/category/201-getting-started
- group: auth
  href: https://artifacts.apis.io/rescuetime/security/rescuetime-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rescuetime-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rescuetime/security/rescuetime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rescuetime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rescuetime/security/rescuetime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rescuetime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rescuetime.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.rescuetime.com/rtx/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.rescuetime.com/api-docs
- group: company
  title: ''
  type: Blog
  url: https://blog.rescuetime.com
- group: operate
  title: ''
  type: Support
  url: https://help.rescuetime.com/
- group: operate
  title: ''
  type: Community
  url: https://community.rescuetime.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rescuetime.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.rescuetime.com/unified/users/new
- group: start
  title: ''
  type: Login
  url: https://www.rescuetime.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rescuetime.com/rtx/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rescuetime.com/rtx/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.rescuetime.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rescuetime.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.rescuetime.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rescuetime
- group: company
  title: ''
  type: About
  url: https://www.rescuetime.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/rescuetime/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/rescuetime
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@RescueTimeOfficial
- group: other
  title: ''
  type: Subprocessors
  url: https://help.rescuetime.com/article/122-what-are-your-sub-processors-as-defined-by-the-gdpr
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.rescuetime.com/mcp
  - status: null
    url: https://dev.rescuetime.com/mcp
  - status: 401
    url: https://rescuetime.com/mcp
  - status: 200
    url: http://rescuetime.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: RescueTime is an automatic time-tracking and productivity company that records time spent in applications and websites, classifies it by category and productivity level, and adds focus sessions, distraction blocking, goals, alerts and automated project timesheets for individuals and teams. It publishes an Analytic Data API for querying logged activity and productivity summaries, a RESTful Resource API for managing projects, tasks, time entries, focus sessions, alerts and goals, and a remote Model Context Protocol server that gives AI assistants OAuth-scoped access to tracked time and focus state.
image: https://assets.rescuetime.com/images/sharing/main-og.png
json_schemas:
- name: GetAnapiFocustimeEndedFeedResponse
  property_count: 2
  slug: rescuetime-get-anapi-focustime-ended-feed-response
- name: PostAnapiHighlightsPostRequest
  property_count: 3
  slug: rescuetime-post-anapi-highlights-post-request
- name: PostAnapiOfflineTimePostRequest
  property_count: 5
  slug: rescuetime-post-anapi-offline-time-post-request
- name: PostAnapiStartFocustimeRequest
  property_count: 1
  slug: rescuetime-post-anapi-start-focustime-request
- name: PostApiResourceAccountsBetaResponse
  property_count: 8
  slug: rescuetime-post-api-resource-accounts-beta-response
- name: PostApiResourceLabeledTimeProjectTimesCreateForProjectTaskRe
  property_count: 5
  slug: rescuetime-post-api-resource-labeled-time-project-times-create-for-project-task-re
- name: PostApiResourceLabeledTimeProjectTimesSplitRequest
  property_count: 8
  slug: rescuetime-post-api-resource-labeled-time-project-times-split-request
- name: PostApiResourceLabeledTimeProjectTimesUpdateForProjectTaskRe
  property_count: 8
  slug: rescuetime-post-api-resource-labeled-time-project-times-update-for-project-task-re
- name: PostApiResourceTasksRequest
  property_count: 7
  slug: rescuetime-post-api-resource-tasks-request
- name: PostApiResourceWebNotificationsRequest
  property_count: 5
  slug: rescuetime-post-api-resource-web-notifications-request
jsonld:
- class_count: 120
  name: Rescuetime Context
  property_count: 131
  slug: rescuetime-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.rescuetime.com requiring OAuth; 17 tools listed.
  name: RescueTime MCP Server
  slug: rescuetime-mcp-server
modified: '2026-12-23'
name: RescueTime
nav: Providers
network: true
overview: 'RescueTime is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Resource API, Analytic Data API, and 1 more. Tagged areas include Company, Time Tracking, Productivity, Focus, and Timesheets.


  The RescueTime catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RescueTime''s developer surface includes authentication, getting-started guide, documentation, engineering blog, support, pricing, signup flow, and 44 more developer resources.'
plans:
- name: RescueTime Plans Pricing
  plan_count: 9
  slug: rescuetime-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: RescueTime Rate Limits
  slug: rescuetime-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: RescueTime API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: rescuetime-rules
scopes:
- name: RescueTime Scopes
  scope_count: 8
  slug: rescuetime-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.34
      facet: regulatory
      mean: 15.1
      score: 50.7
      weight: 0.15
    base: 53.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 27.7
    developer_ergonomics: 62.8
    discoverability: 93.3
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RescueTime Authentication
  slug: rescuetime-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: RescueTime Domain Security
  slug: rescuetime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RescueTime Vulnerability Disclosure
  slug: rescuetime-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: RescueTime Trust Center
  slug: rescuetime-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: rescuetime-log-offline-time
  slug: rescuetime-log-offline-time
  url: https://artifacts.apis.io/rescuetime/skills/rescuetime-log-offline-time.md
- name: rescuetime
  slug: rescuetime-rescuetime
  url: https://artifacts.apis.io/rescuetime/skills/rescuetime-rescuetime.md
- name: rescuetime-weekly-productivity-review
  slug: rescuetime-weekly-productivity-review
  url: https://artifacts.apis.io/rescuetime/skills/rescuetime-weekly-productivity-review.md
slug: rescuetime
tags:
- Company
- Time Tracking
- Productivity
- Focus
- Timesheets
- MCP
- Analytics
website: https://www.rescuetime.com/
---
