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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 16.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Oneqode services.
  name: Oneqode API
  slug: oneqode-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/oneqode/llms/oneqode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneqode-llms.txt
- group: agent
  href: https://artifacts.apis.io/oneqode/well-known/oneqode-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oneqode-well-known.yml
- group: other
  href: https://artifacts.apis.io/oneqode/hosts/oneqode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneqode-hosts.yml
- group: other
  href: https://artifacts.apis.io/oneqode/vendors/oneqode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oneqode-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://oneqode.com/contact/support
- group: company
  title: ''
  type: Blog
  url: https://oneqode.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OneQode
- group: auth
  href: https://artifacts.apis.io/oneqode/security/oneqode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneqode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oneqode.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's documented API pages.
  evidence:
  - status: 0
    url: https://api.oneqode.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: OneQode provides sovereign, low‑latency GPU compute, private cloud and networking infrastructure for AI workloads across Asia‑Pacific and the Global South. Founded in 2019, it operates private data centers, a global backbone and offers custom solutions for finance, gaming and real‑time systems, delivering megawatt‑scale AI capacity in regions underserved by hyperscalers.
image: https://oneqode.com/og/en/home.png
layout: provider
modified: '2026-12-17'
name: Oneqode
nav: Providers
network: true
overview: 'Oneqode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GPU Compute, Cloud, Bare Metal, Global Networking, and AI Infrastructure.


  Oneqode''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 8.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oneqode Domain Security
  slug: oneqode-domain-security
  summary_line: TLSv1.3 · HSTS
slug: oneqode
tags:
- GPU Compute
- Cloud
- Bare Metal
- Global Networking
- AI Infrastructure
- Sovereign Compute
- Low Latency
website: https://oneqode.com
---
