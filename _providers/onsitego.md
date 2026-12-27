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
  url: https://www.onsitego.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onsitego.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onsitego.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://onsitego.com/write-to-us
- group: auth
  href: https://artifacts.apis.io/onsitego/security/onsitego-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onsitego-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/onsitego/terms/onsitego-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onsitego-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onsitego/privacy/onsitego-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onsitego-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onsitego/eligibility/onsitego-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onsitego-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onsitego/ai-preferences/onsitego-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onsitego-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onsitego/data-license/onsitego-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onsitego-data-license.yml
created: '2026-07-17'
description: Onsitego is a Mumbai-based Indian consumer device-protection company that sells extended warranty, accidental and liquid damage protection, and repair and maintenance (AMC) plans for consumer electronics and home appliances including mobile phones, laptops, televisions, refrigerators, washing machines and air conditioners. Sold at point of sale through 10,000+ retail stores and serviced via 3,300+ service centers, the company reports 2.5+ crore (25M+) customers and lets buyers activate coverage, manage devices and plans, and request service online. Onsitego is a portfolio company of Accel. No public developer API, documentation, or programmatic surface was found during enrichment; this profile captures the company identity and probed domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onsitego.png
layout: provider
modified: '2026-07-20'
name: Onsitego
nav: Providers
network: true
overview: 'Onsitego is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Consumer Electronics, Device Protection, and Extended Warranty.


  Onsitego''s developer surface includes support and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onsitego/onsitego-2026-08-07T190414.png
security:
- kind: domain-security
  name: Onsitego Domain Security
  slug: onsitego-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onsitego
tags:
- Company
- Consumer
- Consumer Electronics
- Device Protection
- Extended Warranty
- Insurance
- Repair Services
- India
website: https://www.onsitego.com
---
