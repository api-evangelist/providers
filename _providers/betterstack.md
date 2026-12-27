---
access_model:
  confidence: high
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 57.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Better Stack Agentic Access
  operation_count: 28
  slug: betterstack-agentic-access
  summary_line: 28 operations · 15 acting
api_count: 1
apis:
- baseURL: https://uptime.betterstack.com/api/v2
  baseurl_source: declared
  description: The Heartbeats API from Better Stack — create and manage heartbeat monitors that alert when a cron job or background task stops reporting.
  name: Better Stack Heartbeats API
  phrasing_intents:
  - id: listHeartbeats
    intent: List heartbeat monitors
    question: Which heartbeats are set up in my Better Stack account?
  - id: createHeartbeat
    intent: Create a heartbeat for a scheduled job
    question: How do I get alerted when a cron job stops checking in?
  - id: getHeartbeat
    intent: Get a heartbeat's details
    question: What period and grace settings does one specific heartbeat have?
  - id: updateHeartbeat
    intent: Change an existing heartbeat's settings
    question: Can I change how often an existing heartbeat expects a ping?
  - id: deleteHeartbeat
    intent: Delete a heartbeat
    question: Can I remove a heartbeat for a job I've retired?
  - id: getHeartbeatAvailability
    intent: Get a heartbeat's availability
    question: What uptime percentage has my cron job heartbeat achieved?
  phrasing_ops: 6
  slug: betterstack-heartbeats-api
- baseURL: https://uptime.betterstack.com/api/v2
  baseurl_source: declared
  description: The Incidents API from Better Stack — create, acknowledge, escalate, resolve and reopen incidents, and read the incident timeline.
  name: Better Stack Incidents API
  phrasing_intents:
  - id: listIncidents
    intent: List incidents
    question: Which incidents have been opened in my Better Stack account?
  - id: createIncident
    intent: Open a new incident and alert the team
    question: How do I manually raise an incident and page my on-call team?
  - id: getIncident
    intent: Get an incident's details
    question: What is the current status of a specific incident?
  - id: deleteIncident
    intent: Delete an incident
    question: Can I permanently remove an incident that was opened by mistake?
  - id: getIncidentTimeline
    intent: View an incident's timeline of events
    question: What happened during an incident, step by step?
  - id: acknowledgeIncident
    intent: Acknowledge an incident
    question: How do I tell the team I'm working on an incident so alerts stop escalating?
  - id: resolveIncident
    intent: Resolve an incident
    question: Can I close out an incident once the problem is fixed?
  - id: reopenIncident
    intent: Reopen a resolved incident
    question: The problem came back. Can I reopen an incident I already resolved?
  phrasing_ops: 9
  slug: betterstack-incidents-api
- baseURL: https://uptime.betterstack.com/api/v2
  baseurl_source: declared
  description: The Monitors API from Better Stack — create and manage uptime monitors and read their availability and response-time series.
  name: Better Stack Monitors API
  phrasing_intents:
  - id: listMonitors
    intent: List uptime monitors
    question: Which URLs am I monitoring in Better Stack?
  - id: createMonitor
    intent: Create an uptime monitor for a URL
    question: How do I start monitoring a website for downtime?
  - id: getMonitor
    intent: Get a monitor's configuration
    question: What URL and check frequency is a specific monitor using?
  - id: updateMonitor
    intent: Change an existing monitor's settings
    question: Can I change the URL or check interval of a monitor I already have?
  - id: deleteMonitor
    intent: Delete a monitor
    question: Can I stop and remove monitoring for a site I've shut down?
  - id: getMonitorResponseTimes
    intent: Get a monitor's response times
    question: How fast has my website been responding to uptime checks?
  - id: getMonitorAvailability
    intent: Get a monitor's uptime availability
    question: What uptime percentage has my website had?
  phrasing_ops: 7
  slug: betterstack-monitors-api
- baseURL: https://uptime.betterstack.com/api/v2
  baseurl_source: declared
  description: The Status Pages API from Better Stack — create and manage public and private status pages and the resources shown on them.
  name: Better Stack Status Pages API
  phrasing_intents:
  - id: listStatusPages
    intent: List status pages
    question: Which public status pages do I have in Better Stack?
  - id: createStatusPage
    intent: Create a public status page
    question: How do I publish a status page for my customers?
  - id: getStatusPage
    intent: Get a status page's settings
    question: What subdomain and custom domain is a specific status page using?
  - id: updateStatusPage
    intent: Change an existing status page
    question: Can I post an announcement on a status page I already have?
  - id: deleteStatusPage
    intent: Delete a status page
    question: Can I take down a status page I no longer need?
  - id: listStatusPagesInGroup
    intent: List the status pages in a group
    question: Which status pages belong to a particular status page group?
  phrasing_ops: 6
  slug: betterstack-status-pages-api
- description: The Telemetry API from Better Stack — manage log, trace and metric sources, fields, metric expressions, dashboards, charts and chart alerts. Declared by Better Stack's own /.well-known/api-catalog; no
  name: Better Stack Telemetry API
  slug: betterstack-telemetry-api
