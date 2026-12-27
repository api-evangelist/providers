---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://blockchalk.com/api
  baseurl_source: declared
  description: Location-pinned neighborhood messages.
  name: BlockChalk Chalks API
  slug: blockchalk-chalks-api
artifact_total: 5
collections:
- collection_type: open
  name: BlockChalk API (historical) chalks API
  slug: open-blockchalk-chalks-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.archive.org/
- group: other
  href: https://artifacts.apis.io/blockchalk/overlays/blockchalk-chalks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blockchalk-chalks-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: http://web.archive.org/web/20090810213933/http://blockchalk.com/developers
- group: docs
  title: ''
  type: APIReference
  url: http://web.archive.org/web/20090810213933/http://blockchalk.com/developers
- group: build
  href: https://artifacts.apis.io/blockchalk/packages/blockchalk-packages.yml
  title: ''
  type: Packages
  url: packages/blockchalk-packages.yml
- group: agent
  href: https://artifacts.apis.io/blockchalk/well-known/blockchalk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockchalk-well-known.yml
- group: auth
  href: https://artifacts.apis.io/blockchalk/security/blockchalk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockchalk-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/blockchalk/llms/blockchalk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockchalk-llms.txt
created: '2026-07-17'
description: 'BlockChalk was a location-based neighborhood messaging service founded in 2009 by Stephen Hood, the former product lead for Delicious, and Dave Baggeroer of the Stanford Institute of Design. Users with GPS-enabled smartphones left short public messages called "chalks" pinned to a specific geographic point, and read the chalks other people had left on their block, so neighbors could ask, answer, praise, gripe, report potholes and lost pets, announce garage sales and organize locally. The company raised $1M in seed financing in May 2010 from Joshua Schachter, Battery Ventures, Founder Collective, Harrison Metal, Mitch Kapor, Josh Stylman, Tom McInerney and David Liu. BlockChalk published a small read-only public API on its developer page, offering XML, JSON and RSS interfaces that returned nearby chalks for a supplied latitude and longitude, later joined by a versioned GeoRSS endpoint. The product and the company are retired: blockchalk.com holds an active domain registration
  but its delegated nameservers no longer resolve, and no BlockChalk host answers on the public internet. This profile preserves the historical API surface as documentation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blockchalk.png
layout: provider
modified: '2026-07-20'
name: BlockChalk
nav: Providers
network: true
overview: 'BlockChalk publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Chalks API. Tagged areas include Company, Location, Geolocation, Social, and Messaging.


  The BlockChalk catalog on APIs.io includes 1 Spectral governance ruleset.


  BlockChalk''s developer surface includes documentation, API reference, and 6 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: BlockChalk API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: blockchalk-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/blockchalk/blockchalk-2026-07-25T203346.png
security:
- kind: authentication
  name: BlockChalk Authentication
  slug: blockchalk-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BlockChalk Domain Security
  slug: blockchalk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blockchalk
tags:
- Company
- Location
- Geolocation
- Social
- Messaging
- Local
- Neighborhood
- Mobile
- Retired
website: https://www.archive.org/
---
