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
  type: Blog
  url: https://www.aestheticpartners.com/press
- group: auth
  href: https://artifacts.apis.io/aestheticpartners/security/aestheticpartners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aestheticpartners-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aestheticpartners.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aestheticpartners.com/terms-of-service-2
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aestheticpartners.com/terms-of-service-2
- group: commercial
  href: https://artifacts.apis.io/aestheticpartners/terms/aestheticpartners-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aestheticpartners-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aestheticpartners/privacy/aestheticpartners-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aestheticpartners-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aestheticpartners/eligibility/aestheticpartners-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aestheticpartners-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aestheticpartners/data-license/aestheticpartners-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aestheticpartners-data-license.yml
created: '2026-07-17'
description: Aesthetic Partners is a clinical-aesthetics practice-management company that partners with physician-led medical aesthetics, cosmetic dermatology, and plastic surgery clinics to help them grow through expansion rather than consolidation. It provides partner practices with capital, marketing, HR, recruiting, IT, accounting, and legal support, plus professional development and new-clinic launch help. Incubated at Harvard and distinguished as female- and minority-owned, the company operates a network of practices across California, Florida, North Carolina, and Virginia, is headquartered in Miami, FL, and is backed by a strategic investment from Norwest Venture Partners. Aesthetic Partners is a non-technical healthcare-services business and does not currently publish a public API, developer portal, or technical documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aestheticpartners.png
layout: provider
modified: '2026-10-06'
name: Aestheticpartners
nav: Providers
network: true
overview: 'Aestheticpartners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Aesthetics, Healthcare, Dermatology, and Plastic Surgery.


  Aestheticpartners'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aestheticpartners/aestheticpartners-2026-07-25T181731.png
security:
- kind: domain-security
  name: Aestheticpartners Domain Security
  slug: aestheticpartners-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aestheticpartners
tags:
- Company
- Medical Aesthetics
- Healthcare
- Dermatology
- Plastic Surgery
- Practice Management
- Cosmetic
website: https://aestheticpartners.com
---
