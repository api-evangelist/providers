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
  url: https://www.pfchangs.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pfchangs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pfchangs.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.pfchangs.com/contact-us
- group: auth
  href: https://artifacts.apis.io/pf-changs/security/pf-changs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pf-changs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pf-changs/terms/pf-changs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pf-changs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pf-changs/privacy/pf-changs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pf-changs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pf-changs/eligibility/pf-changs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pf-changs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pf-changs/data-license/pf-changs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pf-changs-data-license.yml
created: '2026-07-17'
description: 'P.F. Chang''s is an American casual-dining restaurant chain specializing in Asian-inspired cuisine, operating restaurants and a Home Menu retail line. It was surfaced as a portfolio company of trinity-ventures and added to the API Evangelist network for enrichment. The enrichment pipeline found no public developer API surface: no developer portal, documentation, OpenAPI, or well-known discovery endpoints are published. The only live host, api.pfchangs.com, returns a default Azure Function App page (an internal app backend, not a public API). This profile captures the company''s public web and domain-security posture only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pf-changs.png
layout: provider
modified: '2026-07-20'
name: P.F. Chang's
nav: Providers
network: true
overview: 'P.F. Chang''s is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Restaurant, Dining, and Food.


  P.F. Chang''s'' developer surface includes support and 8 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/pf-changs/pf-changs-2026-09-02T151125.png
security:
- kind: domain-security
  name: P.F. Chang's Domain Security
  slug: pf-changs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pf-changs
tags:
- Company
- Consumer
- Restaurant
- Dining
- Food
- Hospitality
website: https://www.pfchangs.com
---
