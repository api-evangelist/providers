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
- group: other
  href: https://artifacts.apis.io/bally-s-intralot/hosts/bally-s-intralot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bally-s-intralot-hosts.yml
- group: other
  href: https://artifacts.apis.io/bally-s-intralot/vendors/bally-s-intralot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bally-s-intralot-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://ballysintralot.com/leadership/
- group: auth
  href: https://artifacts.apis.io/bally-s-intralot/security/bally-s-intralot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bally-s-intralot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bally-s-intralot/security/bally-s-intralot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bally-s-intralot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ballysintralot.com/
- group: company
  title: ''
  type: About
  url: https://ballysintralot.com/about-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ballysintralot.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://ballysintralot.com/news-insights/news/
- group: company
  title: ''
  type: Investors
  url: https://ballysintralot.com/investor/
- group: company
  title: ''
  type: Careers
  url: https://ballysintralot.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ballys-intralot/home/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@BallysIntralotTV
coverage:
  checked: '2026-11-24'
  detail: Bally's Intralot markets LotosX Omni and its digital platforms as API-first with open APIs for lottery-operator integrations, but ballysintralot.com links no developer portal, docs or contract and serves 404 for /openapi.json and /llms.txt, so the interfaces are available only to contracted operators.
  evidence:
  - status: 200
    url: https://ballysintralot.com/what-we-do/lottery/platforms-systems/lotosx-omni/
  - status: 404
    url: https://ballysintralot.com/openapi.json
  - status: 404
    url: https://ballysintralot.com/llms.txt
  - status: 525
    url: https://intralot.com/
  reason: customer-only-docs
  state: gated
created: '2026-11-24'
description: Bally's Intralot (formerly INTRALOT, renamed after combining with Bally's International Interactive) is an Athens-headquartered gaming and lottery technology company supplying lottery operators and regulators worldwide with lottery platforms and systems (LotosX Omni), retail terminals, iLottery, sportsbook, iGaming, player account management, VLT systems and managed services, and running B2C gaming brands. Its product pages describe the platforms as API-first with open APIs for operator integrations, but it publishes no public developer documentation or API contract.
layout: provider
modified: '2026-11-24'
name: Bally's Intralot
nav: Providers
network: true
overview: 'Bally''s Intralot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lottery, Gaming, iGaming, and Sports Betting.


  Bally''s Intralot''s developer surface includes engineering blog, YouTube channel, and 11 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - greece
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bally's Intralot Domain Security
  slug: bally-s-intralot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bally's Intralot Trust Center
  slug: bally-s-intralot-trust-center
  summary_line: trust center published
slug: bally-s-intralot
tags:
- Company
- Lottery
- Gaming
- iGaming
- Sports Betting
- Gambling Technology
- Retail Terminals
website: https://ballysintralot.com/
---