- description: The Errors API from Better Stack — manage error-tracking applications, application groups and releases, and triage error patterns and exceptions. Declared by Better Stack's own /.well-known/api-catalo
  name: Better Stack Errors API
  slug: betterstack-errors-api
artifact_total: 41
asyncapis:
- description: ''
  name: Betterstack Webhooks
  slug: betterstack-webhooks
collections:
- collection_type: open
  name: Better Stack Uptime Heartbeats API
  slug: open-betterstack-heartbeats-api
- collection_type: open
  name: Better Stack Uptime Heartbeats Incidents API
  slug: open-betterstack-incidents-api
- collection_type: open
  name: Better Stack Uptime Heartbeats Monitors API
  slug: open-betterstack-monitors-api
- collection_type: open
  name: Better Stack Uptime Heartbeats Status Pages API
  slug: open-betterstack-status-pages-api
- collection_type: open
  name: Better Stack Uptime API
  slug: open-betterstack
common:
- group: other
  href: https://artifacts.apis.io/betterstack/capabilities/betterstack-capability-edges.yml
  title: Better Stack Business Capability Map
  type: CapabilityMap
  url: capabilities/betterstack-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/betterstack/vendor-facets/betterstack-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/betterstack-vendor-facets.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/better-stack/overview
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/better-stack/refs/heads/main/rules/better-stack-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/better-stack/refs/heads/main/vocabulary/better-stack-vocabulary.yaml
- group: company
  title: ''
  type: Website
  url: https://betterstack.com/
- group: agent
  href: https://artifacts.apis.io/betterstack/agentic-access/betterstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/betterstack-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/betterstack/mcp/betterstack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/betterstack-mcp.yml
- group: build
  href: https://artifacts.apis.io/betterstack/mcp/betterstack-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/betterstack-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/betterstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/betterstack/llms/betterstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betterstack-llms.txt
- group: agent
  href: https://artifacts.apis.io/betterstack/well-known/betterstack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/betterstack-well-known.yml
- group: design
  href: https://artifacts.apis.io/betterstack/conformance/betterstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/betterstack-conformance.yml
- group: auth
  href: https://artifacts.apis.io/betterstack/security/betterstack-trust-center.yml
  title: ''
  type: Compliance
  url: security/betterstack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/betterstack/security/betterstack-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/betterstack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/betterstack/security/betterstack-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/betterstack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/betterstack/security/betterstack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/betterstack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/betterstack/security/betterstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/betterstack/authentication/betterstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/betterstack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/betterstack/scopes/betterstack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/betterstack-scopes.yml
- group: design
  href: https://artifacts.apis.io/betterstack/conventions/betterstack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/betterstack-conventions.yml
- group: design
  href: https://artifacts.apis.io/betterstack/errors/betterstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/betterstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/betterstack/lifecycle/betterstack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/betterstack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/betterstack/data-model/betterstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/betterstack-data-model.yml
- group: design
  href: https://artifacts.apis.io/betterstack/asyncapi/betterstack-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/betterstack-webhooks.yml
- group: build
  href: https://artifacts.apis.io/betterstack/packages/betterstack-packages.yml
  title: ''
  type: Packages
  url: packages/betterstack-packages.yml
- group: build
  href: https://artifacts.apis.io/betterstack/packages/betterstack-packages.yml
  title: ''
  type: SDKs
  url: packages/betterstack-packages.yml
- group: commercial
  href: https://artifacts.apis.io/betterstack/plans/betterstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betterstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/betterstack/rate-limits/betterstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/betterstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/betterstack/finops/betterstack-finops.yml
  title: ''
  type: FinOps
  url: finops/betterstack-finops.yml
- group: operate
  href: https://artifacts.apis.io/betterstack/changelog/betterstack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/betterstack-changelog.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/betterstack
- group: start
  title: ''
  type: Portal
  url: https://betterstack.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://betterstack.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://betterstack.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://betterstack.com/docs/uptime/api
- group: start
  title: ''
  type: GettingStarted
  url: https://betterstack.com/docs/uptime/api/getting-started-with-uptime-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://betterstack.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.betterstack.com/
- group: company
  title: ''
  type: Blog
  url: https://betterstack.com/community/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://betterstack.com/tag/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BetterStackHQ
- group: operate
  title: ''
  type: Support
  url: https://betterstack.com/help
- group: start
  title: ''
  type: SignUp
  url: https://betterstack.com/users/sign-up
- group: start
  title: ''
  type: Login
  url: https://betterstack.com/users/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://betterstack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://betterstack.com/privacy
- group: commercial
  href: https://artifacts.apis.io/betterstack/terms/betterstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/betterstack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/betterstack/privacy/betterstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/betterstack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/betterstack/compliance/betterstack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/betterstack-compliance.yml
- group: other
  href: https://artifacts.apis.io/betterstack/eligibility/betterstack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/betterstack-eligibility.yml
