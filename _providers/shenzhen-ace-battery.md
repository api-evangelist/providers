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
    rate_limit_signal: documented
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
- group: other
  href: https://artifacts.apis.io/shenzhen-ace-battery/hosts/shenzhen-ace-battery-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shenzhen-ace-battery-hosts.yml
- group: auth
  href: https://artifacts.apis.io/shenzhen-ace-battery/security/shenzhen-ace-battery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shenzhen-ace-battery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.acebattery.com/
- group: company
  title: ''
  type: About
  url: https://www.acebattery.com/pages/Company-Profile
- group: operate
  title: ''
  type: Support
  url: https://www.acebattery.com/pages/Contact-Us
- group: company
  title: ''
  type: Blog
  url: https://www.acebattery.com/blogs/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acebattery.com/pages/Privacy-Policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.acebattery.com/pages/certification-and-compliance
created: '2026-12-21'
description: ACE Battery (Shenzhen ACE Battery Co., Ltd.) is a lithium-ion battery and energy storage manufacturer headquartered in Shenzhen, Guangdong, China. It designs and produces LiFePO4 battery cells, modules and packs and offers custom and ODM energy storage solutions for residential, commercial and industrial applications, backed by in-house engineering, intelligent manufacturing, battery testing labs and certification and compliance programs. No public developer API, documentation portal or SDK is published on its website.
layout: provider
modified: '2026-12-24'
name: ACE Battery
nav: Providers
network: true
overview: 'ACE Battery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Batteries, Lithium-Ion, Energy Storage, and LiFePO4.


  ACE Battery''s developer surface includes support, engineering blog, and 6 more developer resources.'
plans:
- name: ACE Battery Plans Pricing
  plan_count: 0
  slug: shenzhen-ace-battery-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: ACE Battery Rate Limits
  slug: shenzhen-ace-battery-rate-limits
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 13.2
      score: 8.9
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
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
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ACE Battery Domain Security
  slug: shenzhen-ace-battery-domain-security
  summary_line: DNSSEC · DMARC
slug: shenzhen-ace-battery
tags:
- Company
- Batteries
- Lithium-Ion
- Energy Storage
- LiFePO4
- Manufacturing
- China
website: https://www.acebattery.com/
---
