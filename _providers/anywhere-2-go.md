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
  href: https://artifacts.apis.io/anywhere-2-go/security/anywhere-2-go-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anywhere-2-go-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://claimdi.com
- group: company
  title: ''
  type: Blog
  url: https://claimdi.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://claimdi.com/policy/TH/ClaimdiPrivacyPolicy.html
- group: other
  href: https://artifacts.apis.io/anywhere-2-go/privacy/anywhere-2-go-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anywhere-2-go-privacy-policy.yml
created: '2026-07-17'
description: Anywhere 2 Go Co., Ltd. is a Bangkok, Thailand insurtech company and the maker of Claim Di, a mobile application ecosystem that streamlines motor insurance claims and vehicle inspection between drivers, independent surveyors, and insurance companies. Its flagship "Shake and Go" (K4K) feature lets two Claim Di users resolve minor accidents on the spot, while Emergency Alert, self-service Car Inspection, photo-based Non-Accident Claims, and the Claim Di Bike surveyor-dispatch program cut claim processing time and help insurers reduce fraud. The company is a 500 Global portfolio company. Claim Di is a consumer/B2B mobile product (iOS and Android); no public developer API or documentation surface was found during enrichment.
image: https://claimdi.com/includes/images/favicon.png
layout: provider
modified: '2026-07-17'
name: Anywhere 2 Go
nav: Providers
network: true
overview: 'Anywhere 2 Go is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Claims, and Automotive.


  Anywhere 2 Go''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 16.6
      score: 4.3
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.0
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anywhere-2-go/anywhere-2-go-2026-07-25T200517.png
security:
- kind: domain-security
  name: Anywhere 2 Go Domain Security
  slug: anywhere-2-go-domain-security
  summary_line: TLSv1.3
slug: anywhere-2-go
tags:
- Company
- Insurance
- Insurtech
- Claims
- Automotive
- Mobile
- Thailand
website: https://claimdi.com
---
