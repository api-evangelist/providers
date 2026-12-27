---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ubiden/plans/ubiden-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ubiden-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ubiden/llms/ubiden-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubiden-llms.txt
- group: other
  href: https://artifacts.apis.io/ubiden/hosts/ubiden-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ubiden-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ubiden
- group: auth
  href: https://artifacts.apis.io/ubiden/security/ubiden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubiden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ubiden.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ubiden.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.ubiden.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ubiden.com/privacy/app2
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/ubiden
created: '2026-12-24'
description: Ubiden, Inc. (ユビ電株式会社), founded in 2019 and headquartered in Shinjuku, Tokyo, is a Japanese EV charging infrastructure company. It operates WeCharge, an app-based electric vehicle charging service for condominiums, workplaces and hotels, along with environmental value creation. It also helps global companies bring EV charging, energy management, mobility and residential infrastructure solutions to the Japanese market.
image: https://irp.cdn-website.com//5f6ebd3e/dms3rep/multi/opt/yokologo-1920w.png
layout: provider
modified: '2026-12-24'
name: Ubiden
nav: Providers
network: true
overview: 'Ubiden is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Electric Vehicles, Energy, and Mobility.


  Ubiden''s developer surface includes engineering blog, support, and 8 more developer resources.'
plans:
- name: Ubiden Plans Pricing
  plan_count: 5
  slug: ubiden-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Ubiden Rate Limits
  slug: ubiden-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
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
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ubiden Domain Security
  slug: ubiden-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ubiden
tags:
- Company
- EV Charging
- Electric Vehicles
- Energy
- Mobility
- Japan
website: https://www.ubiden.com/
---
