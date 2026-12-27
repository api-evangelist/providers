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
- group: auth
  href: https://artifacts.apis.io/petra-power/security/petra-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petra-power-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/petra-power/llms/petra-power-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/petra-power-llms.txt
- group: company
  title: ''
  type: Website
  url: https://petrapower.com/
- group: operate
  title: ''
  type: Support
  url: https://petrapower.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://petrapower.com/press/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/petra-power-llc
created: '2026-07-17'
description: Petra Power is an on-site power generation company based in Solon, Ohio, and backed by Techstars, building rapidly deployable, high-efficiency generation systems positioned as "the next 100GW of on-site power." Its technology runs on natural gas, diesel, or hydrogen, claims up to 3x fuel savings versus conventional generators and turbines, and operates silently and odorlessly for use in populated areas. Target applications include data centers, critical backup power, heavy industry, and utility-scale deployment. Petra Power is a hardware/energy company with no public developer or API surface; this profile is maintained in the API Evangelist network as a company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/petra-power.png
layout: provider
modified: '2026-07-20'
name: Petra Power
nav: Providers
network: true
overview: 'Petra Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Power Generation, Fuel Cells, and On-Site Power.


  Petra Power''s developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.1
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/petra-power/petra-power-2026-09-02T151121.png
security:
- kind: domain-security
  name: Petra Power Domain Security
  slug: petra-power-domain-security
  summary_line: TLSv1.3 · DMARC
slug: petra-power
tags:
- Company
- Energy
- Power Generation
- Fuel Cells
- On-Site Power
- Backup Power
- Data Center
- Clean Energy
website: https://petrapower.com/
---
