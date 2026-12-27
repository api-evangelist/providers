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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Server and client API for on-ramp, off-ramp, swaps, quotes, sessions, customers (KYC), payment methods, transactions, and virtual accounts.
  name: MoonPay Platform API
  slug: moonpay-platform-api
- description: Widget integration API for buy/sell/swap quotes and transactions, supported currencies and countries, DeFi tokens, network fees, and virtual accounts.
  name: MoonPay Widget API
  slug: moonpay-widget-api
artifact_total: 15
asyncapis:
- description: ''
  name: Moonpay Webhooks
  slug: moonpay-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.moonpay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.moonpay.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.moonpay.com
- group: docs
  title: ''
  type: APIReference
  url: https://dev.moonpay.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.moonpay.com/api-reference/platform/documentation/using-the-api
- group: operate
  title: ''
  type: Support
  url: https://support.moonpay.com
- group: company
  title: ''
  type: Blog
  url: https://www.moonpay.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moonpay
- group: start
  title: ''
  type: Login
  url: https://dashboard.moonpay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moonpay.com/legal/terms_of_use_row
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moonpay.com/legal/privacy_policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.moonpay.com
- group: auth
  href: https://artifacts.apis.io/moonpay/authentication/moonpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moonpay-authentication.yml
- group: design
  href: https://artifacts.apis.io/moonpay/conventions/moonpay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moonpay-conventions.yml
- group: design
  href: https://artifacts.apis.io/moonpay/lifecycle/moonpay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moonpay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/moonpay/errors/moonpay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moonpay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moonpay/conformance/moonpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moonpay-conformance.yml
- group: auth
  href: https://artifacts.apis.io/moonpay/conformance/moonpay-conformance.yml
  title: ''
  type: Compliance
  url: conformance/moonpay-conformance.yml
- group: design
  href: https://artifacts.apis.io/moonpay/data-model/moonpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moonpay-data-model.yml
- group: design
  href: https://artifacts.apis.io/moonpay/components/moonpay-components.yml
  title: ''
  type: Components
  url: components/moonpay-components.yml
- group: start
  href: https://artifacts.apis.io/moonpay/sandbox/moonpay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moonpay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/moonpay/asyncapi/moonpay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moonpay-webhooks.yml
- group: build
  href: https://artifacts.apis.io/moonpay/packages/moonpay-packages.yml
  title: ''
  type: Packages
  url: packages/moonpay-packages.yml
- group: build
  href: https://artifacts.apis.io/moonpay/packages/moonpay-packages.yml
  title: ''
  type: SDKs
  url: packages/moonpay-packages.yml
- group: build
  href: https://artifacts.apis.io/moonpay/cli/moonpay-cli.yml
  title: ''
  type: CLI
  url: cli/moonpay-cli.yml
- group: agent
  href: https://artifacts.apis.io/moonpay/mcp/moonpay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moonpay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moonpay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/moonpay/llms/moonpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonpay-llms.txt
- group: agent
  href: https://artifacts.apis.io/moonpay/well-known/moonpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moonpay-well-known.yml
- group: auth
  href: https://artifacts.apis.io/moonpay/well-known/moonpay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moonpay-security.txt
- group: auth
  href: https://artifacts.apis.io/moonpay/security/moonpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonpay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moonpay/security/moonpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moonpay-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/moonpay
- group: auth
  href: https://artifacts.apis.io/moonpay/security/moonpay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moonpay-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/moonpay/terms/moonpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moonpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moonpay/privacy/moonpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moonpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moonpay/compliance/moonpay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moonpay-compliance.yml
- group: other
  href: https://artifacts.apis.io/moonpay/eligibility/moonpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moonpay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moonpay/ai-preferences/moonpay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moonpay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moonpay/data-license/moonpay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moonpay-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/moonpay/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/moonpay/paybox-plugin
created: '2026-07-17'
description: MoonPay is a crypto payments infrastructure company that lets businesses and their users buy, sell, and swap digital assets. Its developer platform exposes a Platform API and a Widget API over https://api.moonpay.com covering fiat-to-crypto on-ramp, crypto-to-fiat off-ramp, token swaps and cross-chain bridging, virtual bank accounts for programmatic banking, DeFi token data, KYC/customer management, and a rich webhook event surface. MoonPay ships first-party JavaScript SDKs (the moonpay-js widget SDK and login SDK), web and React Native inline components, a CLI (@moonpay/cli), a published MCP server, and an official Agent Skills library ("skills for AI agents to move money"). Surfaced as a portfolio company of Paradigm and Speedinvest and enriched from its public developer surface.
image: https://github.com/moonpay.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: MoonPay MCP Server
  slug: moonpay
modified: '2026-07-20'
name: MoonPay
nav: Providers
network: true
overview: 'MoonPay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Infrastructure, Payments, Cryptocurrency, and On-Ramp.


  The MoonPay catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  MoonPay''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 35 more developer resources.'
random_paper: 11
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 19.5
      score: 39.3
      weight: 0.15
    base: 52.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.84
  coverage:
    artifact_dirs: 29
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 86.0
    discoverability: 71.7
    operational_transparency: 35.7
  previous_composite: 55.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moonpay/moonpay-2026-08-07T184245.png
security:
- kind: authentication
  name: MoonPay Authentication
  slug: moonpay-authentication
  summary_line: apiKey/http-bearer/request-signing · 4 schemes
- kind: domain-security
  name: MoonPay Domain Security
  slug: moonpay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MoonPay Vulnerability Disclosure
  slug: moonpay-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: MoonPay Trust Center
  slug: moonpay-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 7
skills:
- name: moonpay-auth
  slug: moonpay-auth
  url: https://artifacts.apis.io/moonpay/skills/moonpay-auth.md
- name: moonpay-buy-crypto
  slug: moonpay-buy-crypto
  url: https://artifacts.apis.io/moonpay/skills/moonpay-buy-crypto.md
- name: moonpay-deposit
  slug: moonpay-deposit
  url: https://artifacts.apis.io/moonpay/skills/moonpay-deposit.md
- name: moonpay-export-data
  slug: moonpay-export-data
  url: https://artifacts.apis.io/moonpay/skills/moonpay-export-data.md
- name: moonpay-mcp
  slug: moonpay-mcp
  url: https://artifacts.apis.io/moonpay/skills/moonpay-mcp.md
- name: moonpay-swap-tokens
  slug: moonpay-swap-tokens
  url: https://artifacts.apis.io/moonpay/skills/moonpay-swap-tokens.md
- name: moonpay-virtual-account
  slug: moonpay-virtual-account
  url: https://artifacts.apis.io/moonpay/skills/moonpay-virtual-account.md
slug: moonpay
tags:
- Company
- Crypto Infrastructure
- Payments
- Cryptocurrency
- On-Ramp
- Off-Ramp
- Fintech
- Digital Wallet
- Blockchain
- KYC
website: https://www.moonpay.com
---
