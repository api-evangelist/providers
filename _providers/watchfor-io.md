---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 80.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 11
  name: WatchFor Agentic Access
  operation_count: 132
  slug: watchfor-io-agentic-access
  summary_line: 132 operations · 71 acting · 11 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) exposing WatchFor monitoring, incident and status-page tools, resources and prompt templates over the same REST API, credentials, scopes and rate
  name: WatchFor MCP Server
  slug: watchfor-mcp-server
- description: 'Agent2Agent (JSON-RPC 2.0 over HTTPS) agent that lets other AI agents delegate task-shaped monitoring work to WatchFor: check status, diagnose incidents, report and act. Agent Card at /.well-known/age'
  name: WatchFor A2A Agent
  slug: watchfor-a2a-agent
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The activity API from WatchFor, for activity.
  name: WatchFor Activity API
  slug: watchfor-io-activity-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The contact-groups API from WatchFor, for contact-groups.
  name: WatchFor Contact Groups API
  slug: watchfor-io-contact-groups-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The contacts API from WatchFor, for contacts.
  name: WatchFor Contacts API
  slug: watchfor-io-contacts-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The diagnostics API from WatchFor, for diagnostics.
  name: WatchFor Diagnostics API
  slug: watchfor-io-diagnostics-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: 'Homes: each Home Assistant install as one home (one monitor slot): its checks, open incidents, who is told and how urgently, test alerts and one-click alert routes.'
  name: WatchFor Homes API
  slug: watchfor-io-homes-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The hosts API from WatchFor, for hosts.
  name: WatchFor Hosts API
  slug: watchfor-io-hosts-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The incidents API from WatchFor, for incidents.
  name: WatchFor Incidents API
  slug: watchfor-io-incidents-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The locations API from WatchFor, for locations.
  name: WatchFor Locations API
  slug: watchfor-io-locations-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The maintenance-windows API from WatchFor, for maintenance-windows.
  name: WatchFor Maintenance Windows API
  slug: watchfor-io-maintenance-windows-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The organization's members — the people an on-call layer, an override or an escalation step can name.
  name: WatchFor Members API
  slug: watchfor-io-members-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The meta API from WatchFor, for meta.
  name: WatchFor Meta API
  slug: watchfor-io-meta-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: Prometheus text exposition of the organization (Pro plan and above) for your own Prometheus and Grafana.
  name: WatchFor Metrics API
  slug: watchfor-io-metrics-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The monitors API from WatchFor, for monitors.
  name: WatchFor Monitors API
  slug: watchfor-io-monitors-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The notification-channels API from WatchFor, for notification-channels.
  name: WatchFor Notification Channels API
  slug: watchfor-io-notification-channels-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The notifications API from WatchFor, for notifications.
  name: WatchFor Notifications API
  slug: watchfor-io-notifications-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: 'Who gets paged: schedules (rotation layers and overrides) and escalation policies. A policy starts when an incident alerts a contact group that names it (escalationPolicyId on the group).'
  name: WatchFor On Call API
  slug: watchfor-io-on-call-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The organizations a credential can act on — the ids X-WatchFor-Organization accepts.
  name: WatchFor Organizations API
  slug: watchfor-io-organizations-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The plan API from WatchFor, for plan.
  name: WatchFor Plan API
  slug: watchfor-io-plan-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: 'Browser checks: monitors of type `playwright` that run a Playwright Test script as a scheduled journey. Not the `browser` type, which is Core Web Vitals (Lighthouse).'
  name: WatchFor Playwright API
  slug: watchfor-io-playwright-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The reports API from WatchFor, for reports.
  name: WatchFor Reports API
  slug: watchfor-io-reports-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The status-pages API from WatchFor, for status-pages.
  name: WatchFor Status Pages API
  slug: watchfor-io-status-pages-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The summary API from WatchFor, for summary.
  name: WatchFor Summary API
  slug: watchfor-io-summary-api
- baseURL: https://watchfor.io/api/v1
  baseurl_source: declared
  description: The variables API from WatchFor, for variables.
  name: WatchFor Variables API
  slug: watchfor-io-variables-api
