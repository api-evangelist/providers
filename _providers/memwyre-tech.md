---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Memwyre provides an AI memory platform with a Model Context Protocol (MCP) server for real‑time access. Documentation is hosted at https://docs.memwyre.tech/.
  name: Memwyre API
  slug: memwyre-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/memwyre-tech/plans/memwyre-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memwyre-tech-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/memwyre-tech/llms/memwyre-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memwyre-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/memwyre-tech/a2a/memwyre-tech-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/memwyre-tech-a2a.yml
- group: agent
  href: https://artifacts.apis.io/memwyre-tech/mcp/memwyre-tech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/memwyre-tech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/memwyre-tech/well-known/memwyre-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memwyre-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/memwyre-tech/hosts/memwyre-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memwyre-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/memwyre-tech/vendors/memwyre-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memwyre-tech-vendors.yml
- group: auth
  href: https://artifacts.apis.io/memwyre-tech/security/memwyre-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memwyre-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memwyre.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.memwyre.tech/
- group: commercial
  title: ''
  type: Pricing
  url: https://memwyre.tech/pricing
- group: company
  title: ''
  type: About
  url: https://memwyre.tech/about
- group: company
  title: ''
  type: Blog
  url: https://memwyre.tech/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memwyre.tech/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memwyre.tech/terms
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://memwyre.tech/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.memwyre.tech/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.memwyre.tech/.well-known/skills/index.json
coverage:
  checked: '2026-11-18'
  detail: Docs site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.memwyre.tech/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Memwyre is an AI memory platform that provides persistent, shared memory for AI tools, agents, and conversations. It enables developers to capture, store, and retrieve context across multiple applications such as ChatGPT, Claude, Cursor, and custom IDE integrations. The service offers free and paid tiers, supports secure encrypted storage, and includes a Model Context Protocol (MCP) server for real‑time access. Founded by Himansh Shivhare, Memwyre aims to eliminate agent amnesia and streamline context engineering for developers.
image: https://memwyre.tech/sequence/ezgif-frame-015.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.memwyre.tech.
  name: Memwyre MCP Server
  slug: memwyre-tech-mcp-yml
modified: '2026-11-18'
name: Memwyre
nav: Providers
network: true
overview: 'Memwyre is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Platform, and Developers.


  Memwyre''s developer surface includes documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Memwyre Plans Pricing
  plan_count: 3
  slug: memwyre-tech-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memwyre-tech/memwyre-tech-2026-12-08T230729.png
security:
- kind: domain-security
  name: Memwyre Domain Security
  slug: memwyre-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memwyre-tech
tags:
- Company
- Artificial Intelligence
- Memory
- Platform
- Developers
website: https://memwyre.tech/
---
