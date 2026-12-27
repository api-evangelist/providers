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
  url: https://www.duetti.co/
- group: company
  title: ''
  type: About
  url: https://www.duetti.co/about-us
- group: other
  title: ''
  type: Services
  url: https://www.duetti.co/what-we-do
- group: start
  title: ''
  type: Login
  url: https://duo.duetti.co/login
- group: operate
  title: ''
  type: ContactUs
  url: https://www.duetti.co/request-a-meeting
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.duetti.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.duetti.co/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/duetti
- group: company
  title: ''
  type: Newsroom
  url: https://www.duetti.co/about-us/#newsroom
- group: other
  title: 2025 Music Economics Report
  type: Research
  url: https://www.duetti.co/2025-music-economics-report
- group: other
  title: Billboard Music Finance Index
  type: Research
  url: https://www.duetti.co/music-finance-index
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duetti
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/duetti.co/
- group: agent
  href: https://artifacts.apis.io/duetti/llms/duetti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duetti-llms.txt
- group: auth
  href: https://artifacts.apis.io/duetti/security/duetti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duetti-domain-security.yml
- group: other
  href: https://artifacts.apis.io/duetti/well-known/duetti-well-known.yml
  title: ''
  type: ContractDiscovery
  url: well-known/duetti-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/duetti/terms/duetti-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/duetti-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/duetti/privacy/duetti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/duetti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/duetti/eligibility/duetti-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/duetti-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/duetti/ai-preferences/duetti-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/duetti-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/duetti/data-license/duetti-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/duetti-data-license.yml
created: '2026-08-04'
description: Duetti is a New York-headquartered music finance and catalog services company founded in 2022 by Lior Tibon and Christopher Nolte that buys music rights directly from independent artists, songwriters and creators. Artists earning at least $2,000 a year from tracks at least six months old can sell masters, publishing shares or a percentage of their royalties for an upfront cash payment — no debt, interest or recoupment — while keeping whatever they do not sell. Alongside the catalog purchases Duetti provides distribution, royalty tracking and claiming, playlisting across a network of owned Spotify playlists, sync placement, paid advertising, influencer and UGC campaigns, and a commissioned remix program. The company has raised more than $435 million, works with 1,100+ music creators, and publishes the Music Economics Report and the Billboard Music Finance Index. Duetti operates artist-facing web applications (DUO onboarding, statements vault, sync portal) but publishes no public
  developer API, SDK, or machine-readable API contract as of this profile.
image: https://cdn.prod.website-files.com/67af989e5cd8af2a77713c77/67b3708eccafbbb17baea776_Logo%20Lockup%20with%20Symbol%20-%20Black%201.svg
layout: provider
modified: '2026-08-04'
name: Duetti
nav: Providers
network: true
overview: Duetti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Music Rights, Royalties, and Catalog Acquisition.
random_paper: 15
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duetti/duetti-2026-08-07T164537.png
security:
- kind: domain-security
  name: Duetti Domain Security
  slug: duetti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: duetti
tags:
- Company
- Music
- Music Rights
- Royalties
- Catalog Acquisition
- Music Finance
- Publishing
- Distribution
- Creator Economy
- Entertainment
website: https://www.duetti.co/
---
