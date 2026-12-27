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
  href: https://artifacts.apis.io/hawaiian-holdings/security/hawaiian-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hawaiian-holdings-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hawaiian-airlines
- group: company
  title: ''
  type: Website
  url: https://www.hawaiianairlines.com/
- group: company
  title: ''
  type: Investor Relations
  url: https://newsroom.hawaiianairlines.com/
- group: company
  title: ''
  type: About
  url: https://www.hawaiianairlines.com/about-us
- group: other
  title: ''
  type: Parent Company
  url: https://www.alaskaair.com/
- group: company
  title: ''
  type: Press
  url: https://newsroom.hawaiianairlines.com/releases
created: '2025-08-19'
description: Hawaiian Holdings was the parent company of Hawaiian Airlines, the largest and longest-serving airline of Hawaii, providing scheduled passenger service to destinations across the Pacific. In 2024 the company combined with Alaska Air Group, and Hawaiian Holdings became a wholly-owned subsidiary of Alaska Air Group. No public developer portal or production-facing APIs are advertised.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hawaiian-holdings.png
layout: provider
modified: '2026-04-28'
name: Hawaiian Holdings
nav: Providers
network: true
overview: Hawaiian Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Airlines, Aviation, Travel, Holding Company, and Fortune 1000.
press:
- date: ''
  title: Hawaiian Air shareholders approve acquisition, marking ' ...
  url: https://www.hawaiinewsnow.com/2024/02/16/hawaiian-air-shareholders-approve-alaska-air-acquisition-marking-important-milestone/
- date: ''
  title: Alaska Airlines and Hawaiian Airlines to Combine ...
  url: https://www.prnewswire.com/news-releases/alaska-airlines-and-hawaiian-airlines-to-combine-expanding-benefits-and-choice-for-travelers-throughout-hawaii-and-the-west-coast-302003943.html
- date: ''
  title: Alaska Airlines completes purchase of Hawaiian Airlines
  url: https://klewtv.com/news/nation-world/alaska-airlines-completes-purchase-hawaiian-airlines-faa-flight-airport-flying
- date: ''
  title: XBRL Viewer
  url: https://www.sec.gov/ix?doc=/Archives/edgar/data/1172222/000117222221000019/ha-20210128.htm
- date: ''
  title: Page 27 – Alaska Airlines, Hawaiian Airlines and Horizon Air
  url: https://news.alaskaair.com/page/27/?p=t
random_paper: 15
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.4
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
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 3.4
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
screenshot: https://apis.io/screenshots/hawaiian-holdings/hawaiian-holdings-2026-06-20T182538.png
security:
- kind: domain-security
  name: Hawaiian Holdings Domain Security
  slug: hawaiian-holdings-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: hawaiian-holdings
tags:
- Airlines
- Aviation
- Travel
- Holding Company
- Fortune 1000
website: https://www.hawaiianairlines.com/
---
