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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/latitud/security/latitud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latitud-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/latitud/llms/latitud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latitud-llms.txt
- group: company
  title: ''
  type: Website
  url: https://latitud.com/
- group: start
  title: ''
  type: SignUp
  url: https://apply.latitud.com/r/gDzAAd
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/latitud
- group: other
  title: ''
  type: Portfolio
  url: https://latitud.com/portfolio
- group: other
  title: ''
  type: Fellowship
  url: https://latitud.com/fellowship
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/latitudlatam/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/latitudlatam
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/latitudlatam/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/latitudlatam
- group: other
  title: ''
  type: Podcast
  url: https://open.spotify.com/show/0dnDFI8sk9veyQ3yJwr2cm
created: '2026-07-17'
description: Latitud is an early-stage venture capital firm and founder platform that writes first checks for Latin American founders, positioning itself as a bridge between the LatAm startup ecosystem and Silicon Valley. Its flagship program is the Latitud Fellowship, an eight-week remote program for pre-founders, dealmakers and technical builders that ends with a week-long roadshow in San Francisco, and which invests a $62,500 ideation check on a SAFE for a 2.5 percent stake in a cohort of eight fellows. Latitud also runs a portfolio support practice, a mentor network drawn from companies such as Mercado Libre, Vercel, Auth0 and Cornershop, and a Spanish- and Portuguese-language media surface including a podcast and community channels. Latitud publishes no public API, developer portal, SDKs or machine-readable specifications; its public surface is a three-page marketing site (home, fellowship, portfolio) plus an application form, so this profile is an identity and web-properties record
  rather than an API profile.
image: https://framerusercontent.com/images/TQRRlxytU5PnXrijy4dN2hYGYw.png
layout: provider
modified: '2026-07-19'
name: Latitud
nav: Providers
network: true
overview: 'Latitud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Startups, Latin America, and Accelerator.


  Latitud''s developer surface includes signup flow, YouTube channel, and 10 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 6.3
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
screenshot: https://apis.io/screenshots/latitud/latitud-2026-10-11T190507.png
security:
- kind: domain-security
  name: Latitud Domain Security
  slug: latitud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: latitud
tags:
- Company
- Venture Capital
- Startups
- Latin America
- Accelerator
- Fellowship
- Early Stage
- Investment
website: https://latitud.com/
---
