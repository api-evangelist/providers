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
  href: https://artifacts.apis.io/numan/security/numan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.numan.com
- group: operate
  title: ''
  type: Support
  url: https://help.numan.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.numan.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.numan.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.numan.com/login
- group: commercial
  href: https://artifacts.apis.io/numan/terms/numan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/numan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/numan/privacy/numan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/numan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/numan/eligibility/numan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/numan-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/numan/data-license/numan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/numan-data-license.yml
created: '2026-07-17'
description: Numan (trading as Vir Health Limited) is a UK-based digital healthcare and telemedicine company offering convenient, clinician-led care direct to consumers. Its services span weight-loss programmes (including GLP-1 medications such as Mounjaro and Wegovy), men's health (erectile dysfunction, hair loss, testosterone), women's health (menopause support), at-home blood tests and diagnostics, supplements, and one-off doctor consultations, delivered through its website and iOS/Android app. Numan is regulated by the Care Quality Commission and operates a GPhC-licensed pharmacy. It is a portfolio company of Anthemis. As of this enrichment pass Numan publishes no public developer API, SDKs, MCP server, or partner integration surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/numan.png
layout: provider
modified: '2026-07-20'
name: Numan
nav: Providers
network: true
overview: 'Numan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Telehealth, Digital Health, and Men''s Health.


  Numan''s developer surface includes support and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/numan/numan-2026-08-07T185726.png
security:
- kind: domain-security
  name: Numan Domain Security
  slug: numan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: numan
tags:
- Company
- Health Tech
- Telehealth
- Digital Health
- Men's Health
- Weight Loss
- Diagnostics
- Pharmacy
- United Kingdom
website: https://www.numan.com
---
