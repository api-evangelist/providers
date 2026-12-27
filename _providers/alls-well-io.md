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
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 65.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: All's Well Agentic Access
  operation_count: 22
  slug: alls-well-io-agentic-access
  summary_line: 22 operations · 11 acting
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP) that lets AI assistants such as Claude Code, Codex and Cursor check plan usage, create and manage monitors, alert contacts, servers, sites, projects and status page
  name: All's Well MCP Server
  slug: alls-well-mcp-server
- baseURL: https://alls-well.io/api/v1
  baseurl_source: declared
  description: SVG status badges for monitors shown on a public status page.
  name: All's Well Badges API
  slug: alls-well-io-badges-api
- baseURL: https://alls-well.io/api/v1
  baseurl_source: declared
  description: The result of each check run against a monitor.
  name: All's Well Checks API
  slug: alls-well-io-checks-api
- baseURL: https://alls-well.io/api/v1
  baseurl_source: declared
  description: Pings a scheduled job sends to its heartbeat monitor after each run.
  name: All's Well Heartbeats API
  slug: alls-well-io-heartbeats-api
- baseURL: https://alls-well.io/api/v1
  baseurl_source: declared
  description: Periods when a monitor was down, open or resolved.
  name: All's Well Incidents API
  slug: alls-well-io-incidents-api
- baseURL: https://alls-well.io/api/v1
  baseurl_source: declared
  description: The URLs, hosts and jobs a team watches, and how often each is checked.
  name: All's Well Monitors API
  slug: alls-well-io-monitors-api
- baseURL: https://alls-well.io/api/v1
  baseurl_source: declared
  description: Where alerts go when a monitor goes down or recovers.
  name: All's Well Notification contacts API
  slug: alls-well-io-notification-contacts-api
- baseURL: https://alls-well.io/api/v1
  baseurl_source: declared
  description: Groups of one client's monitors, servers, sites and status pages inside a team.
  name: All's Well Projects API
  slug: alls-well-io-projects-api
- baseURL: https://alls-well.io/api/v1
  baseurl_source: declared
  description: The team a token belongs to, its plan and how much of the plan is used.
  name: All's Well Teams API
  slug: alls-well-io-teams-api
artifact_total: 27
asyncapis:
- description: ''
  name: Alls Well Io Webhooks
  slug: alls-well-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/alls-well-io/asyncapi/alls-well-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alls-well-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/alls-well-io/integrations/alls-well-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alls-well-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/alls-well-io/agentic-access/alls-well-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alls-well-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alls-well-io/rate-limits/alls-well-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alls-well-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alls-well-io/plans/alls-well-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alls-well-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alls-well-io/rules/alls-well-io-rules.yml
  title: ''
  type: Spectral
  url: rules/alls-well-io-rules.yml
- group: design
  href: https://artifacts.apis.io/alls-well-io/json-ld/alls-well-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alls-well-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/alls-well-io/vocabulary/alls-well-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alls-well-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alls-well-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alls-well-io/data-model/alls-well-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alls-well-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/alls-well-io/components/alls-well-io-components.yml
  title: ''
  type: Components
  url: components/alls-well-io-components.yml
- group: operate
  href: https://artifacts.apis.io/alls-well-io/changelog/alls-well-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alls-well-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/alls-well-io/conventions/alls-well-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alls-well-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alls-well-io/scopes/alls-well-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alls-well-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://alls-well.io/docs/api/changelog
- group: design
  href: https://artifacts.apis.io/alls-well-io/lifecycle/alls-well-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alls-well-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alls-well-io/errors/alls-well-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alls-well-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alls-well-io/conformance/alls-well-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alls-well-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alls-well-io/llms/alls-well-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alls-well-io-llms.txt
