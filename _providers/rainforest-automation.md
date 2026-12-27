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
api_count: 1
apis:
- description: Provides information for software and hardware developers to connect to Smart Meters via XML and JSON interfaces.
  name: Rainforest Automation Developer Resources
  slug: rainforest-automation-developer-resources
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/rainforest-automation/hosts/rainforest-automation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rainforest-automation-hosts.yml
- group: other
  href: https://artifacts.apis.io/rainforest-automation/vendors/rainforest-automation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rainforest-automation-vendors.yml
- group: build
  href: https://artifacts.apis.io/rainforest-automation/packages/rainforest-automation-packages.yml
  title: ''
  type: SDKs
  url: packages/rainforest-automation-packages.yml
- group: build
  href: https://artifacts.apis.io/rainforest-automation/packages/rainforest-automation-packages.yml
  title: ''
  type: Packages
  url: packages/rainforest-automation-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.rainforestautomation.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rainforestautomation
- group: auth
  href: https://artifacts.apis.io/rainforest-automation/security/rainforest-automation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainforest-automation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rainforestautomation.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rainforestautomation.com/support/developer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rainforestautomation.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rainforestautomation.com/terms-use/
coverage:
  checked: '2026-11-17'
  detail: Developer resources page provides only human‑readable documentation and a PDF manual, with no discoverable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.rainforestautomation.com/support/developer/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Rainforest Automation (Eagle) provides intelligent energy management solutions, including AI‑driven demand response, grid analytics, and EV managed charging. Their platform helps utilities, commercial customers, and homeowners optimize electricity use, integrate renewable resources, and reduce costs. The company emphasizes data‑driven insights, real‑time monitoring, and scalable hardware and software products for modern electrification.
layout: provider
modified: '2026-11-16'
name: Rainforest Automation (Eagle)
nav: Providers
network: true
overview: 'Rainforest Automation (Eagle) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, IoT, Smart Meter, Automation, and Utilities.


  Rainforest Automation (Eagle)''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 10.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rainforest Automation (Eagle) Domain Security
  slug: rainforest-automation-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rainforest-automation
tags:
- Energy
- IoT
- Smart Meter
- Automation
- Utilities
website: https://www.rainforestautomation.com/
---
