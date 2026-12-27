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
  href: https://artifacts.apis.io/bbot/security/bbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://owner.bbot.menu/
- group: start
  title: ''
  type: Login
  url: https://app.bbot.menu/
- group: operate
  title: ''
  type: Support
  url: https://dd1psupport.zendesk.com/hc/en-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bbot
created: '2026-06-02'
description: Bbot is an order-and-pay solution for the hospitality industry, letting guests scan a QR code to view menus, order, and pay from their phones, including placing orders with a server on the same tab. Bbot was acquired by DoorDash and is now offered as Tableside Order & Pay by DoorDash, serving restaurants, bars, breweries, and hotels with on-premise digital ordering and payment, plus POS integrations such as Toast. Bbot operates owner and admin web portals but does not publish a standalone public or partner-facing developer API or documentation portal, so no API products are listed here.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bbot.png
layout: provider
modified: '2026-06-02'
name: Bbot
nav: Providers
network: true
overview: 'Bbot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Order and Pay, Tableside, Hospitality, and Point-of-Sale.


  Bbot''s developer surface includes support and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.78
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bbot/bbot-2026-06-20T173055.png
security:
- kind: domain-security
  name: Bbot Domain Security
  slug: bbot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bbot
tags:
- Restaurant
- Order and Pay
- Tableside
- Hospitality
- Point-of-Sale
website: https://owner.bbot.menu/
---
