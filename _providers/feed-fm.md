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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Feed.fm public radio API (v3) for streaming music.
  name: Feed Radio API
  slug: feed-radio-api
- baseURL: https://feed.fm/api/v3
  baseurl_source: declared
  description: The `https://feed.fm/api/v3` surface is the public, customer-facing Feed.fm radio API.
  name: Feed Radio API (v3) API
  slug: feed-radio-api-v3-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/feed-fm/rules/feed-fm-rules.yml
  title: ''
  type: Spectral
  url: rules/feed-fm-rules.yml
- group: design
  href: https://artifacts.apis.io/feed-fm/json-ld/feed-fm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feed-fm-context.jsonld
- group: design
  href: https://artifacts.apis.io/feed-fm/vocabulary/feed-fm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feed-fm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feed-fm/data-model/feed-fm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feed-fm-data-model.yml
- group: auth
  href: https://artifacts.apis.io/feed-fm/authentication/feed-fm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feed-fm-authentication.yml
- group: design
  href: https://artifacts.apis.io/feed-fm/errors/feed-fm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/feed-fm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/feed-fm/conformance/feed-fm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feed-fm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feed-fm/well-known/feed-fm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feed-fm-well-known.yml
- group: other
  href: https://artifacts.apis.io/feed-fm/hosts/feed-fm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feed-fm-hosts.yml
- group: other
  href: https://artifacts.apis.io/feed-fm/vendors/feed-fm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feed-fm-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feed.fm/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.feed.fm/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.feed.fm/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.feed.fm/pricing-page
- group: company
  title: ''
  type: Blog
  url: https://blog.feed.fm/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.feed.fm/
- group: auth
  href: https://artifacts.apis.io/feed-fm/security/feed-fm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feed-fm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.feed.fm
created: '2026-12-01'
description: Feed.fm provides a unified music system for apps, delivering licensed, curated, and family‑friendly music through APIs and SDKs. It offers pre‑cleared catalogs from major and indie labels, a music rating system, data‑driven curation, and compliance handling, enabling developers to integrate music that boosts engagement, retention, and brand safety across digital fitness, wellness, and other consumer experiences.
image: https://www.feed.fm/hubfs/Hero_Feed.fm_API%20SDK%20genre%20circles.png
json_schemas:
- name: CreatePlayRequest
  property_count: 9
  slug: feed-fm-create-play-request
- name: PlayStartResponse
  property_count: 3
  slug: feed-fm-play-start-response
- name: SessionEventRequest
  property_count: 3
  slug: feed-fm-session-event-request
- name: SessionResponse
  property_count: 6
  slug: feed-fm-session-response
- name: StationListResponse
  property_count: 5
  slug: feed-fm-station-list-response
- name: StationSearchRequest
  property_count: 4
  slug: feed-fm-station-search-request
jsonld:
- class_count: 38
  name: Feed Fm Context
  property_count: 83
  slug: feed-fm-context
layout: provider
modified: '2026-12-01'
name: Feed.fm
nav: Providers
network: true
overview: 'Feed.fm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Feed Radio API (v3) API, and 1 more. Tagged areas include Music, SDK, Licensing, and Wellness.


  The Feed.fm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Feed.fm''s developer surface includes authentication, pricing, engineering blog, API reference, and 14 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Feed.fm API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 7
  slug: feed-fm-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 51.7
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Feed.fm Authentication
  slug: feed-fm-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Feed.fm Domain Security
  slug: feed-fm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feed-fm
tags:
- Music
- SDK
- Licensing
- Wellness
website: https://www.feed.fm
---
