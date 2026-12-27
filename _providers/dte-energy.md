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
  href: https://artifacts.apis.io/dte-energy/security/dte-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dte-energy-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dteenergy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dte-energy
- group: company
  title: ''
  type: Website
  url: https://www.dteenergy.com
description: DTE Energy is a Detroit-based diversified energy company involved in the development and management of energy-related businesses and services nationwide, with utility operations in Michigan.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dte-energy.png
layout: provider
modified: '2026-04-28'
name: DTE Energy
nav: Providers
network: true
overview: DTE Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500.
press:
- date: ''
  title: DTE Energy intends to pause future electric rate requests ...
  url: https://www.prnewswire.com/news-releases/dte-energy-intends-to-pause-future-electric-rate-requests-following-upcoming-filing-as-data-centers-come-online-302752078.html
- date: ''
  title: Google, DTE deal hints at new power framework
  url: https://www.argusmedia.com/en/news-and-insights/latest-market-news/2803538-google-dte-deal-hints-at-new-power-framework
- date: ''
  title: ARTIFICALINTELLIGENCE
  url: https://www.energy.gov/sites/default/files/2024-01/18-08-2020_doe-voe-artificial-intelligence-report-2_0.pdf
- date: ''
  title: 🔗 https://l.mlive.com/zrnohb DTE Energy wants Michigan ...
  url: https://www.facebook.com/annarbornews/posts/-httpslmlivecomzrnohb-dte-energy-wants-michigan-regulators-to-rush-approval-of-a/1398039142332110/
- date: ''
  title: DTE Energy powers OpenAI Stargate with 1.4 GW data ...
  url: https://www.linkedin.com/posts/bill-chiu-b1aba93_expanding-stargate-to-michigan-activity-7392582899608215552-POq5
random_paper: 12
score:
  band: minimal
  composite: 1.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 25.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 1.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DTE Energy Domain Security
  slug: dte-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dte-energy
tags:
- Fortune 500
website: https://www.dteenergy.com
---
