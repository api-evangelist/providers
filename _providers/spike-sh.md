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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 3
  name: Spike.sh Agentic Access
  operation_count: 85
  slug: spike-sh-agentic-access
  summary_line: 85 operations · 36 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Alert rule (automation) management endpoints
  name: Spike.sh Alert Rules API
  slug: spike-sh-alert-rules-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Status page component management endpoints
  name: Spike.sh Components API
  slug: spike-sh-components-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Escalation policy management endpoints
  name: Spike.sh Escalations API
  slug: spike-sh-escalations-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Actions that can be performed on incidents
  name: Spike.sh Incident Actions API
  slug: spike-sh-incident-actions-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Incident management endpoints
  name: Spike.sh Incidents API
  slug: spike-sh-incidents-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Integration management endpoints
  name: Spike.sh Integrations API
  slug: spike-sh-integrations-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: On-call override management endpoints
  name: Spike.sh On-Call Overrides API
  slug: spike-sh-on-call-overrides-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: On-call schedule management endpoints
  name: Spike.sh On-Call Schedules API
  slug: spike-sh-on-call-schedules-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Organization management endpoints
  name: Spike.sh Orgs API
  slug: spike-sh-orgs-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Planned maintenance management endpoints
  name: Spike.sh Planned Maintenances API
  slug: spike-sh-planned-maintenances-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Service management endpoints
  name: Spike.sh Services API
  slug: spike-sh-services-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Status page incident management endpoints
  name: Spike.sh Status Page Incidents API
  slug: spike-sh-status-page-incidents-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Status page management endpoints
  name: Spike.sh Status Pages API
  slug: spike-sh-status-pages-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Status page subscriber management endpoints
  name: Spike.sh Subscribers API
  slug: spike-sh-subscribers-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Suppressed incident management
  name: Spike.sh Suppressed Incidents API
  slug: spike-sh-suppressed-incidents-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: Team management endpoints
  name: Spike.sh Teams API
  slug: spike-sh-teams-api
- baseURL: https://api.spike.sh
  baseurl_source: declared
  description: User management endpoints
  name: Spike.sh Users API
  slug: spike-sh-users-api
artifact_total: 51
collections:
- collection_type: open
  name: Spike.sh Alert Rules API
  slug: open-spike-sh-alert-rules-api
- collection_type: open
  name: Spike.sh Alert Rules Components API
  slug: open-spike-sh-components-api
- collection_type: open
  name: Spike.sh Alert Rules Escalations API
  slug: open-spike-sh-escalations-api
- collection_type: open
  name: Spike.sh Alert Rules Incident Actions API
  slug: open-spike-sh-incident-actions-api
- collection_type: open
  name: Spike.sh Alert Rules Incidents API
  slug: open-spike-sh-incidents-api
- collection_type: open
  name: Spike.sh Alert Rules Integrations API
  slug: open-spike-sh-integrations-api
- collection_type: open
  name: Spike.sh Alert Rules On-Call Overrides API
  slug: open-spike-sh-on-call-overrides-api
- collection_type: open
  name: Spike.sh Alert Rules On-Call Schedules API
  slug: open-spike-sh-on-call-schedules-api
- collection_type: open
  name: Spike.sh Alert Rules Orgs API
  slug: open-spike-sh-orgs-api
- collection_type: open
  name: Spike.sh Alert Rules Planned Maintenances API
  slug: open-spike-sh-planned-maintenances-api
- collection_type: open
  name: Spike.sh Alert Rules Services API
  slug: open-spike-sh-services-api
- collection_type: open
  name: Spike.sh Alert Rules Status Page Incidents API
  slug: open-spike-sh-status-page-incidents-api
- collection_type: open
  name: Spike.sh Alert Rules Status Pages API
  slug: open-spike-sh-status-pages-api
- collection_type: open
  name: Spike.sh Alert Rules Subscribers API
  slug: open-spike-sh-subscribers-api
