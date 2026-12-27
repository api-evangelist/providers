---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: Megaphone Agentic Access
  operation_count: 121
  slug: megaphone-agentic-access
  summary_line: 121 operations · 56 acting
api_count: 1
apis:
- baseURL: https://cms.megaphone.fm/api
  baseurl_source: declared
  description: Legacy Direct Sales campaigns scoped to an organization.
  name: Megaphone Campaigns API
  slug: megaphone-campaigns-api
- baseURL: https://cms.megaphone.fm/api
  baseurl_source: declared
  description: v2 advertisers, campaigns, orders, assets, advertisements, and targeting (modeled).
  name: Megaphone Direct Sales v2 API
  slug: megaphone-direct-sales-v2-api
- baseURL: https://cms.megaphone.fm/api
  baseurl_source: declared
  description: Episodes within a podcast, including dynamic ad insertion.
  name: Megaphone Episodes API
  slug: megaphone-episodes-api
- baseURL: https://cms.megaphone.fm/api
  baseurl_source: declared
  description: Metrics Export Service and Impressions Export Service (modeled).
  name: Megaphone Exports API
  slug: megaphone-exports-api
- baseURL: https://cms.megaphone.fm/api
  baseurl_source: declared
  description: Top-level account containers that scope podcasts and episodes.
  name: Megaphone Networks API
  slug: megaphone-networks-api
- baseURL: https://cms.megaphone.fm/api
  baseurl_source: declared
  description: Legacy Direct Sales campaign and promo orders and their advertisements.
  name: Megaphone Orders API
  slug: megaphone-orders-api
- baseURL: https://cms.megaphone.fm/api
  baseurl_source: declared
  description: Shows within a network, including feed and monetization settings.
  name: Megaphone Podcasts API
  slug: megaphone-podcasts-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: The Advertisements API from Megaphone — 4 operation(s) for advertisements.
  name: Megaphone Advertisements API
  slug: megaphone-advertisements-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: Megaphone provides an endpoint for listing Advertiser Categories for Advertiser/Podcast association.
  name: Megaphone Advertiser Categories API
  slug: megaphone-advertiser-categories-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: '**⚠️ BREAKING CHANGE NOTICE ⚠️** These legacy endpoints will continue to work until **July 14, 2026 11:59:59 UTC**. v2 endpoints become available on **April 15, 2026**. Please migrate to the v2 Advert'
  name: Megaphone Advertisers API
  slug: megaphone-advertisers-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: The Agencies API from Megaphone — 2 operation(s) for agencies.
  name: Megaphone Agencies API
  slug: megaphone-agencies-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: '**⚠️ BREAKING CHANGE NOTICE ⚠️** These legacy endpoints will continue to work until **July 14, 2026 11:59:59 UTC**. v2 endpoints become available on **April 15, 2026**. Please migrate to the v2 Orders'
  name: Megaphone Campaign Orders API
  slug: megaphone-campaign-orders-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: '**⚠️ IMPORTANT: Sponsorship Cuepoints ⚠️** These endpoints manage **all cuepoints** on an episode, including: - **Ad Cuepoints**: Standard ad break markers (preroll, midroll, postroll) - **Sponsorship'
  name: Megaphone Cuepoints API
  slug: megaphone-cuepoints-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: '**⚠️ AVAILABILITY ⚠️** The Direct Sales API v2 provides enhanced endpoints for managing advertisers, campaigns, orders, assets, and advertisements for Standard and Priority campaign types. **Base URL:'
  name: Megaphone Direct Sales API v2 API
  slug: megaphone-direct-sales-api-v2-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: Megaphone provides an endpoint for listing IAB Advertiser Categories used for Advertiser/Podcast association.
  name: Megaphone IAB Advertiser Categories API
  slug: megaphone-iab-advertiser-categories-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: Megaphone provides an endpoint for listing Organization Tags.
  name: Megaphone Organization Tags API
  slug: megaphone-organization-tags-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: '**⚠️ AVAILABILITY ⚠️** The Promo API v2 provides endpoints for managing promos, promo advertisements, and promo assets. - **Base URL:**`https://cms.megaphone.fm/api/v2` - **Available From:** May 15, 2'
  name: Megaphone Promo API v2 API
  slug: megaphone-promo-api-v2-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: The Promo Orders API from Megaphone — 2 operation(s) for promo orders.
  name: Megaphone Promo Orders API
  slug: megaphone-promo-orders-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: '# Search Megaphone provides a top-level search endpoint for various objects in our database. By default, these endpoints will return every instance of the object accessible to the requesting user. Add'
  name: Megaphone Search Endpoints API
  slug: megaphone-search-endpoints-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: '**⚠️ AVAILABILITY NOTICE ⚠️** These Sponsorship API endpoints will be available starting in late April. The Sponsorship API provides endpoints for managing sponsorships and sponsors, and for viewing b'
  name: Megaphone Sponsorships API
  slug: megaphone-sponsorships-api
