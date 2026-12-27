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
- group: other
  href: https://artifacts.apis.io/consolidated-edison/hosts/consolidated-edison-hosts.yml
  title: ''
  type: Hosts
  url: hosts/consolidated-edison-hosts.yml
- group: auth
  href: https://artifacts.apis.io/consolidated-edison/security/consolidated-edison-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consolidated-edison-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.conedison.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.conedison.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/con-edison
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Con-Edison
- group: other
  title: ''
  type: Subsidiary
  url: https://www.coned.com
- group: other
  title: ''
  type: Subsidiary
  url: https://www.oru.com
created: '2026-03-21'
description: 'Consolidated Edison, Inc. (NYSE: ED) is a Fortune 500 utility holding company headquartered in New York City. It publishes no APIs of its own; it operates through its regulated subsidiaries, principally Consolidated Edison Company of New York (CECONY), which serves electric, gas and steam customers in New York City and Westchester County, and Orange and Rockland Utilities (O&R), along with Con Edison Transmission. The developer surface - Green Button Connect My Data (Share My Data) and Green Button Download My Data, both served from coned.com - belongs to CECONY and is profiled under the con-edison provider. This profile covers the holding company only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/consolidated-edison.png
layout: provider
modified: '2026-10-13'
name: Consolidated Edison
nav: Providers
network: true
overview: Consolidated Edison is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Fortune 500, Holding Company, New York, and Utility.
press:
- date: ''
  title: 'Document 2 - file: ed-20251231xexx991.htm'
  url: https://www.sec.gov/Archives/edgar/data/1047862/000104786226000028/ed-20251231xexx991.htm
- date: ''
  title: CON EDISON REPORTS 2026 FIRST QUARTER EARNINGS
  url: https://www.prnewswire.com/news-releases/con-edison-reports-2026-first-quarter-earnings-302766258.html
- date: ''
  title: CON EDISON REPORTS 2026 FIRST QUARTER EARNINGS
  url: https://investor.conedison.com/news-releases/news-release-details/con-edison-reports-2026-first-quarter-earnings
- date: ''
  title: Con Edison Selects C3.ai for Big Data and Predictive ...
  url: https://c3.ai/utility-selects-c3-iot-big-data-predictive-analytics-platform-applications/
- date: ''
  title: Con Edison posts higher 2025 earnings, sets 2026 EPS view
  url: https://www.stocktitan.net/sec-filings/ED/8-k-consolidated-edison-inc-reports-material-event-0907b1b03c4d.html
random_paper: 0
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.88
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/consolidated-edison/consolidated-edison-2026-07-25T210311.png
security:
- kind: domain-security
  name: Consolidated Edison Domain Security
  slug: consolidated-edison-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: consolidated-edison
tags:
- Energy
- Fortune 500
- Holding Company
- New York
- Utility
website: https://www.conedison.com/
---
