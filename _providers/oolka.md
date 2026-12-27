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
  href: https://artifacts.apis.io/oolka/security/oolka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oolka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oolka.in/
- group: company
  title: ''
  type: Blog
  url: https://oolka.in/blog
- group: operate
  title: ''
  type: Support
  url: https://oolka.in/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oolka.in/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oolka.in/app-privacy-policy
- group: commercial
  href: https://artifacts.apis.io/oolka/terms/oolka-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oolka-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oolka/privacy/oolka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oolka-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oolka/eligibility/oolka-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oolka-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oolka/data-license/oolka-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oolka-data-license.yml
created: '2026-07-17'
description: Oolka is a Bangalore-based consumer fintech that helps people in India check, monitor, and improve their credit scores. Its mobile app provides free bureau-integrated credit-score checks (Experian), a Credit Builder for users with no prior credit history, EMI and bill payments with cashback via Bharat Bill Pay (the RBI-NPCI initiative), AI-guided insights on credit utilization and payment timing, and assistance disputing incorrect credit-report entries. Oolka operates as a co-branded financial-product partner working with banks and financial institutions. It is a consumer-facing mobile application and does not currently publish a public developer API or SDK surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oolka.png
layout: provider
modified: '2026-07-20'
name: Oolka
nav: Providers
network: true
overview: 'Oolka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit Score, Credit Building, and Consumer Finance.


  Oolka''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oolka/oolka-2026-08-07T190440.png
security:
- kind: domain-security
  name: Oolka Domain Security
  slug: oolka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oolka
tags:
- Company
- Fintech
- Credit Score
- Credit Building
- Consumer Finance
- Personal Finance
- India
website: https://oolka.in/
---
