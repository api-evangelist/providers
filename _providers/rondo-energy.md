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
  type: Website
  url: https://www.rondo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rondo.com/news-press
- group: operate
  title: ''
  type: Support
  url: https://www.rondo.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rondo.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rondo.com/purchase-order-terms-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rondo-energy/
- group: auth
  href: https://artifacts.apis.io/rondo-energy/security/rondo-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rondo-energy-domain-security.yml
- group: design
  href: https://artifacts.apis.io/rondo-energy/conformance/rondo-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rondo-energy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rondo-energy/llms/rondo-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rondo-energy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rondo-energy/terms/rondo-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rondo-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rondo-energy/privacy/rondo-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rondo-energy-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Rondo Energy sells a physical product - a refractory-brick industrial heat battery, bought outright, leased, or paid for as delivered steam - and its entire web surface is a 44-page Next.js marketing site plus a Jetty login portal; there is no developer section, no API host (api/developer/docs .rondo.com do not resolve), and the one identity host that exists, login.rondo.com, is an Okta custom domain whose TLS certificate does not match the name.
  evidence:
  - status: 404
    url: https://www.rondo.com/openapi.json
  - status: 404
    url: https://www.rondo.com/docs
  - status: 404
    url: https://www.rondo.com/llms.txt
  - status: 404
    url: https://www.rondo.com/.well-known/agent-card.json
  - status: 302
    url: https://portal.rondo.com/web/home
  - status: 200
    url: https://www.rondo.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Rondo Energy is an Alameda, California industrial decarbonization company led by CEO John O''Donnell that builds the Rondo Heat Battery (RHB), a thermal energy storage system that converts intermittent wind and solar electricity into heat stored in thousands of tons of refractory brick at temperatures up to 1,500C and returns it as continuous steam, thermal oil, superheated air, or combined heat and power at rated outputs from 2MWth to over 100MWth. The RHB is sold as a drop-in replacement for a fossil-fuel boiler, via capital purchase, lease, or heat purchase agreement, into cement, food and beverage, chemicals, fuels and ethanol, textiles, pulp and paper, mining, pharmaceuticals, and direct air capture. Rondo operates the world''s largest industrial heat battery and has announced a 90GWh factory plan with Siam Cement Group, backed by Breakthrough Energy Ventures and Catalyst, Energy Impact Partners, Microsoft''s Climate Innovation Fund, Rio Tinto, SABIC, Aramco Ventures,
  and the European Investment Bank. Rondo sells hardware and delivered heat, not software: it publishes no developer portal, API reference, or machine-readable specification.'
image: https://www.rondo.com/favicon.png
layout: provider
modified: '2026-08-05'
name: Rondo Energy
nav: Providers
network: true
overview: 'Rondo Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Storage, Thermal Energy Storage, and Industrial Heat.


  Rondo Energy''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 13.2
      score: 13.9
      weight: 0.15
    base: 13.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rondo-energy/rondo-energy-2026-09-02T154107.png
security:
- kind: domain-security
  name: Rondo Energy Domain Security
  slug: rondo-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rondo-energy
tags:
- Company
- Energy
- Energy Storage
- Thermal Energy Storage
- Industrial Heat
- Decarbonization
- Climate Tech
- Renewable Energy
- Manufacturing
- Hardware
website: https://www.rondo.com/
---
