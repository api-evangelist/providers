---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 103
  human_in_the_loop: 0
  name: StalkChain Agentic Access
  operation_count: 210
  slug: stalkchain-com-agentic-access
  summary_line: 210 operations · 103 acting
api_count: 1
apis:
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: 'REST API for crypto social-trading and on-chain intelligence: tracked-trader wallets and PnL, token holders and flow, trader theses, token safety and exit quotes across multiple chains, authenticated '
  name: StalkChain Data API
  slug: stalkchain-data-api
- description: Remote streamable-HTTP MCP server exposing StalkChain Data tools to AI agents, authenticated with OAuth, as described by the provider MCP server card.
  name: StalkChain MCP Server
  slug: stalkchain-mcp-server
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/stalkchain-com/capabilities/stalkchain-com-capability-edges.yml
  title: StalkChain Business Capability Map
  type: CapabilityMap
  url: capabilities/stalkchain-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stalkchain-com/agentic-access/stalkchain-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stalkchain-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/rules/stalkchain-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stalkchain-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/json-ld/stalkchain-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stalkchain-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stalkchain-com/vocabulary/stalkchain-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stalkchain-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/data-model/stalkchain-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stalkchain-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/errors/stalkchain-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stalkchain-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/conformance/stalkchain-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stalkchain-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/stalkchain-com/integrations/stalkchain-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/stalkchain-com-integration-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stalkchain.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://stalkchain.com/news
- group: auth
  href: https://artifacts.apis.io/stalkchain-com/authentication/stalkchain-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stalkchain-com-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/stalkchain-com/plans/stalkchain-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stalkchain-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/stalkchain-com/cli/stalkchain-com-cli.yml
  title: ''
  type: CLI
  url: cli/stalkchain-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/stalkchain-com/llms/stalkchain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stalkchain-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stalkchain-com/mcp/stalkchain-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stalkchain-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stalkchain-com/well-known/stalkchain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stalkchain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stalkchain-com/hosts/stalkchain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stalkchain-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stalkchain-com/vendors/stalkchain-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stalkchain-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/stalkchain-com/packages/stalkchain-com-packages.yml
  title: ''
  type: SDKs
  url: packages/stalkchain-com-packages.yml
- group: build
  href: https://artifacts.apis.io/stalkchain-com/packages/stalkchain-com-packages.yml
  title: ''
  type: Packages
  url: packages/stalkchain-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stalkchain.com/terms-conditions
- group: start
  title: ''
  type: GettingStarted
  url: https://stalkchain.com/docs/guides/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://data.stalkchain.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StalkC
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/StalkC/stalkchain-plugin
- group: auth
  href: https://artifacts.apis.io/stalkchain-com/security/stalkchain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stalkchain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stalkchain.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stalkchain.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://stalkchain.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://stalkchain.com/blog
- group: operate
  title: ''
  type: Support
  url: https://stalkchain.com/contact
- group: commercial
  href: https://artifacts.apis.io/stalkchain-com/terms/stalkchain-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stalkchain-com-terms-of-service.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.stalkchain.com/docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stalkc/stalkchain-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://stalkchain.com/.well-known/agent-skills/index.json
created: '2026-10-21'
description: StalkChain provides the StalkChain Data API and a remote Crypto MCP Server that aggregate on-chain and social data across Robinhood Chain, Solana, Base, BNB Chain, Ethereum, Monad and Hyperliquid. It offers tracked-trader wallets and PnL, token holders and flow, written trader theses, token safety checks, alerts and executable exit quotes for AI agents such as Claude and ChatGPT, authenticated with sc_ dashboard API keys or OAuth.
image: https://stalkchain.com/og/home.jpg
json_schemas:
- name: CallerAccount
  property_count: 2
  slug: stalkchain-com-caller-account
- name: ToolResult
  property_count: 4
  slug: stalkchain-com-tool-result
jsonld:
- class_count: 3
  name: Stalkchain Com Context
  property_count: 5
  slug: stalkchain-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at data.stalkchain.com requiring OAuth.
  name: StalkChain MCP Server
  slug: stalkchain-com-mcp-yml
modified: '2026-12-05'
name: StalkChain
nav: Providers
network: true
overview: 'StalkChain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Data API, and 1 more. Tagged areas include Company, Cryptocurrency, Data, Artificial Intelligence, and Blockchain.


  The StalkChain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StalkChain''s developer surface includes authentication, CLI, getting-started guide, API reference, documentation, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: StalkChain Plans Pricing
  plan_count: 3
  slug: stalkchain-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: StalkChain API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 7
  slug: stalkchain-com-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.31
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 78.4
    discoverability: 86.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stalkchain-com/stalkchain-com-2026-11-03T143722.png
security:
- kind: authentication
  name: StalkChain Authentication
  slug: stalkchain-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StalkChain Domain Security
  slug: stalkchain-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stalkchain-com
tags:
- Company
- Cryptocurrency
- Data
- Artificial Intelligence
- Blockchain
- Analytics
website: https://stalkchain.com/
---
