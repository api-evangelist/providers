---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only personal-finance MCP server. The provider's own llms.txt documents 10 MCP tools (balances, transactions, categories, update, stat, sync, link_bank, status, feedback, help) that AI clients ca
  name: FinContext MCP
  slug: fincontext-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/fincontext-ai/rate-limits/fincontext-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fincontext-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fincontext-ai/plans/fincontext-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fincontext-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fincontext-ai/conventions/fincontext-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fincontext-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fincontext-ai/authentication/fincontext-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fincontext-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/fincontext-ai/lifecycle/fincontext-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fincontext-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fincontext-ai/errors/fincontext-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fincontext-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fincontext-ai/conformance/fincontext-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fincontext-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fincontext-ai/llms/fincontext-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fincontext-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/fincontext-ai/mcp/fincontext-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fincontext-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fincontext-ai/well-known/fincontext-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fincontext-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fincontext-ai/hosts/fincontext-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fincontext-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fincontext-ai/vendors/fincontext-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fincontext-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fincontext-ai/security/fincontext-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fincontext-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fincontext-ai/security/fincontext-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fincontext-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fincontext.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fincontext.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://fincontext.ai/developers
- group: start
  title: ''
  type: SignUp
  url: https://fincontext.ai/signup
- group: start
  title: ''
  type: Login
  url: https://fincontext.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fincontext.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fincontext.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://fincontext.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fincontext
- group: agent
  title: ''
  type: LLMsTxt
  url: https://fincontext.ai/llms.txt
coverage:
  checked: '2026-11-07'
  detail: The only machine-readable surface FinContext publishes is its MCP endpoint at https://fincontext.ai/mcp; an anonymous JSON-RPC tools/list to that documented endpoint returns 401 Unauthorized, and tokens are minted only by signing up for an account (FinContext's own site notice says it is winding down and no longer accepting new accounts). No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is published on fincontext.ai, api.fincontext.ai, the /developers portal, the llms.txt index or the fincontext GitHub organization.
  evidence:
  - status: 401
    url: https://fincontext.ai/mcp
  - status: 200
    url: https://fincontext.ai/developers
  - status: 200
    url: https://fincontext.ai/llms.txt
  reason: auth-required
  state: gated
created: '2026-11-07'
description: FinContext is a read-only bank-context layer that connects personal bank, credit card and investment accounts to AI assistants such as Claude, ChatGPT, Cursor, Cline and Zed over the open Model Context Protocol (MCP). Account access is brokered by Plaid and is strictly read-only, so the AI can answer questions like spending pace, runway, savings rate and card-benefit utilisation against the account holder's actual numbers rather than pasted CSVs. FinContext LLC publishes the service at fincontext.ai, a developer/MCP page at /developers, an llms.txt index and a gated MCP endpoint at /mcp. As of the site notice captured on 2026-11-07, FinContext is winding down and no longer accepts new accounts.
image: https://fincontext.ai/og-image.png
layout: provider
mcp_servers:
- description: FinContext's remote MCP server for read-only personal finance. The provider's own llms.txt (https://fincontext.ai/llms.txt) documents 10 tools exposed over MCP JSON-RPC at https://fincontext.ai/mcp. T
  name: FinContext MCP Server
  slug: fincontext-mcp-server
modified: '2026-11-07'
name: FinContext
nav: Providers
network: true
overview: 'FinContext is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Artificial Intelligence, Personal Finance, and Banking.


  FinContext''s developer surface includes authentication, documentation, signup flow, and 21 more developer resources.'
plans:
- name: FinContext Plans Pricing
  plan_count: 2
  slug: fincontext-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: FinContext Rate Limits
  slug: fincontext-ai-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.4
      score: 22.8
      weight: 0.15
    base: 30.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 30.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FinContext Authentication
  slug: fincontext-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FinContext Domain Security
  slug: fincontext-ai-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: FinContext Vulnerability Disclosure
  slug: fincontext-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: fincontext-ai
tags:
- Company
- MCP
- Artificial Intelligence
- Personal Finance
- Banking
- Plaid
- Fintech
- Read Only
website: https://fincontext.ai/
---
