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
- description: ZeroRISC provides an API platform for chip design, provisioning and management, as described on the Get Started page.
  name: ZeroRISC API
  slug: zerorisc-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/zerorisc/hosts/zerorisc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zerorisc-hosts.yml
- group: other
  href: https://artifacts.apis.io/zerorisc/vendors/zerorisc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zerorisc-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zerorisc.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.zerorisc.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zerorisc
- group: auth
  href: https://artifacts.apis.io/zerorisc/security/zerorisc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerorisc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zerorisc.com/
created: '2026-12-25'
description: ZeroRISC provides open-source silicon and end‑to‑end supply‑chain security for chips, offering design‑time IP, verifiable provisioning, and lifecycle management. Their platform enables post‑quantum ready hardware, transparent verification, and compliance with standards such as FIPS 140‑3, targeting markets from IoT to data‑center chiplets.
layout: provider
modified: '2026-12-25'
name: zeroRISC
nav: Providers
network: true
overview: 'zeroRISC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open‑source silicon, Post-Quantum Security, Device lifecycle management, IoT, and Automotive.


  zeroRISC''s developer surface includes getting-started guide, engineering blog, and 5 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: zeroRISC Domain Security
  slug: zerorisc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zerorisc
tags:
- Open‑source silicon
- Post-Quantum Security
- Device lifecycle management
- IoT
- Automotive
- Data Center
- Secure hardware
website: https://www.zerorisc.com/
---