artifact_total: 54
asyncapis:
- description: ''
  name: Watchfor Io Webhooks
  slug: watchfor-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/watchfor-io/agentic-access/watchfor-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/watchfor-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/watchfor-io/rate-limits/watchfor-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/watchfor-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/watchfor-io/plans/watchfor-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/watchfor-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/watchfor-io/rules/watchfor-io-rules.yml
  title: ''
  type: Spectral
  url: rules/watchfor-io-rules.yml
- group: design
  href: https://artifacts.apis.io/watchfor-io/json-ld/watchfor-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/watchfor-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/watchfor-io/vocabulary/watchfor-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/watchfor-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/watchfor-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/watchfor-io/asyncapi/watchfor-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/watchfor-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/watchfor-io/data-model/watchfor-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/watchfor-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/watchfor-io/cli/watchfor-io-cli.yml
  title: ''
  type: CLI
  url: cli/watchfor-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/watchfor-io/changelog/watchfor-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/watchfor-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/watchfor-io/conventions/watchfor-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/watchfor-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/watchfor-io/conventions/watchfor-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/watchfor-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/watchfor-io/sandbox/watchfor-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/watchfor-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://watchfor.io/trust
- group: auth
  title: ''
  type: Security
  url: https://watchfor.io/docs/security
- group: operate
  title: ''
  type: Deprecation
  url: https://watchfor.io/docs/api/operations
- group: design
  href: https://artifacts.apis.io/watchfor-io/lifecycle/watchfor-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/watchfor-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/watchfor-io/errors/watchfor-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/watchfor-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/watchfor-io/conformance/watchfor-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/watchfor-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/watchfor-io/llms/watchfor-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/watchfor-io-llms.txt
- group: other
  href: https://artifacts.apis.io/watchfor-io/a2a/watchfor-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/watchfor-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/watchfor-io/mcp/watchfor-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/watchfor-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/watchfor-io/mcp/watchfor-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/watchfor-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/watchfor-io/well-known/watchfor-io-ws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watchfor-io-ws-security.txt
- group: auth
  href: https://artifacts.apis.io/watchfor-io/well-known/watchfor-io-webservices-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watchfor-io-webservices-security.txt
- group: auth
  href: https://artifacts.apis.io/watchfor-io/well-known/watchfor-io-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watchfor-io-status-security.txt
- group: auth
  href: https://artifacts.apis.io/watchfor-io/well-known/watchfor-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watchfor-io-security.txt
- group: auth
  href: https://artifacts.apis.io/watchfor-io/well-known/watchfor-io-devportal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watchfor-io-devportal-security.txt
- group: auth
  href: https://artifacts.apis.io/watchfor-io/well-known/watchfor-io-apidocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watchfor-io-apidocs-security.txt
- group: auth
  href: https://artifacts.apis.io/watchfor-io/well-known/watchfor-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watchfor-io-api-security.txt
- group: auth
  href: https://artifacts.apis.io/watchfor-io/well-known/watchfor-io-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watchfor-io-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/watchfor-io/well-known/watchfor-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/watchfor-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/watchfor-io/hosts/watchfor-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/watchfor-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/watchfor-io/integrations/watchfor-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/watchfor-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/watchfor-io/vendors/watchfor-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/watchfor-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/watchfor-io/packages/watchfor-io-packages.yml
  title: ''
  type: Packages
  url: packages/watchfor-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://watchfor.io/integrations/webhooks
- group: build
  title: ''
  type: SDKs
  url: https://github.com/watchfor-io/sdk/issues
- group: auth
  href: https://artifacts.apis.io/watchfor-io/authentication/watchfor-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/watchfor-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/watchfor-io/scopes/watchfor-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/watchfor-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/watchfor-io/security/watchfor-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/watchfor-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/watchfor-io/security/watchfor-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/watchfor-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/watchfor-io/security/watchfor-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/watchfor-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://watchfor.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://watchfor.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://watchfor.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://watchfor.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://watchfor.io/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://watchfor.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://watchfor.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/watchfor-io
- group: commercial
  title: ''
  type: Pricing
  url: https://watchfor.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://watchfor.io/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://watchfor.io/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://watchfor.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://watchfor.io/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://watchfor.io/press
- group: operate
  title: ''
  type: Support
  url: https://watchfor.io/contact
- group: company
  title: ''
  type: About
  url: https://watchfor.io/about
