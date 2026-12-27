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
- description: Open data of the city Umeå in northen Sweden
  name: Umeå Open Data
  slug: umeå-open-data
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opendata.umea.se/terms/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opendata.umea.se/terms/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/ume-open-data/security/ume-open-data-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ume-open-data-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ume-open-data/security/ume-open-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ume-open-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opendata.umea.se/api/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Open data of the city Umeå in northen Sweden
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ume-open-data.png
layout: provider
modified: '2026-05-28'
name: Umeå Open Data
nav: Providers
network: true
overview: Umeå Open Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, Public APIs, and Sweden.
random_paper: 21
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 13.3
      score: 23.0
      weight: 0.15
    base: 10.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.88
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ume-open-data/ume-open-data-2026-06-20T200014.png
security:
- kind: domain-security
  name: Umeå Open Data Domain Security
  slug: ume-open-data-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Umeå Open Data Vulnerability Disclosure
  slug: ume-open-data-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ume-open-data
tags:
- Open Data
- Public APIs
- Sweden
website: https://opendata.umea.se/api/
---
