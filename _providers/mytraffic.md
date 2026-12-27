---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Public API documentation for MyTraffic location intelligence platform.
  name: MyTraffic API
  slug: mytraffic-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mytraffic/plans/mytraffic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mytraffic-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mytraffic/llms/mytraffic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mytraffic-llms.txt
- group: other
  href: https://artifacts.apis.io/mytraffic/hosts/mytraffic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mytraffic-hosts.yml
- group: other
  href: https://artifacts.apis.io/mytraffic/vendors/mytraffic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mytraffic-vendors.yml
- group: build
  href: https://artifacts.apis.io/mytraffic/packages/mytraffic-packages.yml
  title: ''
  type: SDKs
  url: packages/mytraffic-packages.yml
- group: build
  href: https://artifacts.apis.io/mytraffic/packages/mytraffic-packages.yml
  title: ''
  type: Packages
  url: packages/mytraffic-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mytraffic.io/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mytraffic.io/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mytraffic.io/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.mytraffic.io/en/press
- group: company
  title: ''
  type: Blog
  url: https://www.mytraffic.io/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MYTRAFFIC
- group: auth
  href: https://artifacts.apis.io/mytraffic/security/mytraffic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mytraffic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mytraffic.io/en
created: '2026-12-16'
description: MyTraffic provides location intelligence solutions that turn complex real‑world signals into clear, actionable data. Their platform helps businesses make smarter decisions about retail, restaurants, franchising, commercial real‑estate, and more by analyzing footfall, demographics, and market trends. With products like Gini, DataLibrary, AudienceLabs, and SmartMonitor, they serve over 600 clients across Europe and the US, offering insights to reduce risk, optimize site selection, and improve marketing effectiveness.
image: https://cdn.prod.website-files.com/662f5870f0c828bf08df0e6d/69a5b0f732b0bed935ce0221_Website%20Opengraph.png
layout: provider
modified: '2026-12-16'
name: Mytraffic
nav: Providers
network: true
overview: 'Mytraffic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Location Intelligence, Geospatial Analytics, Retail, Real Estate, and Advertising.


  Mytraffic''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Mytraffic Plans Pricing
  plan_count: 2
  slug: mytraffic-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 13.3
      score: 10.2
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mytraffic Domain Security
  slug: mytraffic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mytraffic
tags:
- Location Intelligence
- Geospatial Analytics
- Retail
- Real Estate
- Advertising
- Consumer Packaged Goods
- Public Sector
website: https://www.mytraffic.io/en
---
