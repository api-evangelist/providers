---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Nim video platform, providing access to video templates and creation tools.
  name: Nim Video API
  slug: nim-video-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/nim/authentication/nim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nim-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nim/llms/nim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nim-llms.txt
- group: agent
  href: https://artifacts.apis.io/nim/well-known/nim-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nim-well-known.yml
- group: other
  href: https://artifacts.apis.io/nim/hosts/nim-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nim-hosts.yml
- group: other
  href: https://artifacts.apis.io/nim/vendors/nim-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nim-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://nim.video/login
- group: docs
  title: ''
  type: Documentation
  url: https://nim.video/blog/guides
- group: company
  title: ''
  type: Blog
  url: https://nim.video/blog
- group: auth
  href: https://artifacts.apis.io/nim/security/nim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nim.video/
created: '2026-12-23'
description: 'Nim is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by signalfire) and added to the network as a stub for full-pipeline profiling.'
image: https://static.nim.video/output/landing/landing-v3/v2/og/og-platform.jpg
layout: provider
modified: '2026-12-23'
name: Nim
nav: Providers
network: true
overview: 'Nim is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Video Generation, Image Generation, Templates, Creators Platform, and AI Models.


  Nim''s developer surface includes authentication, documentation, engineering blog, and 7 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 17.9
      score: 8.9
      weight: 0.15
    base: 13.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nim Authentication
  slug: nim-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nim Domain Security
  slug: nim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nim
tags:
- AI Video Generation
- Image Generation
- Templates
- Creators Platform
- AI Models
- MCP integration
website: https://nim.video/
---
