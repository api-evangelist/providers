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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: NHL historical data and statistics
  name: NHL Records and Stats
  slug: nhl-records-and-stats
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/nhl-records-and-stats/security/nhl-records-and-stats-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nhl-records-and-stats-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nhl-records-and-stats/security/nhl-records-and-stats-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nhl-records-and-stats-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nhl-records-and-stats/security/nhl-records-and-stats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nhl-records-and-stats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gitlab.com/dword4/nhlapi
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: NHL historical data and statistics
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nhl-records-and-stats.png
layout: provider
modified: '2026-05-28'
name: NHL Records and Stats
nav: Providers
network: true
overview: NHL Records and Stats is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public APIs, Sports, Sports Data, and Hockey.
random_paper: 5
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 8.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.55
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nhl-records-and-stats/nhl-records-and-stats-2026-06-20T190310.png
security:
- kind: domain-security
  name: NHL Records and Stats Domain Security
  slug: nhl-records-and-stats-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NHL Records and Stats Vulnerability Disclosure
  slug: nhl-records-and-stats-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: NHL Records and Stats Trust Center
  slug: nhl-records-and-stats-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, GDPR, CSA STAR
slug: nhl-records-and-stats
tags:
- Public APIs
- Sports
- Sports Data
- Hockey
website: https://gitlab.com/dword4/nhlapi
---
