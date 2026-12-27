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
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/drivezy_stock/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drivezy
- group: build
  href: https://artifacts.apis.io/drivezy/packages/drivezy-packages.yml
  title: ''
  type: Packages
  url: packages/drivezy-packages.yml
- group: agent
  href: https://artifacts.apis.io/drivezy/llms/drivezy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drivezy-llms.txt
coverage:
  checked: '2026-08-12'
  detail: drivezy.com is still delegated to dina/jeremy.ns.cloudflare.com but those authoritative nameservers answer REFUSED, so every lookup SERVFAILs and no host of the company's — including the app backend secure.drivezy.com — resolves at all; the Internet Archive shows the domain was squatted by an unrelated Indonesian gambling site from December 2025 until its final capture on 2026-05-11, and the only real remnant is a GitHub organization last pushed 2021-02-09 whose fourteen repository trees contain no OpenAPI, Swagger, AsyncAPI, GraphQL, Postman or .proto artifact.
  evidence:
  - status: 0
    url: https://drivezy.com/
  - status: 0
    url: https://secure.drivezy.com/
  - status: 0
    url: https://drivezy.com/.well-known/agent-card.json
  - status: 200
    url: http://web.archive.org/web/20260511053620id_/https://drivezy.com/
  - status: 200
    url: https://api.github.com/orgs/drivezy/repos?per_page=100
  - status: 200
    url: https://packagist.org/packages/list.json?vendor=drivezy
  reason: defunct
  state: none
created: '2026-08-12'
description: 'Drivezy — founded in Bengaluru, India in 2015 and originally launched as JustRide — operated a peer-to-peer vehicle-sharing and self-drive rental marketplace covering cars, motorcycles and scooters, pairing a company-operated fleet with vehicles listed by individual owners. It raised venture funding through a Series B and held acquisition talks with Yamaha. Drivezy never ran a public developer program: no portal, no API reference and no machine-readable contract were ever published. The /api/* endpoints visible in archived captures of secure.drivezy.com were the private backend of its consumer mobile app. As of 2026-08-12 drivezy.com does not resolve: the registry still delegates it to Cloudflare nameservers, but those nameservers answer REFUSED, so every lookup returns SERVFAIL. The domain had already left the company before it went dark — Internet Archive captures show the real site through mid-2024, a bare WordPress shell through 2025, and unrelated Indonesian gambling SEO
  spam from December 2025 until the final capture on 2026-05-11 — so a drivezy.com that resolves again should not be read as this company without fresh evidence. What remains public is the github.com/drivezy organization and thirteen packages on Packagist and npm — internal Laravel and JavaScript platform libraries, not API client SDKs.'
image: https://avatars.githubusercontent.com/u/33040400?v=4
layout: provider
modified: '2026-08-12'
name: Drivezy
nav: Providers
network: true
overview: Drivezy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Mobility, Car Rental, and Vehicle Sharing.
random_paper: 21
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 3.9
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
screenshot: https://apis.io/screenshots/drivezy/drivezy-2026-10-11T184806.png
slug: drivezy
tags:
- Company
- Transportation
- Mobility
- Car Rental
- Vehicle Sharing
- Marketplace
- India
- Open Source
---
