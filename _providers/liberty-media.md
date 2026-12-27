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
  href: https://artifacts.apis.io/liberty-media/security/liberty-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liberty-media-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liberty-media
- group: company
  title: ''
  type: Website
  url: https://www.libertymedia.com/
- group: company
  title: ''
  type: About
  url: https://www.libertymedia.com/about
- group: company
  title: ''
  type: News
  url: https://www.libertymedia.com/news
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.libertymedia.com/investors
- group: company
  title: ''
  type: Blog
  url: https://www.libertymedia.com/news/rss
created: '2026-03-24'
description: Liberty Media Corporation is a media and entertainment holding company headquartered in Englewood, Colorado, owning interests in a portfolio of assets across media, entertainment, and sports. Its primary holding is the Formula One Group, which encompasses Formula 1 racing operations and MotoGP motorcycle racing, alongside investments in companies such as Liberty Broadband, QVC Group, Atlanta Braves Holdings, and Liberty Live Holdings.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/liberty-media.png
layout: provider
modified: '2026-04-28'
name: Liberty Media
nav: Providers
network: true
overview: 'Liberty Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Entertainment, Holding Company, Media, Sports, and Formula 1.


  Liberty Media''s developer surface includes product news, engineering blog, and 5 more developer resources.'
press:
- date: ''
  title: Liberty Media Corporation to Present at Morgan Stanley Technology, Media & Telecom Conference
  url: https://www.libertymedia.com/news/detail/578/liberty-media-corporation-to-present-at-morgan-stanley
- date: ''
  title: Liberty Media Corporation Completes Split-Off of Liberty Live Holdings, Inc.
  url: https://www.libertymedia.com/news/detail/575/liberty-media-corporation-completes-split-off-of-liberty
- date: ''
  title: Liberty Media Corporation Announces Fourth Quarter Earnings Release and Conference Call
  url: https://www.libertymedia.com/news/detail/576/liberty-media-corporation-announces-fourth-quarter-earnings
- date: ''
  title: LIBERTY MEDIA CORPORATION_December 31, 2025
  url: https://www.libertymedia.com/investors/financial-information/sec-filings/content/0001104659-26-020653/lmca-20251231x10k.htm
- date: ''
  title: Liberty Media Corporation Announces 2026 Virtual Annual Meeting of Stockholders
  url: https://www.libertymedia.com/news/detail/581/liberty-media-corporation-announces-2026-virtual-annual
- date: ''
  title: 10-K Filing
  url: https://www.libertymedia.com/investors/financial-information/sec-filings/content/0001558370-24-002013/lmca-20231231x10k.htm
- date: ''
  title: Liberty Media Corporation Announces First Quarter Earnings Release and Conference Call
  url: https://www.libertymedia.com/news/detail/582/liberty-media-corporation-announces-first-quarter-earnings
- date: ''
  title: Liberty Media Corporation Announces Virtual Special Meeting ...
  url: http://markets.chroniclejournal.com/chroniclejournal/article/bizwire-2025-10-14-liberty-media-corporation-announces-virtual-special-meeting-of-stockholders-in-connection-with-liberty-live-group-split-off
random_paper: 0
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.53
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.5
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
screenshot: https://apis.io/screenshots/liberty-media/liberty-media-2026-06-20T184457.png
security:
- kind: domain-security
  name: Liberty Media Domain Security
  slug: liberty-media-domain-security
  summary_line: TLSv1.3 · DMARC
slug: liberty-media
tags:
- Entertainment
- Holding Company
- Media
- Sports
- Formula 1
website: https://www.libertymedia.com/
---
