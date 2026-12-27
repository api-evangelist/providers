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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/prypco/security/prypco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prypco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prypco.com
- group: company
  title: ''
  type: Blog
  url: https://prypco.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://prypco.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prypco.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prypco.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/prypco/terms/prypco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prypco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prypco/privacy/prypco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prypco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prypco/eligibility/prypco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prypco-eligibility.yml
created: '2026-07-17'
description: PRYPCO is a Dubai-based PropTech platform building an integrated real estate ecosystem for the United Arab Emirates. Its products include Blocks (fractional property investment starting from AED 500), Mint (blockchain-based tokenized real estate buying, selling, and trading, run in partnership with the Dubai Land Department), Mortgage (instant pre-approval and mortgage comparison), Golden Visa application assistance, a general property buy/sell/rent management service, and One (an agent platform with listing and commission tooling). PRYPCO Real Estate LLC is registered in Dubai, UAE. The company operates a consumer web and mobile product surface and publishes no public developer API; this profile is a company identity record in the API Evangelist network, surfaced as a portfolio company of General Catalyst and awaiting any future developer/API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prypco.png
layout: provider
modified: '2026-07-20'
name: Prypco
nav: Providers
network: true
overview: 'Prypco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Real Estate, Tokenization, and Fractional Investment.


  Prypco''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/prypco/prypco-2026-10-11T112921.png
security:
- kind: domain-security
  name: Prypco Domain Security
  slug: prypco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prypco
tags:
- Company
- PropTech
- Real Estate
- Tokenization
- Fractional Investment
- Blockchain
- Mortgage
- Dubai
- United Arab Emirates
website: https://prypco.com
---
