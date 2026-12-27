---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    operation_distinctiveness: false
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
  score: 21.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation is provided at the developer portal but no machine‑readable contract was found.
  name: Like Magic API
  slug: like-magic-api-2
- description: 'LIKE MAGIC API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: LIKE MAGIC API
  slug: like-magic-api
artifact_total: 15
asyncapis:
- description: ''
  name: Like Magic Webhooks
  slug: like-magic-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/like-magic/well-known/like-magic-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/like-magic-status-security.txt
- group: operate
  title: ''
  type: Support
  url: https://support.likemagic.tech
- group: operate
  href: https://artifacts.apis.io/like-magic/rate-limits/like-magic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/like-magic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/like-magic/plans/like-magic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/like-magic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/like-magic/rules/like-magic-rules.yml
  title: ''
  type: Spectral
  url: rules/like-magic-rules.yml
- group: design
  href: https://artifacts.apis.io/like-magic/json-ld/like-magic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/like-magic-context.jsonld
- group: design
  href: https://artifacts.apis.io/like-magic/vocabulary/like-magic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/like-magic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/like-magic/asyncapi/like-magic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/like-magic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/like-magic/data-model/like-magic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/like-magic-data-model.yml
- group: operate
  href: https://artifacts.apis.io/like-magic/changelog/like-magic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/like-magic-changelog.yml
- group: auth
  href: https://artifacts.apis.io/like-magic/authentication/like-magic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/like-magic-authentication.yml
- group: design
  href: https://artifacts.apis.io/like-magic/conformance/like-magic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/like-magic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/like-magic/llms/like-magic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/like-magic-llms.txt
- group: agent
  href: https://artifacts.apis.io/like-magic/well-known/like-magic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/like-magic-well-known.yml
- group: other
  href: https://artifacts.apis.io/like-magic/hosts/like-magic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/like-magic-hosts.yml
- group: other
  href: https://artifacts.apis.io/like-magic/vendors/like-magic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/like-magic-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.likemagic.tech/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://likemagic.tech/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://api-docs.likemagic.tech/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.likemagic.tech/docs/category/getting-started/
- group: auth
  href: https://artifacts.apis.io/like-magic/security/like-magic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/like-magic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://likemagic.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://likemagic.tech/api-integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://likemagic.tech/pricing
- group: company
  title: ''
  type: Blog
  url: https://likemagic.tech/blog
- group: other
  href: https://artifacts.apis.io/like-magic/privacy/like-magic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/like-magic-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: The API reference site renders documentation via JavaScript, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api-docs.likemagic.tech/api-spec/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: LIKE MAGIC is a Swiss hospitality technology company providing a connected guest journey and hotel operations platform. It aims to increase efficiency, drive revenue, and create a game‑changing experience for guests and hotel staff through its integrated solutions for reservations, check‑in, room service, and AI‑powered personalization.
image: https://likemagic.tech/assets/img/og-share.jpg
json_schemas:
- name: GetUserProfilesIdResponse
  property_count: 6
  slug: like-magic-get-user-profiles-id-response
- name: PostApiUnifiedMessagingServiceGuestConversationsMessagesRequ
  property_count: 5
  slug: like-magic-post-api-unified-messaging-service-guest-conversations-messages-requ
- name: PostApiUnifiedMessagingServiceGuestConversationsSendMessageR
  property_count: 10
  slug: like-magic-post-api-unified-messaging-service-guest-conversations-send-message-r
- name: PostBookingRes99812Request
  property_count: 4
  slug: like-magic-post-booking-res99812-request
- name: PostManualsMicrowavePdfRequest
  property_count: 5
  slug: like-magic-post-manuals-microwave-pdf-request
- name: PostTokenResponse
  property_count: 4
  slug: like-magic-post-token-response
jsonld:
- class_count: 10
  name: Like Magic Context
  property_count: 32
  slug: like-magic-context
layout: provider
modified: '2026-10-27'
name: LIKE MAGIC
nav: Providers
network: true
overview: 'LIKE MAGIC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Technology, Guest Experience, and Hotel Operations.


  The LIKE MAGIC catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LIKE MAGIC''s developer surface includes support, changelog, authentication, getting-started guide, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: LIKE MAGIC Plans Pricing
  plan_count: 2
  slug: like-magic-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: LIKE MAGIC Rate Limits
  slug: like-magic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: LIKE MAGIC API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 3
  slug: like-magic-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 41.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 33.2
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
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
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/like-magic/like-magic-2026-11-03T134859.png
security:
- kind: authentication
  name: LIKE MAGIC Authentication
  slug: like-magic-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LIKE MAGIC Domain Security
  slug: like-magic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: like-magic
tags:
- Company
- Hospitality
- Technology
- Guest Experience
- Hotel Operations
website: https://likemagic.tech/
---
