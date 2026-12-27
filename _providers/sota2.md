---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, read-only Model Context Protocol server (Streamable HTTP, no authentication) for finding AI companies for a business problem, reading task- and industry-scoped product rankings, and checking a
  name: SOTA2 MCP Server
  slug: sota2-mcp-server
artifact_total: 6
common:
- group: start
  title: ''
  type: Sandbox
  url: https://www.sota2.com/companies/console
- group: commercial
  href: https://artifacts.apis.io/sota2/plans/sota2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sota2-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sota2/conventions/sota2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sota2-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sota2/authentication/sota2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sota2-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sota2/llms/sota2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sota2-llms.txt
- group: agent
  href: https://artifacts.apis.io/sota2/mcp/sota2-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sota2-mcp.yml
- group: other
  href: https://artifacts.apis.io/sota2/hosts/sota2-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sota2-hosts.yml
- group: build
  href: https://artifacts.apis.io/sota2/integrations/sota2-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sota2-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sota2/vendors/sota2-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sota2-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.sota2.com
- group: auth
  href: https://artifacts.apis.io/sota2/security/sota2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sota2-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.sota2.com/for-ai
- group: company
  title: ''
  type: Blog
  url: https://www.sota2.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.sota2.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://www.sota2.com/list-your-company
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sota2.com/for-vendors
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sota2.com/mcp-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sota2.com/mcp-privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/144016457
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sota2.com/mcp-privacy
created: '2026-12-23'
description: SOTA2 is a Y Combinator-backed directory and ranking service for AI companies and products, built in Bellevue, WA and Singapore. It ranks AI products within specific task and industry scopes on public evidence (rankings are never paid for), publishes first-party benchmarks and research leaderboards, and exposes its catalog to AI assistants through a public, anonymous, read-only remote MCP server listed in the Claude directory, plus llms.txt and markdown reading guides.
image: https://www.sota2.com/home/share-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.sota2.com over streamable HTTP; 7 tools listed.
  name: SOTA2 MCP server
  slug: sota2
modified: '2026-12-23'
name: SOTA2
nav: Providers
network: true
overview: 'SOTA2 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Rankings, Research, Analytics, Workflows, and Security.


  SOTA2''s developer surface includes sandbox, authentication, documentation, engineering blog, signup flow, pricing, and 14 more developer resources.'
plans:
- name: SOTA2 Plans Pricing
  plan_count: 4
  slug: sota2-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: SOTA2 Rate Limits
  slug: sota2-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SOTA2 Authentication
  slug: sota2-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SOTA2 Domain Security
  slug: sota2-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sota2
tags:
- Rankings
- Research
- Analytics
- Workflows
- Security
website: https://www.sota2.com
---
