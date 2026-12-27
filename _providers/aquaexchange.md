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
  href: https://artifacts.apis.io/aquaexchange/hosts/aquaexchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aquaexchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/aquaexchange/vendors/aquaexchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aquaexchange-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aquaexchange.com/TermsAndConditions.html
- group: start
  title: ''
  type: Login
  url: https://app.aquaexchange.com/admin/login/?next=/admin/
- group: company
  title: ''
  type: Blog
  url: https://blog.aquaexchange.com/
- group: auth
  href: https://artifacts.apis.io/aquaexchange/security/aquaexchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aquaexchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aquaexchange.com
- group: commercial
  href: https://artifacts.apis.io/aquaexchange/terms/aquaexchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aquaexchange-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/aquaexchange/data-license/aquaexchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aquaexchange-data-license.yml
coverage:
  checked: 2026-09-25
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found after probing known API hosts.
  evidence:
  - status: 0
    url: https://api.aquaexchange.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-25'
description: Aquaexchange is an IT solution company focused on transforming aquaculture through innovative IoT technology and data‑driven insights. Their platform offers farmers comprehensive, affordable tools to enhance productivity, sustainability, and resource efficiency in fish and shrimp farming. Founded in 2020, Aquaexchange provides services ranging from farm monitoring to data analytics, aiming to promote smarter, sustainable farm management worldwide.
layout: provider
modified: '2026-09-25'
name: Aquaexchange
nav: Providers
network: true
overview: 'Aquaexchange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aquaculture, IoT, Sustainable Farming, and AgTech.


  Aquaexchange''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aquaexchange/aquaexchange-2026-10-11T100108.png
security:
- kind: domain-security
  name: Aquaexchange Domain Security
  slug: aquaexchange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aquaexchange
tags:
- Company
- Aquaculture
- IoT
- Sustainable Farming
- AgTech
website: https://aquaexchange.com
---
