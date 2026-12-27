---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'SetLuca API as documented publicly: 86 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: SetLuca API
  slug: setluca-com-api
- baseURL: https://api.setluca.com
  baseurl_source: declared
  description: The Luca API is the same surface the coach dashboard runs on. Every endpoint is
  name: SetLuca Openapi API
  slug: setluca-openapi-api
artifact_total: 20
common:
- group: design
  href: https://artifacts.apis.io/setluca-com/errors/setluca-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/setluca-com-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/setluca-com/rate-limits/setluca-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/setluca-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/setluca-com/plans/setluca-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/setluca-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/setluca-com/rules/setluca-com-rules.yml
  title: ''
  type: Spectral
  url: rules/setluca-com-rules.yml
- group: design
  href: https://artifacts.apis.io/setluca-com/json-ld/setluca-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/setluca-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/setluca-com/vocabulary/setluca-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/setluca-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/setluca-com/data-model/setluca-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/setluca-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/setluca-com/conventions/setluca-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/setluca-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/setluca-com/conventions/setluca-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/setluca-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/setluca-com/authentication/setluca-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/setluca-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/setluca-com/conformance/setluca-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/setluca-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/setluca-com/llms/setluca-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/setluca-com-llms.txt
- group: other
  href: https://artifacts.apis.io/setluca-com/a2a/setluca-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/setluca-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/setluca-com/well-known/setluca-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/setluca-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/setluca-com/hosts/setluca-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/setluca-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/setluca-com/vendors/setluca-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/setluca-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/setluca-com/packages/setluca-com-packages.yml
  title: ''
  type: SDKs
  url: packages/setluca-com-packages.yml
- group: build
  href: https://artifacts.apis.io/setluca-com/packages/setluca-com-packages.yml
  title: ''
  type: Packages
  url: packages/setluca-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://setluca.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://setluca.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://setluca.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.setluca.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://setluca.com/developers
- group: company
  title: ''
  type: Blog
  url: https://setluca.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://setluca.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://setluca.com/blog/click-to-messenger-ads-for-coaches/index
- group: docs
  title: ''
  type: APIReference
  url: https://api.setluca.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/setluca
- group: auth
  href: https://artifacts.apis.io/setluca-com/security/setluca-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/setluca-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://setluca.com/
created: '2026-11-24'
description: SetLuca provides a DM sales platform that connects Instagram, Messenger, and Telegram to automatically reply, qualify leads, and book calls. Built for coaches, experts, creators, and agencies, it offers a free 7‑day trial and tiered pricing for scaling businesses. The service emphasizes privacy, no password sharing, and does not train shared AI models.
image: https://setluca.com/og/og-default.png
json_schemas:
- name: BroadcastDetail
  property_count: 31
  slug: setluca-com-broadcast-detail
- name: CampaignDetail
  property_count: 10
  slug: setluca-com-campaign-detail
- name: CampaignGenerateResponse
  property_count: 13
  slug: setluca-com-campaign-generate-response
- name: ConversationDetailResponse
  property_count: 10
  slug: setluca-com-conversation-detail-response
- name: GetApiCampaignsIdResponse
  property_count: 1
  slug: setluca-com-get-api-campaigns-id-response
- name: GetApiLeadsResponse
  property_count: 1
  slug: setluca-com-get-api-leads-response
- name: PostApiBookingsTypesIdAttendeesRequest
  property_count: 1
  slug: setluca-com-post-api-bookings-types-id-attendees-request
- name: PostApiBookingsTypesIdAttendeesResponse
  property_count: 1
  slug: setluca-com-post-api-bookings-types-id-attendees-response
- name: ProviderLabFaultRequest
  property_count: 0
  slug: setluca-com-provider-lab-fault-request
- name: PutApiBookingsCalendarsRequest
  property_count: 2
  slug: setluca-com-put-api-bookings-calendars-request
- name: PutApiBookingsTypesIdScheduleRequest
  property_count: 1
  slug: setluca-com-put-api-bookings-types-id-schedule-request
- name: ReviewListResponse
  property_count: 3
  slug: setluca-com-review-list-response
jsonld:
- class_count: 120
  name: Setluca Com Context
  property_count: 319
  slug: setluca-com-context
layout: provider
modified: '2026-11-24'
name: SetLuca
nav: Providers
network: true
overview: 'SetLuca publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Openapi API, and 1 more. Tagged areas include DM sales, Messaging automation, Instagram, Messenger, and Telegram.


  The SetLuca catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SetLuca''s developer surface includes authentication, engineering blog, pricing, getting-started guide, API reference, and 25 more developer resources.'
plans:
- name: SetLuca Plans Pricing
  plan_count: 6
  slug: setluca-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: SetLuca Rate Limits
  slug: setluca-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: SetLuca API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 9
  slug: setluca-com-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 46.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.61
  coverage:
    artifact_dirs: 25
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: SetLuca Authentication
  slug: setluca-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SetLuca Domain Security
  slug: setluca-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: setluca-com
tags:
- DM sales
- Messaging automation
- Instagram
- Messenger
- Telegram
website: https://setluca.com/
---
