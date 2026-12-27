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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, unauthenticated streamable-HTTP Model Context Protocol server (serverInfo corduroy-labs 1.28.1, protocol 2025-06-18) that projects the studio's JSON Feed into two tools, list_updates and get_u
  name: Corduroy Labs MCP Server
  slug: corduroy-labs-mcp
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/corduroy-labs-ai/rate-limits/corduroy-labs-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corduroy-labs-ai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/corduroy-labs-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corduroy-labs-ai/conventions/corduroy-labs-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corduroy-labs-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corduroy-labs-ai/security/corduroy-labs-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/corduroy-labs-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/corduroy-labs-ai/lifecycle/corduroy-labs-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corduroy-labs-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corduroy-labs-ai/conformance/corduroy-labs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corduroy-labs-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corduroy-labs-ai/llms/corduroy-labs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corduroy-labs-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/corduroy-labs-ai/a2a/corduroy-labs-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/corduroy-labs-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/corduroy-labs-ai/mcp/corduroy-labs-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corduroy-labs-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/corduroy-labs-ai/well-known/corduroy-labs-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corduroy-labs-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/corduroy-labs-ai/well-known/corduroy-labs-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corduroy-labs-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/corduroy-labs-ai/hosts/corduroy-labs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corduroy-labs-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/corduroy-labs-ai/integrations/corduroy-labs-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corduroy-labs-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/corduroy-labs-ai/packages/corduroy-labs-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/corduroy-labs-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/corduroy-labs-ai/packages/corduroy-labs-ai-packages.yml
  title: ''
  type: Packages
  url: packages/corduroy-labs-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://corduroy-labs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://corduroy-labs.ai/mcp/
- group: company
  title: ''
  type: Blog
  url: https://corduroy-labs.ai/updates/
- group: other
  title: ''
  type: RSSFeed
  url: https://corduroy-labs.ai/feed.xml
- group: other
  title: ''
  type: JSONFeed
  url: https://corduroy-labs.ai/feed.json
- group: agent
  title: ''
  type: LLMsTxt
  url: https://corduroy-labs.ai/llms.txt
- group: agent
  title: ''
  type: AgentSkills
  url: https://corduroy-labs.ai/skills/
- group: company
  title: ''
  type: About
  url: https://corduroy-labs.ai/about/
- group: operate
  title: ''
  type: Support
  url: https://corduroy-labs.ai/contact/
- group: auth
  href: https://artifacts.apis.io/corduroy-labs-ai/security/corduroy-labs-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corduroy-labs-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corduroy-labs-ai/security/corduroy-labs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corduroy-labs-ai-domain-security.yml
created: '2026-11-04'
description: 'Corduroy Labs is an AI Architecture Studio in Truckee, California (est. 2025) that builds agent-first foundations on open systems for small and mid-size organizations: role inboxes, CRM records, routing, approval gates and workflow automation that people and agents share. It publishes an open library of MIT-licensed Agent Skills, RSS/JSON feeds, an llms.txt, and a public streamable-HTTP MCP server (ai.corduroy-labs/updates, https://corduroy-labs.ai/mcp) that exposes list_updates and get_update over its JSON Feed.'
image: https://corduroy-labs.ai/og.png
json_schemas:
- name: Corduroy Labs Ai Mcp Tools List
  property_count: 0
  slug: corduroy-labs-ai-mcp-tools-list
layout: provider
mcp_servers:
- description: Public, unauthenticated streamable-HTTP MCP server run by Corduroy Labs. It exposes the studio's JSON Feed (https://corduroy-labs.ai/feed.json) as two read-only tools. The docs page lists the transpor
  name: Corduroy Labs MCP Server
  slug: ai-corduroy-labs-mcp
modified: '2026-11-04'
name: Corduroy Labs
nav: Providers
network: true
overview: 'Corduroy Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Agentic Operations, and MCP.


  Corduroy Labs'' developer surface includes documentation, engineering blog, support, and 23 more developer resources.'
plans:
- name: Corduroy Labs Plans Pricing
  plan_count: 0
  slug: corduroy-labs-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Corduroy Labs Rate Limits
  slug: corduroy-labs-ai-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 22.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.0
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 30.2
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Corduroy Labs Authentication
  slug: corduroy-labs-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Corduroy Labs Domain Security
  slug: corduroy-labs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corduroy Labs Vulnerability Disclosure
  slug: corduroy-labs-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: defensive-llm-json-parsing
  slug: corduroy-labs-ai-defensive-llm-json-parsing
  url: https://artifacts.apis.io/corduroy-labs-ai/skills/corduroy-labs-ai-defensive-llm-json-parsing.md
- name: fail-closed-static-deploys
  slug: corduroy-labs-ai-fail-closed-static-deploys
  url: https://artifacts.apis.io/corduroy-labs-ai/skills/corduroy-labs-ai-fail-closed-static-deploys.md
- name: machine-readable-feeds
  slug: corduroy-labs-ai-machine-readable-feeds
  url: https://artifacts.apis.io/corduroy-labs-ai/skills/corduroy-labs-ai-machine-readable-feeds.md
slug: corduroy-labs-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agentic Operations
- MCP
- Agent Skills
- Open Source
- Workflow Automation
- Consulting
website: https://corduroy-labs.ai/
---
