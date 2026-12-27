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
api_count: 1
apis:
- description: comber is distributed as the comber npm CLI (npx comber check <url>) and the comber-mcp MCP server (MCP registry name io.codecomber/comber), which run every-click QA crawls against a web app or API su
  name: comber CLI and MCP Server
  slug: comber
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/codecomber-io/plans/codecomber-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codecomber-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/codecomber-io/cli/codecomber-io-cli.yml
  title: ''
  type: CLI
  url: cli/codecomber-io-cli.yml
- group: design
  href: https://artifacts.apis.io/codecomber-io/conventions/codecomber-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codecomber-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/codecomber-io/lifecycle/codecomber-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codecomber-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/codecomber-io/llms/codecomber-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codecomber-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/codecomber-io/mcp/codecomber-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codecomber-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/codecomber-io/hosts/codecomber-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/codecomber-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/codecomber-io/integrations/codecomber-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/codecomber-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codecomber-io/vendors/codecomber-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/codecomber-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/codecomber-io/packages/codecomber-io-packages.yml
  title: ''
  type: SDKs
  url: packages/codecomber-io-packages.yml
- group: build
  href: https://artifacts.apis.io/codecomber-io/packages/codecomber-io-packages.yml
  title: ''
  type: Packages
  url: packages/codecomber-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/codecomber-io/security/codecomber-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codecomber-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codecomber.io/
- group: docs
  title: ''
  type: Documentation
  url: https://codecomber.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://codecomber.io/docs/
- group: operate
  title: ''
  type: Support
  url: https://codecomber.io/support/
- group: start
  title: ''
  type: SignUp
  url: https://app.codecomber.io/login
- group: start
  title: ''
  type: Login
  url: https://app.codecomber.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codecomber.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codecomber.io/privacy/
- group: build
  title: ''
  type: GitLabRepository
  url: https://gitlab.com/getcomber/comber-public
- group: agent
  title: ''
  type: LLMsTxt
  url: https://codecomber.io/llms.txt
created: '2026-12-24'
description: comber is an AI-driven, every-click QA tool for preview deploys, built by RADLAB LLC (a Wyoming limited liability company). Pointed at a preview URL, it explores a web app like a real user, catches broken clicks and hands back a reproduction, with no test scripts to write. It runs in CI with the customer's own Anthropic key, is distributed as the comber npm CLI, and offers an MCP server (comber-mcp) for use in Cursor, Claude and other agent clients. A hosted app at app.codecomber.io handles accounts and billing.
image: https://codecomber.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Official MCP server for comber (RADLAB LLC), published to npm as comber-mcp and to the MCP registry as io.codecomber/comber. It runs every-click QA crawls of a web app or an API surface (OpenAPI, Grap
  name: comber MCP server (comber-mcp)
  slug: comber-mcp-server-comber-mcp
modified: '2026-12-24'
name: comber
nav: Providers
network: true
overview: 'comber is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, QA, Testing, End-to-End Testing, and Preview Deployments.


  comber''s developer surface includes CLI, documentation, getting-started guide, support, signup flow, and 17 more developer resources.'
plans:
- name: comber Plans Pricing
  plan_count: 4
  slug: codecomber-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: comber Rate Limits
  slug: codecomber-io-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 25.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: comber Domain Security
  slug: codecomber-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: codecomber-io
tags:
- Company
- QA
- Testing
- End-to-End Testing
- Preview Deployments
- Continuous Integration
- AI Agents
- MCP
- Developer Tools
website: https://codecomber.io/
---
