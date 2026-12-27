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
- group: company
  title: ''
  type: Website
  url: https://www.titan.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.titan.com/terms
- group: company
  title: ''
  type: Blog
  url: https://www.titan.com/blog
- group: auth
  href: https://artifacts.apis.io/titan-invest/security/titan-invest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/titan-invest-domain-security.yml
created: '2026-07-17'
description: Titan (titan.com), operating the brand Titan Invest, is a wealth management firm founded in 2017 and headquartered in New York City that serves high-performing technology professionals. Titan combines AI-assisted technology with dedicated human wealth teams to deliver actively managed portfolios, direct indexing and equity-diversification strategies, tax planning, and financial advisory for pre- and post-IPO tech employees, charging a 0.4% annual advisory fee. The company reports managing roughly $1.2B in assets for more than 10,000 clients and is backed by General Catalyst. Titan delivers its service through consumer web and mobile applications and advisor relationships; it does not publish a public developer API, SDKs, or a developer portal, so this profile captures the company identity and domain-security posture rather than an API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/titan-invest.png
layout: provider
modified: '2026-07-21'
name: Titan Invest
nav: Providers
network: true
overview: 'Titan Invest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Investment, Fintech, and Financial Services.


  Titan Invest''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.32
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.3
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
screenshot: https://apis.io/screenshots/titan-invest/titan-invest-2026-09-02T163821.png
security:
- kind: domain-security
  name: Titan Invest Domain Security
  slug: titan-invest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: titan-invest
tags:
- Company
- Wealth Management
- Investment
- Fintech
- Financial Services
- Asset Management
- Robo-Advisor
website: https://www.titan.com/
---
