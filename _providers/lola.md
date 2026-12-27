---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://lola.com/press
- group: other
  title: Capital One
  type: ParentCompany
  url: https://apis.io/providers/capital-one/
- group: company
  title: ''
  type: Website
  url: https://lola.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lola.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lola.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://lola.com/contact
- group: start
  title: ''
  type: Login
  url: https://preview.lola.com
- group: auth
  href: https://artifacts.apis.io/lola/security/lola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lola-domain-security.yml
created: '2026-07-17'
description: Lola is a consumer travel booking platform at lola.com that lets travelers discover, compare, and book flights, hotels, and trips in one place, built around insider access to the world's leading travel brands, competitive rates, and a simple "just ask" booking experience. The lola.com domain was previously the Boston-based corporate travel and expense-management startup founded by Kayak veterans Paul English and Bill O'Donnell (backed by Accel and GV, more than $80M raised) which wound down operations in 2021 with its technology acquired by Capital One; the domain now hosts this new consumer travel product. No public API or developer program is currently published — this profile captures the provider's public web and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lola.png
layout: provider
modified: '2026-10-06'
name: Lola
nav: Providers
network: true
overview: 'Lola is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Booking, and Trip Planning.


  Lola''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lola/lola-2026-07-25T225506.png
security:
- kind: domain-security
  name: Lola Domain Security
  slug: lola-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lola
tags:
- Company
- Consumer
- Travel
- Booking
- Trip Planning
- Flights
- Hotels
- Travel Aggregator
website: https://lola.com
---
