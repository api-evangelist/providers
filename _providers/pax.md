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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Live JSON API host for Pax AI (api.paxai.com). A health endpoint is publicly reachable; no public OpenAPI, reference documentation, or developer program was discoverable at enrichment time.
  name: Pax API
  slug: pax-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/pax/security/pax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pax-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pax/llms/pax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pax-llms.txt
- group: company
  title: ''
  type: Website
  url: https://paxai.com/
- group: company
  title: ''
  type: Blog
  url: https://paxai.com/blog
created: '2026-07-17'
description: Pax (Pax AI) is a San Francisco-based artificial intelligence company that automates U.S. duty drawback claims, letting importers, retailers, and manufacturers reclaim overpaid tariffs and import duties. Branding itself the "AI Broker for Tariff Refunds" and "TurboTax for import duty rebate," Pax uses proprietary AI to automate data extraction, validation, transaction matching, refund calculation, and electronic claim submission to U.S. Customs and Border Protection with minimal manual effort. Founded by former duty-drawback experts and engineers from Charter Brokerage, MIT, Amazon, Flexport, and Brex, Pax is backed by Y Combinator, Initialized Capital, General Catalyst, Flexport, Soma Capital, Basis Set Ventures, and others. This profile was enriched by the API Evangelist pipeline.
image: https://paxai.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Pax
nav: Providers
network: true
overview: 'Pax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Artificial Intelligence, Trade Finance, and Customs.


  Pax''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 7.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pax/pax-2026-08-07T191617.png
security:
- kind: domain-security
  name: Pax Domain Security
  slug: pax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pax
tags:
- Company
- Enterprise Saas
- Artificial Intelligence
- Trade Finance
- Customs
- Duty Drawback
- Tariffs
- Fintech
- Supply Chain
website: https://paxai.com/
---
