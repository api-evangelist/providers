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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for retrieving uploaded timing data and sending remote control commands to RACE RESULT decoders and Track Boxes.
  name: RACE RESULT
  slug: race-result
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/race-result/hosts/race-result-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/race-result-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.raceresult.com/en-us/newshop/register
- group: company
  title: ''
  type: Newsroom
  url: https://www.raceresult.com/en-us/company/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.raceresult.com/en-us/support/index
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
description: RACE RESULT provides a comprehensive timing and scoring solution for sports events, offering hardware such as transponders and race numbers, as well as software for online registration, results processing, and live tracking. The REST API enables retrieval of uploaded timing data, remote control of decoders and track boxes, and integration with third‑party systems. Access requires API keys tied to a customer account, and the service supports multi‑language documentation and global deployment across more than 120 countries.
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


  RACE RESULT''s developer surface includes signup flow, getting-started guide, engineering blog, and 9 more developer resources.'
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
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.7
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
