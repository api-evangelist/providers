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
api_count: 1
apis:
- description: 'Real UK MOT failure data for AI agents and developers: what actually goes wrong on a given car at a given mileage. No auth, CORS-open.'
  name: whatbreaks MOT data API
  slug: whatbreaks-mot-data-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/whatbreaks-uk/llms/whatbreaks-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whatbreaks-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/whatbreaks-uk/hosts/whatbreaks-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatbreaks-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/whatbreaks-uk/vendors/whatbreaks-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whatbreaks-uk-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/physics-star-cat
- group: company
  title: ''
  type: Blog
  url: https://whatbreaks.uk/blog
- group: auth
  href: https://artifacts.apis.io/whatbreaks-uk/security/whatbreaks-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatbreaks-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatbreaks.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://whatbreaks.uk/about
- group: docs
  title: ''
  type: APIReference
  url: https://whatbreaks.uk/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whatbreaks.uk/privacy
created: '2026-11-28'
description: whatbreaks provides a used‑car risk analysis service for the UK market. It leverages Monte Carlo simulations on real MOT failure data from the DVSA to estimate repair costs and reliability for specific makes, models, mileage and price. Users can run a free analysis to receive cost projections and a buy/avoid verdict, helping them make informed purchasing decisions. The platform is run by an independent operator and offers its data and methodology openly via a public API.
image: https://whatbreaks.uk/og-image.png
layout: provider
modified: '2026-11-28'
name: whatbreaks
nav: Providers
network: true
overview: 'whatbreaks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Used Cars, MonteCarlo, Reliability, Data Analytics, and United Kingdom.


  whatbreaks'' developer surface includes engineering blog, documentation, API reference, and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: whatbreaks Domain Security
  slug: whatbreaks-uk-domain-security
  summary_line: TLSv1.3
slug: whatbreaks-uk
tags:
- Used Cars
- MonteCarlo
- Reliability
- Data Analytics
- United Kingdom
website: https://whatbreaks.uk/
---
