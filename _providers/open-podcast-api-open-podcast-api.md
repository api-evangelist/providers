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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Authenticate users against an Open Podcast compliant server, establishing the session used for subsequent subscription, action, and device endpoints.
  name: Open Podcast Authentication API
  slug: authentication-api
- description: Synchronize a user's podcast subscriptions across clients, including adding and removing feed URLs and retrieving the current subscription set per device.
  name: Open Podcast Subscriptions API
  slug: subscriptions-api
- description: Record and synchronize per-episode listening actions such as play, pause, download, delete, and flag, including timestamp and position metadata.
  name: Open Podcast Episode Actions API
  slug: episode-actions-api
- description: Register and manage the devices a user syncs from, allowing servers to track per-device subscription state and last-sync timestamps.
  name: Open Podcast Devices API
  slug: devices-api
- description: Synchronize a user's favorited episodes across clients so that liked or starred items remain consistent regardless of which app or device the user is on.
  name: Open Podcast Favorites API
  slug: favorites-api
- description: Synchronize the user's playback queue (up-next list) across clients, including ordering, additions, and removals of episodes.
  name: Open Podcast Queue API
  slug: queue-api
- description: Open Podcast API API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Open Podcast API API
  slug: open-podcast-api-open-podcast-api-api
artifact_total: 19
common:
- group: design
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/rules/open-podcast-api-open-podcast-api-rules.yml
  title: ''
  type: Spectral
  url: rules/open-podcast-api-open-podcast-api-rules.yml
- group: design
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/json-ld/open-podcast-api-open-podcast-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-podcast-api-open-podcast-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/vocabulary/open-podcast-api-open-podcast-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-podcast-api-open-podcast-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/data-model/open-podcast-api-open-podcast-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-podcast-api-open-podcast-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/conformance/open-podcast-api-open-podcast-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-podcast-api-open-podcast-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/hosts/open-podcast-api-open-podcast-api-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/open-podcast-api-open-podcast-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/vendors/open-podcast-api-open-podcast-api-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/open-podcast-api-open-podcast-api-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/plans/open-podcast-api-open-podcast-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-podcast-api-open-podcast-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/rate-limits/open-podcast-api-open-podcast-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-podcast-api-open-podcast-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/finops/open-podcast-api-open-podcast-api-finops.yml
  title: ''
  type: FinOps
  url: finops/open-podcast-api-open-podcast-api-finops.yml
- group: auth
  href: https://artifacts.apis.io/open-podcast-api-open-podcast-api/security/open-podcast-api-open-podcast-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-podcast-api-open-podcast-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openpodcastapi.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openpodcastapi
- group: operate
  title: ''
  type: Forums
  url: https://github.com/orgs/openpodcastapi/discussions
- group: other
  title: ''
  type: Matrix Chat
  url: https://matrix.to/#/#openpodcastapi:matrix.org
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://openpodcastapi.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-05-02'
description: The Open Podcast API is an initiative aiming to provide a feature-complete synchronization API specification for podcast (web) apps and user-focused servers. The specification covers synchronization of subscriptions, listening progress, favorites, queues, and device state across compliant clients and self-hosted servers, with the goal of giving listeners portable control of their podcast data.
finops:
- has_sources: false
  method: generated
  name: Open Podcast API Finops
  primary_unit: request
  service_category: API
  slug: open-podcast-api-open-podcast-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-podcast-api-open-podcast-api.png
json_schemas:
- name: GetV1DeletionsIdResponse
  property_count: 3
  slug: open-podcast-api-open-podcast-api-get-v1-deletions-id-response
- name: GetV1SubscriptionsGuidResponse
  property_count: 7
  slug: open-podcast-api-open-podcast-api-get-v1-subscriptions-guid-response
- name: GetV1SubscriptionsResponse
  property_count: 13
  slug: open-podcast-api-open-podcast-api-get-v1-subscriptions-response
- name: PatchV1SubscriptionsGuidResponse
  property_count: 5
  slug: open-podcast-api-open-podcast-api-patch-v1-subscriptions-guid-response
- name: PostFeed1Response
  property_count: 2
  slug: open-podcast-api-open-podcast-api-post-feed1-response
- name: PostV1SubscriptionsRequest
  property_count: 2
  slug: open-podcast-api-open-podcast-api-post-v1-subscriptions-request
jsonld:
- class_count: 14
  name: Open Podcast Api Open Podcast Api Context
  property_count: 19
  slug: open-podcast-api-open-podcast-api-context
layout: provider
modified: '2026-04-28'
name: Open Podcast API
nav: Providers
network: true
overview: 'Open Podcast API is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Episodes, Open Standard, Podcasts, and Subscription.


  The Open Podcast API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Open Podcast API Plans Pricing
  plan_count: 3
  slug: open-podcast-api-open-podcast-api-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Open Podcast API Rate Limits
  slug: open-podcast-api-open-podcast-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Open Podcast API API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: open-podcast-api-open-podcast-api-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 21.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.2
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 9.8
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
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-podcast-api-open-podcast-api/open-podcast-api-open-podcast-api-2026-06-20T190848.png
security:
- kind: domain-security
  name: Open Podcast API Domain Security
  slug: open-podcast-api-open-podcast-api-domain-security
  summary_line: TLSv1.3 · HSTS
slug: open-podcast-api-open-podcast-api
tags:
- Audio
- Episodes
- Open Standard
- Podcasts
- Subscription
- Sync
website: https://openpodcastapi.org/
---
