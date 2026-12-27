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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/trawa/security/trawa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trawa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trawa.de/
- group: start
  title: ''
  type: Login
  url: https://portal.trawa.de
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.trawa.de/
- group: company
  title: ''
  type: Blog
  url: https://www.trawa.de/blog
- group: operate
  title: ''
  type: Support
  url: https://www.trawa.de/kontakt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trawa.de/datenschutz
- group: agent
  href: https://artifacts.apis.io/trawa/llms/trawa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trawa-llms.txt
- group: other
  href: https://artifacts.apis.io/trawa/compliance/trawa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trawa-compliance.yml
created: '2026-07-17'
description: trawa (operated by Future Energy Services GmbH) is a Berlin-based energy management company that helps mid-sized businesses procure and manage electricity. It pairs AI-optimized green-electricity sourcing on the wholesale market with cloud energy-management software that gives customers real-time visibility into consumption, costs, and CO2 emissions, alongside battery storage and smart control of energy-consuming assets such as CHP plants and charging stations. Founded in 2022, trawa is backed by Balderton Capital and Speedinvest. The platform is delivered through a customer web portal and a trust center; no public developer API was found as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trawa.png
layout: provider
modified: '2026-07-21'
name: trawa
nav: Providers
network: true
overview: 'trawa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Management, Electricity, and Renewable Energy.


  trawa''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 13.2
      score: 7.8
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trawa/trawa-2026-09-02T164152.png
security:
- kind: domain-security
  name: trawa Domain Security
  slug: trawa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trawa
tags:
- Company
- Energy
- Energy Management
- Electricity
- Renewable Energy
- Sustainability
- Procurement
- Software-as-a-Service
- Germany
website: https://www.trawa.de/
---
