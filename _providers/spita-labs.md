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
- group: other
  href: https://artifacts.apis.io/spita-labs/hosts/spita-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spita-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/spita-labs/vendors/spita-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spita-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spita-labs/security/spita-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spita-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spitalabs.com
- group: company
  title: ''
  type: Careers
  url: https://www.spitalabs.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spita/
coverage:
  checked: '2026-12-23'
  detail: www.spitalabs.com (SPARC backplane, SPARC OS desktop app, H1-H3 routing modules) links to no docs, API reference or SDK, docs.spitalabs.com and api.spitalabs.com return 404, and the spita-labs GitHub org (created 2026-12-13, unverified) has zero public repos, so there's no published contract.
  evidence:
  - status: 404
    url: https://docs.spitalabs.com/
  - status: 404
    url: https://api.spitalabs.com/
  - status: 404
    url: https://www.spitalabs.com/docs
  - status: 200
    url: https://www.spitalabs.com
  - status: 200
    url: https://www.spitalabs.com/sparc-os
  - status: 200
    url: https://www.spitalabs.com/careers
  - status: 200
    url: https://www.linkedin.com/company/spita/
  - status: 200
    url: https://www.spitalabs.com/social/spita-labs-v1
  - status: 404
    url: https://www.spitalabs.com/privacy
  - status: 404
    url: https://www.spitalabs.com/terms
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'SPITA Labs, Inc. is a Y Combinator-backed hardware company building networking for power and data. Its first product, SPARC, is a robotics backplane with plug-in cards whose power and signal connections are set in software. SPARC OS is the desktop app for macOS, Windows and Linux that shows every card, pin and connection and routes signals (I2C, UART, SPI, CAN and others) over USB. The company also builds routing modules: H1 FPGA, H2 hybrid and H3 ASIC. It starts with robotics and plans to move into the data center. Its site does not publish a public API, developer docs or SDKs.'
image: https://www.spitalabs.com/social/spita-labs-v1
layout: provider
modified: '2026-12-23'
name: SPITA Labs
nav: Providers
network: true
overview: SPITA Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Robotics, Networking, and Power Distribution.
plans:
- name: SPITA Labs Plans Pricing
  plan_count: 0
  slug: spita-labs-plans-pricing
random_paper: 8
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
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
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SPITA Labs Domain Security
  slug: spita-labs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spita-labs
tags:
- Company
- Hardware
- Robotics
- Networking
- Power Distribution
- FPGA
- Y Combinator
website: https://www.spitalabs.com
---
