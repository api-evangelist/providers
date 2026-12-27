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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.transfercar.co.nz
- group: company
  title: ''
  type: About
  url: https://www.transfercar.co.nz/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.transfercar.co.nz/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transfercar.co.nz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transfercar.co.nz/privacy
- group: auth
  href: https://artifacts.apis.io/transfercar/security/transfercar-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/transfercar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transfercar/security/transfercar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transfercar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transfercar/security/transfercar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transfercar-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/transfercar/terms/transfercar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transfercar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transfercar/privacy/transfercar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transfercar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transfercar/eligibility/transfercar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transfercar-eligibility.yml
created: '2026-07-17'
description: Transfercar is a free vehicle relocation marketplace that connects rental car and motorhome companies who need vehicles moved between their depots with travelers willing to drive those vehicles one-way. Rental operators list relocation deals for cars and campervans that need to be repositioned, and drivers book them to travel between cities at little or no rental cost, often with extras such as free days, fuel allowances, or ferry contributions. The service operates across New Zealand, Australia, and the United States as a consumer-facing web booking platform rather than a developer API provider. Transfercar was surfaced as a portfolio company of 500 Global and added to the API Evangelist network; this profile has been enriched from its public web surface.
image: https://www.transfercar.co.za/website-template-OG.webp
layout: provider
modified: '2026-07-21'
name: Transfercar
nav: Providers
network: true
overview: 'Transfercar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Car Rental, Vehicle Relocation, and Motorhome.


  Transfercar''s developer surface includes support and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 12.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transfercar/transfercar-2026-09-02T164125.png
security:
- kind: domain-security
  name: Transfercar Domain Security
  slug: transfercar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Transfercar Vulnerability Disclosure
  slug: transfercar-vulnerability-disclosure
  summary_line: no policy recorded
slug: transfercar
tags:
- Company
- Travel
- Car Rental
- Vehicle Relocation
- Motorhome
- Campervan
- Marketplace
- Mobility
- New Zealand
- Australia
website: https://www.transfercar.co.nz
---
