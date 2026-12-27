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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Video API providing transcoding, live streaming, storage, and CDN functionalities as documented in the API Reference.
  name: Qencode API
  slug: qencode-api
- baseURL: https://api-live.qencode.com
  baseurl_source: declared
  description: 'Qencode API as documented publicly: 30 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Qencode API
  slug: qencode-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Qencode Com Webhooks
  slug: qencode-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/qencode-com/capabilities/qencode-com-capability-edges.yml
  title: Qencode Business Capability Map
  type: CapabilityMap
  url: capabilities/qencode-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/qencode-com/plans/qencode-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qencode-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qencode-com/rules/qencode-com-rules.yml
  title: ''
  type: Spectral
  url: rules/qencode-com-rules.yml
- group: design
  href: https://artifacts.apis.io/qencode-com/json-ld/qencode-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qencode-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/qencode-com/vocabulary/qencode-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qencode-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qencode-com/asyncapi/qencode-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qencode-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/qencode-com/data-model/qencode-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qencode-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/qencode-com/changelog/qencode-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qencode-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/qencode-com/conformance/qencode-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qencode-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/qencode-com/hosts/qencode-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qencode-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://cloud.qencode.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.qencode.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.qencode.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qencode.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qencode.com/tutorials/mcp/guide-mcp/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qencode.com/
- group: auth
  href: https://artifacts.apis.io/qencode-com/security/qencode-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qencode-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.qencode.com/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved.
  evidence:
  - status: 200
    url: https://docs.qencode.com/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Qencode is a cloud video services provider offering video transcoding, live streaming, media storage, content delivery, and a suite of video APIs for developers. Their platform enables scalable video processing, adaptive bitrate streaming, and secure media handling, targeting enterprises and developers needing robust video infrastructure.
image: https://cloud.qencode.com/img/social.png
json_schemas:
- name: GetV1LiveStreamsResponse2
  property_count: 28
  slug: qencode-com-get-v1-live-streams-response2
- name: GetV1LiveStreamsStreamidHealthResponse
  property_count: 8
  slug: qencode-com-get-v1-live-streams-streamid-health-response
- name: PostV1LiveStreamsStreamIdPlaybackIdsResponse
  property_count: 8
  slug: qencode-com-post-v1-live-streams-stream-id-playback-ids-response
- name: PostV1SigningKeysResponse
  property_count: 6
  slug: qencode-com-post-v1-signing-keys-response
- name: PostV1TlsSubscriptionsResponse
  property_count: 6
  slug: qencode-com-post-v1-tls-subscriptions-response
- name: PutV1DomainsDomainidResponse
  property_count: 6
  slug: qencode-com-put-v1-domains-domainid-response
jsonld:
- class_count: 32
  name: Qencode Com Context
  property_count: 82
  slug: qencode-com-context
layout: provider
modified: '2026-11-22'
name: Qencode
nav: Providers
network: true
overview: 'Qencode is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Cloud, Media, and Streaming.


  The Qencode catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Qencode''s developer surface includes changelog, pricing, engineering blog, API reference, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Qencode Plans Pricing
  plan_count: 2
  slug: qencode-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Qencode API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 2
  slug: qencode-com-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 31.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.43
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qencode Domain Security
  slug: qencode-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qencode-com
tags:
- Video
- Cloud
- Media
- Streaming
website: https://cloud.qencode.com/
---
