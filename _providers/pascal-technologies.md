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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pascal-technologies/hosts/pascal-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pascal-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/pascal-technologies/vendors/pascal-technologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pascal-technologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pascal-technologies/security/pascal-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pascal-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pascal.cool/
- group: company
  title: ''
  type: Newsroom
  url: https://pascal.cool/news
- group: company
  title: ''
  type: Careers
  url: https://pascal.cool/careers
- group: operate
  title: ''
  type: Contact
  url: https://pascal.cool/contact
coverage:
  checked: '2026-12-23'
  detail: Pascal (pascal.cool) sells solid-refrigerant cooling hardware; its Squarespace site's 9 sitemap pages (home, tech, company, articles, news, careers, contact) name no API, developer docs, SDK or contract, and no spec answered on pascal.cool, pascaltechnology.com or their api. hosts.
  evidence:
  - status: 200
    url: https://pascal.cool/
  - status: 200
    url: https://pascal.cool/sitemap.xml
  - status: 200
    url: https://pascal.cool/company
  - status: 200
    url: https://pascaltechnology.com
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: Pascal (listed on secondary markets as Pascal Technologies) is a Watertown, Massachusetts climate-tech company founded in 2023 out of Professor Jarad Mason's research group at Harvard University by Dr. Adam Slavney, Dr. Jinyoung Seo and Professor Mason. It builds high-efficiency, low-emission cooling systems around low-pressure solid (barocaloric) refrigerants -- leak-free, nonflammable materials that heat and cool in response to pressure changes -- to replace HFC refrigerant gases, starting with commercial refrigeration. Pascal publishes no public API, developer portal or developer documentation.
image: https://static1.squarespace.com/static/6ac5653d6cb694327f00f8b4/t/6ac56a0f9c225e2977143b60/1791322639955/PascalRefreshPurple+%287%29.png?format=1500w
layout: provider
modified: '2026-12-23'
name: Pascal
nav: Providers
network: true
overview: Pascal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Cooling, Refrigeration, and Solid Refrigerants.
plans:
- name: Pascal Plans Pricing
  plan_count: 0
  slug: pascal-technologies-plans-pricing
random_paper: 37
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.31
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
    developer_ergonomics: 0.0
    discoverability: 50.0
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
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pascal Domain Security
  slug: pascal-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pascal-technologies
tags:
- Company
- Climate Tech
- Cooling
- Refrigeration
- Solid Refrigerants
- HVAC
- Clean Energy
website: https://pascal.cool/
---
