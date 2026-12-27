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
  href: https://artifacts.apis.io/source/security/source-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/source-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/source/llms/source-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/source-llms.txt
- group: company
  title: ''
  type: Website
  url: https://source.co/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sourceglobal
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/source-3902
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/source_stock/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/source-stock
coverage:
  checked: '2026-08-05'
  detail: SOURCE Global appears to have wound down — every path on source.co, including the homepage and all /.well-known/* probes, returns HTTP 402 with Shopify's "Store unavailable" page, source.co/llms.txt answers 200 with only "This store is currently unavailable. Agent interaction is not possible at this time.", and the legacy zeromasswater.com domain is now a parked GoDaddy builder page.
  evidence:
  - status: 402
    url: https://source.co/
  - status: 200
    url: https://source.co/llms.txt
  - status: 402
    url: https://source.co/.well-known/agent-card.json
  - status: 402
    url: https://source.co/openapi.json
  - status: 200
    url: https://source.co/robots.txt
  - status: 200
    url: https://zeromasswater.com/
  - status: 404
    url: https://api.github.com/orgs/sourceglobal
  reason: defunct
  state: none
created: '2026-08-05'
description: 'SOURCE Global, PBC (founded as Zero Mass Water) is a Scottsdale, Arizona public benefit corporation started in 2014 by Arizona State University materials scientist Cody Friesen to make drinking water out of sunlight and air. Its SOURCE Hydropanel is an off-grid solar-thermal device that pulls water vapor from the atmosphere, condenses and mineralizes it, and delivers roughly five liters of drinking water a day; the panels were deployed in residential, commercial, community and humanitarian projects across more than 50 countries, and the company later moved into bottled water, acquiring Proud Source Water in 2023. It raised approximately USD 270 million in total, including a USD 50 million Series C led by BlackRock in 2020 and a USD 130 million Series D in 2022 co-led by Breakthrough Energy Ventures and the Drawdown Fund with Microsoft Climate Innovation Fund and Fifth Wall participating. SOURCE was a hardware and consumer-products business rather than a software vendor: it
  never published a developer portal, API reference, SDK or any machine-readable API contract, and the only machine-readable surface its site ever exposed was the Shopify platform behind its direct-to-consumer storefront. The company went quiet during 2025 — an April 2025 SEC filing showed a USD 75 million raise that closed at USD 19.3 million, and founder Cody Friesen announced his departure in June 2025 — and as of August 2026 source.co answers HTTP 402 "Store unavailable" on every path while the legacy zeromasswater.com domain resolves to a parked GoDaddy builder page.'
layout: provider
modified: '2026-08-05'
name: SOURCE Global
nav: Providers
network: true
overview: SOURCE Global is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water, Drinking Water, Cleantech, and Climate Tech.
random_paper: 17
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/source/source-2026-10-11T194019.png
security:
- kind: domain-security
  name: SOURCE Global Domain Security
  slug: source-domain-security
  summary_line: TLSv1.3 · DMARC
slug: source
tags:
- Company
- Water
- Drinking Water
- Cleantech
- Climate Tech
- Atmospheric Water Generation
- Hardware
- Consumer Products
- Renewable Energy
- Public Benefit Corporation
website: https://source.co/
---
