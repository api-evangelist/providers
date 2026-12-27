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
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Waggle provides an AI‑agent search engine API documented at the developer portal.
  name: Waggle API
  slug: waggle-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/waggle-zone/well-known/waggle-zone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waggle-zone-well-known.yml
- group: other
  href: https://artifacts.apis.io/waggle-zone/hosts/waggle-zone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/waggle-zone-hosts.yml
- group: other
  href: https://artifacts.apis.io/waggle-zone/vendors/waggle-zone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/waggle-zone-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://waggle.zone/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://waggle.zone/privacy
- group: start
  title: ''
  type: Login
  url: https://waggle.zone/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Waggle-AI
- group: docs
  title: ''
  type: Documentation
  url: https://waggle.zone/docs
- group: company
  title: ''
  type: Blog
  url: https://waggle.zone/blog
- group: auth
  href: https://artifacts.apis.io/waggle-zone/security/waggle-zone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waggle-zone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waggle.zone/
created: '2026-11-28'
description: Waggle provides an AI‑agent search engine that lets users discover, connect to, and automate workflows with A2A protocol agents. The platform offers free search and chat, with optional accounts for API and MCP access, enabling paid agent interactions via micro‑payments without traditional sign‑ups.
layout: provider
modified: '2026-11-28'
name: Waggle
nav: Providers
network: true
overview: 'Waggle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Agent Discovery, A2A Protocol, Pay-per-use, and Semantic Search.


  Waggle''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Waggle Domain Security
  slug: waggle-zone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waggle-zone
tags:
- AI Agents
- Agent Discovery
- A2A Protocol
- Pay-per-use
- Semantic Search
website: https://waggle.zone/
---
