---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/freecurrencyrates/hosts/freecurrencyrates-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freecurrencyrates-hosts.yml
- group: other
  href: https://artifacts.apis.io/freecurrencyrates/vendors/freecurrencyrates-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freecurrencyrates-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/fawazahmed0/exchange-api
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/fawazahmed0/exchange-api#readme
- group: docs
  title: ''
  type: APIReference
  url: https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/
coverage:
  checked: '2026-11-16'
  detail: The provider’s documentation is only a GitHub README with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://github.com/fawazahmed0/exchange-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Free Currency Exchange Rates API provides free, blazing‑fast access to over 200 currencies, including common cryptocurrencies and metals, with no rate limits. Data is delivered via a CDN (jsDelivr) and a fallback Cloudflare domain, supporting JSON and minified JSON formats. The API offers endpoints for listing all currencies and retrieving rates for a specific base currency, with optional date parameters for historical data.
layout: provider
modified: '2026-11-16'
name: Free Currency Exchange Rates API
nav: Providers
network: true
overview: 'Free Currency Exchange Rates API is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Currency, Free, Open Source, and Finance.


  Free Currency Exchange Rates API''s developer surface includes documentation, API reference, and 3 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freecurrencyrates/freecurrencyrates-2026-12-08T210737.png
slug: freecurrencyrates
tags:
- Currency
- Free
- Open Source
- Finance
---