- group: operate
  title: ''
  type: StatusPage
  url: https://status.watchfor.io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/watchfor-io/sdk
- group: agent
  title: ''
  type: LLMsTxt
  url: https://watchfor.io/llms.txt
- group: other
  title: ''
  type: Subprocessors
  url: https://watchfor.io/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://watchfor.io/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://watchfor.io/trust
created: '2026-12-24'
description: WatchFor is uptime and infrastructure monitoring for humans and AI agents, operated by Innospike, UAB in Lithuania. It runs website, API, SSL, DNS, MCP server, heartbeat/cron, network, email and Playwright browser checks from probe locations worldwide, with confirmed alerting, incidents, on-call and escalations, notification channels and public status pages. The platform is exposed as a versioned REST API with an OpenAPI 3.1 contract, a remote MCP server, an A2A agent, official TypeScript, Python and Ruby SDKs with a CLI, and a Terraform/OpenTofu provider.
image: https://watchfor.io/og-image
json_schemas:
- name: CheckDetail
  property_count: 52
  slug: watchfor-io-check-detail
- name: HomeDetail
  property_count: 26
  slug: watchfor-io-home-detail
- name: Incident
  property_count: 26
  slug: watchfor-io-incident
- name: MonitorCreate
  property_count: 11
  slug: watchfor-io-monitor-create
- name: Monitor
  property_count: 34
  slug: watchfor-io-monitor
- name: ThirdPartyService
  property_count: 13
  slug: watchfor-io-third-party-service
jsonld:
- class_count: 120
  name: Watchfor Io Context
  property_count: 554
  slug: watchfor-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at watchfor.io requiring OAuth; 84 tools listed.
  name: WatchFor MCP server
  slug: watchfor-mcp-server
modified: '2026-12-24'
name: WatchFor
nav: Providers
network: true
overview: 'WatchFor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Activity API, Contact Groups API, Contacts API, and 22 more. Tagged areas include Company, Monitoring, Uptime Monitoring, Observability, and Incident Management.


  The WatchFor catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WatchFor''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 59 more developer resources.'
plans:
- name: WatchFor Plans Pricing
  plan_count: 4
  slug: watchfor-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 6
  name: WatchFor Rate Limits
  slug: watchfor-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: WatchFor API Rules
  rule_count: 61
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 13
  slug: watchfor-io-rules
scopes:
- name: WatchFor Scopes
  scope_count: 7
  slug: watchfor-io-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: exemplar
  composite: 80.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.28
      facet: regulatory
      mean: 15.1
      score: 57.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 73.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.84
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 71.6
    developer_ergonomics: 80.8
    discoverability: 86.7
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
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
    score: 57.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: WatchFor Authentication
  slug: watchfor-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WatchFor Domain Security
  slug: watchfor-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WatchFor Vulnerability Disclosure
  slug: watchfor-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: WatchFor Trust Center
  slug: watchfor-io-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 11
skills:
- name: watchfor-alert-routing
  slug: watchfor-io-alert-routing
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-alert-routing.md
- name: watchfor-browser-checks
  slug: watchfor-io-browser-checks
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-browser-checks.md
- name: watchfor-bulk-operations
  slug: watchfor-io-bulk-operations
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-bulk-operations.md
- name: watchfor-diagnostics
  slug: watchfor-io-diagnostics
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-diagnostics.md
- name: watchfor-game-servers
  slug: watchfor-io-game-servers
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-game-servers.md
- name: watchfor-incident-response
  slug: watchfor-io-incident-response
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-incident-response.md
- name: watchfor-maintenance
  slug: watchfor-io-maintenance
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-maintenance.md
- name: watchfor-monitoring
  slug: watchfor-io-monitoring
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-monitoring.md
- name: watchfor-reliability-reports
  slug: watchfor-io-reliability-reports
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-reliability-reports.md
- name: watchfor-setup
  slug: watchfor-io-setup
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-setup.md
- name: watchfor-status-pages
  slug: watchfor-io-status-pages
  url: https://artifacts.apis.io/watchfor-io/skills/watchfor-io-status-pages.md
slug: watchfor-io
tags:
- Company
- Monitoring
- Uptime Monitoring
- Observability
- Incident Management
- Status Pages
- MCP
- A2A
website: https://watchfor.io/
---