created: '2026-03-25'
description: Better Stack is an infrastructure monitoring and observability platform that combines uptime monitoring, heartbeat monitoring for scheduled jobs, incident management with on-call paging and escalation policies, public and private status pages, log/trace/metric telemetry queried with ClickHouse SQL, error tracking with session replay, and an AI SRE for automated root cause analysis. It is OpenTelemetry-native on ingestion — OTLP/HTTP endpoints for logs, traces and metrics — and publishes three REST management surfaces (Uptime v2, Telemetry v1, Errors v1) declared in its own RFC 9727 /.well-known/api-catalog, alongside a first-party remote MCP server at mcp.betterstack.com exposing roughly 106 agent tools behind OAuth 2.1.
features:
- description: Monitor URLs, APIs, and services for availability with global region checks.
  name: Uptime Monitoring
- description: Monitor scheduled jobs and cron tasks with heartbeat pings.
  name: Heartbeat Monitoring
- description: On-call alerting with escalation policies, acknowledgement, and resolution workflows.
  name: Incident Management
- description: Public and private status pages with custom domains and real-time component status.
  name: Status Pages
- description: Collect, search, and visualize logs across your infrastructure stack.
  name: Log Management
- description: Two-layer error tracking — deduplicated error patterns over individual exceptions — with session replay.
  name: Error Tracking
- description: AI-powered root cause analysis for automated incident investigation.
  name: AI SRE
- description: First-party remote MCP server at mcp.betterstack.com exposing ~106 agent tools across Uptime, Telemetry and Errors behind OAuth 2.1.
  name: MCP Server
finops:
- has_sources: true
  method: derived
  name: Better Stack Finops
  primary_unit: bundle
  service_category: ''
  slug: betterstack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betterstack.png
integrations:
- description: Receive incident alerts in Slack channels.
  name: Slack
- description: Run incident management from initial report to resolution inside Teams.
  name: Microsoft Teams
- description: Forward incidents to PagerDuty.
  name: PagerDuty
- description: Manage Better Stack resources as infrastructure as code via the first-party BetterStackHQ providers.
  name: Terraform
- description: Send logs, metrics and traces over OTLP/HTTP to $INGESTING_HOST/v1/logs, /v1/traces and /v1/metrics.
  name: OpenTelemetry
layout: provider
mcp_servers:
- description: 'Better Stack ships a first-party remote MCP server that fronts the Uptime, Telemetry (logs/traces/metrics) and Error Tracking products, plus a documentation search tool and team administration. It is '
  name: Better Stack MCP Server
  slug: better-stack-mcp-server
modified: '2026-09-04'
name: Better Stack
nav: Providers
network: true
overview: 'Better Stack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Heartbeats API, Incidents API, Monitors API, and 3 more. Tagged areas include Observability, Uptime Monitoring, Incidents, Logs, and Monitoring.


  The Better Stack catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Better Stack''s developer surface includes authentication, changelog, developer portal, documentation, API reference, getting-started guide, pricing, and 44 more developer resources.'
plans:
- name: Better Stack Plans Pricing
  plan_count: 28
  slug: betterstack-plans-pricing
- name: Better Stack Price Estimates
  plan_count: 0
  slug: betterstack-price-estimates
random_paper: 20
rate_limits:
- limit_count: 0
  name: Better Stack Rate Limits
  slug: betterstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Better Stack API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 1
  slug: betterstack-rules
scopes:
- name: Better Stack Scopes
  scope_count: 2
  slug: betterstack-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 70.8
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
    base: 67.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.78
  coverage:
    artifact_dirs: 41
    catalog_earned: 61.0
    catalog_earned_first_party: 12.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 45.5
    contract_quality: 58.4
    developer_ergonomics: 65.7
    discoverability: 85.0
    operational_transparency: 47.6
  previous_composite: 70.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/betterstack/betterstack-2026-06-20T173220.png
security:
- kind: authentication
  name: Better Stack Authentication
  slug: betterstack-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Better Stack Domain Security
  slug: betterstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Better Stack Vulnerability Disclosure
  slug: betterstack-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Better Stack Trust Center
  slug: betterstack-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: betterstack-cover-a-cron-job-with-a-heartbeat
  slug: betterstack-cover-a-cron-job-with-a-heartbeat
  url: https://artifacts.apis.io/betterstack/skills/betterstack-cover-a-cron-job-with-a-heartbeat.md
- name: betterstack-provision-uptime-monitor
  slug: betterstack-provision-uptime-monitor
  url: https://artifacts.apis.io/betterstack/skills/betterstack-provision-uptime-monitor.md
- name: betterstack-report-service-availability
  slug: betterstack-report-service-availability
  url: https://artifacts.apis.io/betterstack/skills/betterstack-report-service-availability.md
- name: betterstack-triage-and-resolve-incident
  slug: betterstack-triage-and-resolve-incident
  url: https://artifacts.apis.io/betterstack/skills/betterstack-triage-and-resolve-incident.md
slug: betterstack
tags:
- Observability
- Uptime Monitoring
- Incidents
- Logs
- Monitoring
- Status Pages
- On-Call
- Error Tracking
- OpenTelemetry
- MCP
website: https://betterstack.com/
---
