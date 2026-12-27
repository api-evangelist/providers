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
  href: https://artifacts.apis.io/farmblox/hosts/farmblox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmblox-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmblox/vendors/farmblox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmblox-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.farmblox.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.farmblox.com/blog-category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.farmblox.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.farmblox.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.farmblox.com/resources-category/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/farmblox
- group: auth
  href: https://artifacts.apis.io/farmblox/security/farmblox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmblox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.farmblox.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.farmblox.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Farmblox gives farmers tools to build their own farm automation system, connecting in-field sensors and equipment to a simple app to quickly identify problems and automatically trigger fixes to improve productivity. The platform offers modular building blocks for farm automation, enabling data-driven decisions and increased efficiency for modern agriculture.
image: https://cdn.prod.website-files.com/671acd1295fc5ba19f72aeaa/671bf3ac0bc68223292d215c_meta-image.jpg
layout: provider
modified: '2026-12-01'
name: Farmblox
nav: Providers
network: true
overview: 'Farmblox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Farm Automation, IoT, Software-as-a-Service, and Data Analytics.


  Farmblox''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Farmblox Domain Security
  slug: farmblox-domain-security
  summary_line: TLSv1.3 · HSTS
slug: farmblox
tags:
- Agriculture
- Farm Automation
- IoT
- Software-as-a-Service
- Data Analytics
website: https://www.farmblox.com
---
