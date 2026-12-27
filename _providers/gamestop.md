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
  href: https://artifacts.apis.io/gamestop/security/gamestop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamestop-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gamestop
- group: company
  title: ''
  type: Website
  url: https://www.gamestop.com
created: '2026-03-24'
description: GameStop is a global multichannel video game, consumer electronics, and gaming merchandise retailer operating retail stores and e-commerce sites.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gamestop.png
layout: provider
modified: '2026-04-28'
name: GameStop
nav: Providers
network: true
overview: GameStop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Electronics, Gaming, Retail, and Fortune 500.
press:
- date: ''
  title: eBay Confirms Receipt of Unsolicited Proposal from ...
  url: https://www.prnewswire.com/news-releases/ebay-confirms-receipt-of-unsolicited-proposal-from-gamestop-302761245.html
- date: ''
  title: GameStop, Artificial Intelligence, Social Media, and the ...
  url: https://rpc.cfainstitute.org/blogs/enterprising-investor/2021/gamestop-artificial-intelligence-social-media-and-the-future-of-investing
- date: ''
  title: Shares of GameStop surged more than 7% in premarket ...
  url: https://www.facebook.com/forbes/posts/shares-of-gamestop-surged-more-than-7-in-premarket-trading-early-on-monday-morni/1200531931936795/
- date: ''
  title: GameStop announces multiyear strategic partnership with ...
  url: https://news.microsoft.com/source/2020/10/08/gamestop-announces-multiyear-strategic-partnership-with-microsoft/
- date: ''
  title: 'Gamestop and AI... : r/Superstonk'
  url: https://www.reddit.com/r/Superstonk/comments/1ibjuol/gamestop_and_ai/
random_paper: 24
score:
  band: minimal
  composite: 1.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.11
  coverage:
    artifact_dirs: 6
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 30.4
    operational_transparency: 0.0
  previous_composite: 1.1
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
screenshot: https://apis.io/screenshots/gamestop/gamestop-2026-10-11T104738.png
security:
- kind: domain-security
  name: GameStop Domain Security
  slug: gamestop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gamestop
tags:
- Consumer Electronics
- Gaming
- Retail
- Fortune 500
website: https://www.gamestop.com
---
