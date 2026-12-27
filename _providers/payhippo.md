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
  href: https://artifacts.apis.io/payhippo/hosts/payhippo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/payhippo-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://payhippo.africa/
coverage:
  checked: '2026-12-23'
  detail: payhippo.africa has a Cloudflare zone but no A record and served nothing, payhippo.ng 301-redirects to rivy.co (a catch-all Next.js consumer site for Rivy solar/EV financing, App Store "Rivy by Payhippo") whose sitemap lists no developer, docs or API page, and api/docs/developers.rivy.co do not resolve.
  evidence:
  - status: 0
    url: https://payhippo.africa/
  - status: 301
    url: https://payhippo.ng/
  - status: 200
    url: https://rivy.co/sitemap.xml
  - status: 0
    url: https://api.rivy.co/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Payhippo is a Y Combinator-backed Nigerian fintech whose payhippo.africa domain no longer serves a site; its payhippo.ng domain now redirects to rivy.co, where the business operates as Rivy, offering solar energy loans, EV, carbon, inventory and microgrid financing plus the Energystack solar equipment shop. The Rivy mobile app is published on the App Store as "Rivy by Payhippo" and the rivy.co footer names Rivy Technology Limited. No public developer program or API was found.
layout: provider
modified: '2026-12-23'
name: Payhippo
nav: Providers
network: true
overview: Payhippo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Nigeria, and Clean Energy Financing.
random_paper: 34
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 13.2
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.48
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: payhippo
tags:
- Company
- Fintech
- Lending
- Nigeria
- Clean Energy Financing
- Solar
website: https://payhippo.africa/
---
