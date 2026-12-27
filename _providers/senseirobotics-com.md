---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
  score: 10.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Customer data API used by the sensei-cli client to list and download dataset files and to query and download robot training-data collection episodes and sessions, filtered by device, operator, task, s
  name: Sensei Data API
  slug: sensei-data-api
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/senseirobotics-com/cli/senseirobotics-com-cli.yml
  title: ''
  type: CLI
  url: cli/senseirobotics-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/senseirobotics-com/authentication/senseirobotics-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/senseirobotics-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/senseirobotics-com/hosts/senseirobotics-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/senseirobotics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/senseirobotics-com/vendors/senseirobotics-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/senseirobotics-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/senseirobotics-com/packages/senseirobotics-com-packages.yml
  title: ''
  type: SDKs
  url: packages/senseirobotics-com-packages.yml
- group: build
  href: https://artifacts.apis.io/senseirobotics-com/packages/senseirobotics-com-packages.yml
  title: ''
  type: Packages
  url: packages/senseirobotics-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/senseirobotics-com/security/senseirobotics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/senseirobotics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://senseirobotics.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/senseirobotics
- group: start
  title: ''
  type: SignUp
  url: https://senseirobotics.com/beta
- group: operate
  title: ''
  type: Contact
  url: https://senseirobotics.com/request-data
created: '2026-12-23'
description: 'Sensei Robotics (Sensei, Y Combinator Summer 2024, Boston) is a robotics training-data marketplace: it connects robotics companies to a network of paid human operators who collect in-the-wild human-demonstration data on Sensei''s low-cost collection hardware, and fulfils data-generation requests submitted through its site. Customers retrieve datasets and collection episodes and sessions through an API-key-authenticated data API, wrapped by the first-party open-source sensei-cli Python command-line tool.'
layout: provider
modified: '2026-12-23'
name: Sensei Robotics
nav: Providers
network: true
overview: 'Sensei Robotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Training Data, Data Marketplace, and Machine Learning.


  Sensei Robotics'' developer surface includes CLI, authentication, signup flow, and 8 more developer resources.'
plans:
- name: Sensei Robotics Plans Pricing
  plan_count: 0
  slug: senseirobotics-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Sensei Robotics Rate Limits
  slug: senseirobotics-com-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 16.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 62.5
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sensei Robotics Authentication
  slug: senseirobotics-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sensei Robotics Domain Security
  slug: senseirobotics-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: senseirobotics-com
tags:
- Company
- Robotics
- Training Data
- Data Marketplace
- Machine Learning
- Datasets
- Y Combinator
website: https://senseirobotics.com
---