- baseURL: https://cms.megaphone.fm
  baseurl_source: declared
  description: '# Targeting Megaphone provides a top-level endpoint for order targeting objects, including Device Targets, IAB Advertiser Categories, MTM Categories, Nielsen Segments, and Geotargeting (Countries, Reg'
  name: Megaphone Targeting API
  slug: megaphone-targeting-api
artifact_total: 37
collections:
- collection_type: open
  name: Megaphone Campaigns API
  slug: open-megaphone-campaigns-api
- collection_type: open
  name: Megaphone Campaigns Direct Sales v2 API
  slug: open-megaphone-direct-sales-v2-api
- collection_type: open
  name: Megaphone Campaigns Episodes API
  slug: open-megaphone-episodes-api
- collection_type: open
  name: Megaphone Campaigns Exports API
  slug: open-megaphone-exports-api
- collection_type: open
  name: Megaphone Campaigns Networks API
  slug: open-megaphone-networks-api
- collection_type: open
  name: Megaphone Campaigns Orders API
  slug: open-megaphone-orders-api
- collection_type: open
  name: Megaphone Campaigns Podcasts API
  slug: open-megaphone-podcasts-api
- collection_type: open
  name: Megaphone API
  slug: open-megaphone
common:
- group: other
  href: https://artifacts.apis.io/megaphone/capabilities/megaphone-capability-edges.yml
  title: Megaphone Business Capability Map
  type: CapabilityMap
  url: capabilities/megaphone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/megaphone/agentic-access/megaphone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/megaphone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/megaphone/security/megaphone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/megaphone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/megaphone/security/megaphone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/megaphone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/megaphone/authentication/megaphone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/megaphone-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/megaphonepods
- group: company
  title: ''
  type: Website
  url: https://megaphone.spotify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.megaphone.fm/
- group: docs
  title: ''
  type: APIReference
  url: https://jsapi.apiary.io/apis/megaphoneapi/reference/podcasts.html
- group: commercial
  href: https://artifacts.apis.io/megaphone/plans/megaphone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/megaphone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/megaphone/rate-limits/megaphone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/megaphone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/megaphone/finops/megaphone-finops.yml
  title: ''
  type: FinOps
  url: finops/megaphone-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://megaphone.spotify.com/pricing
created: '2026-07-05'
description: Megaphone (Megaphone by Spotify) is an enterprise podcast hosting, distribution, and advertising-monetization platform, owned by Spotify since its 2020 acquisition. Its REST API (base https://cms.megaphone.fm/api) lets podcast producers and partners programmatically manage networks, podcasts, and episodes, run dynamic ad insertion, and operate direct-sales advertising - campaigns, orders, advertisements, advertisers, and targeting - plus pull metrics and impressions via export services. API documentation is public, but an API token requires a paid Megaphone account (Professional from $99/month, or Enterprise).
finops:
- has_sources: true
  method: generated
  name: Megaphone Finops
  primary_unit: ''
  service_category: Media and Podcasting
  slug: megaphone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/megaphone.png
layout: provider
modified: '2026-07-05'
name: Megaphone
nav: Providers
network: true
overview: 'Megaphone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Campaigns API, Direct Sales v2 API, Episodes API, and 18 more. Tagged areas include Podcasts, Podcast Hosting, Advertising, Ad Monetization, and Dynamic Ad Insertion.


  The Megaphone catalog on APIs.io includes 1 Spectral governance ruleset.


  Megaphone''s developer surface includes authentication, documentation, API reference, pricing, and 9 more developer resources.'
plans:
- name: Megaphone Plans Pricing
  plan_count: 2
  slug: megaphone-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Megaphone Rate Limits
  slug: megaphone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Megaphone API Rules
  rule_count: 74
  severity_counts:
    error: 59
    hint: 0
    info: 4
    warn: 11
  slug: megaphone-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.88
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 58.8
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 21
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/megaphone/megaphone-2026-08-07T172429.png
security:
- kind: authentication
  name: Megaphone Authentication
  slug: megaphone-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Megaphone Domain Security
  slug: megaphone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Megaphone Vulnerability Disclosure
  slug: megaphone-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: megaphone
tags:
- Podcasts
- Podcast Hosting
- Advertising
- Ad Monetization
- Dynamic Ad Insertion
- Media
- Spotify
website: https://megaphone.spotify.com/
---
