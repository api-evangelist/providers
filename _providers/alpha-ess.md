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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to AlphaESS data and operations.
  name: AlphaESS GraphQL API
  slug: alphaess-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/alpha-ess/llms/alpha-ess-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alpha-ess-llms.txt
- group: agent
  href: https://artifacts.apis.io/alpha-ess/well-known/alpha-ess-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alpha-ess-well-known.yml
- group: other
  href: https://artifacts.apis.io/alpha-ess/hosts/alpha-ess-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alpha-ess-hosts.yml
- group: other
  href: https://artifacts.apis.io/alpha-ess/vendors/alpha-ess-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alpha-ess-vendors.yml
- group: build
  href: https://artifacts.apis.io/alpha-ess/packages/alpha-ess-packages.yml
  title: ''
  type: SDKs
  url: packages/alpha-ess-packages.yml
- group: build
  href: https://artifacts.apis.io/alpha-ess/packages/alpha-ess-packages.yml
  title: ''
  type: Packages
  url: packages/alpha-ess-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alphaess.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.alphaess.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.alphaess.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alphaess.com/apps/alphaess-app/index
- group: docs
  title: ''
  type: Documentation
  url: https://dev.alphaess.com/
- group: auth
  href: https://artifacts.apis.io/alpha-ess/security/alpha-ess-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpha-ess-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alphaess.com/
created: '2026-11-16'
description: AlphaESS provides battery energy storage solutions for residential, commercial, and utility-scale applications. Their product lineup includes modular battery packs, EV chargers, and solar integration systems, managed through the AlphaCloud monitoring platform. The company emphasizes renewable energy adoption, offering customizable storage capacities and professional support to help customers optimize energy use and reduce reliance on the grid.
layout: provider
modified: '2026-11-16'
name: AlphaESS
nav: Providers
network: true
overview: 'AlphaESS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Storage, Battery, and Renewables.


  AlphaESS''s developer surface includes engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.2
      score: 10.6
      weight: 0.15
    base: 14.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alpha-ess/alpha-ess-2026-12-08T192022.png
security:
- kind: domain-security
  name: AlphaESS Domain Security
  slug: alpha-ess-domain-security
  summary_line: TLSv1.3 · HSTS
slug: alpha-ess
tags:
- Company
- Energy
- Storage
- Battery
- Renewables
website: https://alphaess.com/
---
