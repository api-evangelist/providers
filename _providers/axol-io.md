---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: Axol Agentic Access
  operation_count: 24
  slug: axol-io-agentic-access
  summary_line: 24 operations · 9 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Local stdio MCP server shipped with the open-source Raxol Elixir runtime: every interactive Raxol component automatically exposes MCP tools, started with mix mcp.server for agent integrations such as '
  name: Raxol MCP Server
  slug: raxol-mcp
- baseURL: https://api.xochi.fi
  baseurl_source: declared
  description: Live solver capability matrix (chains, tokens, order bounds)
  name: Axol Capabilities API
  slug: axol-io-capabilities-api
- baseURL: https://api.xochi.fi
  baseurl_source: declared
  description: Market and limit order lifecycle
  name: Axol Intents API
  slug: axol-io-intents-api
- baseURL: https://api.xochi.fi
  baseurl_source: declared
  description: Publishable key policy (origin-bound keys for the embeddable widget)
  name: Axol Keys API
  slug: axol-io-keys-api
- baseURL: https://api.xochi.fi
  baseurl_source: declared
  description: Public price feed (DeFi Llama-backed, edge-cached)
  name: Axol Prices API
  slug: axol-io-prices-api
- baseURL: https://api.xochi.fi
  baseurl_source: declared
  description: Referral earnings (aggregates only) and the session wallet's own attribution (wallet-authenticated)
  name: Axol Referrals API
  slug: axol-io-referrals-api
- baseURL: https://api.xochi.fi
  baseurl_source: declared
  description: Claimable settlements and oracle proof verification
  name: Axol Settlements API
  slug: axol-io-settlements-api
- baseURL: https://api.xochi.fi
  baseurl_source: declared
  description: The shielded API from Axol, for shielded.
  name: Axol Shielded API
  slug: axol-io-shielded-api
- baseURL: https://api.xochi.fi
  baseurl_source: declared
  description: Solver revenue and stats (Riddler is the protocol solver)
  name: Axol Solver API
  slug: axol-io-solver-api
- baseURL: https://api.xochi.fi
  baseurl_source: declared
  description: ERC-5564/6538 stealth address registration, scanning, claiming
  name: Axol Stealth API
  slug: axol-io-stealth-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/axol-io/agentic-access/axol-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axol-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/axol-io/rate-limits/axol-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axol-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/axol-io/plans/axol-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axol-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/axol-io/rules/axol-io-rules.yml
  title: ''
  type: Spectral
  url: rules/axol-io-rules.yml
- group: design
  href: https://artifacts.apis.io/axol-io/vocabulary/axol-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axol-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/axol-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/axol-io/changelog/axol-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/axol-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/axol-io/conventions/axol-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/axol-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/axol-io/conventions/axol-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/axol-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/axol-io/errors/axol-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/axol-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/axol-io/conformance/axol-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axol-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/axol-io/llms/axol-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axol-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/axol-io/mcp/axol-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/axol-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/axol-io/hosts/axol-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/axol-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/axol-io/integrations/axol-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/axol-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/axol-io/vendors/axol-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/axol-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/axol-io/packages/axol-io-packages.yml
  title: ''
  type: SDKs
  url: packages/axol-io-packages.yml
- group: build
  href: https://artifacts.apis.io/axol-io/packages/axol-io-packages.yml
  title: ''
  type: Packages
  url: packages/axol-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/axol-io/authentication/axol-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axol-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/axol-io/security/axol-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axol-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axol.io/
- group: company
  title: ''
  type: Blog
  url: https://axol.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://axol.io/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axol-io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axol.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axol.io/terms
- group: operate
  title: ''
  type: Support
  url: https://axol.io/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://axol.io/start/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/DROOdotFOO/raxol-agent/blob/main/docs/features/AGENTIC_COMMERCE.md
- group: operate
  title: ''
  type: StatusPage
  url: https://status.axol.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://xochi.fi/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/axol_io
- group: company
  title: ''
  type: About
  url: https://axol.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://axol.io/privacy
created: '2026-12-24'
description: Axol (axol.io) is a lab building open-source infrastructure for private on-chain commerce. It maintains Raxol, an MIT-licensed Elixir/OTP runtime whose UI components automatically expose MCP tools, and raxol-agent, a ready-to-run agent with payments and Web3 packages that pays through Xochi within spending limits the operator sets. Xochi (xochi.fi), the product that funds the lab, is an intent-based private cross-chain trading and settlement layer with stealth-address settlement, x402 micropayments for agents and a public REST API at api.xochi.fi.
image: https://axol.io/metadata/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Elixir/OTP runtime where every UI component auto-exposes MCP tools; stdio server started with `mix mcp.server` (registry description, verbatim in substance).
  name: Raxol MCP server
  slug: raxol-mcp-server
modified: '2026-12-24'
name: Axol
nav: Providers
network: true
overview: 'Axol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Capabilities API, Intents API, Keys API, and 7 more. Tagged areas include Company, Agentic Commerce, Payments, Blockchain, and MCP.


  The Axol catalog on APIs.io includes 1 Spectral governance ruleset.


  Axol''s developer surface includes changelog, authentication, engineering blog, support, getting-started guide, documentation, pricing, and 27 more developer resources.'
plans:
- name: Axol Plans Pricing
  plan_count: 2
  slug: axol-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: Axol Rate Limits
  slug: axol-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Axol API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: axol-io-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 57.4
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Axol Authentication
  slug: axol-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Axol Domain Security
  slug: axol-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: axol-io-claim-stealth-settlement
  slug: axol-io-claim-stealth-settlement
  url: https://artifacts.apis.io/axol-io/skills/axol-io-claim-stealth-settlement.md
- name: axol-io-quote-and-execute-swap
  slug: axol-io-quote-and-execute-swap
  url: https://artifacts.apis.io/axol-io/skills/axol-io-quote-and-execute-swap.md
- name: axol-io-read-market-data
  slug: axol-io-read-market-data
  url: https://artifacts.apis.io/axol-io/skills/axol-io-read-market-data.md
slug: axol-io
tags:
- Company
- Agentic Commerce
- Payments
- Blockchain
- MCP
- Elixir
- Open Source
- Zero Knowledge
website: https://axol.io/
---