- collection_type: open
  name: Spike.sh Alert Rules Suppressed Incidents API
  slug: open-spike-sh-suppressed-incidents-api
- collection_type: open
  name: Spike.sh Alert Rules Teams API
  slug: open-spike-sh-teams-api
- collection_type: open
  name: Spike.sh Alert Rules Users API
  slug: open-spike-sh-users-api
common:
- group: other
  href: https://artifacts.apis.io/spike-sh/capabilities/spike-sh-capability-edges.yml
  title: Spike.sh Business Capability Map
  type: CapabilityMap
  url: capabilities/spike-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spike-sh/agentic-access/spike-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spike-sh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spike-sh/security/spike-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spike-sh-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spike-sh/authentication/spike-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spike-sh-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://spike.sh
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spike.sh
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/spikehq
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/spike-hq
- group: company
  title: ''
  type: Blog
  url: https://spike.sh/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://spike.sh/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spike.sh
- group: other
  title: ''
  type: X
  url: https://twitter.com/spikedhq
- group: commercial
  href: https://artifacts.apis.io/spike-sh/plans/spike-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spike-sh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spike-sh/rate-limits/spike-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spike-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spike-sh/finops/spike-sh-finops.yml
  title: ''
  type: FinOps
  url: finops/spike-sh-finops.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://mcp.spike.sh/mcp
created: '2026-06-13'
description: Spike.sh is an incident management and on-call platform that helps engineering teams detect, respond to, and resolve incidents faster. It provides a REST API for managing escalation policies, on-call schedules, incidents, services, integrations, and alerting rules. The platform offers phone, SMS, WhatsApp, Telegram, Slack, and Microsoft Teams notifications, along with status pages, war rooms, and 80+ integrations with tools like Prometheus, Datadog, AWS, and Sentry.
examples:
- key_count: 3
  name: Spike.sh Create Escalation Policy Example
  slug: spike-sh-create-escalation-policy-example
- key_count: 6
  name: Spike.sh Create Incident Example
  slug: spike-sh-create-incident-example
- key_count: 5
  name: Spike.sh Create On Call Schedule Example
  slug: spike-sh-create-on-call-schedule-example
- key_count: 7
  name: Spike.sh Create Status Page Incident Example
  slug: spike-sh-create-status-page-incident-example
- key_count: 12
  name: Spike.sh Incident Response Example
  slug: spike-sh-incident-response-example
finops:
- has_sources: false
  method: generated
  name: Spike.sh Finops
  primary_unit: ''
  service_category: ''
  slug: spike-sh-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spike-sh.png
json_schemas:
- name: Spike.sh Escalation Policy
  property_count: 6
  slug: spike-sh-escalation-policy
- name: Spike.sh Incident
  property_count: 12
  slug: spike-sh-incident
- name: Spike.sh On-Call Schedule
  property_count: 7
  slug: spike-sh-on-call-schedule
jsonld:
- class_count: 15
  name: Spike Sh Context
  property_count: 38
  slug: spike-sh-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-07-20'
name: Spike.sh
nav: Providers
network: true
overview: 'Spike.sh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Alert Rules API, Components API, Escalations API, and 14 more. Tagged areas include Incident Management, On-Call, Alerting, Escalation Policies, and Status Pages.


  The Spike.sh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spike.sh''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Spike.sh Plans Pricing
  plan_count: 3
  slug: spike-sh-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Spike.sh Rate Limits
  slug: spike-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spike.sh — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spike-sh-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 62.8
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spike-sh/spike-sh-2026-06-20T194313.png
security:
- kind: authentication
  name: Spike.sh Authentication
  slug: spike-sh-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Spike.sh Domain Security
  slug: spike-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spike-sh
tags:
- Incident Management
- On-Call
- Alerting
- Escalation Policies
- Status Pages
- Monitoring
- DevOps
- SRE
website: https://spike.sh
---