- group: build
  href: https://artifacts.apis.io/alls-well-io/mcp/alls-well-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alls-well-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alls-well-io/mcp/alls-well-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alls-well-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alls-well-io/well-known/alls-well-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alls-well-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/alls-well-io/hosts/alls-well-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alls-well-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/alls-well-io/vendors/alls-well-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alls-well-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/alls-well-io/packages/alls-well-io-packages.yml
  title: ''
  type: SDKs
  url: packages/alls-well-io-packages.yml
- group: build
  href: https://artifacts.apis.io/alls-well-io/packages/alls-well-io-packages.yml
  title: ''
  type: Packages
  url: packages/alls-well-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/alls-well-io/authentication/alls-well-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alls-well-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alls-well-io/security/alls-well-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alls-well-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alls-well.io/
- group: docs
  title: ''
  type: Documentation
  url: https://alls-well.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://alls-well.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://alls-well.io/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://alls-well.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://alls-well.io/register
- group: start
  title: ''
  type: Login
  url: https://alls-well.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alls-well.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alls-well.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agilepixel
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://alls-well.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://alls-well.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://alls-well.io/privacy
created: '2026-12-24'
description: All's Well is an uptime monitoring service from Agile Pixel Ltd (United Kingdom). It checks websites, APIs, SSL certificates, domains, ports and cron-job heartbeats on a schedule, alerts by email, Slack, Discord, Telegram or webhook, and publishes status pages. It exposes a REST API (OpenAPI 3.1) for monitors, projects, alert contacts, checks, incidents and the team plan, a remote MCP server at https://alls-well.io/mcp with OAuth or API-token sign-in, an agent skill for Claude Code and Codex, and WordPress, Craft CMS and PHP connectors.
image: https://alls-well.io/favicon.ico
json_schemas:
- name: MonitorCreate
  property_count: 17
  slug: alls-well-io-monitor-create
- name: MonitorUpdate
  property_count: 16
  slug: alls-well-io-monitor-update
- name: NotificationContactCreate
  property_count: 6
  slug: alls-well-io-notification-contact-create
- name: NotificationContact
  property_count: 8
  slug: alls-well-io-notification-contact
- name: NotificationContactUpdate
  property_count: 4
  slug: alls-well-io-notification-contact-update
- name: Team
  property_count: 9
  slug: alls-well-io-team
jsonld:
- class_count: 31
  name: Alls Well Io Context
  property_count: 82
  slug: alls-well-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server (Streamable HTTP) for managing a team's monitors, alert contacts, servers, sites, projects and status pages, reading checks and incidents, and drafting status-page notices f
  name: All's Well MCP Server
  slug: all-s-well-mcp-server
modified: '2026-12-24'
name: All's Well
nav: Providers
network: true
overview: 'All''s Well publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Badges API, Checks API, Heartbeats API, and 6 more. Tagged areas include Company, Uptime Monitoring, Status Pages, Incident Management, and Heartbeat Monitoring.


  The All''s Well catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  All''s Well''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 34 more developer resources.'
plans:
- name: All's Well Plans Pricing
  plan_count: 4
  slug: alls-well-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: All's Well Rate Limits
  slug: alls-well-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: All's Well API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 5
    warn: 6
  slug: alls-well-io-rules
scopes:
- name: All's Well Scopes
  scope_count: 1
  slug: alls-well-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 64.4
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
    base: 61.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.37
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.5
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 61.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: All's Well Authentication
  slug: alls-well-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: All's Well Domain Security
  slug: alls-well-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: alls-well-io-heartbeat-a-cron-job
  slug: alls-well-io-heartbeat-a-cron-job
  url: https://artifacts.apis.io/alls-well-io/skills/alls-well-io-heartbeat-a-cron-job.md
- name: alls-well-io-monitor-a-site
  slug: alls-well-io-monitor-a-site
  url: https://artifacts.apis.io/alls-well-io/skills/alls-well-io-monitor-a-site.md
slug: alls-well-io
tags:
- Company
- Uptime Monitoring
- Status Pages
- Incident Management
- Heartbeat Monitoring
- SSL Monitoring
- Observability
- MCP
- Alerting
website: https://alls-well.io/
---
