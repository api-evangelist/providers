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
- group: agent
  href: https://artifacts.apis.io/metaltakip-com/llms/metaltakip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metaltakip-com-llms.txt
- group: other
  href: https://artifacts.apis.io/metaltakip-com/hosts/metaltakip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metaltakip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/metaltakip-com/vendors/metaltakip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metaltakip-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metaltakip.com/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.metaltakip.com/en/news
- group: auth
  href: https://artifacts.apis.io/metaltakip-com/security/metaltakip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metaltakip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metaltakip.com/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.metaltakip.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MetalTakip provides historical financial data and current price information for metals, currencies, stock indices, cryptocurrencies, and oil, covering data from 1871 to present. The platform offers free access in multiple languages, delivering daily updates on gold, silver, exchange rates, and market indices, along with analytical tools and reports. It is operated by KOLAXA, a product of Balıkesir University Teknokent, and aims to serve investors, analysts, and the general public with reliable, publicly sourced market data.
layout: provider
modified: '2026-11-18'
name: MetalTakip
nav: Providers
network: true
overview: MetalTakip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, Markets, Turkey, and Metals.
random_paper: 32
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metaltakip-com/metaltakip-com-2026-12-08T230914.png
security:
- kind: domain-security
  name: MetalTakip Domain Security
  slug: metaltakip-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: metaltakip-com
tags:
- Finance
- Data
- Markets
- Turkey
- Metals
website: https://metaltakip.com/
---
