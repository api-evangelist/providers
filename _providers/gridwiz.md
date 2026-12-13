---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.gridwiz.com/en/
- group: operate
  title: ''
  type: Support
  url: https://www.gridwiz.com/en/contact/contact.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gridwiz.com/en/etc/privacy.php
- group: company
  title: ''
  type: Blog
  url: https://www.gridwiz.com/en/media/media.php
- group: agent
  href: https://artifacts.apis.io/gridwiz/llms/gridwiz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridwiz-llms.txt
- group: auth
  href: https://artifacts.apis.io/gridwiz/security/gridwiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridwiz-domain-security.yml
- group: design
  href: https://artifacts.apis.io/gridwiz/conformance/gridwiz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gridwiz-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/gridwiz/plans/gridwiz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridwiz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gridwiz/rate-limits/gridwiz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gridwiz-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/gridwiz/privacy/gridwiz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gridwiz-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: Gridwiz sells demand response aggregation, ESS, renewable-energy advisory and CCS/V2G EV charging hardware, all through a contact form and a phone number; contract discovery against every host it controls found no OpenAPI, GraphQL, MCP, A2A or .well-known surface, and gridwiz.com answers every nonexistent subdomain (api., dev., openapi., portal.) from one wildcard catch-all returning HTTP 406 behind a self-signed certificate, so there is no API host to document.
  evidence:
  - status: 200
    url: https://www.gridwiz.com/en/
  - status: 404
    url: https://www.gridwiz.com/openapi.json
  - status: 404
    url: https://em.gridwiz.com/openapi.json
  - status: 406
    url: https://api.gridwiz.com/
  - status: 404
    url: https://www.gridwiz.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Gridwiz Inc. is a South Korean clean-energy software and hardware company founded in 2013 and headquartered in Seoul. It operates one of Korea's largest demand response (DR) aggregation portfolios, gathering electricity that industrial and commercial customers curtail and selling it into the national power market, and it pairs that with energy storage (ESS), renewable energy / RE100 and PPA advisory, and an e-mobility line covering EV charging controllers, CCS communication modems (EVCC/SECC), bidirectional V2G chargers and the Skyblue consumer charging service. Its e-mobility products are built to the international EV charging standards DIN SPEC 70121, ISO 15118 (including 15118-20 AC/DC) and OCPP, and its demand response management system is described as OpenADR-based. Gridwiz sells energy services and certified hardware to utilities, EVSE suppliers and enterprises; it publishes no public developer program, API reference, or machine-readable API contract.
image: https://www.gridwiz.com/data/og-image/gridwiz-min.jpg
layout: provider
modified: '2026-08-22'
name: Gridwiz
nav: Providers
network: true
overview: 'Gridwiz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Demand Response, Electric Vehicles, and EV Charging.


  Gridwiz''s developer surface includes support, engineering blog, and 8 more developer resources.'
plans:
- name: Gridwiz Plans Pricing
  plan_count: 0
  slug: gridwiz-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Gridwiz Rate Limits
  slug: gridwiz-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 13.2
      score: 7.4
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 10.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridwiz/gridwiz-2026-09-02T145638.png
security:
- kind: domain-security
  name: Gridwiz Domain Security
  slug: gridwiz-domain-security
  summary_line: TLSv1.2
slug: gridwiz
tags:
- Company
- Energy
- Demand Response
- Electric Vehicles
- EV Charging
- Smart Grid
- Energy Storage
- Renewable Energy
- Vehicle-to-Grid
- South Korea
website: https://www.gridwiz.com/en/
---
