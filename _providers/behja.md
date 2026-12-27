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
  href: https://artifacts.apis.io/behja/security/behja-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/behja-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://behja.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://behja.co/ar/privacy-policy
- group: other
  href: https://artifacts.apis.io/behja/privacy/behja-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/behja-privacy-policy.yml
created: '2026-07-17'
description: Behja (Behja Holdings Limited Inc) is a licensed real estate platform in Saudi Arabia (License 120022677) that offers flexible rental-to-own housing. Its model lets residents select a property, apply, sign a three-year lease, and then buy with a full year's rent credited back toward the purchase. The integrated platform handles leases, purchases, and utility payments in one place. Behja is a portfolio company of 500 Global and was added to the API Evangelist network as a company profile; it does not currently publish a public developer program, API, SDKs, or technical documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/behja.png
layout: provider
modified: '2026-07-18'
name: Behja
nav: Providers
network: true
overview: Behja is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Rent-to-Own, and Housing.
random_paper: 26
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.17
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/behja/behja-2026-07-25T202657.png
security:
- kind: domain-security
  name: Behja Domain Security
  slug: behja-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: behja
tags:
- Company
- Real Estate
- PropTech
- Rent-to-Own
- Housing
- Saudi Arabia
- Fintech
website: https://behja.co
---
