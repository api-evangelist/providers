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
- group: other
  href: https://artifacts.apis.io/tangfengenergy/hosts/tangfengenergy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tangfengenergy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tangfengenergy/security/tangfengenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tangfengenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tangfengenergy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tangfengenergy.com/index.php/news/
- group: operate
  title: ''
  type: Support
  url: https://en.tangfengenergy.com/index.php/contact_custom/
created: '2026-12-23'
description: Shanghai TangFeng Energy Technology Co., Ltd. (上海唐锋能源科技有限公司), founded in July 2017 as a spin-out of the Institute of Fuel Cells at Shanghai Jiao Tong University, develops and mass-manufactures membrane electrode assemblies (MEA) and catalysts for hydrogen fuel cells and PEM water-electrolysis hydrogen production, including automotive and air-cooled fuel cell MEAs, platinum fuel cell catalysts and iridium electrolysis catalysts. The company publishes a corporate website in Chinese and English; no public developer API, API documentation or developer portal was found on its site.
image: https://www.tangfengenergy.com/wp-content/themes/tangfeng/images/logo.png
layout: provider
modified: '2026-12-24'
name: TangFeng Energy
nav: Providers
network: true
overview: 'TangFeng Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hydrogen, Fuel Cells, Energy, and Clean Energy.


  TangFeng Energy''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TangFeng Energy Domain Security
  slug: tangfengenergy-domain-security
  summary_line: TLSv1.2
slug: tangfengenergy
tags:
- Company
- Hydrogen
- Fuel Cells
- Energy
- Clean Energy
- Manufacturing
- China
website: https://www.tangfengenergy.com/
---
