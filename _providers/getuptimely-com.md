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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: Uptimely Agentic Access
  operation_count: 34
  slug: getuptimely-com-agentic-access
  summary_line: 34 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.getuptimely.com
  baseurl_source: declared
  description: Alerts — monitor-level events with lifecycle states; creating one drives episode grouping and on-call.
  name: Uptimely Alerts API
  slug: getuptimely-com-alerts-api
- baseURL: https://app.getuptimely.com
  baseurl_source: declared
  description: Incidents — declared service disruptions with lifecycle states, severities and postmortems.
  name: Uptimely Incidents API
  slug: getuptimely-com-incidents-api
- baseURL: https://app.getuptimely.com
  baseurl_source: declared
  description: Monitors — the probed targets (websites, APIs, pings, ports, certificates) and their current status.
  name: Uptimely Monitors API
  slug: getuptimely-com-monitors-api
- baseURL: https://app.getuptimely.com
  baseurl_source: declared
  description: Live on-call rosters — who is on call right now.
  name: Uptimely On Call API
  slug: getuptimely-com-on-call-api
- baseURL: https://app.getuptimely.com
  baseurl_source: declared
  description: Scheduled maintenance windows and their current state.
  name: Uptimely Scheduled Maintenances API
  slug: getuptimely-com-scheduled-maintenances-api
- baseURL: https://app.getuptimely.com
  baseurl_source: declared
  description: The project's public status pages.
  name: Uptimely Status Pages API
  slug: getuptimely-com-status-pages-api
- baseURL: https://app.getuptimely.com
  baseurl_source: declared
  description: API allowances and consumption — plan quota and per-key burst limits.
  name: Uptimely Usage API
  slug: getuptimely-com-usage-api
- baseURL: https://app.getuptimely.com
  baseurl_source: declared
  description: Webhooks
  name: Uptimely Webhooks API
  slug: getuptimely-com-webhooks-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/getuptimely-com/capabilities/getuptimely-com-capability-edges.yml
  title: Uptimely Business Capability Map
  type: CapabilityMap
  url: capabilities/getuptimely-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getuptimely-com/agentic-access/getuptimely-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getuptimely-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getuptimely-com/rate-limits/getuptimely-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getuptimely-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getuptimely-com/plans/getuptimely-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getuptimely-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getuptimely-com/rules/getuptimely-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getuptimely-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getuptimely-com/json-ld/getuptimely-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getuptimely-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getuptimely-com/vocabulary/getuptimely-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getuptimely-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getuptimely-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getuptimely-com/data-model/getuptimely-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getuptimely-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getuptimely-com/changelog/getuptimely-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getuptimely-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/getuptimely-com/conventions/getuptimely-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getuptimely-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/getuptimely-com/conventions/getuptimely-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getuptimely-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getuptimely-com/security/getuptimely-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getuptimely-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getuptimely-com/authentication/getuptimely-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getuptimely-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getuptimely-com/errors/getuptimely-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getuptimely-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getuptimely-com/conformance/getuptimely-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getuptimely-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getuptimely-com/llms/getuptimely-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getuptimely-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getuptimely-com/well-known/getuptimely-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getuptimely-com-security.txt
- group: auth
  href: https://artifacts.apis.io/getuptimely-com/well-known/getuptimely-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getuptimely-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/getuptimely-com/well-known/getuptimely-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getuptimely-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getuptimely-com/hosts/getuptimely-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getuptimely-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getuptimely-com/vendors/getuptimely-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getuptimely-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://getuptimely.com/glossary/webhook
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getuptimely.com/
- group: start
  title: ''
  type: Login
  url: https://app.getuptimely.com/accounts/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.getuptimely.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://getuptimely.com/changelog
- group: auth
  href: https://artifacts.apis.io/getuptimely-com/security/getuptimely-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getuptimely-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getuptimely-com/security/getuptimely-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getuptimely-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getuptimely.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getuptimely.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://getuptimely.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://getuptimely.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://getuptimely.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getuptimely.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getuptimely.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://app.getuptimely.com/support
