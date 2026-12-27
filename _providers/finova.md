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
  href: https://artifacts.apis.io/finova/security/finova-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finova-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finova.in
- group: company
  title: ''
  type: About
  url: https://finova.in/about-us
- group: company
  title: ''
  type: Blog
  url: https://finova.in/blog
- group: operate
  title: ''
  type: Support
  url: https://finova.in/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finova.in/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finova.in/terms-and-condition
- group: commercial
  href: https://artifacts.apis.io/finova/terms/finova-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finova-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finova/privacy/finova-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finova-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finova/eligibility/finova-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finova-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/finova/data-license/finova-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finova-data-license.yml
created: '2026-07-17'
description: Finova Capital is a non-banking financial company (NBFC) licensed by the Reserve Bank of India, founded in 2015 by Mohit Sahney and Sunita Sahney and headquartered in Jaipur, Rajasthan. It provides secured lending to micro, small and medium enterprises (MSMEs) and self-employed customers across India, including MSME business loans, home loans, working capital and machinery loans, and personal loans, all secured against immovable property. Operating across 17 states through 450+ branches, Finova Capital is backed by investors including Peak XV Partners, Norwest Venture Partners, Faering Capital, Maj Invest, Sofina Ventures, Avataar Ventures and Madison India Capital. The company holds a Certificate of Registration issued by the RBI under Section 45-IA of the Reserve Bank of India Act, 1934. This is a financial-services provider with a public marketing and investor-relations website; it does not currently expose a public developer API surface.
image: https://finova.in/public/assets/front/images/fav.png
layout: provider
modified: '2026-07-19'
name: Finova Capital
nav: Providers
network: true
overview: 'Finova Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, NBFC, Lending, and MSME.


  Finova Capital''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 3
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
    artifact_dirs: 8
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
screenshot: https://apis.io/screenshots/finova/finova-2026-08-07T165316.png
security:
- kind: domain-security
  name: Finova Capital Domain Security
  slug: finova-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finova
tags:
- Company
- Financial Services
- NBFC
- Lending
- MSME
- Housing Finance
- India
- Fintech
website: https://finova.in
---
