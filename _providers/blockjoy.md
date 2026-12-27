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
  href: https://artifacts.apis.io/blockjoy/hosts/blockjoy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blockjoy-hosts.yml
- group: other
  href: https://artifacts.apis.io/blockjoy/vendors/blockjoy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blockjoy-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.github.com
- group: start
  title: ''
  type: SignUp
  url: https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F%3Corg-login%3E&source=header
- group: auth
  title: ''
  type: Security
  url: https://github.com/security/advanced-security/code-security
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/why-github
- group: auth
  href: https://artifacts.apis.io/blockjoy/security/blockjoy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockjoy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blockjoy.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/blockjoy/platform
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/blockjoy
coverage:
  checked: '2026-09-29'
  detail: Blockjoy's website serves a JavaScript shell and no machine‑readable API documentation is available.
  evidence:
  - status: 200
    url: https://blockjoy.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-29'
description: Blockjoy provides Web3 infrastructure services, enabling developers to deploy and manage blockchain nodes through its Blockvisor stack. The company offers a suite of tools for protocol configuration, resource isolation, and scalable deployment across private data centers and bare metal servers. Blockjoy aims to simplify blockchain operations for enterprises and developers alike.
image: https://avatars.githubusercontent.com/u/91785009?s=280&v=4
layout: provider
modified: '2026-09-29'
name: Blockjoy
nav: Providers
network: true
overview: 'Blockjoy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Web3, Infrastructure, Blockchain, Node Management, and Open Source.


  Blockjoy''s developer surface includes support, signup flow, pricing, documentation, and 7 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 14.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blockjoy/blockjoy-2026-11-03T122012.png
security:
- kind: domain-security
  name: Blockjoy Domain Security
  slug: blockjoy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blockjoy
tags:
- Web3
- Infrastructure
- Blockchain
- Node Management
- Open Source
website: https://blockjoy.com
---
