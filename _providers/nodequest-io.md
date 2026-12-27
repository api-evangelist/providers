---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A public, stateless Streamable HTTP Model Context Protocol server with no account or API key. Its read-only tools find the best NodeQuest lesson for an automation task described in English or Romanian
  name: NodeQuest MCP Server
  slug: nodequest-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/nodequest-io/rate-limits/nodequest-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nodequest-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nodequest-io/plans/nodequest-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nodequest-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nodequest-io/conventions/nodequest-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nodequest-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nodequest-io/authentication/nodequest-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nodequest-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nodequest-io/llms/nodequest-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodequest-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nodequest-io/mcp/nodequest-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nodequest-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nodequest-io/hosts/nodequest-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nodequest-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nodequest-io/integrations/nodequest-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nodequest-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nodequest-io/vendors/nodequest-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nodequest-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nodequest-io/security/nodequest-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodequest-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nodequest.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nodequest.io/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://nodequest.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nodequest.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nodequest.io/terms
created: '2026-12-25'
description: 'NodeQuest is a browser puzzle game built by PUSUCIP | AI Studio (Turda, Cluj, Romania) that teaches workflow automation: players drag and wire automation nodes into working pipelines to solve story quests, then export the finished workflow as real n8n JSON. It runs as a PWA and an Android app, with free starter levels and a one-time purchase for the full campaign, and it operates a public, no-key Model Context Protocol server that lets AI assistants search the lesson catalog, map game nodes to n8n node types and export importable n8n workflows.'
image: https://nodequest.io/og/nodequest-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at nodequest.io; 7 tools listed.
  name: NodeQuest MCP Server
  slug: nodequest
modified: '2026-12-25'
name: NodeQuest
nav: Providers
network: true
overview: 'NodeQuest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Games, Workflow Automation, and n8n.


  NodeQuest''s developer surface includes authentication, documentation, pricing, and 12 more developer resources.'
plans:
- name: NodeQuest Plans Pricing
  plan_count: 2
  slug: nodequest-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: NodeQuest Rate Limits
  slug: nodequest-io-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NodeQuest Authentication
  slug: nodequest-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NodeQuest Domain Security
  slug: nodequest-io-domain-security
  summary_line: TLSv1.3
slug: nodequest-io
tags:
- Company
- Education
- Games
- Workflow Automation
- n8n
- No-Code
- MCP
website: https://nodequest.io/
---
