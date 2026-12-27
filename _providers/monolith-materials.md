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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/monolith-materials/security/monolith-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monolith-materials-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monolith-corp.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monolith-corp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monolith-corp.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://monolith-corp.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/monolith-corp/
- group: commercial
  href: https://artifacts.apis.io/monolith-materials/terms/monolith-materials-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monolith-materials-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monolith-materials/privacy/monolith-materials-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monolith-materials-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monolith-materials/eligibility/monolith-materials-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monolith-materials-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/monolith-materials/data-license/monolith-materials-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monolith-materials-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Monolith Inc. is a physical carbon-black and clean-hydrogen manufacturer in Lincoln, Nebraska whose entire corporate site is six marketing pages (carbon-black, technology, resiliency, about, contact, privacy/terms) with no developer, docs, portal or integration link anywhere in the nav or footer; every OpenAPI/GraphQL/MCP/agent-card path probed on monolith-corp.com returns a hard 404, no api./docs./developer./status. subdomain resolves at all, and the only other host, carbonblack.monolith-corp.com, is an SPA catch-all that answers 200 with the same 21,174-byte shell for a random control path.
  evidence:
  - status: 404
    url: https://monolith-corp.com/openapi.json
  - status: 404
    url: https://monolith-corp.com/.well-known/agent-card.json
  - status: 404
    url: https://monolith-corp.com/developers
  - status: 404
    url: https://monolith-corp.com/llms.txt
  - status: 200
    url: https://carbonblack.monolith-corp.com/zz-api-evangelist-control
  - status: 200
    url: https://monolith-corp.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Monolith (legally Monolith Inc., formerly Monolith Materials) is an American chemicals and advanced-materials manufacturer headquartered in Lincoln, Nebraska and founded in 2012. It is the first company to run methane pyrolysis at commercial scale, using an electrified thermal-plasma process to split natural gas or renewable biogas into solid carbon and clean hydrogen with no direct CO2 combustion. The solid carbon is finished into carbon black for tire, rubber, plastics, battery and electronics manufacturing, and the co-produced hydrogen is used on-site or converted into anhydrous ammonia. Monolith operates a demonstration plant in Redwood City, California and its commercial Olive Creek facility in Hallam, Nebraska, which since 2023 has supplied made-in-Nebraska carbon black to Goodyear. Monolith is a physical materials producer and sells industrial product, not software: it publishes no developer program, no public API, and no machine-readable API contract of any kind.'
layout: provider
modified: '2026-08-26'
name: Monolith Materials
nav: Providers
network: true
overview: 'Monolith Materials is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advanced Materials, Chemicals, Manufacturing, and Clean Hydrogen.


  Monolith Materials'' developer surface includes support and 9 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monolith-materials/monolith-materials-2026-09-02T150626.png
security:
- kind: domain-security
  name: Monolith Materials Domain Security
  slug: monolith-materials-domain-security
  summary_line: TLSv1.3 · DMARC
slug: monolith-materials
tags:
- Company
- Advanced Materials
- Chemicals
- Manufacturing
- Clean Hydrogen
- Carbon Black
- Energy Transition
- Industrial
website: https://monolith-corp.com/
---
