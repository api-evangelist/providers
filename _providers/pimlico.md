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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified ERC-4337 JSON-RPC endpoint exposing both the Pimlico bundler (eth_sendUserOperation, eth_estimateUserOperationGas, eth_getUserOperationReceipt, pimlico_getUserOperationGasPrice, pimlico_getUse
  name: Pimlico Bundler & Paymaster API
  slug: pimlico-bundler-paymaster-api
- description: 'REST management API for the Pimlico platform used to create, list, retrieve, and update sponsorship policies that govern which user operations are eligible for gas sponsorship. Uses cursor pagination '
  name: Pimlico Platform API
  slug: pimlico-platform-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/pimlico/plans/pimlico-plans.yml
  title: ''
  type: Plans
  url: plans/pimlico-plans.yml
- group: operate
  href: https://artifacts.apis.io/pimlico/rate-limits/pimlico-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pimlico-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pimlico/finops/pimlico-finops.yml
  title: ''
  type: FinOps
  url: finops/pimlico-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pimlico.io/pricing
- group: commercial
  href: https://artifacts.apis.io/pimlico/terms/pimlico-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pimlico-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pimlico/privacy/pimlico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pimlico-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pimlico/eligibility/pimlico-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pimlico-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pimlico/data-license/pimlico-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pimlico-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://www.pimlico.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.pimlico.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pimlico.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pimlico.io/references/bundler
- group: start
  title: ''
  type: Quickstart
  url: https://docs.pimlico.io/references/permissionless
- group: operate
  title: ''
  type: Support
  url: https://t.me/pimlicoHQ
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pimlicolabs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pimlico.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.pimlico.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pimlico.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pimlico.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pimlico.io
- group: other
  title: ''
  type: X
  url: https://x.com/pimlicoHQ
- group: agent
  href: https://artifacts.apis.io/pimlico/llms/pimlico-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pimlico-llms.txt
- group: auth
  href: https://artifacts.apis.io/pimlico/well-known/pimlico-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pimlico-security.txt
- group: agent
  href: https://artifacts.apis.io/pimlico/well-known/pimlico-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pimlico-well-known.yml
- group: build
  href: https://artifacts.apis.io/pimlico/packages/pimlico-packages.yml
  title: ''
  type: Packages
  url: packages/pimlico-packages.yml
- group: build
  href: https://artifacts.apis.io/pimlico/packages/pimlico-packages.yml
  title: ''
  type: SDKs
  url: packages/pimlico-packages.yml
- group: auth
  href: https://artifacts.apis.io/pimlico/authentication/pimlico-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pimlico-authentication.yml
- group: design
  href: https://artifacts.apis.io/pimlico/conventions/pimlico-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pimlico-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pimlico/security/pimlico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pimlico-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pimlico/security/pimlico-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pimlico-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pimlico.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/pimlico/security/pimlico-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pimlico-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pimlico/security/pimlico-trust-center.yml
  title: ''
  type: Compliance
  url: security/pimlico-trust-center.yml
- group: design
  href: https://artifacts.apis.io/pimlico/lifecycle/pimlico-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pimlico-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pimlico/lifecycle/pimlico-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pimlico-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pimlico/conformance/pimlico-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pimlico-conformance.yml
- group: design
  href: https://artifacts.apis.io/pimlico/errors/pimlico-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pimlico-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pimlico/data-model/pimlico-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pimlico-data-model.yml
- group: start
  href: https://artifacts.apis.io/pimlico/sandbox/pimlico-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pimlico-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/pimlico/rate-limits/pimlico-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pimlico-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pimlico/plans/pimlico-plans.yml
  title: ''
  type: Plans
  url: plans/pimlico-plans.yml
- group: commercial
  href: https://artifacts.apis.io/pimlico/finops/pimlico-finops.yml
  title: ''
  type: FinOps
  url: finops/pimlico-finops.yml
- group: agent
  href: https://artifacts.apis.io/pimlico/mcp/pimlico-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pimlico-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pimlico/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Pimlico is the world's most popular ERC-4337 account abstraction infrastructure platform, providing production bundler and paymaster APIs plus a platform management API for building, deploying, and operating smart accounts on Ethereum and 100+ EVM-compatible chains. Its verifying paymaster sponsors gas for gasless transactions, its ERC-20 paymaster lets users pay gas in stablecoins and other tokens, and its bundler submits, estimates, and tracks ERC-4337 user operations. Developers integrate through the permissionless.js TypeScript SDK (built on viem) against a single JSON-RPC endpoint keyed by chain, and manage sponsorship policies, API keys, and billing through the Pimlico dashboard.
finops:
- has_sources: true
  method: searched
  name: Pimlico Finops
  primary_unit: ''
  service_category: ''
  slug: pimlico-finops
  template: false
image: https://avatars.githubusercontent.com/u/125581500?v=4
layout: provider
modified: '2026-07-20'
name: Pimlico
nav: Providers
network: true
overview: 'Pimlico is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Account Abstraction, ERC-4337, Blockchain, and Ethereum.


  Pimlico''s developer surface includes pricing, documentation, API reference, quickstart, support, signup flow, authentication, and 37 more developer resources.'
plans:
- name: Pimlico Plans
  plan_count: 2
  slug: pimlico-plans
random_paper: 29
rate_limits:
- limit_count: 2
  name: Pimlico Rate Limits
  slug: pimlico-rate-limits
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 19.5
      score: 34.6
      weight: 0.15
    base: 41.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.18
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 44.2
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pimlico/pimlico-2026-08-17T081231.png
security:
- kind: authentication
  name: Pimlico Authentication
  slug: pimlico-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pimlico Domain Security
  slug: pimlico-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pimlico Vulnerability Disclosure
  slug: pimlico-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pimlico Trust Center
  slug: pimlico-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Pay gas in an ERC-20 token via the ERC-20 paymaster
  slug: pimlico-pay-gas-in-erc20
  url: https://artifacts.apis.io/pimlico/skills/pimlico-pay-gas-in-erc20.md
- name: Sponsor a gasless user operation with the verifying paymaster
  slug: pimlico-sponsor-gasless-user-operation
  url: https://artifacts.apis.io/pimlico/skills/pimlico-sponsor-gasless-user-operation.md
slug: pimlico
tags:
- Company
- Account Abstraction
- ERC-4337
- Blockchain
- Ethereum
- Web3
- Paymaster
- Bundler
- Smart Accounts
- Gas Sponsorship
- Wallets
- Infrastructure
website: https://www.pimlico.io
---
