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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: REST API for audio fingerprint lookup and submission. Accepts Chromaprint-generated fingerprints and returns AcoustID track identifiers along with linked MusicBrainz metadata including recordings, art
  name: AcoustID Web Service API
  slug: acoustid-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/acoustid/security/acoustid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acoustid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acoustid.org/
- group: docs
  title: ''
  type: Documentation
  url: https://acoustid.org/webservice
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/acoustid
- group: company
  title: ''
  type: Blog
  url: https://blog.acoustid.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://acoustid.biz/
- group: other
  title: ''
  type: X
  url: https://twitter.com/acoustid
- group: commercial
  href: https://artifacts.apis.io/acoustid/plans/acoustid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acoustid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acoustid/rate-limits/acoustid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acoustid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acoustid/finops/acoustid-finops.yml
  title: ''
  type: FinOps
  url: finops/acoustid-finops.yml
created: '2026-06-13'
description: AcoustID is an open-source audio fingerprinting service providing a REST API for identifying music tracks by audio fingerprint and linking results to MusicBrainz metadata records. Built on the Chromaprint library, it offers a crowdsourced fingerprint database free for non-commercial use, with commercial plans available through AcoustID OÜ.
finops:
- has_sources: false
  method: generated
  name: AcoustID Finops
  primary_unit: ''
  service_category: ''
  slug: acoustid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acoustid.png
layout: provider
modified: '2026-06-13'
name: AcoustID
nav: Providers
network: true
overview: 'AcoustID is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Fingerprinting, Music, MusicBrainz, and Open Source.


  AcoustID''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
plans:
- name: AcoustID Plans Pricing
  plan_count: 5
  slug: acoustid-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: AcoustID Rate Limits
  slug: acoustid-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 13.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acoustid/acoustid-2026-06-20T163933.png
security:
- kind: domain-security
  name: AcoustID Domain Security
  slug: acoustid-domain-security
  summary_line: TLSv1.3 · HSTS
slug: acoustid
tags:
- Audio
- Fingerprinting
- Music
- MusicBrainz
- Open Source
- Identification
website: https://acoustid.org/
---
