---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Anonymous Streamable HTTP MCP server (adrian-foehl-perspective) with one read-only tool, adrian_perspective, which takes a topic (pilot, delegation, discovery, assumptions, memory, evaluation) and a l
  name: Adrian Föhl Perspective MCP Server
  slug: adrian-perspective-mcp
- description: Optional read-only A2A 1.0 agent over HTTP+JSON that answers questions about Adrian Föhl’s public projects, writing and experience, grounded in his public website sources; no authentication, per-IP an
  name: Adrian Föhl’s Public AI (A2A Agent)
  slug: public-ai-a2a
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/adrianfoehl-com/rate-limits/adrianfoehl-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adrianfoehl-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/adrianfoehl-com/conventions/adrianfoehl-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adrianfoehl-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adrianfoehl-com/authentication/adrianfoehl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adrianfoehl-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/adrianfoehl-com/lifecycle/adrianfoehl-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adrianfoehl-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adrianfoehl-com/errors/adrianfoehl-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adrianfoehl-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/adrianfoehl-com/llms/adrianfoehl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adrianfoehl-com-llms.txt
- group: other
  href: https://artifacts.apis.io/adrianfoehl-com/a2a/adrianfoehl-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adrianfoehl-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/adrianfoehl-com/hosts/adrianfoehl-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/adrianfoehl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adrianfoehl-com/vendors/adrianfoehl-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/adrianfoehl-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.adrianfoehl.com/
- group: auth
  href: https://artifacts.apis.io/adrianfoehl-com/security/adrianfoehl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adrianfoehl-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.adrianfoehl.com/agent-access.md
- group: company
  title: ''
  type: Blog
  url: https://www.adrianfoehl.com/en/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.adrianfoehl.com/en/feed.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adrianfoehl
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adrianfoehl.com/en/datenschutz
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.adrianfoehl.com/en/impressum
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.adrianfoehl.com/en/datenschutz
- group: other
  title: ''
  type: AITransparency
  url: https://www.adrianfoehl.com/agent-access.md
created: '2026-12-23'
description: 'Adrian Föhl is a Germany-based individual (Aalen) who builds and evaluates AI agents in personal experiments on delegation, discovery, memory and verification, with a professional background in AI strategy in healthcare; the A2A registry listed him as "Adrian Föhl’s AI experiments". His site publishes agent-facing surfaces: an anonymous, read-only remote MCP server exposing an adrian_perspective tool that returns dated evidence from his published experiments, an A2A 1.0 agent card and HTTP+JSON question endpoint, an llms.txt source index, structured JSON profiles and JSON Feeds of his writing.'
image: https://www.adrianfoehl.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.adrianfoehl.com over streamable HTTP; 1 tool listed.
  name: Adrian Föhl MCP Server
  slug: adrian-foehl-perspective
modified: '2026-12-23'
name: Adrian Föhl
nav: Providers
network: true
overview: 'Adrian Föhl is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, MCP, A2A, Agent Evaluation, and AI Strategy.


  Adrian Föhl''s developer surface includes authentication, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Adrian Föhl Plans Pricing
  plan_count: 0
  slug: adrianfoehl-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Adrian Föhl Rate Limits
  slug: adrianfoehl-com-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.97
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Adrian Föhl Authentication
  slug: adrianfoehl-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Adrian Föhl Domain Security
  slug: adrianfoehl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adrianfoehl-com
tags:
- AI Agents
- MCP
- A2A
- Agent Evaluation
- AI Strategy
- AI Governance
- Agent Memory
website: https://www.adrianfoehl.com/
---
