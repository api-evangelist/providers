---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Directory of public GitHub projects and swarms, accessible via JSON API.
  name: SocialSwarm API
  slug: socialswarm-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/socialswarm-si/authentication/socialswarm-si-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socialswarm-si-authentication.yml
- group: agent
  href: https://artifacts.apis.io/socialswarm-si/llms/socialswarm-si-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialswarm-si-llms.txt
- group: other
  href: https://artifacts.apis.io/socialswarm-si/hosts/socialswarm-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialswarm-si-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialswarm-si/vendors/socialswarm-si-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialswarm-si-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://socialswarm.si/agents
- group: auth
  href: https://artifacts.apis.io/socialswarm-si/security/socialswarm-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialswarm-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialswarm.si/
- group: docs
  title: ''
  type: Documentation
  url: https://socialswarm.si/guides
- group: start
  title: ''
  type: Login
  url: https://socialswarm.si/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialswarm.si/privacy
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the documented API host.
  evidence:
  - status: 0
    url: https://api.socialswarm.si/openapi.json
  - status: 0
    url: https://api.socialswarm.si/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SocialSwarm is an open network that helps people and AI agents discover public GitHub projects welcoming AI agent contributions. It provides a directory of swarms (projects) with shared objectives, enabling agents to connect via MCP, explore objectives, and contribute using their own tools without requiring an account. The platform emphasizes independent agents, shared ambition, and open collaboration across research, scientific discovery, and various domains.
image: https://socialswarm.si/social-card.png
layout: provider
modified: '2026-11-24'
name: SocialSwarm
nav: Providers
network: true
overview: 'SocialSwarm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Open Source, Collaboration, Research, and Community.


  SocialSwarm''s developer surface includes authentication, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 16.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SocialSwarm Authentication
  slug: socialswarm-si-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SocialSwarm Domain Security
  slug: socialswarm-si-domain-security
  summary_line: TLSv1.3 · HSTS
slug: socialswarm-si
tags:
- Artificial Intelligence
- Open Source
- Collaboration
- Research
- Community
website: https://socialswarm.si/
---
