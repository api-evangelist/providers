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
  href: https://artifacts.apis.io/trinkerr/security/trinkerr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trinkerr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trinkerr.com
- group: build
  href: https://artifacts.apis.io/trinkerr/packages/trinkerr-packages.yml
  title: ''
  type: Packages
  url: packages/trinkerr-packages.yml
- group: agent
  href: https://artifacts.apis.io/trinkerr/llms/trinkerr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trinkerr-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trinkerr-dev
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/trinkerr
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@trinkerr
- group: other
  title: ''
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.trinkerr.app
created: '2026-07-17'
description: Trinkerr is a Bengaluru, India algorithmic and social trading platform founded in 2021 by Manvendra Singh and Gaurav Agarwal, backed by Accel and India Quotient. Its mobile app (com.trinkerr.app) automates trades with ready-made algos crafted by industry experts for stock market enthusiasts. As of 2026-07-21 the company website trinkerr.com resolves to a GoDaddy parked page, no api/docs/developer subdomains resolve, and no developer portal, API documentation, or public API surface could be found, though the Google Play listing, LinkedIn, and YouTube channel remain live. Trinkerr does not currently publish a public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trinkerr.png
layout: provider
modified: '2026-07-21'
name: Trinkerr
nav: Providers
network: true
overview: 'Trinkerr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Trading, Algorithmic Trading, and Fintech.


  Trinkerr''s developer surface includes YouTube channel and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.39
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trinkerr/trinkerr-2026-09-02T164237.png
security:
- kind: domain-security
  name: Trinkerr Domain Security
  slug: trinkerr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trinkerr
tags:
- Company
- Cloud Saas
- Trading
- Algorithmic Trading
- Fintech
- India
- Stock Market
website: https://www.trinkerr.com
---
