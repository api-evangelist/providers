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
  band: human-only
  dimensions:
    agent_card: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://maple.finance/insights
- group: company
  title: ''
  type: BlogRSS
  url: https://maple.finance/insights/rss.xml
- group: company
  title: ''
  type: Website
  url: https://maple.finance
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.maple.finance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.maple.finance
- group: docs
  title: ''
  type: APIReference
  url: https://docs.maple.finance/technical-resources/interfaces
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.maple.finance/integrate/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maple-labs
- group: start
  title: ''
  type: SignUp
  url: https://maple.finance/app
- group: operate
  title: ''
  type: Support
  url: https://docs.maple.finance/contact-us/get-in-touch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.maple.finance/legal/interface-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.maple.finance/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/maple-finance/llms/maple-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maple-finance-llms.txt
- group: agent
  href: https://artifacts.apis.io/maple-finance/mcp/maple-finance-mcp.yml
  title: Maple Docs MCP Server
  type: MCPServer
  url: mcp/maple-finance-mcp.yml
- group: build
  href: https://artifacts.apis.io/maple-finance/packages/maple-finance-packages.yml
  title: ''
  type: Packages
  url: packages/maple-finance-packages.yml
- group: build
  href: https://artifacts.apis.io/maple-finance/packages/maple-finance-packages.yml
  title: Maple JS SDK (@maplelabs/maple-js)
  type: SDKs
  url: packages/maple-finance-packages.yml
- group: design
  href: https://artifacts.apis.io/maple-finance/conformance/maple-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maple-finance-conformance.yml
- group: auth
  href: https://artifacts.apis.io/maple-finance/security/maple-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maple-finance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/maple-finance/well-known/maple-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maple-finance-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/maple-finance/terms/maple-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maple-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maple-finance/privacy/maple-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maple-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maple-finance/eligibility/maple-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maple-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maple-finance/ai-preferences/maple-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maple-finance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maple-finance/data-license/maple-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maple-finance-data-license.yml
created: '2026-07-17'
description: Maple Finance is an onchain asset management and institutional DeFi lending protocol launched in 2019 (Maple Labs Pty Ltd) that has facilitated over $23 billion in loan originations. It offers digital-asset lending and yield products for individuals and institutions, including the syrupUSDC, syrupUSDT and syrupUSDG ERC-4626 vaults, institutional secured lending, and a cash management pool, spanning Ethereum mainnet and crosschain deployments (Solana, Arbitrum, Base, Plasma) via Chainlink CCIP. Maple's integration surface is onchain smart contracts plus the official @maplelabs/maple-js SDK, a GitBook documentation MCP server, and an extensive technical reference covering loans, pools, strategies, withdrawal managers, and the SYRUP token.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maple-finance.png
layout: provider
mcp_servers:
- description: 'Maple''s documentation MCP server (GitBook-hosted). Gives AI agents and MCP-enabled tools (Cursor, Claude Code, etc.) access to the full Maple protocol and integration context for syrupUSD integration '
  name: Maple Docs MCP Server
  slug: maple-docs
modified: '2026-10-06'
name: Maple Finance
nav: Providers
network: true
overview: 'Maple Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defi Lending, DeFi, Onchain Asset Management, and Institutional Lending.


  Maple Finance''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, support, and 18 more developer resources.'
random_paper: 16
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 27.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.28
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.0
    operational_transparency: 4.8
  previous_composite: 27.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maple-finance/maple-finance-2026-07-25T230119.png
security:
- kind: domain-security
  name: Maple Finance Domain Security
  slug: maple-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: maple-finance
tags:
- Company
- Defi Lending
- DeFi
- Onchain Asset Management
- Institutional Lending
- Stablecoin Yield
- Ethereum
- SDK
- MCP
website: https://maple.finance
---
