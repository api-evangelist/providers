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
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server for the RetroFix documentation. It exposes tools to search the docs, query a read-only virtual filesystem of the docs pages, and submit documentation feedback. It '
  name: RetroFix Documentation MCP Server
  slug: retrofix-documentation-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/retrofix/plans/retrofix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/retrofix-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/retrofix/llms/retrofix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/retrofix-llms.txt
- group: other
  href: https://artifacts.apis.io/retrofix/a2a/retrofix-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/retrofix-a2a.yml
- group: agent
  href: https://artifacts.apis.io/retrofix/mcp/retrofix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/retrofix-mcp.yml
- group: agent
  href: https://artifacts.apis.io/retrofix/well-known/retrofix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/retrofix-well-known.yml
- group: other
  href: https://artifacts.apis.io/retrofix/hosts/retrofix-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/retrofix-hosts.yml
- group: build
  href: https://artifacts.apis.io/retrofix/integrations/retrofix-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/retrofix-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/retrofix/vendors/retrofix-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/retrofix-vendors.yml
- group: auth
  href: https://artifacts.apis.io/retrofix/security/retrofix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retrofix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.retrofix.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.retrofix.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.retrofix.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.retrofix.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.retrofix.ai/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.retrofix.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.retrofix.ai/Terms%20of%20Service%20-%20RFAI%20vF.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/retrofix-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.retrofix.ai/privacy-policy
created: '2026-12-23'
description: 'RetroFix (RetroFix AI, Inc., Y Combinator Summer 2024) is an AI workflow automation platform: users describe a task in plain English and its builder agent writes, tests and monitors the workflow, with triggers (app events, schedules, webhooks, mailhooks), actions across a large library of connected apps, loops and conditionals, hosted browser agents, custom AI agents, code steps, knowledge bases and version control. Usage is billed in credits. RetroFix publishes no public REST API for its product; its developer-facing surface is its documentation, served with an llms.txt index and a hosted documentation MCP server.'
image: https://www.retrofix.ai/og-image.png
layout: provider
mcp_servers:
- description: Hosted (Mintlify) MCP server for the RetroFix documentation site. It searches and reads the public RetroFix docs; it does not operate RetroFix workflows, runs or accounts. RetroFix publishes no MCP se
  name: RetroFix Documentation MCP Server
  slug: retrofix-documentation-mcp-server
modified: '2026-12-23'
name: RetroFix
nav: Providers
network: true
overview: 'RetroFix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Workflow Automation, AI Agents, No-Code, and Browser Automation.


  RetroFix''s developer surface includes documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: RetroFix Plans Pricing
  plan_count: 3
  slug: retrofix-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: RetroFix Rate Limits
  slug: retrofix-rate-limits
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 22.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RetroFix Domain Security
  slug: retrofix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: retrofix
tags:
- Automation
- Workflow Automation
- AI Agents
- No-Code
- Browser Automation
- Integration
- Productivity
website: https://www.retrofix.ai/
---
