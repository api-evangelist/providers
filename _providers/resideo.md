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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/resideo/llms/resideo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resideo-llms.txt
- group: agent
  href: https://artifacts.apis.io/resideo/well-known/resideo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resideo-well-known.yml
- group: other
  href: https://artifacts.apis.io/resideo/hosts/resideo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resideo-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.resideo.com/us/en/corporate/legal/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.resideo.com/us/en/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.resideo.com/
- group: auth
  title: ''
  type: Security
  url: https://www.resideo.com/us/en/pro/products/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.resideo.com/us/en/corporate/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.resideo.com/us/en/corporate/newsroom/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.resideo.com/
- group: auth
  href: https://artifacts.apis.io/resideo/security/resideo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resideo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resideo.com
coverage:
  checked: '2026-12-14'
  detail: GraphQL endpoint returns only error messages and no schema, and docs are JavaScript-rendered without machine-readable spec.
  evidence:
  - status: 200
    url: https://customer.resideo.com/api/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Resideo is a leading smart home technology company that designs, manufactures, and delivers innovative connected devices and solutions for residential comfort, security, and energy efficiency. Their portfolio includes thermostats, security systems, water leak detectors, and other IoT products that integrate with major voice assistants and mobile platforms, enabling homeowners to monitor and control their environments remotely. Resideo leverages data analytics and cloud services to provide actionable insights, improve device performance, and enhance user experiences across its ecosystem.
layout: provider
modified: '2026-12-14'
name: Resideo
nav: Providers
network: true
overview: 'Resideo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, IoT, Connected Devices, and Energy Efficiency.


  Resideo''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 13.2
      score: 15.6
      weight: 0.15
    base: 14.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resideo Domain Security
  slug: resideo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resideo
tags:
- Company
- Smart Home
- IoT
- Connected Devices
- Energy Efficiency
website: https://resideo.com
---
