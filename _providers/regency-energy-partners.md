---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.regencyenergy.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.energytransfer.com/ — a different registrable domain (regencyenergy.com -> energytransfer.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/regency-energy-partners/security/regency-energy-partners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regency-energy-partners-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regency-energy-partners-lp
- group: company
  title: ''
  type: Website
  url: https://www.regencyenergy.com
- group: company
  title: ''
  type: Website
  url: https://ir.energytransfer.com
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/regency-energy-partners/refs/heads/main/vocabulary/regency-energy-partners-vocabulary.yml
description: 'Regency Energy Partners LP (NYSE: RGP) was a publicly traded master limited partnership focused on midstream natural gas services including gathering, processing, contract compression, treating, and transportation of natural gas, crude oil, and natural gas liquids. Regency operated in North Louisiana, West Texas, and the Mid-Continent region before being acquired by Energy Transfer Partners in a $11 billion transaction in 2015 and merged into Energy Transfer''s broader midstream operations.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regency-energy-partners.png
jsonld:
- class_count: 17
  name: Regency Energy Partners Context
  property_count: 5
  slug: regency-energy-partners-context
layout: provider
modified: '2026-05-02'
name: Regency Energy Partners
nav: Providers
network: true
overview: 'Regency Energy Partners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Midstream, Natural Gas, Energy, Master Limited Partnership, and Oil and Gas.


  The Regency Energy Partners catalog on APIs.io includes 1 JSON-LD context.'
press:
- date: ''
  title: 'American Energy Partners Update: What is McClendon Up ...'
  url: https://www.oilandgas360.com/american-energy-partners-update-mcclendon-now/
- date: ''
  title: Energy Transfer Values Regency At $11.2B In Buyout Deal
  url: https://www.law360.com/articles/614859/energy-transfer-values-regency-at-11-2b-in-buyout-deal
- date: ''
  title: Congratulations to Clint Green on his new role as Chief ...
  url: https://www.facebook.com/EnergyTransferFacts/posts/congratulations-to-clint-green-on-his-new-role-as-chief-executive-officer-at-usa/938561131646612/
- date: ''
  title: Merger with Energy Transfer Partners, LP | Experience
  url: https://www.bakerbotts.com/en/experience/r/regency-energy-partners-lp--merger-with
- date: ''
  title: Regency Energy to buy field services co for $185 million
  url: https://www.reuters.com/article/business/regency-energy-to-buy-field-services-co-for-185-million-idUSTRE67822L/
random_paper: 8
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 13.2
      score: 3.9
      weight: 0.15
    base: 7.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/regency-energy-partners/regency-energy-partners-2026-10-11T125045.png
security:
- kind: domain-security
  name: Regency Energy Partners Domain Security
  slug: regency-energy-partners-domain-security
  summary_line: TLSv1.3 · DMARC
slug: regency-energy-partners
tags:
- Midstream
- Natural Gas
- Energy
- Master Limited Partnership
- Oil and Gas
- Pipelines
- Gathering And Processing
website: https://www.regencyenergy.com
---
