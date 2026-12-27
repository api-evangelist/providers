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
  href: https://artifacts.apis.io/europass/security/europass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/europass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://europasschina.com/
- group: company
  title: ''
  type: Blog
  url: https://europasschina.com/blog-homepage/
- group: operate
  title: ''
  type: Support
  url: https://europasschina.com/contact/
created: '2026-07-17'
description: 'EuroPass is a Paris-based digital agency founded in 2016 that specializes in Chinese outbound tourism, describing itself as the European leader in implementing Chinese digital solutions for destinations, retailers, transportation, attractions, and hospitality brands. Its services span Chinese social-media management (notably WeChat and Weibo), WeChat mini-programs and stores, e-commerce, digital ticketing, destination marketing, and mobile payment acceptance via WeChat Pay and Alipay so European businesses can serve and transact with Chinese travelers. EuroPass operates as a services and marketing company rather than a developer platform: it publishes no public API, developer portal, SDKs, or technical documentation. This profile was surfaced as a portfolio company of Partech and enriched with the identity and domain-security data available from its public web presence.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/europass.png
layout: provider
modified: '2026-07-19'
name: Europass
nav: Providers
network: true
overview: 'Europass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Agency, Chinese Tourism, Mobile Payments, and WeChat.


  Europass'' developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.73
      facet: regulatory
      mean: 19.5
      score: 1.3
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/europass/europass-2026-07-25T213701.png
security:
- kind: domain-security
  name: Europass Domain Security
  slug: europass-domain-security
  summary_line: TLSv1.3
slug: europass
tags:
- Company
- Digital Agency
- Chinese Tourism
- Mobile Payments
- WeChat
- E-Commerce
- Destination Marketing
- Travel Technology
website: https://europasschina.com/
---
