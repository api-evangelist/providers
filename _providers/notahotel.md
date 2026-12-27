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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/notahotel/llms/notahotel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notahotel-llms.txt
- group: agent
  href: https://artifacts.apis.io/notahotel/well-known/notahotel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notahotel-well-known.yml
- group: other
  href: https://artifacts.apis.io/notahotel/hosts/notahotel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notahotel-hosts.yml
- group: other
  href: https://artifacts.apis.io/notahotel/vendors/notahotel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notahotel-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.notahotel.com/hc/ja
- group: company
  title: ''
  type: Newsroom
  url: https://notahotel.com/news/notice-202611
- group: other
  title: ''
  type: Leadership
  url: https://notahotel.com/management
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notahotel
- group: auth
  href: https://artifacts.apis.io/notahotel/security/notahotel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notahotel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notahotel.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://contact.notahotel.com/api/mcp
  - status: 200
    url: https://notahotel.com
  - status: 403
    url: https://equityzen.com/company/notahotel
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Notahotel, operating under the brand NOT A HOTEL, is a Japan‑based membership service that lets users toggle their property between a private villa and a hotel offering. Launched in 2020, the platform enables owners to list unused dates up to three months in advance, allowing guests to book stays via a mobile app. Members can also gift stays to friends, family, or business partners, and receive in‑app key delivery and chat support. The service targets accredited investors through EquityZen, offering private‑market liquidity for its shares. It positions itself at the intersection of artificial intelligence, software, and data analytics within the hospitality sector.
image: https://notahotel.com/assets/images/ogp/ogp.png
layout: provider
modified: '2026-12-17'
name: Notahotel
nav: Providers
network: true
overview: 'Notahotel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Notahotel''s developer surface includes support and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 6.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Notahotel Domain Security
  slug: notahotel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notahotel
tags:
- Company
website: https://notahotel.com
---
