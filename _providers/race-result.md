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
api_count: 1
apis:
- description: REST API for retrieving uploaded timing data and sending remote control commands to RACE RESULT decoders and Track Boxes.
  name: RACE RESULT
  slug: race-result
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/race-result/plans/race-result-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/race-result-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/race-result/rate-limits/race-result-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/race-result-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/race-result/finops/race-result-finops.yml
  title: ''
  type: FinOps
  url: finops/race-result-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.raceresult.com/en-us/company/news
- group: company
  title: ''
  type: Website
  url: https://raceresult.com
- group: auth
  href: https://artifacts.apis.io/race-result/security/race-result-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/race-result-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/raceresult
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/race-result-ag
created: '2025-02-06'
description: The RACE RESULT REST interface allows retrieval of data from systems uploading to RACE RESULT servers, including RACE RESULT decoders that upload via TCP and Track Boxes, and supports remote control commands sent to decoders. Communication with the REST API requires API keys for the Customer ID being accessed.
finops:
- has_sources: false
  method: generated
  name: RACE RESULT Finops
  primary_unit: request
  service_category: API
  slug: race-result-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/race-result.png
layout: provider
modified: '2026-10-06'
name: RACE RESULT
nav: Providers
network: true
overview: 'RACE RESULT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Race Timing, Decoder, Sports, Hardware, and Race Results.


  RACE RESULT''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: RACE RESULT Plans Pricing
  plan_count: 3
  slug: race-result-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: RACE RESULT Rate Limits
  slug: race-result-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/race-result/race-result-2026-06-20T192512.png
security:
- kind: domain-security
  name: RACE RESULT Domain Security
  slug: race-result-domain-security
  summary_line: TLSv1.3 · DMARC
slug: race-result
tags:
- Race Timing
- Decoder
- Sports
- Hardware
- Race Results
website: https://raceresult.com
---
