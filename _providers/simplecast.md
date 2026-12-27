---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Simplecast Agentic Access
  operation_count: 62
  slug: simplecast-agentic-access
  summary_line: 62 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.simplecast.com
  baseurl_source: declared
  description: Audience analytics for podcasts and episodes.
  name: Simplecast Analytics API
  slug: simplecast-analytics-api
- baseURL: https://api.simplecast.com
  baseurl_source: declared
  conformant_ops: 2
  description: Distribution channels a podcast is syndicated to.
  name: Simplecast Distribution API
  slug: simplecast-distribution-api
- baseURL: https://api.simplecast.com
  baseurl_source: declared
  description: Episodes and their authors, keywords, markers, and audio.
  name: Simplecast Episodes API
  slug: simplecast-episodes-api
- baseURL: https://api.simplecast.com
  baseurl_source: declared
  conformant_ops: 2
  description: Account, categories, keywords, authors, and helper resources.
  name: Simplecast Metadata API
  slug: simplecast-metadata-api
- baseURL: https://api.simplecast.com
  baseurl_source: declared
  description: Podcasts (shows) and their related metadata.
  name: Simplecast Podcasts API
  slug: simplecast-podcasts-api
artifact_total: 18
collections:
- collection_type: open
  name: Simplecast Analytics API
  slug: open-simplecast-analytics-api
- collection_type: open
  name: Simplecast Analytics Distribution API
  slug: open-simplecast-distribution-api
- collection_type: open
  name: Simplecast Analytics Episodes API
  slug: open-simplecast-episodes-api
- collection_type: open
  name: Simplecast Analytics Metadata API
  slug: open-simplecast-metadata-api
- collection_type: open
  name: Simplecast Analytics Podcasts API
  slug: open-simplecast-podcasts-api
- collection_type: open
  name: Simplecast API
  slug: open-simplecast
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.simplecast.com/rss.xml
- group: other
  title: SiriusXM
  type: ParentCompany
  url: https://apis.io/providers/sirius-xm/
- group: other
  href: https://artifacts.apis.io/simplecast/capabilities/simplecast-capability-edges.yml
  title: Simplecast Business Capability Map
  type: CapabilityMap
  url: capabilities/simplecast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simplecast/agentic-access/simplecast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simplecast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simplecast/security/simplecast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplecast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/simplecast/authentication/simplecast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplecast-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simplecast
- group: company
  title: ''
  type: Website
  url: https://www.simplecast.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.simplecast.com/
- group: commercial
  href: https://artifacts.apis.io/simplecast/plans/simplecast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplecast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simplecast/rate-limits/simplecast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplecast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simplecast/finops/simplecast-finops.yml
  title: ''
  type: FinOps
  url: finops/simplecast-finops.yml
created: '2026-07-05'
description: Simplecast is a podcast hosting, distribution, and analytics platform for creators, networks, and brands, owned by SiriusXM Media (acquired by SiriusXM in 2020). It provides podcast and episode management, distribution to Apple Podcasts, Spotify, and other channels, embeddable players, and IAB-certified audience analytics. Simplecast exposes a documented REST API at https://api.simplecast.com covering podcasts, episodes, analytics, and distribution channels, authenticated with a bearer token generated from the Private Apps page in the Simplecast dashboard. The API is read-oriented and self-describing - each response returns the actions available to the authenticated user - with a small number of write operations such as uploading episode audio. Access requires a Simplecast account; broader API integration is positioned as part of the higher-tier (Professional / Enterprise) plans.
finops:
- has_sources: true
  method: generated
  name: Simplecast Finops
  primary_unit: ''
  service_category: Media and Podcasting
  slug: simplecast-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simplecast.png
layout: provider
modified: '2026-10-06'
name: Simplecast
nav: Providers
network: true
overview: 'Simplecast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analytics API, Distribution API, Episodes API, and 2 more. Tagged areas include Podcasts, Podcast Hosting, Podcast Distribution, Podcast Analytics, and Audio.


  The Simplecast catalog on APIs.io includes 1 Spectral governance ruleset.


  Simplecast''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Simplecast Plans Pricing
  plan_count: 5
  slug: simplecast-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Simplecast Rate Limits
  slug: simplecast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Simplecast API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: simplecast-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.14
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simplecast/simplecast-2026-09-02T155534.png
security:
- kind: authentication
  name: Simplecast Authentication
  slug: simplecast-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Simplecast Domain Security
  slug: simplecast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simplecast
tags:
- Podcasts
- Podcast Hosting
- Podcast Distribution
- Podcast Analytics
- Audio
- Media
- SiriusXM Media
website: https://www.simplecast.com
---
