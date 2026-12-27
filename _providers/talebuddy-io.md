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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Talebuddy provides AI‑powered writing assistance APIs documented in the Guides section.
  name: Talebuddy API
  slug: talebuddy-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/talebuddy-io/conformance/talebuddy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talebuddy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/talebuddy-io/llms/talebuddy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talebuddy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/talebuddy-io/mcp/talebuddy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/talebuddy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/talebuddy-io/well-known/talebuddy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talebuddy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/talebuddy-io/hosts/talebuddy-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talebuddy-io-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://talebuddy.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://talebuddy.io/guides
- group: auth
  href: https://artifacts.apis.io/talebuddy-io/security/talebuddy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talebuddy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talebuddy.io/
- group: operate
  title: ''
  type: Support
  url: https://talebuddy.io/help-center
- group: company
  title: ''
  type: Blog
  url: https://talebuddy.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kadima-tech
- group: commercial
  title: ''
  type: Pricing
  url: https://talebuddy.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://talebuddy.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talebuddy.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://talebuddy.io/api/mcp
  - status: 200
    url: https://talebuddy.io/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Talebuddy provides an AI‑powered writing companion that tracks characters, places, objects and plot details across a story, offering real‑time suggestions, continuity checks, translation, and editorial assistance. It aims to help authors, game creators, and storytellers maintain consistency and overcome writer’s block without leaving the writing interface.
image: https://talebuddy.io/landing/hero-buddies.webp
layout: provider
mcp_servers:
- description: Remote MCP server at talebuddy.io requiring OAuth.
  name: Talebuddy MCP Server
  slug: talebuddy-io-mcp-yml
modified: '2026-11-26'
name: Talebuddy
nav: Providers
network: true
overview: 'Talebuddy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Writing, Artificial Intelligence, Storytelling, Author Tools, and Companion.


  Talebuddy''s developer surface includes documentation, support, engineering blog, pricing, and 11 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 19.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.32
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 4.8
  previous_composite: 20.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Talebuddy Domain Security
  slug: talebuddy-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: talebuddy-io
tags:
- Writing
- Artificial Intelligence
- Storytelling
- Author Tools
- Companion
website: https://talebuddy.io/
---
