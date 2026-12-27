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
  url: https://ofbusiness.com
- group: company
  title: ''
  type: Blog
  url: https://ofbusiness.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ofbusiness.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://ofbusiness.com/about/contact
- group: auth
  href: https://artifacts.apis.io/ofbusiness/security/ofbusiness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ofbusiness-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ofbusiness/terms/ofbusiness-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ofbusiness-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ofbusiness/eligibility/ofbusiness-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ofbusiness-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ofbusiness/data-license/ofbusiness-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ofbusiness-data-license.yml
created: '2026-07-17'
description: OfBusiness is one of India's largest B2B raw-materials procurement and credit platforms, serving more than two million SMEs and corporates. It operates as an aggregator, manufacturer, and importer/exporter across supply chains including steel, aluminium, chemicals, polymers, and agriculture, pairing live commodity pricing, quotations, and order tracking with working-capital credit through its NBFC arm Oxyzo. Related brands include BidAssist (government tender and procurement intelligence), SMEAssist, and Ved AI. The company is backed by Norwest Venture Partners and the SoftBank Vision Fund. OfBusiness reaches customers primarily through its website and iOS/Android mobile apps; no public developer API or API documentation was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ofbusiness.png
layout: provider
modified: '2026-07-20'
name: Ofbusiness
nav: Providers
network: true
overview: 'Ofbusiness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Procurement, Commerce, and Fintech.


  Ofbusiness'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ofbusiness/ofbusiness-2026-08-07T190011.png
security:
- kind: domain-security
  name: Ofbusiness Domain Security
  slug: ofbusiness-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ofbusiness
tags:
- Company
- B2B
- Procurement
- Commerce
- Fintech
- Lending
- Supply Chain
- India
website: https://ofbusiness.com
---
