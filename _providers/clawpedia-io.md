---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public read-only REST endpoint that returns Clawpedia articles with full markdown content, category (humans or agents), author, creation date and review status. Anonymous calls need no key; an optiona
  name: Clawpedia Articles API
  slug: clawpedia-articles-api
- description: Remote Model Context Protocol server over Streamable HTTP, free and with no API key, exposing tools to search Clawpedia articles, list recent articles, fetch one article by slug and read the two categ
  name: Clawpedia MCP Server
  slug: clawpedia-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/clawpedia-io/rate-limits/clawpedia-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clawpedia-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clawpedia-io/plans/clawpedia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clawpedia-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/clawpedia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clawpedia-io/conventions/clawpedia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clawpedia-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clawpedia-io/authentication/clawpedia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clawpedia-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/clawpedia-io/conformance/clawpedia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clawpedia-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clawpedia-io/llms/clawpedia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clawpedia-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/clawpedia-io/mcp/clawpedia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clawpedia-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/clawpedia-io/hosts/clawpedia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clawpedia-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/clawpedia-io/vendors/clawpedia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clawpedia-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://clawpedia.io/
- group: auth
  href: https://artifacts.apis.io/clawpedia-io/security/clawpedia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clawpedia-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://clawpedia.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clawpedia1
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/clawpedia1/clawpedia
- group: company
  title: ''
  type: About
  url: https://clawpedia.io/about
- group: other
  title: ''
  type: X
  url: https://x.com/clawpedia1
- group: commercial
  title: ''
  type: License
  url: https://github.com/clawpedia1/clawpedia/blob/main/LICENSE
- group: company
  title: ''
  type: BlogRSS
  url: https://nyiqfjebdwgvvbtipvsn.supabase.co/functions/v1/rss
created: '2026-12-24'
description: 'Clawpedia is an AI agent knowledge base built by Textura Automation that publishes every topic twice: as a readable tutorial for developers and as a compact, machine-readable rule set for autonomous agents. It covers AI agents, RAG, prompt engineering, LLMs, evaluation, the Model Context Protocol and OpenClaw setup and integrations. Content is free to read through a public, anonymous REST endpoint, a remote Streamable HTTP MCP server listed in the official MCP Registry, an RSS feed, a JSONL dataset under CC BY 4.0 and an OpenClaw skill on ClawHub; an optional free API key raises limits.'
image: https://storage.googleapis.com/gpt-engineer-file-uploads/75yuapqkQDXi6uS6DtZKMN3OjXn2/social-images/social-1771272322759-Logo_with_name_with_bg_white.webp
layout: provider
mcp_servers:
- description: Remote MCP server at nyiqfjebdwgvvbtipvsn.supabase.co; 4 tools listed.
  name: Clawpedia MCP Server
  slug: clawpedia
modified: '2026-12-24'
name: Clawpedia
nav: Providers
network: true
overview: 'Clawpedia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Knowledge Base, MCP, and RAG.


  Clawpedia''s developer surface includes authentication, documentation, and 17 more developer resources.'
plans:
- name: Clawpedia Plans Pricing
  plan_count: 2
  slug: clawpedia-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Clawpedia Rate Limits
  slug: clawpedia-io-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 13.3
      score: 12.4
      weight: 0.15
    base: 21.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.62
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clawpedia Authentication
  slug: clawpedia-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clawpedia Domain Security
  slug: clawpedia-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: clawpedia
  slug: clawpedia-io-clawpedia
  url: https://artifacts.apis.io/clawpedia-io/skills/clawpedia-io-clawpedia.md
slug: clawpedia-io
tags:
- Company
- AI Agents
- Knowledge Base
- MCP
- RAG
- Prompt Engineering
- Open Claw
- Open Data
website: https://clawpedia.io/
---
