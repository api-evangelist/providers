---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Catalytic integrates with PagerDuty to provide workflow automation for incident response. Documentation is hosted on PagerDuty's platform.
  name: Catalytic Integration
  slug: catalytic-integration
- baseURL: https://api.pagerduty.com
  baseurl_source: declared
  description: Catalytic API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Catalytic API
  slug: catalytic-api
artifact_total: 14
asyncapis:
- description: ''
  name: Catalytic Webhooks
  slug: catalytic-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/catalytic/rate-limits/catalytic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/catalytic-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/catalytic/rules/catalytic-rules.yml
  title: ''
  type: Spectral
  url: rules/catalytic-rules.yml
- group: design
  href: https://artifacts.apis.io/catalytic/json-ld/catalytic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/catalytic-context.jsonld
- group: design
  href: https://artifacts.apis.io/catalytic/vocabulary/catalytic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/catalytic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/catalytic/asyncapi/catalytic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/catalytic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/catalytic/data-model/catalytic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/catalytic-data-model.yml
- group: operate
  href: https://artifacts.apis.io/catalytic/changelog/catalytic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/catalytic-changelog.yml
- group: design
  href: https://artifacts.apis.io/catalytic/conventions/catalytic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/catalytic-conventions.yml
- group: auth
  href: https://artifacts.apis.io/catalytic/authentication/catalytic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/catalytic-authentication.yml
- group: design
  href: https://artifacts.apis.io/catalytic/conformance/catalytic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/catalytic-conformance.yml
- group: other
  href: https://artifacts.apis.io/catalytic/hosts/catalytic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catalytic-hosts.yml
- group: other
  href: https://artifacts.apis.io/catalytic/vendors/catalytic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/catalytic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/catalytic/security/catalytic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catalytic-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pagerduty.com/platform/automation/workflow/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pagerduty.com/platform/automation/workflow/
- group: docs
  title: ''
  type: APIReference
  url: https://www.pagerduty.com/platform/automation/workflow/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pagerduty.com/platform/automation/workflow/
- group: operate
  title: ''
  type: Support
  url: https://www.pagerduty.com/contact-us/
coverage:
  checked: '2026-11-29'
  detail: The provider’s website redirects to a parked domain and the docs are only available via PagerDuty’s platform, which does not expose a Catalytic‑specific API spec.
  evidence:
  - status: 200
    url: https://catalytic.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Catalytic is a workflow automation platform that enables users to build, orchestrate, and automate complex processes across tools and services. Integrated with PagerDuty, it provides AI‑first automation for incident response, operational workflows, and business logic, allowing teams to accelerate resolution, reduce manual effort, and improve reliability. The solution supports visual workflow design, reusable components, and extensive integrations, positioning Catalytic as a bridge between DevOps, ITSM, and business automation needs.
json_schemas:
- name: GetAnalyticsRawIncidentsIdResponse
  property_count: 2
  slug: catalytic-get-analytics-raw-incidents-id-response
- name: GetAuditRecordsResponse
  property_count: 8
  slug: catalytic-get-audit-records-response
- name: GetChangeEventsResponse
  property_count: 5
  slug: catalytic-get-change-events-response
- name: GetEventOrchestrationsIdResponse
  property_count: 12
  slug: catalytic-get-event-orchestrations-id-response
- name: PostAnalyticsRawIncidentsResponse
  property_count: 11
  slug: catalytic-post-analytics-raw-incidents-response
- name: PostAnalyticsRawUsersResponse
  property_count: 9
  slug: catalytic-post-analytics-raw-users-response
jsonld:
- class_count: 28
  name: Catalytic Context
  property_count: 41
  slug: catalytic-context
layout: provider
modified: '2026-11-29'
name: Catalytic
nav: Providers
network: true
overview: 'Catalytic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Workflows, Integration, and Incident Response.


  The Catalytic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Catalytic''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, and 12 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 5
  name: Catalytic Rate Limits
  slug: catalytic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Catalytic API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: catalytic-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    base: 34.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.32
  coverage:
    artifact_dirs: 18
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 53.5
    discoverability: 53.6
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Catalytic Authentication
  slug: catalytic-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Catalytic Domain Security
  slug: catalytic-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: catalytic
tags:
- Company
- Automation
- Workflows
- Integration
- Incident Response
website: https://www.pagerduty.com/platform/automation/workflow/
---
