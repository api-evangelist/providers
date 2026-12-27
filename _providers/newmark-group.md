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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/newmark-group/security/newmark-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/newmark-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/newmark-group/security/newmark-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newmark-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nmrk.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.nmrk.com
- group: other
  title: ''
  type: Insights
  url: https://www.nmrk.com/insights
- group: company
  title: ''
  type: News
  url: https://www.nmrk.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/newmark-knight-frank
- group: other
  title: ''
  type: X
  url: https://x.com/newmark
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/NewmarkKF
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Newmark_Group
created: '2026-05-23'
description: 'Newmark Group, Inc. (NASDAQ: NMRK) is a global commercial real estate advisory and services firm headquartered in New York City. Founded in 1929 and acquired by BGC Partners in October 2011, Newmark provides capital markets, leasing, valuation & advisory, global corporate services (GCS), property management, industrial and logistics, multifamily, and retail services. The firm expanded its international footprint with the 2023 acquisition of UK-based Gerald Eve and its multifamily platform via Open Realty Advisors. Newmark publishes recurring industry research under the MarketBeat / market-report brand but does not operate a public developer program or expose machine-readable APIs.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newmark-group.png
layout: provider
modified: '2026-05-23'
name: Newmark Group
nav: Providers
network: true
overview: 'Newmark Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Real Estate, Capital Markets, Leasing, Valuation, and Property Management.


  Newmark Group''s developer surface includes product news, YouTube channel, and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 6.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.68
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newmark-group/newmark-group-2026-10-11T192212.png
security:
- kind: domain-security
  name: Newmark Group Domain Security
  slug: newmark-group-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Newmark Group Vulnerability Disclosure
  slug: newmark-group-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: newmark-group
tags:
- Commercial Real Estate
- Capital Markets
- Leasing
- Valuation
- Property Management
- Global Corporate Services
- Industrial
- Multifamily
- Public Company
website: https://www.nmrk.com
---
