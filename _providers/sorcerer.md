---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/sorcerer/hosts/sorcerer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sorcerer-hosts.yml
- group: other
  href: https://artifacts.apis.io/sorcerer/vendors/sorcerer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sorcerer-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sorcerer/security/sorcerer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sorcerer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sorcerer.earth
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sorcerer.earth/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sorcerer-corp
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/sorcerercorp/
coverage:
  checked: '2026-12-23'
  detail: Sorcerer sells its Stratocast airborne-operations forecast through an on-page "request access / discuss tailored solutions" demo form on a three-page Webflow site, with no docs host, no API reference, no llms.txt and only firmware forks (Zephyr, RockBLOCK) in its sorcerer-corp GitHub org.
  evidence:
  - status: 200
    url: https://www.sorcerer.earth/
  - status: 200
    url: https://www.sorcerer.earth/stratocast
  - status: 404
    url: https://www.sorcerer.earth/llms.txt
  - status: 200
    url: https://github.com/sorcerer-corp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sorcerer (Sorcerer Corporation, San Francisco, a Y Combinator-backed company) is deploying a global network of high-altitude weather balloons carrying airborne sensors to collect atmospheric observations over oceans and data-sparse regions, and uses AI modeling to produce higher-resolution regional forecasts. Its first product, Stratocast, is a high-resolution weather forecast designed for airborne operations, offered by request-access and tailored engagement; the company publishes no public developer program, API documentation or machine-readable contract.
image: https://cdn.prod.website-files.com/66be5954bbf7a2e5430e6260/66c16f3519a9bbe9022d1f72_Sorcerer%20Logos-05.png
layout: provider
modified: '2026-12-23'
name: Sorcerer
nav: Providers
network: true
overview: Sorcerer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weather, Forecasting, Atmospheric Data, and Weather Balloons.
plans:
- name: Sorcerer Plans Pricing
  plan_count: 0
  slug: sorcerer-plans-pricing
random_paper: 29
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sorcerer Domain Security
  slug: sorcerer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sorcerer
tags:
- Company
- Weather
- Forecasting
- Atmospheric Data
- Weather Balloons
- Aerospace
- Sensors
- Artificial Intelligence
website: https://sorcerer.earth
---
