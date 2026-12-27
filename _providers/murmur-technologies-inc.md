---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://murmurcars.com
- group: auth
  href: https://artifacts.apis.io/murmur-technologies-inc/security/murmur-technologies-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murmur-technologies-inc-domain-security.yml
coverage:
  checked: '2026-08-12'
  detail: Both Murmur marketing domains resolve to Route 53 nameservers with no A record whatsoever, and the private REST backend the advertiser portal calls (backendapp.murmurcars.com) still resolves but has TCP 443 and 80 dead — the only surface left standing is a static React portal shell on S3/CloudFront whose last build shipped 2024-12-26 and which can no longer reach its own API.
  evidence:
  - status: 0
    url: https://murmurcars.com
  - status: 0
    url: https://murmurads.com
  - status: 0
    url: https://backendapp.murmurcars.com/api/v1/zipcode/get-us-information
  - status: 200
    url: https://portal.murmurads.com/
  - status: 404
    url: https://portal.murmurads.com/.well-known/security.txt
  - status: 404
    url: https://portal.murmurads.com/llms.txt
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Murmur Technologies INC (Murmur) is a Chicago, Illinois out-of-home advertising technology company operating a mobile digital billboard platform. It mounts smart LCD screens on car-tops and pedestrian backpacks to display geo-targeted ads on city streets, using sensors, computer vision, and location data to segment audiences by demographics, location, and behavior, measure ad performance in real time, and retarget viewers across other channels such as Facebook and Google. The company was surfaced as a portfolio company of 500 Global and added to the API Evangelist network as a lead for enrichment. As of the 2026-08-12 enrichment pass the operation appears dormant: both marketing domains (murmurcars.com and murmurads.com) carry Route 53 nameservers but no A record at all, and the blog host times out. The one surviving surface is portal.murmurads.com, the advertiser portal, a static React single-page app served from Amazon S3 behind CloudFront whose last build shipped 2024-12-26.
  Its JavaScript bundle calls a private REST backend at backendapp.murmurcars.com/api/v1/ (campaigns, venues, zipcode demographics, GPS, air quality and user endpoints), but that host — while it still resolves — has TCP 443 and 80 dead, so the portal front-end can no longer reach its own API. Murmur publishes no public API, developer portal, documentation, SDK, or machine-readable specification of any kind, and no package exists for it in any public registry.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/murmur-technologies-inc.png
layout: provider
modified: '2026-08-12'
name: Murmur Technologies INC
nav: Providers
network: true
overview: Murmur Technologies INC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Out-of-Home Advertising, and Digital Billboards.
random_paper: 8
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Murmur Technologies INC Domain Security
  slug: murmur-technologies-inc-domain-security
  summary_line: DMARC
slug: murmur-technologies-inc
tags:
- Company
- Advertising
- AdTech
- Out-of-Home Advertising
- Digital Billboards
- Mobile Advertising
- Marketing
website: https://murmurcars.com
---
