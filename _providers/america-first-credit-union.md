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
  url: https://www.americafirst.com/content/afcu/us/en/about/news
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.americafirst.com/trust
- group: auth
  href: https://artifacts.apis.io/america-first-credit-union/security/america-first-credit-union-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/america-first-credit-union-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.americafirst.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.americafirst.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.americafirst.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.americafirst.com/about/help/legal-disclosures-and-documents.html
- group: operate
  title: ''
  type: Support
  url: https://www.americafirst.com/about/help/support.html
- group: commercial
  href: https://artifacts.apis.io/america-first-credit-union/terms/america-first-credit-union-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/america-first-credit-union-terms-of-service.yml
created: '2026-07-23'
description: America First Credit Union is a federally chartered, NCUA-insured credit union headquartered in Riverdale, Utah, founded in 1939. With roughly $19 billion in assets, more than one million members, and about 124 branches across seven western states (Utah, Idaho, Oregon, New Mexico, Arizona, Nevada, and California), it is one of the largest credit unions in the United States. Like the vast majority of US credit unions, America First operates no public first-party developer portal and publishes no downloadable OpenAPI/Swagger specifications. It provides no self-serve, publicly documented API surface; consumer-permissioned account data access is handled through third-party data aggregators and its core banking provider rather than a direct first-party API. No public FDX participation or CFPB Section 1033 data-access posture is documented on its public website as of this bootstrap. This record is an honest identity profile with no fabricated API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: America First Credit Union
nav: Providers
network: true
overview: 'America First Credit Union is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Credit Union, and Consumer Banking.


  America First Credit Union''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.4
      score: 17.9
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/america-first-credit-union/america-first-credit-union-2026-07-25T200050.png
security:
- kind: domain-security
  name: America First Credit Union Domain Security
  slug: america-first-credit-union-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: america-first-credit-union
tags:
- Financial Services
- Banking
- United States
- Credit Union
- Consumer Banking
- Open Finance
website: https://www.americafirst.com
---
