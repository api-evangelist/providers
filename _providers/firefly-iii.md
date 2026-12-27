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
- group: operate
  title: ''
  type: Support
  url: https://support.firefly-iii.org/
- group: auth
  href: https://artifacts.apis.io/firefly-iii/well-known/firefly-iii-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firefly-iii-support-security.txt
- group: auth
  href: https://artifacts.apis.io/firefly-iii/well-known/firefly-iii-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firefly-iii-security.txt
- group: auth
  href: https://artifacts.apis.io/firefly-iii/well-known/firefly-iii-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firefly-iii-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/firefly-iii/well-known/firefly-iii-demo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firefly-iii-demo-security.txt
- group: auth
  href: https://artifacts.apis.io/firefly-iii/well-known/firefly-iii-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firefly-iii-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/firefly-iii/well-known/firefly-iii-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firefly-iii-well-known.yml
- group: other
  href: https://artifacts.apis.io/firefly-iii/hosts/firefly-iii-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firefly-iii-hosts.yml
- group: other
  href: https://artifacts.apis.io/firefly-iii/vendors/firefly-iii-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firefly-iii-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/firefly-iii/firefly-iii/security
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.firefly-iii.org/
- group: auth
  href: https://artifacts.apis.io/firefly-iii/security/firefly-iii-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firefly-iii-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/firefly-iii/security/firefly-iii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firefly-iii-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firefly-iii.org/
created: '2026-10-26'
description: Firefly III is an open-source personal finance manager that helps users track expenses, manage budgets, and visualize financial data. It offers features such as multi-currency support, transaction import, reporting, and automated budgeting, aiming to provide a self-hosted alternative to commercial finance tools. The project is community-driven and provides a web interface for managing personal finances securely.
layout: provider
modified: '2026-10-26'
name: Firefly III
nav: Providers
network: true
overview: 'Firefly III is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Open Source, Personal Finance, Budgeting, and Community.


  Firefly III''s developer surface includes support, API reference, and 12 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firefly-iii/firefly-iii-2026-11-03T132044.png
security:
- kind: domain-security
  name: Firefly III Domain Security
  slug: firefly-iii-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Firefly III Vulnerability Disclosure
  slug: firefly-iii-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: firefly-iii
tags:
- Finance
- Open Source
- Personal Finance
- Budgeting
- Community
website: https://firefly-iii.org/
---
