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
api_count: 1
apis:
- description: Bank holidays in England and Wales, Scotland and Northern Ireland
  name: UK Bank Holidays
  slug: uk-bank-holidays
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gov.uk/government/publications/dematerialisation-market-action-taskforce/terms-of-reference-for-dematerialisation-market-action-taskforce-demat
- group: start
  title: ''
  type: SignUp
  url: https://www.gov.uk/guidance/registering-and-renewing-eu-domain-names-in-the-uk
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gov.uk/government/news/plans-announced-for-regional-growth-and-technology-centres
- group: company
  title: ''
  type: Newsroom
  url: https://www.gov.uk/world/mongolia/news
- group: auth
  href: https://artifacts.apis.io/uk-bank-holidays/security/uk-bank-holidays-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uk-bank-holidays-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uk-bank-holidays/security/uk-bank-holidays-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uk-bank-holidays-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gov.uk/bank-holidays.json
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Bank holidays in England and Wales, Scotland and Northern Ireland
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uk-bank-holidays.png
layout: provider
modified: '2026-05-28'
name: UK Bank Holidays
nav: Providers
network: true
overview: 'UK Bank Holidays is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Calendar and Public APIs.


  UK Bank Holidays'' developer surface includes signup flow, pricing, and 6 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 12.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 41.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uk-bank-holidays/uk-bank-holidays-2026-06-20T195958.png
security:
- kind: domain-security
  name: UK Bank Holidays Domain Security
  slug: uk-bank-holidays-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: UK Bank Holidays Vulnerability Disclosure
  slug: uk-bank-holidays-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: uk-bank-holidays
tags:
- Calendar
- Public APIs
website: https://www.gov.uk/bank-holidays.json
---
