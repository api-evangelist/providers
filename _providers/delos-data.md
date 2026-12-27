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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/delos-data/well-known/delos-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delos-data-well-known.yml
- group: other
  href: https://artifacts.apis.io/delos-data/hosts/delos-data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delos-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/delos-data/vendors/delos-data-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delos-data-vendors.yml
- group: auth
  href: https://artifacts.apis.io/delos-data/security/delos-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delos-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.delosdata.com/
- group: company
  title: ''
  type: About
  url: https://www.delosdata.com/about
- group: other
  title: ''
  type: Product
  url: https://www.delosdata.com/product
- group: company
  title: ''
  type: Newsroom
  url: https://www.delosdata.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.delosdata.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.delosdata.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.delosdata.com/hc/en-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/delosdata/
- group: other
  title: ''
  type: X
  url: https://x.com/delosdata
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCBeQYO11P9GFCo5ajGZRmGA
created: '2026-12-15'
description: 'Delos Data (Delos Data Inc., Palo Alto, California) builds resilient data movement and interconnect infrastructure for agentic AI and inference workloads. Its Delos Nonstop AI(TM) portfolio combines software, systems and silicon: Nonstop AI Clusters for cluster management and observability, the Nonstop AI Server for disaggregated scale-up connectivity, the Nonstop AI Data Interface silicon and I/O chiplet that link GPUs, XPUs, accelerators, memory and storage into one low-latency domain, and MoXI, its Mixture of "X" Infrastructure reference architecture. The company is backed by Matrix and other investors. Delos Data publishes no public API; its customer documentation portal requires sign-in.'
image: https://www.delosdata.com/images/top-nav/top-nav-logo.svg
layout: provider
modified: '2026-12-15'
name: Delos Data
nav: Providers
network: true
overview: 'Delos Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Infrastructure, Interconnect, and Data Movement.


  Delos Data''s developer surface includes documentation, YouTube channel, and 12 more developer resources.'
plans:
- name: Delos Data Plans Pricing
  plan_count: 0
  slug: delos-data-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Delos Data Rate Limits
  slug: delos-data-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Delos Data Domain Security
  slug: delos-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: delos-data
tags:
- Company
- Artificial Intelligence
- AI Infrastructure
- Interconnect
- Data Movement
- Inference
- Semiconductors
- Networking
website: https://www.delosdata.com/
---
