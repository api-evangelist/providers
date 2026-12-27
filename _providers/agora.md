---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Agora Agentic Access
  operation_count: 12
  slug: agora-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.agora.finance
  baseurl_source: declared
  description: The Accounts API from Agora — 2 operation(s) for accounts.
  name: Agora Accounts API
  slug: agora-accounts-api
- baseURL: https://api.agora.finance
  baseurl_source: declared
  description: The Auth API from Agora — 1 operation(s) for auth.
  name: Agora Auth API
  slug: agora-auth-api
- baseURL: https://api.agora.finance
  baseurl_source: declared
  conformant_ops: 1
  description: The Metrics API from Agora — 3 operation(s) for metrics.
  name: Agora Metrics API
  slug: agora-metrics-api
- baseURL: https://api.agora.finance
  baseurl_source: declared
  description: The Routes API from Agora — 2 operation(s) for routes.
  name: Agora Routes API
  slug: agora-routes-api
- baseURL: https://api.agora.finance
  baseurl_source: declared
  description: The Transactions API from Agora — 2 operation(s) for transactions.
  name: Agora Transactions API
  slug: agora-transactions-api
artifact_total: 17
collections:
- collection_type: open
  name: Endpoints Accounts API
  slug: open-agora-accounts-api
- collection_type: open
  name: Endpoints Accounts Auth API
  slug: open-agora-auth-api
- collection_type: open
  name: Endpoints Accounts Metrics API
  slug: open-agora-metrics-api
- collection_type: open
  name: Endpoints Accounts Routes API
  slug: open-agora-routes-api
- collection_type: open
  name: Endpoints Accounts Transactions API
  slug: open-agora-transactions-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.agora.finance/
- group: agent
  href: https://artifacts.apis.io/agora/agentic-access/agora-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agora-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agora/security/agora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agora-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agora.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agora.finance/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agora.finance/api/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agora.finance/api
- group: company
  title: ''
  type: Blog
  url: https://www.agora.finance/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agora-finance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://static.agora.finance/termsofuse.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.agora.finance/privacypolicy.pdf
- group: start
  title: ''
  type: SignUp
  url: https://www.agora.finance/contact
- group: operate
  title: ''
  type: Support
  url: https://www.agora.finance/contact
- group: auth
  href: https://artifacts.apis.io/agora/authentication/agora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agora-authentication.yml
- group: design
  href: https://artifacts.apis.io/agora/conventions/agora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agora-conventions.yml
- group: design
  href: https://artifacts.apis.io/agora/errors/agora-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agora-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agora/lifecycle/agora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agora-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/agora/changelog/agora-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agora-changelog.yml
- group: design
  href: https://artifacts.apis.io/agora/conformance/agora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agora-conformance.yml
- group: design
  href: https://artifacts.apis.io/agora/data-model/agora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agora-data-model.yml
- group: other
  href: https://artifacts.apis.io/agora/overlays/agora-endpoints-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agora-endpoints-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agora/well-known/agora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agora-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agora/llms/agora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agora-llms.txt
- group: agent
  href: https://artifacts.apis.io/agora/mcp/agora-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agora-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/agora/terms/agora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agora/privacy/agora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agora-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agora/eligibility/agora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agora-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agora/ai-preferences/agora-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agora-ai-preferences.yml
created: '2026-07-17'
description: Agora (agora.finance) is a stablecoin infrastructure company building "money and payments for internet markets." Its core product is AUSD, the Agora Dollar — a digital dollar minted 1:1 with USD and backed 100% by cash, overnight repurchase agreements, and short-term U.S. Treasuries. AUSD is an ERC-20 token live across 12+ EVM and Solana networks, with reserves managed by VanEck and State Street. Agora also offers white-labeled stablecoins (launch your own branded token on an ERC-4626 vault architecture over AUSD), instant liquidity (atomic minting against USDC/USDT), and Stable Swaps (a fixed-price, zero-slippage swap protocol for verified users). The Agora Public API (Beta, v0) exposes real-time AUSD supply metrics plus authenticated Accounts, Routes, and Transactions endpoints for mint/redeem flows. Founded by Nick van Eck; backed by General Catalyst, Paradigm, and Dragonfly.
image: https://www.agora.finance/favicon.ico
layout: provider
mcp_servers:
- description: Agora publishes a hosted MCP server over its developer documentation for AI clients (Claude Code, Cursor, etc.), advertised in llms.txt. It exposes the docs corpus (AUSD contract, Public API, stable s
  name: Agora MCP Server
  slug: agora-docs
modified: '2026-07-17'
name: Agora
nav: Providers
network: true
overview: 'Agora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Auth API, Metrics API, and 2 more. Tagged areas include Company, Fintech, Stablecoins, Digital Dollar, and Payments.


  The Agora catalog on APIs.io includes 1 Spectral governance ruleset.


  Agora''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, authentication, and 22 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Agora API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: agora-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.05
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 57.6
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agora/agora-2026-07-25T195314.png
security:
- kind: authentication
  name: Agora Authentication
  slug: agora-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Agora Domain Security
  slug: agora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Authenticate, register an account, and create a mint/redeem route
  slug: agora-authenticate-and-create-route
  url: https://artifacts.apis.io/agora/skills/agora-authenticate-and-create-route.md
- name: Read AUSD supply metrics
  slug: agora-read-ausd-metrics
  url: https://artifacts.apis.io/agora/skills/agora-read-ausd-metrics.md
slug: agora
tags:
- Company
- Fintech
- Stablecoins
- Digital Dollar
- Payments
- Cryptocurrency
- Blockchain
- AUSD
- Stablecoin Issuance
website: https://www.agora.finance/
---
