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
- group: auth
  href: https://artifacts.apis.io/the-pill-club/security/the-pill-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-pill-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nurx.com/
- group: other
  title: ''
  type: X-LegacyDomain
  url: https://thepillclub.com/
created: '2026-07-17'
description: 'The Pill Club was a US direct-to-consumer telehealth and pharmacy service for birth control and reproductive health, delivering prescription contraception and sexual-health products by mail. The brand has been consolidated into Nurx (a Thirty Madison company): its domain thepillclub.com now 301-redirects to nurx.com. It was surfaced as a portfolio company of GV and added to the API Evangelist network for enrichment. No public developer, API, or documentation surface was found for either the legacy brand or its Nurx successor; this is a consumer healthcare service with no external API program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-pill-club.png
layout: provider
modified: '2026-07-21'
name: The Pill Club
nav: Providers
network: true
overview: The Pill Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Healthcare, Telehealth, and Women's Health.
random_paper: 26
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
  coverage:
    artifact_dirs: 4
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-pill-club/the-pill-club-2026-09-02T163407.png
security:
- kind: domain-security
  name: The Pill Club Domain Security
  slug: the-pill-club-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-pill-club
tags:
- Company
- Consumer
- Healthcare
- Telehealth
- Women's Health
- Birth Control
- Pharmacy
- Acquired
website: https://www.nurx.com/
---
