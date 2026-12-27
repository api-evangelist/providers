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
  url: https://www.on.com/en-us/blog/
- group: company
  title: ''
  type: Website
  url: https://www.on.com
- group: company
  title: ''
  type: About
  url: https://www.on.com/en-us/explore/about-on
- group: operate
  title: ''
  type: Support
  url: https://www.on.com/en-us/support
- group: company
  title: ''
  type: Blog
  url: https://press.on-running.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.on.com/en-us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.on.com/en-us/privacy-policy
- group: auth
  href: https://artifacts.apis.io/on/security/on-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/on-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/on/terms/on-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/on-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/on/privacy/on-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/on-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/on/eligibility/on-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/on-eligibility.yml
created: '2026-07-17'
description: On (On Holding AG) is a Swiss performance sportswear company founded in 2010, known for its CloudTec running shoes and athletic apparel. It designs and sells premium running footwear, clothing, and accessories worldwide through on.com and retail partners, and is publicly traded on the NYSE (ONON). On was surfaced as a portfolio company of Bond Capital. On does not publish a public developer API; this profile captures the company identity and its domain-security posture within the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/on.png
layout: provider
modified: '2026-10-06'
name: 'On'
nav: Providers
network: true
overview: 'On is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Footwear, Running, and Apparel.


  On''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/on/on-2026-08-07T190209.png
security:
- kind: domain-security
  name: On Domain Security
  slug: on-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: 'on'
tags:
- Company
- Consumer
- Footwear
- Running
- Apparel
- Athletic
- Sportswear
- Retail
website: https://www.on.com
---
