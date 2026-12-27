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
  href: https://artifacts.apis.io/42-floors/security/42-floors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/42-floors-domain-security.yml
- group: other
  title: Knotel
  type: ParentCompany
  url: https://apis.io/providers/knotel/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/42floors/mls-gem/issues
- group: company
  title: ''
  type: Website
  url: https://42floors.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/42floors
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/42floors/mls-gem
- group: build
  href: https://artifacts.apis.io/42-floors/packages/42-floors-packages.yml
  title: ''
  type: Packages
  url: packages/42-floors-packages.yml
- group: build
  href: https://artifacts.apis.io/42-floors/packages/42-floors-packages.yml
  title: ''
  type: SDKs
  url: packages/42-floors-packages.yml
created: '2026-07-17'
description: 42Floors was a Y Combinator- and 500 Global-backed commercial real estate search platform founded in 2011 by Jason Freedman to make it easy to discover and lease office, coworking, retail, industrial, and warehouse space across top U.S. markets. It aggregated a large listings database (the "42Floors MLS") that brokers and tenants searched online. The company was acquired by Knotel in 2018, and the 42floors.com domain and listings service were later taken over by Yardi, which folded them into CommercialCafe — 42floors.com now redirects there. The only surviving developer surface is the first-party `mls` RubyGem, a client for the (now-decommissioned) 42Floors MLS API at mls.42floors.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/42-floors.png
layout: provider
modified: '2026-07-17'
name: 42 Floors
nav: Providers
network: true
overview: 42 Floors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Real Estate, PropTech, Real Estate Listings, and Office Space.
random_paper: 8
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.58
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/42-floors/42-floors-2026-10-11T134425.png
security:
- kind: domain-security
  name: 42 Floors Domain Security
  slug: 42-floors-domain-security
  summary_line: TLSv1.3
slug: 42-floors
tags:
- Company
- Commercial Real Estate
- PropTech
- Real Estate Listings
- Office Space
- MLS
- Acquired
website: https://42floors.com
---