created: '2026-11-10'
description: Uptimely provides a comprehensive uptime monitoring platform that includes on‑call management and status pages. It checks services every minute, alerts the right person when a failure occurs, and offers a public status page for customers. The service combines monitoring, incident management, and status communication in one product, replacing separate tools like Pingdom, PagerDuty, and Statuspage. Uptimely also offers a REST API (v1) with OpenAPI 3.1 documentation, a TypeScript SDK, and AI‑enabled MCP tools for agents. Plans include a free tier with API access, and all plans include on‑call and status page features.
image: https://getuptimely.com/opengraph-image?6daa213181c5ac17
json_schemas:
- name: AlertCreated
  property_count: 2
  slug: getuptimely-com-alert-created
- name: AlertList
  property_count: 3
  slug: getuptimely-com-alert-list
- name: IncidentDetail
  property_count: 10
  slug: getuptimely-com-incident-detail
- name: MonitorConfigImportResult
  property_count: 7
  slug: getuptimely-com-monitor-config-import-result
- name: Monitor
  property_count: 9
  slug: getuptimely-com-monitor
- name: MonitorStatusHistory
  property_count: 3
  slug: getuptimely-com-monitor-status-history
- name: OnCallCurrent
  property_count: 1
  slug: getuptimely-com-on-call-current
- name: ScheduledMaintenanceList
  property_count: 3
  slug: getuptimely-com-scheduled-maintenance-list
- name: StateChangeResult
  property_count: 1
  slug: getuptimely-com-state-change-result
- name: StatusPageDeleted
  property_count: 3
  slug: getuptimely-com-status-page-deleted
- name: StatusPageList
  property_count: 3
  slug: getuptimely-com-status-page-list
- name: StatusPageResourceDetached
  property_count: 2
  slug: getuptimely-com-status-page-resource-detached
- name: StatusPageResourceList
  property_count: 3
  slug: getuptimely-com-status-page-resource-list
- name: StatusPageResource
  property_count: 7
  slug: getuptimely-com-status-page-resource
- name: StatusPage
  property_count: 7
  slug: getuptimely-com-status-page
- name: Usage
  property_count: 5
  slug: getuptimely-com-usage
- name: WebhookEndpoint
  property_count: 10
  slug: getuptimely-com-webhook-endpoint
jsonld:
- class_count: 53
  name: Getuptimely Com Context
  property_count: 122
  slug: getuptimely-com-context
layout: provider
modified: '2026-11-10'
name: Uptimely
nav: Providers
network: true
overview: 'Uptimely publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Alerts API, Incidents API, Monitors API, and 5 more. Tagged areas include Monitoring, Uptime, Status Pages, and On-Call.


  The Uptimely catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Uptimely''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 30 more developer resources.'
plans:
- name: Uptimely Plans Pricing
  plan_count: 3
  slug: getuptimely-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Uptimely Rate Limits
  slug: getuptimely-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Uptimely API Rules
  rule_count: 76
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 14
  slug: getuptimely-com-rules
score:
  band: exemplar
  composite: 67.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 61.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.5
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.6
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 67.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/getuptimely-com/getuptimely-com-2026-12-08T212232.png
security:
- kind: authentication
  name: Uptimely Authentication
  slug: getuptimely-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Uptimely Domain Security
  slug: getuptimely-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Uptimely Vulnerability Disclosure
  slug: getuptimely-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: getuptimely-com-create-and-attach-status-page
  slug: getuptimely-com-create-and-attach-status-page
  url: https://artifacts.apis.io/getuptimely-com/skills/getuptimely-com-create-and-attach-status-page.md
- name: getuptimely-com-create-monitor-workflow
  slug: getuptimely-com-create-monitor-workflow
  url: https://artifacts.apis.io/getuptimely-com/skills/getuptimely-com-create-monitor-workflow.md
- name: getuptimely-com-manage-alerts
  slug: getuptimely-com-manage-alerts
  url: https://artifacts.apis.io/getuptimely-com/skills/getuptimely-com-manage-alerts.md
slug: getuptimely-com
tags:
- Monitoring
- Uptime
- Status Pages
- On-Call
website: https://getuptimely.com/
---
