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
  href: https://artifacts.apis.io/powerup-money/security/powerup-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerup-money-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/powerup-money/well-known/powerup-money-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/powerup-money-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.powerup.money/
- group: company
  title: ''
  type: Blog
  url: https://www.powerup.money/blog
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/in/app/powerup-money-learn-invest/id6470202376
- group: operate
  title: ''
  type: Support
  url: mailto:care@powerup.money
created: '2026-07-17'
description: PowerUp Money is an India-based mutual fund advisory app that helps retail investors select, monitor, and rebalance their mutual fund portfolios. It is operated by a SEBI-registered Investment Advisor (RIA No. INA000019798) and BSE member (IA-BSE Membership No. 2465), and describes itself as "India's trusted Mutual Fund Advisory App" serving 900,000+ investors. Consumer-facing features include portfolio performance analysis, fund recommendations (start/pause/exit SIP guidance), monthly portfolio reports, and Elite membership tools such as Power Rank fund selection, Rank Trends monitoring, and Power Rebalancing for tax-efficient quarterly adjustments. It is distributed as iOS and Android mobile apps; no public developer API, documentation, or SDK surface was found. Added to the API Evangelist network as an Accel portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/powerup-money.png
layout: provider
modified: '2026-07-20'
name: Powerup Money
nav: Providers
network: true
overview: 'Powerup Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, Investing, and Mutual Funds.


  Powerup Money''s developer surface includes engineering blog, signup flow, support, and 3 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.74
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/powerup-money/powerup-money-2026-09-02T151852.png
security:
- kind: domain-security
  name: Powerup Money Domain Security
  slug: powerup-money-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: powerup-money
tags:
- Company
- Fintech
- Wealth Management
- Investing
- Mutual Funds
- Personal Finance
- India
website: https://www.powerup.money/
---
