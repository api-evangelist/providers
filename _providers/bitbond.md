---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public investor REST API for the Bitbond Offering Manager securities-issuance platform. Covers offerings lookup, orders, checkout/payments, KYC, investor profiles, and GDPR data export/erase. Protecte
  name: Bitbond Offering Manager API
  slug: bitbond-offering-manager-api
- description: Programmatic token and smart-contract deployment API for Token Tool. Enables minting, burning, transferring, pausing, and metadata updates on CertiK-audited ERC-20/ERC-1400/ERC-721 contracts, plus tok
  name: Bitbond Token Tool API
  slug: bitbond-token-tool-api
artifact_total: 10
asyncapis:
- description: ''
  name: Bitbond Offering Manager Webhooks
  slug: bitbond-offering-manager-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/bitbond/plans/bitbond-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitbond-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitbond.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bitbond.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitbond.com/asset-tokenization-suite
- group: docs
  title: ''
  type: APIReference
  url: https://om.bitbond.com/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bitbond.com/asset-tokenization-suite/offering-manager/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.bitbond.com/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bitbond.com/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitbond
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitbond.com
- group: operate
  title: ''
  type: Support
  url: mailto:service@bitbond.com
- group: commercial
  title: ''
  type: Pricing
  url: https://tokentool.bitbond.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://tokentool.bitbond.com
- group: start
  title: ''
  type: Login
  url: https://om.bitbond.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokentool.bitbond.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitbond.com/legal
- group: agent
  href: https://artifacts.apis.io/bitbond/mcp/bitbond-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitbond-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bitbond/llms/bitbond-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitbond-llms.txt
- group: build
  href: https://artifacts.apis.io/bitbond/packages/bitbond-packages.yml
  title: ''
  type: Packages
  url: packages/bitbond-packages.yml
- group: build
  href: https://artifacts.apis.io/bitbond/cli/bitbond-cli.yml
  title: ''
  type: CLI
  url: cli/bitbond-cli.yml
- group: auth
  href: https://artifacts.apis.io/bitbond/authentication/bitbond-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitbond-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitbond/conventions/bitbond-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitbond-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitbond/errors/bitbond-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitbond-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitbond/lifecycle/bitbond-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitbond-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitbond/conformance/bitbond-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitbond-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitbond/well-known/bitbond-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitbond-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bitbond/security/bitbond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitbond-domain-security.yml
- group: start
  href: https://artifacts.apis.io/bitbond/sandbox/bitbond-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bitbond-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bitbond/asyncapi/bitbond-offering-manager-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bitbond-offering-manager-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bitbond/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bitbond/terms/bitbond-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitbond-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitbond/privacy/bitbond-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitbond-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitbond/eligibility/bitbond-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitbond-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitbond/token-tool-mcp
created: '2026-07-17'
description: Bitbond is a Berlin-based tokenization technology company (Bitbond GmbH) that provides an Asset Tokenization Suite for issuing, managing, and distributing digital assets on public blockchains. Its two developer-facing products are Token Tool, a self-serve platform and API for deploying and managing compliant ERC-20, ERC-1400, and ERC-721 smart contracts (minting, burning, transfers, vesting, token sales, airdrops, and payment automation) across 11+ EVM and non-EVM chains; and Offering Manager, an end-to-end securities-issuance platform with a public investor REST API covering offerings, orders, payments, KYC/AML, and investor profiles. Bitbond also ships an official Token Tool MCP server so AI agents can deploy and manage tokens, plus documented webhooks, testnet faucets, and a status page.
finops:
- has_sources: true
  method: derived
  name: Bitbond Finops
  primary_unit: token creation
  service_category: ''
  slug: bitbond-finops
  template: false
image: https://www.bitbond.com/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 17 tools listed.
  name: Bitbond MCP Server
  slug: token-tool-mcp
modified: '2026-07-18'
name: Bitbond
nav: Providers
network: true
overview: 'Bitbond is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tokenization, Blockchain, Digital Assets, and Smart Contracts.


  The Bitbond catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Bitbond''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Bitbond Plans Pricing
  plan_count: 11
  slug: bitbond-plans-pricing
- name: Bitbond Price Estimates
  plan_count: 0
  slug: bitbond-price-estimates
random_paper: 18
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    base: 51.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 51.0
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitbond/bitbond-2026-07-25T203131.png
security:
- kind: authentication
  name: Bitbond Authentication
  slug: bitbond-authentication
  summary_line: http-bearer/apiKey/wallet · 4 schemes
- kind: domain-security
  name: Bitbond Domain Security
  slug: bitbond-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Deploy and manage a compliant ERC-20 token with Bitbond Token Tool
  slug: bitbond-deploy-token
  url: https://artifacts.apis.io/bitbond/skills/bitbond-deploy-token.md
slug: bitbond
tags:
- Company
- Tokenization
- Blockchain
- Digital Assets
- Smart Contracts
- Web3
- Securities
- Payments
- MCP
website: https://www.bitbond.com
---
