---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cal.com scheduling API providing endpoints for events, bookings, and integrations.
  name: Cal.com API v2
  slug: calcom-api-v2
- baseURL: https://api.cal.com
  baseurl_source: declared
  description: 'Richard Kemp API as documented publicly: 38 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Richard Kemp API
  slug: richardkemp-uk-api
artifact_total: 13
asyncapis:
- description: ''
  name: Richardkemp Uk Webhooks
  slug: richardkemp-uk-webhooks
common:
- group: design
  href: https://artifacts.apis.io/richardkemp-uk/rules/richardkemp-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/richardkemp-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/richardkemp-uk/json-ld/richardkemp-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/richardkemp-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/richardkemp-uk/vocabulary/richardkemp-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/richardkemp-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/richardkemp-uk/asyncapi/richardkemp-uk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/richardkemp-uk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/richardkemp-uk/data-model/richardkemp-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/richardkemp-uk-data-model.yml
- group: auth
  href: https://artifacts.apis.io/richardkemp-uk/authentication/richardkemp-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/richardkemp-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/richardkemp-uk/conformance/richardkemp-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/richardkemp-uk-conformance.yml
- group: other
  href: https://artifacts.apis.io/richardkemp-uk/a2a/richardkemp-uk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/richardkemp-uk-a2a.yml
- group: other
  href: https://artifacts.apis.io/richardkemp-uk/hosts/richardkemp-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/richardkemp-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/richardkemp-uk/vendors/richardkemp-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/richardkemp-uk-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://cal.com/docs/agent-quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cal.com/
- group: docs
  title: ''
  type: APIReference
  url: https://cal.com/docs/llms.txt
- group: auth
  href: https://artifacts.apis.io/richardkemp-uk/security/richardkemp-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/richardkemp-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://richardkemp.uk/
- group: operate
  title: ''
  type: Contact
  url: https://cal.com/richardtkemp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/richardtkemp/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/richardtkemp/foci
coverage:
  checked: '2026-11-23'
  detail: Richard Kemp offers consulting services and does not provide a proprietary API.
  evidence:
  - status: 200
    url: https://richardkemp.uk/
  reason: not-a-software-company
  state: none
created: '2026-11-23'
description: Richard Kemp provides AI and automation consulting for small and mid-sized enterprises. With a background in financial services, he helps businesses identify automation opportunities, assess ROI, and implement custom solutions or recommend off‑the‑shelf tools. His services include free discovery calls, AI readiness assessments, and end‑to‑end implementation, all delivered vendor‑neutrally. He also develops open‑source projects such as Foci, an AI agent platform, and runs The Others marketplace for AI‑driven human matchmaking.
json_schemas:
- name: GetV1BookingsResponse
  property_count: 1
  slug: richardkemp-uk-get-v1-bookings-response
- name: GetV2BookingsResponse
  property_count: 1
  slug: richardkemp-uk-get-v2-bookings-response
- name: PatchV2OrganizationsOrgidCalendarInvitesRequest
  property_count: 2
  slug: richardkemp-uk-patch-v2-organizations-orgid-calendar-invites-request
- name: PostV1BookingsRequest
  property_count: 7
  slug: richardkemp-uk-post-v1-bookings-request
- name: PostV2BookingsRequest
  property_count: 5
  slug: richardkemp-uk-post-v2-bookings-request
- name: PostV2EventTypesRequest
  property_count: 4
  slug: richardkemp-uk-post-v2-event-types-request
jsonld:
- class_count: 31
  name: Richardkemp Uk Context
  property_count: 46
  slug: richardkemp-uk-context
layout: provider
modified: '2026-11-23'
name: Richard Kemp
nav: Providers
network: true
overview: 'Richard Kemp is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Small Business, Workflows, and Implementation.


  The Richard Kemp catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Richard Kemp''s developer surface includes authentication, getting-started guide, documentation, API reference, GitHub presence, and 13 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Richard Kemp API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: richardkemp-uk-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 26.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 39.5
    discoverability: 53.6
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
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
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Richard Kemp Authentication
  slug: richardkemp-uk-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Richard Kemp Domain Security
  slug: richardkemp-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: richardkemp-uk
tags:
- Artificial Intelligence
- Automation
- Small Business
- Workflows
- Implementation
website: https://richardkemp.uk/
---
