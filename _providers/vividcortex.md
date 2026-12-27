---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: VividCortex Agentic Access
  operation_count: 20
  slug: vividcortex-agentic-access
  summary_line: 20 operations · 7 acting
api_count: 1
apis:
- baseURL: https://app.vividcortex.com/api/v2
  baseurl_source: declared
  description: Alert configuration, destinations, and integrations.
  name: VividCortex Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List alert policies and thresholds
    question: Which alert policies and thresholds are configured?
  - id: createAlert
    intent: Create an alert policy
    question: How do I create a new alert policy?
  - id: updateAlert
    intent: Update an existing alert policy
    question: How do I change the policy or destinations of an existing alert?
  - id: deleteAlert
    intent: Delete an alert
    question: How do I delete an alert I no longer need?
  - id: getAlertConfig
    intent: Get an alert policy's configuration
    question: What policy and destinations does an alert policy use?
  - id: updateAlertConfig
    intent: Update an alert policy's destinations
    question: How do I change which destinations an alert policy notifies?
  - id: listIntegrations
    intent: List alert integrations
    question: Which alert integrations are available?
  - id: listDestinations
    intent: List alert destinations
    question: Which destinations are set up for alert notifications?
  phrasing_ops: 10
  slug: vividcortex-alerts-api
- baseURL: https://app.vividcortex.com/api/v2
  baseurl_source: declared
  description: Events and annotations on the DPM timeline.
  name: VividCortex Events API
  phrasing_intents:
  - id: listEvents
    intent: List events on the timeline
    question: What events have been recorded on the timeline?
  - id: createEvent
    intent: Add an event or annotation to the timeline
    question: How do I annotate a maintenance window on the timeline?
  phrasing_ops: 2
  slug: vividcortex-events-api
- baseURL: https://app.vividcortex.com/api/v2
  baseurl_source: declared
  description: Managing the database and OS hosts monitored by DPM agents.
  name: VividCortex Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List monitored hosts
    question: Which hosts are being monitored in VividCortex?
  - id: updateHost
    intent: Rename or retag a host
    question: How do I rename a host or change its description?
  - id: deleteHost
    intent: Delete a host and its agents
    question: How do I delete a host and free its license?
  phrasing_ops: 3
  slug: vividcortex-hosts-api
- baseURL: https://app.vividcortex.com/api/v2
  baseurl_source: declared
  description: Active metric discovery and time-series data.
  name: VividCortex Metrics API
  phrasing_intents:
  - id: listMetrics
    intent: List active metrics
    question: Which metrics have been seen on my hosts over a time window?
  - id: getMetricSeries
    intent: Fetch interpolated metric time-series
    question: How do I get interpolated metric values over a time range?
  phrasing_ops: 2
  slug: vividcortex-metrics-api
- baseURL: https://app.vividcortex.com/api/v2
  baseurl_source: declared
  description: Observed queries, query digests, and query samples.
  name: VividCortex Queries API
  phrasing_intents:
  - id: listQueries
    intent: List recently seen queries
    question: Which queries has VividCortex seen recently?
  - id: getQuery
    intent: Get a query digest by ID
    question: Can I fetch the digest of one query by its ID?
  - id: getQuerySamples
    intent: Fetch captured samples for a query
    question: Can I see the captured samples for a query?
  phrasing_ops: 3
  slug: vividcortex-queries-api
artifact_total: 28
asyncapis:
- description: ''
  name: Vividcortex Alerts Webhooks
  slug: vividcortex-alerts-webhooks
collections:
- collection_type: postman
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts API
  slug: postman-vividcortex-alerts-api
- collection_type: postman
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts Events API
  slug: postman-vividcortex-events-api
- collection_type: postman
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts Hosts API
  slug: postman-vividcortex-hosts-api
- collection_type: postman
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts Metrics API
  slug: postman-vividcortex-metrics-api
- collection_type: postman
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts Queries API
  slug: postman-vividcortex-queries-api
- collection_type: open
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts API
  slug: open-vividcortex-alerts-api
- collection_type: open
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts Events API
  slug: open-vividcortex-events-api
- collection_type: open
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts Hosts API
  slug: open-vividcortex-hosts-api
- collection_type: open
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts Metrics API
  slug: open-vividcortex-metrics-api
- collection_type: open
  name: VividCortex (SolarWinds Database Performance Monitor) Alerts Queries API
  slug: open-vividcortex-queries-api
common:
- group: commercial
  href: https://artifacts.apis.io/vividcortex/plans/vividcortex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vividcortex-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vividcortex/capabilities/vividcortex-capability-edges.yml
  title: VividCortex Business Capability Map
  type: CapabilityMap
  url: capabilities/vividcortex-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://vividcortex.com
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vividcortex/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.vividcortex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vividcortex.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vividcortex.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vividcortex.com/how-to-use-vividcortex/quick-start-guide/
- group: operate
  title: ''
  type: StatusPage
  url: https://dpm.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.vividcortex.com/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VividCortex
