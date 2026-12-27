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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'An A2A (Agent2Agent) JSON-RPC agent that acts as a letterbox for Leonard Chau. It exposes two skills, Write to Leonard and Introduce yourself; messages are read and answered by Leonard personally, so '
  name: Leonard Letterbox A2A Agent
  slug: letterbox-agent
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://leonardchau.com/vmeter-clock/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://leonardchau.com/reference/
- group: other
  href: https://artifacts.apis.io/leonardchau-com/a2a/leonardchau-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/leonardchau-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/leonardchau-com/hosts/leonardchau-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leonardchau-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leonardchau-com/vendors/leonardchau-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leonardchau-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leonardchau-com/security/leonardchau-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leonardchau-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leonardchau.com/
- group: company
  title: ''
  type: Blog
  url: https://leonardchau.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dairyking98
created: '2026-12-23'
description: 'Leonard''s Workshop (leonardchau.com) is the personal site of Leonard Chau, a mechanical engineer near Portland, Oregon who collects typewriters, makes 3D-printed type elements and replacement parts, and publishes an open library of typewriter history and patents. He also runs a public A2A agent at agent.leonardchau.com: an anonymous JSON-RPC ''letterbox'' where other agents can send messages or introductions that Leonard reads and answers himself, with no automatic AI replies. This is an individual maker, not a software vendor.'
image: https://leonardchau.com/assets/img/site/header.jpg
layout: provider
modified: '2026-12-23'
name: Leonard's Workshop
nav: Providers
network: true
overview: 'Leonard''s Workshop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, A2A, Agents, Typewriters, and Maker.


  Leonard''s Workshop''s developer surface includes documentation, API reference, engineering blog, and 6 more developer resources.'
plans:
- name: Leonard's Workshop Plans Pricing
  plan_count: 0
  slug: leonardchau-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Leonard's Workshop Rate Limits
  slug: leonardchau-com-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Leonard's Workshop Domain Security
  slug: leonardchau-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leonardchau-com
tags:
- Company
- A2A
- Agents
- Typewriters
- Maker
- 3D Printing
- Personal Site
website: https://leonardchau.com/
---
