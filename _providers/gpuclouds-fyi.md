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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/gpuclouds-fyi/security/gpuclouds-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gpuclouds-fyi-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/gpuclouds-fyi/llms/gpuclouds-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpuclouds-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/gpuclouds-fyi/a2a/gpuclouds-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gpuclouds-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/gpuclouds-fyi/well-known/gpuclouds-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gpuclouds-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/gpuclouds-fyi/well-known/gpuclouds-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gpuclouds-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/gpuclouds-fyi/hosts/gpuclouds-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gpuclouds-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/gpuclouds-fyi/vendors/gpuclouds-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gpuclouds-fyi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://gpuclouds.fyi/support
- group: company
  title: ''
  type: Newsroom
  url: https://gpuclouds.fyi/news
- group: auth
  href: https://artifacts.apis.io/gpuclouds-fyi/security/gpuclouds-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gpuclouds-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gpuclouds-fyi/security/gpuclouds-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpuclouds-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gpuclouds.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://gpuclouds.fyi/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://gpuclouds.fyi/sponsor
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gpuclouds.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gpuclouds.fyi/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://gpuclouds.fyi/mcp
  - status: 200
    url: https://gpuclouds.fyi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: GPUClouds aggregates and compares GPU cloud providers, offering a searchable directory of services for training and inference. The site provides free, keyless JSON API access to listings, enabling developers to query providers by name, category, location, and features.
image: https://gpuclouds.fyi/og
layout: provider
modified: '2026-11-16'
name: GPUClouds
nav: Providers
network: true
overview: 'GPUClouds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GPU, Cloud, Artificial Intelligence, and Compute.


  GPUClouds'' developer surface includes support, documentation, pricing, and 13 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gpuclouds-fyi/gpuclouds-fyi-2026-12-08T213034.png
security:
- kind: domain-security
  name: GPUClouds Domain Security
  slug: gpuclouds-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GPUClouds Vulnerability Disclosure
  slug: gpuclouds-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gpuclouds-fyi
tags:
- Company
- GPU
- Cloud
- Artificial Intelligence
- Compute
- Marketplace
website: https://gpuclouds.fyi
---