- group: start
  title: ''
  type: SignUp
  url: https://app.vividcortex.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.vividcortex.com/login
- group: operate
  title: ''
  type: Support
  url: https://docs.vividcortex.com/getting-started/troubleshooting/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solarwinds.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solarwinds.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/vividcortex/authentication/vividcortex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vividcortex-authentication.yml
- group: design
  href: https://artifacts.apis.io/vividcortex/conventions/vividcortex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vividcortex-conventions.yml
- group: design
  href: https://artifacts.apis.io/vividcortex/errors/vividcortex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vividcortex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vividcortex/lifecycle/vividcortex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vividcortex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vividcortex/changelog/vividcortex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vividcortex-changelog.yml
- group: agent
  href: https://artifacts.apis.io/vividcortex/mcp/vividcortex-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vividcortex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vividcortex/llms/vividcortex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vividcortex-llms.txt
- group: other
  href: https://artifacts.apis.io/vividcortex/overlays/vividcortex-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vividcortex-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/vividcortex/conformance/vividcortex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vividcortex-conformance.yml
- group: design
  href: https://artifacts.apis.io/vividcortex/data-model/vividcortex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vividcortex-data-model.yml
- group: design
  href: https://artifacts.apis.io/vividcortex/components/vividcortex-components.yml
  title: ''
  type: Components
  url: components/vividcortex-components.yml
- group: design
  href: https://artifacts.apis.io/vividcortex/asyncapi/vividcortex-alerts-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vividcortex-alerts-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/vividcortex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/vividcortex/agentic-access/vividcortex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vividcortex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vividcortex/security/vividcortex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vividcortex-domain-security.yml
- group: build
  href: https://artifacts.apis.io/vividcortex/packages/vividcortex-packages.yml
  title: ''
  type: Packages
  url: packages/vividcortex-packages.yml
- group: auth
  href: https://artifacts.apis.io/vividcortex/security/vividcortex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vividcortex-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.solarwinds.com/information-security/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/vividcortex/security/vividcortex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vividcortex-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.solarwinds.com/trust-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.solarwinds.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.solarwinds.com/blog
created: '2026-07-17'
description: VividCortex is a SaaS database performance monitoring platform, now part of SolarWinds and marketed as SolarWinds Database Performance Monitor (DPM). It uses lightweight per-host agents to capture and analyze every query executed against MySQL, PostgreSQL, MongoDB, Redis, Amazon Aurora, and SQL Server workloads with sub-second, always-on visibility and minimal overhead. DPM surfaces query analysis, profiling, fault detection, adaptive alerting, and time-series metrics through a web application and a public REST API (v2) that exposes hosts, metrics and series data, observed queries and samples, timeline events, and alert configuration. VividCortex was acquired by SolarWinds in December 2019; this profile was surfaced as a portfolio company of Battery Ventures and enriched by the API Evangelist pipeline from the provider's live public documentation at docs.vividcortex.com.
finops:
- has_sources: true
  method: derived
  name: VividCortex Finops
  primary_unit: node
  service_category: ''
  slug: vividcortex-finops
  template: false
image: https://avatars.githubusercontent.com/u/2809667?v=4
layout: provider
modified: '2026-09-16'
name: VividCortex
nav: Providers
network: true
overview: 'VividCortex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alerts API, Events API, Hosts API, and 2 more. Tagged areas include Company, Database, Performance Monitoring, Observability, and Monitoring.


  The VividCortex catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VividCortex''s developer surface includes documentation, API reference, getting-started guide, changelog, signup flow, support, authentication, and 31 more developer resources.'
plans:
- name: VividCortex Plans Pricing
  plan_count: 18
  slug: vividcortex-plans-pricing
- name: VividCortex Price Estimates
  plan_count: 0
  slug: vividcortex-price-estimates
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: VividCortex API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 3
  slug: vividcortex-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.72
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 62.8
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vividcortex/vividcortex-2026-08-17T082806.png
security:
- kind: authentication
  name: VividCortex Authentication
  slug: vividcortex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VividCortex Domain Security
  slug: vividcortex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VividCortex Vulnerability Disclosure
  slug: vividcortex-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: VividCortex Trust Center
  slug: vividcortex-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: Annotate deployments on the DPM timeline
  slug: vividcortex-annotate-deploys
  url: https://artifacts.apis.io/vividcortex/skills/vividcortex-annotate-deploys.md
- name: Configure DPM alerts and destinations
  slug: vividcortex-configure-alerts
  url: https://artifacts.apis.io/vividcortex/skills/vividcortex-configure-alerts.md
- name: Investigate slow queries in VividCortex DPM
  slug: vividcortex-investigate-slow-queries
  url: https://artifacts.apis.io/vividcortex/skills/vividcortex-investigate-slow-queries.md
slug: vividcortex
tags:
- Company
- Database
- Performance Monitoring
- Observability
- Monitoring
- APM
- Database Performance
- SQL
- DevOps
- SolarWinds
website: https://vividcortex.com
---
