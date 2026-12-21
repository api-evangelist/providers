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
  band: human-only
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 6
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
artifact_total: 10
common:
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
- group: docs
  title: ''
  type: Documentation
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
layout: provider
modified: '2026-04-28'
name: Open Podcast API
nav: Providers
network: true
overview: 'Open Podcast API is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Episodes, Open Standard, Podcasts, and Subscription.


  Open Podcast API''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Open Podcast API Plans Pricing
  plan_count: 3
  slug: open-podcast-api-open-podcast-api-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Open Podcast API Rate Limits
  slug: open-podcast-api-open-podcast-api-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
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
