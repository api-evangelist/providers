---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/faircom/plans/faircom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faircom-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/faircom/sandbox/faircom-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/faircom-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/faircom/authentication/faircom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/faircom-authentication.yml
- group: other
  href: https://artifacts.apis.io/faircom/hosts/faircom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faircom-hosts.yml
- group: other
  href: https://artifacts.apis.io/faircom/vendors/faircom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faircom-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.faircom.com/tickets-view
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.faircom.com/company/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.faircom.com/products/edge/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.faircom.com/learn/news
- group: company
  title: ''
  type: Blog
  url: https://www.faircom.com/learn/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.faircom.com/en_US/faircom-standalone-sql/application-data-setup
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.faircom.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FairCom
- group: auth
  href: https://artifacts.apis.io/faircom/security/faircom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faircom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.faircom.com
coverage:
  checked: '2026-12-01'
  detail: Documentation is provided as HTML pages without any machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://documentation.faircom.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Faircom is a technology company that provides data integration and management solutions for enterprises. It offers a suite of products and services designed to help organizations securely store, process, and analyze large volumes of data across multiple environments. Faircom focuses on delivering high-performance, scalable platforms that support real-time data streaming, analytics, and compliance requirements. The company serves industries such as finance, healthcare, and logistics, aiming to enable digital transformation through robust data infrastructure.
image: https://cdn.prod.website-files.com/65021260e4fae0ddc09307a3/660c768dad9de884b85d50e4_793dd603245daa81eec10189c823290e_FairCom-Growth-Colors-Open-Graph.png
layout: provider
modified: '2026-12-01'
name: Faircom
nav: Providers
network: true
overview: 'Faircom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Integration, Enterprise Software, Real-Time Analytics, and Cloud.


  Faircom''s developer surface includes sandbox, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 8 more developer resources.'
plans:
- name: Faircom Plans Pricing
  plan_count: 3
  slug: faircom-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 23.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Faircom Authentication
  slug: faircom-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Faircom Domain Security
  slug: faircom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: faircom
tags:
- Company
- Data Integration
- Enterprise Software
- Real-Time Analytics
- Cloud
website: https://www.faircom.com
---
