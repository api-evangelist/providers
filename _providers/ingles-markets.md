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
  href: https://artifacts.apis.io/ingles-markets/security/ingles-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ingles-markets-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inglescareers
- group: company
  title: ''
  type: Website
  url: https://www.ingles-markets.com
description: Ingles Markets is a regional supermarket chain in the southeastern United States. The company operates retail grocery stores and provides store locator, weekly ad, and digital coupon experiences through its consumer website. No public developer API is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ingles-markets.png
layout: provider
modified: '2026-04-28'
name: Ingles Markets
nav: Providers
network: true
overview: Ingles Markets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Grocery, Retail, Supermarket, and Fortune 1000.
press:
- date: ''
  title: Ingles Markets Incorporated Class A Common Stock (IMKTA ...
  url: https://qz.com/ingles-markets-incorporated-class-a-common-stock-imkta-1851757554
- date: ''
  title: Ingles Markets holder Summer Road says candidate Rory ...
  url: https://seekingalpha.com/news/4583031-ingles-markets-holder-summer-road-says-candidate-rory-held-elected-to-board
- date: ''
  title: Ingles Markets (IMKT.A) Net Margin Improvement ...
  url: https://simplywall.st/stocks/us/consumer-retailing/nasdaq-imkt.a/ingles-markets/news/ingles-markets-imkta-net-margin-improvement-challenges-longs
- date: ''
  title: Ingles Markets Inc (IMKTA) Stock Price, Trades & News
  url: https://www.gurufocus.com/stock/IMKTA/summary
- date: ''
  title: Ingles Markets publishes investor presentation ahead of ...
  url: https://www.sahmcapital.com/news/content/ingles-markets-publishes-investor-presentation-ahead-of-annual-meeting-2026-04-13
random_paper: 6
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.0
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.0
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
screenshot: https://apis.io/screenshots/ingles-markets/ingles-markets-2026-06-20T183352.png
security:
- kind: domain-security
  name: Ingles Markets Domain Security
  slug: ingles-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ingles-markets
tags:
- Grocery
- Retail
- Supermarket
- Fortune 1000
website: https://www.ingles-markets.com
---
