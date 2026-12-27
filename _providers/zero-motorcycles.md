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
- group: company
  title: ''
  type: Blog
  url: https://zeromotorcycles.com/stories
- group: auth
  href: https://artifacts.apis.io/zero-motorcycles/security/zero-motorcycles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zero-motorcycles-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zero-motorcycles/llms/zero-motorcycles-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zero-motorcycles-llms.txt
- group: company
  title: ''
  type: Website
  url: https://zeromotorcycles.com/
- group: other
  title: ''
  type: Company
  url: https://zeromotorcycles.com/company
- group: operate
  title: ''
  type: Support
  url: https://zeromotorcycles.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeromotorcycles.com/zero-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeromotorcycles.com/zero-privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/zero-motorcycles_stock/
- group: commercial
  href: https://artifacts.apis.io/zero-motorcycles/terms/zero-motorcycles-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zero-motorcycles-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zero-motorcycles/privacy/zero-motorcycles-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zero-motorcycles-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/zero-motorcycles/data-license/zero-motorcycles-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zero-motorcycles-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Zero ships a real connected-vehicle stack — the Cypher OS, the NextGen app and the Cypher Store paid-upgrade backend at api-cypherstore.zeromotorcycles.com — but that host answers every path, including a nonsense control path, with the same 351-byte "Welcome to Zeromotor" HTML page, and a 4,100-URL sitemap contains no developer, API or integration page anywhere.
  evidence:
  - status: 200
    url: https://api-cypherstore.zeromotorcycles.com/openapi.json
  - status: 200
    url: https://api-cypherstore.zeromotorcycles.com/zzz-control-nonsense-9f3
  - status: 404
    url: https://zeromotorcycles.com/developers
  - status: 404
    url: https://zeromotorcycles.com/.well-known/agent-card.json
  - status: 404
    url: https://zeromotorcycles.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Zero Motorcycles is an American manufacturer of electric motorcycles and powertrains, founded in 2006 in Santa Cruz, California. It designs and builds street, dual-sport and off-road electric motorcycles across its S, DS, FX and X lines — including the SR/S, SR/F, DSR/X, FXE and XE — around a proprietary Z-Force electric powertrain and aircraft-grade aluminum frame. Its bikes run the Cypher operating system, which pairs with the Zero Motorcycles NextGen mobile app over Bluetooth and cellular telematics for ride data, remote diagnostics, over-the-air updates and performance customization, and with the Cypher Store, where owners purchase software upgrades that unlock additional power, top speed and features. Zero sells internationally through a dealer network and serves retail, fleet and authority/first-responder segments. Its connected-vehicle platform is consumer-facing only: Zero publishes no public developer program, API documentation, SDKs or machine-readable specification.'
image: https://images.prismic.io/zero-cms-disco/ZyTe6K8jQArT0HpQ_Zero_2025_XBXE_CoastLifestyle-1465-web.jpg?auto=format,compress
layout: provider
modified: '2026-10-06'
name: Zero Motorcycles
nav: Providers
network: true
overview: 'Zero Motorcycles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Motorcycles, Automotive, and Manufacturing.


  Zero Motorcycles'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zero-motorcycles/zero-motorcycles-2026-09-02T171634.png
security:
- kind: domain-security
  name: Zero Motorcycles Domain Security
  slug: zero-motorcycles-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zero-motorcycles
tags:
- Company
- Electric Vehicles
- Motorcycles
- Automotive
- Manufacturing
- Connected Vehicles
- Telematics
- Mobility
website: https://zeromotorcycles.com/
---
