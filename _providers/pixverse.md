---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    event_surface_described: false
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public developer API for Pixverse platform
  name: Pixverse API
  slug: pixverse-api-2
- baseURL: https://app-api.pixverse.ai
  baseurl_source: declared
  description: Pixverse API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Pixverse API
  slug: pixverse-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/pixverse/rules/pixverse-rules.yml
  title: ''
  type: Spectral
  url: rules/pixverse-rules.yml
- group: design
  href: https://artifacts.apis.io/pixverse/json-ld/pixverse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixverse-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixverse/vocabulary/pixverse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixverse-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pixverse/data-model/pixverse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixverse-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pixverse/changelog/pixverse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pixverse-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pixverse/authentication/pixverse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixverse-authentication.yml
- group: design
  href: https://artifacts.apis.io/pixverse/conformance/pixverse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixverse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pixverse/llms/pixverse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixverse-llms.txt
- group: auth
  href: https://artifacts.apis.io/pixverse/well-known/pixverse-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pixverse-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/pixverse/well-known/pixverse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixverse-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixverse/hosts/pixverse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixverse-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixverse/vendors/pixverse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixverse-vendors.yml
- group: build
  href: https://artifacts.apis.io/pixverse/packages/pixverse-packages.yml
  title: ''
  type: SDKs
  url: packages/pixverse-packages.yml
- group: build
  href: https://artifacts.apis.io/pixverse/packages/pixverse-packages.yml
  title: ''
  type: Packages
  url: packages/pixverse-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://pixverse.ai/en/help-center
- group: start
  title: ''
  type: SignUp
  url: https://app.pixverse.ai/register
- group: company
  title: ''
  type: Newsroom
  url: https://pixverse.ai/en/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pixverse.ai/en/developers
- group: company
  title: ''
  type: Blog
  url: https://pixverse.ai/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.platform.pixverse.ai/quick-start-2394985m0
- group: auth
  href: https://artifacts.apis.io/pixverse/security/pixverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixverse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixverse.ai
- group: docs
  title: ''
  type: Documentation
  url: https://pixverse.ai/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixverse.ai/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixverse.ai/en/privacy-policy
created: '2026-12-14'
description: Pixverse provides a generative AI platform for creating and editing video, image, and audio content. Their services include AI video generation, image‑to‑video, text‑to‑video, AI‑driven video transitions, extensions, editing tools, motion control, and a suite of AI models for avatars, speech, and music. The platform targets creators, developers, and enterprises seeking to integrate AI‑powered media creation into applications via APIs and SDKs.
image: https://cdn.pixverse.ai/media/pixverse/default.jpg
json_schemas:
- name: PostOpenapiV2VideoRealtimeSegmentQueryResponse
  property_count: 11
  slug: pixverse-post-openapi-v2-video-realtime-segment-query-response
- name: PostOpenapiV2VideoRealtimeSessionCreateResponse
  property_count: 9
  slug: pixverse-post-openapi-v2-video-realtime-session-create-response
- name: PostOpenapiV2VideoRealtimeWorldCharacterCreateRequest
  property_count: 10
  slug: pixverse-post-openapi-v2-video-realtime-world-character-create-request
- name: PostOpenapiV2VideoRealtimeWorldCharacterPersonaCreateRequest
  property_count: 11
  slug: pixverse-post-openapi-v2-video-realtime-world-character-persona-create-request
- name: PostOpenapiV2VideoRealtimeWorldCreateRequest
  property_count: 9
  slug: pixverse-post-openapi-v2-video-realtime-world-create-request
- name: PostReservationCreateResponse
  property_count: 10
  slug: pixverse-post-reservation-create-response
jsonld:
- class_count: 64
  name: Pixverse Context
  property_count: 89
  slug: pixverse-context
layout: provider
modified: '2026-12-14'
name: Pixverse
nav: Providers
network: true
overview: 'Pixverse is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Generation, Media, and Platform.


  The Pixverse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixverse''s developer surface includes changelog, authentication, support, signup flow, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Pixverse API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 5
  slug: pixverse-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    base: 37.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 55.8
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pixverse Authentication
  slug: pixverse-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pixverse Domain Security
  slug: pixverse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pixverse
tags:
- Company
- Artificial Intelligence
- Video Generation
- Media
- Platform
website: https://pixverse.ai
---
