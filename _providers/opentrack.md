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
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: OpenTrack Agentic Access
  operation_count: 11
  slug: opentrack-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.opentrack.co
  baseurl_source: declared
  description: Track containers.
  name: OpenTrack /containers API
  slug: opentrack-containers-api
- baseURL: https://api.opentrack.co
  baseurl_source: declared
  description: The /events API from OpenTrack — 1 operation(s) for /events.
  name: OpenTrack /events API
  slug: opentrack-events-api
- baseURL: https://api.opentrack.co
  baseurl_source: declared
  description: The /master-bills API from OpenTrack — 1 operation(s) for /master-bills.
  name: OpenTrack /master Bills API
  slug: opentrack-master-bills-api
- baseURL: https://api.opentrack.co/
  baseurl_source: declared
  description: The /v1/partners/ingestion API from OpenTrack — 1 operation(s) for /v1/partners/ingestion.
  name: OpenTrack /v1/partners/ingestion API
  slug: opentrack-v1-partners-ingestion-api
- baseURL: https://api.opentrack.co
  baseurl_source: declared
  description: Manage webhooks to receive container updates.
  name: OpenTrack /webhooks API
  slug: opentrack-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Opentrack Webhooks
  slug: opentrack-webhooks
common:
- group: other
  href: https://artifacts.apis.io/opentrack/capabilities/opentrack-capability-edges.yml
  title: OpenTrack Business Capability Map
  type: CapabilityMap
  url: capabilities/opentrack-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: http://legal.opentrack.co/terms-of-service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opentrack.co/privacy-policy
- group: agent
  href: https://artifacts.apis.io/opentrack/agentic-access/opentrack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opentrack-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/opentrack/rate-limits/opentrack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentrack-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/opentrack/rules/opentrack-rules.yml
  title: ''
  type: Spectral
  url: rules/opentrack-rules.yml
- group: design
  href: https://artifacts.apis.io/opentrack/json-ld/opentrack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opentrack-context.jsonld
- group: design
  href: https://artifacts.apis.io/opentrack/vocabulary/opentrack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opentrack-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opentrack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opentrack/asyncapi/opentrack-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opentrack-webhooks.yml
- group: design
  href: https://artifacts.apis.io/opentrack/data-model/opentrack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opentrack-data-model.yml
- group: auth
  href: https://artifacts.apis.io/opentrack/authentication/opentrack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opentrack-authentication.yml
- group: design
  href: https://artifacts.apis.io/opentrack/errors/opentrack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opentrack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opentrack/conformance/opentrack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentrack-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opentrack/llms/opentrack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opentrack-llms.txt
- group: auth
  href: https://artifacts.apis.io/opentrack/well-known/opentrack-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opentrack-support-security.txt
- group: agent
  href: https://artifacts.apis.io/opentrack/well-known/opentrack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opentrack-well-known.yml
- group: other
  href: https://artifacts.apis.io/opentrack/hosts/opentrack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opentrack-hosts.yml
- group: other
  href: https://artifacts.apis.io/opentrack/vendors/opentrack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opentrack-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.opentrack.co/status
- group: auth
  href: https://artifacts.apis.io/opentrack/security/opentrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentrack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opentrack.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.opentrack.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.opentrack.co/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.opentrack.co/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.opentrack.co/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.opentrack.co/en/
- group: company
  title: ''
  type: Blog
  url: https://www.opentrack.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://opentrack.co/solution-features/api
created: '2026-11-15'
description: OpenTrack provides end‑to‑end container, ocean, rail, and customs visibility solutions for logistics companies. Their platform aggregates real‑time shipment data, integrates with email processing, AI features, and offers dashboards, APIs, and a knowledge base to help freight forwarders, trucking carriers, and customs brokers improve operational efficiency and reduce costs.
image: https://cdn.prod.website-files.com/6043556610212489ee59130a/67980e2dab57b0541162d1c9_Open_Graph.png
json_schemas:
- name: ContainerRoute
  property_count: 5
  slug: opentrack-container-route
- name: ContainerStatus
  property_count: 82
  slug: opentrack-container-status
- name: Ocean Container Tracking
  property_count: 4
  slug: opentrack-container-tracking-request
- name: MasterBillStatus
  property_count: 6
  slug: opentrack-master-bill-status
- name: PartnerDataPayload
  property_count: 1
  slug: opentrack-partner-data-payload
- name: Success
  property_count: 2
  slug: opentrack-success
- name: WebhookEvent
  property_count: 4
  slug: opentrack-webhook-event
- name: WebhookRegistrationRequest
  property_count: 5
  slug: opentrack-webhook-registration-request
jsonld:
- class_count: 43
  name: Opentrack Context
  property_count: 137
  slug: opentrack-context
layout: provider
modified: '2026-11-15'
name: OpenTrack
nav: Providers
network: true
overview: 'OpenTrack publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including /containers API, /events API, /master Bills API, and 2 more. Tagged areas include Container Visibility, Freight Tracking, Logistics Software, API Integration, and Supply Chain Analytics.


  The OpenTrack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OpenTrack''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 22 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 2
  name: OpenTrack Rate Limits
  slug: opentrack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: OpenTrack API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: opentrack-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.12
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 80.8
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenTrack Authentication
  slug: opentrack-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OpenTrack Domain Security
  slug: opentrack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: opentrack-manage-webhook
  slug: opentrack-manage-webhook
  url: https://artifacts.apis.io/opentrack/skills/opentrack-manage-webhook.md
- name: opentrack-track-container-flow
  slug: opentrack-track-container-flow
  url: https://artifacts.apis.io/opentrack/skills/opentrack-track-container-flow.md
- name: opentrack-track-master-bill
  slug: opentrack-track-master-bill
  url: https://artifacts.apis.io/opentrack/skills/opentrack-track-master-bill.md
slug: opentrack
tags:
- Container Visibility
- Freight Tracking
- Logistics Software
- API Integration
- Supply Chain Analytics
- Customs Data
website: https://opentrack.co/
---
