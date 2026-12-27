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
api_count: 1
apis:
- description: Provides Dutch day-ahead electricity price data per hour and quarter hour, including taxes and VAT. Data is presented in JSON format on the API page.
  name: Stroomprijzen API
  slug: stroomprijzen-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/stroomwekker-nl/llms/stroomwekker-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stroomwekker-nl-llms.txt
- group: other
  href: https://artifacts.apis.io/stroomwekker-nl/hosts/stroomwekker-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stroomwekker-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/stroomwekker-nl/vendors/stroomwekker-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stroomwekker-nl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stroomwekker-nl/security/stroomwekker-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stroomwekker-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stroomwekker.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stroomwekker.nl/
- group: docs
  title: ''
  type: APIReference
  url: https://www.stroomwekker.nl/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stroomwekker.nl/privacy
coverage:
  checked: '2026-11-26'
  detail: API documentation page is a JavaScript-rendered single-page app with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.stroomwekker.nl/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Stroomwekker is a Dutch energy comparison platform that helps consumers calculate the profitability of home battery installations, compare electricity prices, and understand upcoming regulatory changes such as the end of the salderingsregeling in 2027. The site offers tools for estimating solar panel returns, provides up‑to‑date day‑ahead electricity price data via its Stroomprijzen API, and maintains a knowledge base covering energy saving, smart charging, and budgeting advice.
image: https://www.stroomwekker.nl/api/og-images/stroomprijs-2026-11-26.png
layout: provider
modified: '2026-11-25'
name: Stroomwekker
nav: Providers
network: true
overview: 'Stroomwekker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Stroomwekker''s developer surface includes documentation, API reference, and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.29
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stroomwekker Domain Security
  slug: stroomwekker-nl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: stroomwekker-nl
tags:
- Company
website: https://stroomwekker.nl/
---
