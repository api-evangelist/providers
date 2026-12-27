---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Cachet Agentic Access
  operation_count: 116
  slug: cachethq-agentic-access
  summary_line: 116 operations · 70 acting
api_count: 1
apis:
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Cachet API from Cachet — 3 operation(s) for cachet.
  name: Cachet Cachet API
  slug: cachethq-cachet-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Component Groups API from Cachet — 2 operation(s) for component groups.
  name: Cachet Component Groups API
  slug: cachethq-component-groups-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Components API from Cachet — 2 operation(s) for components.
  name: Cachet Components API
  slug: cachethq-components-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Incident Templates API from Cachet — 2 operation(s) for incident templates.
  name: Cachet Incident Templates API
  slug: cachethq-incident-templates-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Incident Updates API from Cachet — 2 operation(s) for incident updates.
  name: Cachet Incident Updates API
  slug: cachethq-incident-updates-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Incidents API from Cachet — 2 operation(s) for incidents.
  name: Cachet Incidents API
  slug: cachethq-incidents-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Metric Points API from Cachet — 2 operation(s) for metric points.
  name: Cachet Metric Points API
  slug: cachethq-metric-points-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Metrics API from Cachet — 2 operation(s) for metrics.
  name: Cachet Metrics API
  slug: cachethq-metrics-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Schedule Updates API from Cachet — 2 operation(s) for schedule updates.
  name: Cachet Schedule Updates API
  slug: cachethq-schedule-updates-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Schedules API from Cachet — 2 operation(s) for schedules.
  name: Cachet Schedules API
  slug: cachethq-schedules-api
- baseURL: https://v3.cachethq.io/api
  baseurl_source: declared
  description: The Subscribers API from Cachet — 2 operation(s) for subscribers.
  name: Cachet Subscribers API
  slug: cachethq-subscribers-api
artifact_total: 28
asyncapis:
- description: ''
  name: Cachethq Webhooks
  slug: cachethq-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cachethq/capabilities/cachethq-capability-edges.yml
  title: Cachet Business Capability Map
  type: CapabilityMap
  url: capabilities/cachethq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cachethq/agentic-access/cachethq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cachethq-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cachethq/rate-limits/cachethq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cachethq-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cachethq/rules/cachethq-rules.yml
  title: ''
  type: Spectral
  url: rules/cachethq-rules.yml
- group: design
  href: https://artifacts.apis.io/cachethq/json-ld/cachethq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cachethq-context.jsonld
- group: design
  href: https://artifacts.apis.io/cachethq/vocabulary/cachethq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cachethq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cachethq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cachethq/asyncapi/cachethq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cachethq-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cachethq/data-model/cachethq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cachethq-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cachethq/changelog/cachethq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cachethq-changelog.yml
- group: design
  href: https://artifacts.apis.io/cachethq/conventions/cachethq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cachethq-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cachethq/authentication/cachethq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cachethq-authentication.yml
- group: design
  href: https://artifacts.apis.io/cachethq/errors/cachethq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cachethq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cachethq/conformance/cachethq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cachethq-conformance.yml
- group: other
  href: https://artifacts.apis.io/cachethq/hosts/cachethq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cachethq-hosts.yml
- group: other
  href: https://artifacts.apis.io/cachethq/vendors/cachethq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cachethq-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://cachethq.io/docs/v3.x/changelog
- group: auth
  href: https://artifacts.apis.io/cachethq/security/cachethq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cachethq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cachethq.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cachethq.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cachethq.io/docs/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://blog.cachethq.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cachethq
created: '2026-11-16'
description: Cachet is an open‑source status page system that lets organizations communicate incidents, maintenance, and system health to their users. It provides a customizable, self‑hosted web interface, a JSON API for automation, and features like incident tracking, metrics, subscriber management, and webhook integrations. Trusted by thousands of companies, Cachet helps build transparency and trust during downtime.
image: https://cachethq.io/images/og/home.png
json_schemas:
- name: ComponentGroup
  property_count: 4
  slug: cachethq-component-group
- name: Component
  property_count: 4
  slug: cachethq-component
- name: Incident
  property_count: 4
  slug: cachethq-incident
- name: Metric
  property_count: 4
  slug: cachethq-metric
- name: Schedule
  property_count: 4
  slug: cachethq-schedule
- name: Update
  property_count: 4
  slug: cachethq-update
jsonld:
- class_count: 51
  name: Cachethq Context
  property_count: 41
  slug: cachethq-context
layout: provider
modified: '2026-11-16'
name: Cachet
nav: Providers
network: true
overview: 'Cachet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Cachet API, Component Groups API, Components API, and 8 more. Tagged areas include Company, Open Source, Status Pages, Incident Management, and Monitoring.


  The Cachet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cachet''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, and 18 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 1
  name: Cachet Rate Limits
  slug: cachethq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Cachet API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 2
  slug: cachethq-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.22
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 32.0
    discoverability: 66.1
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cachet Authentication
  slug: cachethq-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cachet Domain Security
  slug: cachethq-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: cachethq-create-and-get-incident
  slug: cachethq-create-and-get-incident
  url: https://artifacts.apis.io/cachethq/skills/cachethq-create-and-get-incident.md
- name: cachethq-create-incident-template
  slug: cachethq-create-incident-template
  url: https://artifacts.apis.io/cachethq/skills/cachethq-create-incident-template.md
- name: cachethq-metric-lifecycle
  slug: cachethq-metric-lifecycle
  url: https://artifacts.apis.io/cachethq/skills/cachethq-metric-lifecycle.md
- name: cachethq-schedule-crud
  slug: cachethq-schedule-crud
  url: https://artifacts.apis.io/cachethq/skills/cachethq-schedule-crud.md
slug: cachethq
tags:
- Company
- Open Source
- Status Pages
- Incident Management
- Monitoring
website: https://cachethq.io/
---
