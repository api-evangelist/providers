---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenUptime API provides endpoints for monitoring checks, incidents, and status pages.
  name: OpenUptime API
  slug: openuptime-api
- description: 'OpenUptime API as documented publicly: 69 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OpenUptime API
  slug: openuptime-app-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/openuptime-app/capabilities/openuptime-app-capability-edges.yml
  title: OpenUptime Business Capability Map
  type: CapabilityMap
  url: capabilities/openuptime-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openuptime-app/plans/openuptime-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openuptime-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openuptime-app/rules/openuptime-app-rules.yml
  title: ''
  type: Spectral
  url: rules/openuptime-app-rules.yml
- group: design
  href: https://artifacts.apis.io/openuptime-app/json-ld/openuptime-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openuptime-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/openuptime-app/vocabulary/openuptime-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openuptime-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openuptime-app/data-model/openuptime-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openuptime-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/openuptime-app/changelog/openuptime-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openuptime-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/openuptime-app/conformance/openuptime-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openuptime-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openuptime-app/llms/openuptime-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openuptime-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/openuptime-app/well-known/openuptime-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openuptime-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/openuptime-app/hosts/openuptime-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openuptime-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/openuptime-app/vendors/openuptime-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openuptime-app-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://openuptime.app/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openuptime.app/terms
- group: operate
  title: ''
  type: Support
  url: https://openuptime.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openuptime.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://openuptime.app/pricing
- group: start
  title: ''
  type: Login
  url: https://openuptime.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://openuptime.app/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://openuptime.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://openuptime.app/blog
- group: auth
  href: https://artifacts.apis.io/openuptime-app/security/openuptime-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openuptime-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openuptime.app/
coverage:
  checked: '2026-11-20'
  detail: API docs require an API key for all endpoints, returning 401 when unauthenticated.
  evidence:
  - status: 401
    url: https://openuptime.app/api/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-19'
description: OpenUptime is an open source uptime monitor with status pages and an MCP server, MIT licensed and also available as a hosted service from BECOOL INC. It provides HTTP, TCP, DNS, and heartbeat checks, with alerts via Slack, Lark, Telegram, and email, and offers public status pages for transparent service monitoring. The platform aims to centralize uptime data, enabling teams to track reliability and share status with stakeholders efficiently.
image: https://openuptime.app/og.png
json_schemas:
- name: GetAlertLogResponse
  property_count: 10
  slug: openuptime-app-get-alert-log-response
- name: GetMaintenanceResponse
  property_count: 9
  slug: openuptime-app-get-maintenance-response
- name: GetStatusPagesIdDomainResponse
  property_count: 6
  slug: openuptime-app-get-status-pages-id-domain-response
- name: PatchStatusPagesIdRequest
  property_count: 12
  slug: openuptime-app-patch-status-pages-id-request
- name: PostChannelsRequest
  property_count: 6
  slug: openuptime-app-post-channels-request
- name: PostStatusPagesRequest
  property_count: 13
  slug: openuptime-app-post-status-pages-request
jsonld:
- class_count: 55
  name: Openuptime App Context
  property_count: 109
  slug: openuptime-app-context
layout: provider
modified: '2026-11-19'
name: OpenUptime
nav: Providers
network: true
overview: 'OpenUptime is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Open Source, Status Pages, Alerts, and Uptime.


  The OpenUptime catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenUptime''s developer surface includes changelog, support, pricing, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: OpenUptime Plans Pricing
  plan_count: 4
  slug: openuptime-app-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: OpenUptime API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: openuptime-app-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 33.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.4
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenUptime Domain Security
  slug: openuptime-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openuptime-app
tags:
- Monitoring
- Open Source
- Status Pages
- Alerts
- Uptime
website: https://openuptime.app/
---
