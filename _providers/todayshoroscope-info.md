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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides horoscope and zodiac calculator data as described on the website. No public machine‑readable API contract was found.
  name: Today's Horoscope API
  slug: todays-horoscope-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/todayshoroscope-info/llms/todayshoroscope-info-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/todayshoroscope-info-llms.txt
- group: agent
  href: https://artifacts.apis.io/todayshoroscope-info/well-known/todayshoroscope-info-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/todayshoroscope-info-well-known.yml
- group: other
  href: https://artifacts.apis.io/todayshoroscope-info/hosts/todayshoroscope-info-hosts.yml
  title: ''
  type: Hosts
  url: hosts/todayshoroscope-info-hosts.yml
- group: other
  href: https://artifacts.apis.io/todayshoroscope-info/vendors/todayshoroscope-info-vendors.yml
  title: ''
  type: Vendors
  url: vendors/todayshoroscope-info-vendors.yml
- group: auth
  href: https://artifacts.apis.io/todayshoroscope-info/security/todayshoroscope-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/todayshoroscope-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://todayshoroscope.info/
- group: operate
  title: ''
  type: Contact
  url: https://todayshoroscope.info/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://todayshoroscope.info/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://todayshoroscope.info/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite probing known endpoints and documentation pages.
  evidence:
  - status: 404
    url: https://todayshoroscope.info/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Today's Horoscope provides daily horoscope readings and a suite of zodiac calculators across multiple traditions, including Western, Vedic, Chinese, Mayan, Celtic, Akan, and Tibetan systems. Users can access personalized sign, moon, rising, and compatibility calculators, as well as daily challenges and games. The site offers extensive content on zodiac signs, astrology compatibility, and related cultural astrology tools, serving enthusiasts seeking daily guidance and deeper astrological insights.
layout: provider
modified: '2026-11-26'
name: Today's Horoscope
nav: Providers
network: true
overview: Today's Horoscope is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Horoscope, Astrology, Zodiac Calculators, Compatibility, and Birthstones.
random_paper: 31
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Today's Horoscope Domain Security
  slug: todayshoroscope-info-domain-security
  summary_line: TLSv1.3 · HSTS
slug: todayshoroscope-info
tags:
- Horoscope
- Astrology
- Zodiac Calculators
- Compatibility
- Birthstones
- Gemstones
website: https://todayshoroscope.info/
---
