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
  href: https://artifacts.apis.io/anthem-music/hosts/anthem-music-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anthem-music-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://anthem.music/
- group: company
  title: ''
  type: About
  url: https://anthem.music/about/
- group: company
  title: ''
  type: Newsroom
  url: https://anthem.music/news/
- group: operate
  title: ''
  type: Contact
  url: https://anthem.music/contact/
- group: company
  title: ''
  type: Careers
  url: https://anthem.music/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anthem.music/privacy-policy/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCVn_y0Xq3ZwPyLjFYfT2NEw
- group: auth
  href: https://artifacts.apis.io/anthem-music/security/anthem-music-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anthem-music-domain-security.yml
coverage:
  checked: '2026-12-09'
  detail: anthem.music is a WordPress marketing site for a Toronto music publisher and label; its only machine-readable surfaces are the stock WordPress /wp-json/ CMS endpoint and a third-party DISCO catalog portal, api/developer/docs subdomains do not resolve, and no developer docs, contract or llms.txt are published.
  evidence:
  - status: 200
    url: https://anthem.music/
  - status: 200
    url: https://anthem.music/licensing/
  - status: 404
    url: https://anthem.music/llms.txt
  - status: 200
    url: https://anthem.music/wp-json/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Anthem Entertainment L.P. (Anthem) is an independent music company headquartered in Toronto, with operations in Nashville, New York, Los Angeles and London. It is home to Anthem Music Publishing and Anthem Records, and its subsidiary Compact Media manages film and television audio-visual secondary rights. Anthem supports songwriters and artists and licenses its song and master catalog for synchronization in film, TV, advertising and digital media; the catalog is browsed through a DISCO portal and licenses are requested through a web form. Anthem publishes no developer program or public API.
layout: provider
modified: '2026-12-09'
name: Anthem Entertainment
nav: Providers
network: true
overview: 'Anthem Entertainment is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Music Publishing, Record Labels, and Sync Licensing.


  Anthem Entertainment''s developer surface includes YouTube channel and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.0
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
security:
- kind: domain-security
  name: Anthem Entertainment Domain Security
  slug: anthem-music-domain-security
  summary_line: TLSv1.3 · DMARC
slug: anthem-music
tags:
- Company
- Music
- Music Publishing
- Record Labels
- Sync Licensing
- Entertainment
- Canada
website: https://anthem.music/
---
