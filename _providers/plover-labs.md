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
    auth_clarity: false
    cli: three_quarters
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/plover-labs/cli/plover-labs-cli.yml
  title: ''
  type: CLI
  url: cli/plover-labs-cli.yml
- group: agent
  href: https://artifacts.apis.io/plover-labs/llms/plover-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plover-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/plover-labs/mcp/plover-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plover-labs-mcp.yml
- group: other
  href: https://artifacts.apis.io/plover-labs/hosts/plover-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plover-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/plover-labs/integrations/plover-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plover-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plover-labs/vendors/plover-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plover-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/plover-labs/packages/plover-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/plover-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/plover-labs/packages/plover-labs-packages.yml
  title: ''
  type: Packages
  url: packages/plover-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/plover-labs/security/plover-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plover-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ploverlabs.ai/
- group: company
  title: ''
  type: Blog
  url: https://ploverlabs.ai/writing
- group: operate
  title: ''
  type: FAQ
  url: https://ploverlabs.ai/faq
- group: operate
  title: ''
  type: Support
  url: https://ploverlabs.ai/contact
- group: company
  title: ''
  type: Careers
  url: https://ploverlabs.ai/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Plover-Labs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Plover-Labs/fledge
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ploverlabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ploverlabs.ai/privacy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://ploverlabs.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Plover Labs builds systems that learn a company's product and engineering judgment from its own record (decisions, reviews and incidents) so AI coding agents know what has worked at that company and what has not. Its earned-autonomy system has four parts, Context, Constraints, Gate and Loop, which decide what an agent can ship alone and what goes to a person, and retrain on every outcome. It works with any agent (customers use Claude Code, Cursor, Codex and Devin). Plover Labs also publishes Fledge, an open-source Playwright code-mode runtime with a local STDIO MCP server. Backed by Y Combinator. There is no public REST API or developer program.
image: https://ploverlabs.ai/opengraph-image.png
layout: provider
mcp_servers:
- description: Fledge is Plover Labs' open-source (Apache-2.0), agent-agnostic Playwright code-mode layer. It ships a STDIO MCP server (dist/mcp.js, bin fledge-mcp) that gives a host coding agent a persistent browse
  name: Plover Labs MCP Server
  slug: fledge
modified: '2026-12-23'
name: Plover Labs
nav: Providers
network: true
overview: 'Plover Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Coding Agents, and Developer Tools.


  Plover Labs'' developer surface includes CLI, engineering blog, FAQ, support, and 14 more developer resources.'
plans:
- name: Plover Labs Plans Pricing
  plan_count: 0
  slug: plover-labs-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Plover Labs Rate Limits
  slug: plover-labs-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plover Labs Domain Security
  slug: plover-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plover-labs
tags:
- Company
- Artificial Intelligence
- AI Agents
- Coding Agents
- Developer Tools
- MCP
- Y Combinator
website: https://ploverlabs.ai/
---
