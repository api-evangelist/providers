---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://quotes.eco.com
  baseurl_source: declared
  description: The Quotes V1 API from Eco — 2 operation(s) for quotes v1.
  name: Eco Quotes V1 API
  slug: eco-quotes-v1-api
- baseURL: https://quotes.eco.com
  baseurl_source: declared
  description: The Quotes V2 API from Eco — 4 operation(s) for quotes v2.
  name: Eco Quotes V2 API
  slug: eco-quotes-v2-api
- baseURL: https://quotes.eco.com
  baseurl_source: declared
  description: The Quotes V3 API from Eco — 9 operation(s) for quotes v3.
  name: Eco Quotes V3 API
  slug: eco-quotes-v3-api
artifact_total: 11
collections:
- collection_type: open
  name: Eco Routes Quotes V1 API
  slug: open-eco-quotes-v1-api
- collection_type: open
  name: Eco Routes Quotes V1 Quotes V2 API
  slug: open-eco-quotes-v2-api
- collection_type: open
  name: Eco Routes Quotes V1 Quotes V3 API
  slug: open-eco-quotes-v3-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.eco.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://eco.com/blog/rss/
- group: auth
  href: https://artifacts.apis.io/eco/security/eco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eco.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.eco.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eco.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.eco.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.eco.com/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://eco.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eco
- group: operate
  title: ''
  type: Support
  url: https://www.eco.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eco.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eco.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/eco/packages/eco-packages.yml
  title: ''
  type: Packages
  url: packages/eco-packages.yml
- group: build
  href: https://artifacts.apis.io/eco/packages/eco-packages.yml
  title: ''
  type: SDKs
  url: packages/eco-packages.yml
- group: build
  href: https://artifacts.apis.io/eco/cli/eco-cli.yml
  title: ''
  type: CLI
  url: cli/eco-cli.yml
- group: agent
  href: https://artifacts.apis.io/eco/llms/eco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eco-llms.txt
- group: agent
  href: https://artifacts.apis.io/eco/mcp/eco-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eco-mcp.yml
- group: other
  href: https://artifacts.apis.io/eco/overlays/eco-routes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eco-routes-overlay.yaml
- group: design
  href: https://artifacts.apis.io/eco/conformance/eco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eco-conformance.yml
- group: design
  href: https://artifacts.apis.io/eco/errors/eco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eco/lifecycle/eco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eco-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eco/conventions/eco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eco-conventions.yml
- group: design
  href: https://artifacts.apis.io/eco/data-model/eco-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eco-data-model.yml
- group: auth
  href: https://artifacts.apis.io/eco/authentication/eco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eco-authentication.yml
- group: start
  href: https://artifacts.apis.io/eco/sandbox/eco-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eco-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/eco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/eco/terms/eco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eco/privacy/eco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eco/eligibility/eco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eco/ai-preferences/eco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eco-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eco/data-license/eco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eco-data-license.yml
created: '2026-07-17'
description: 'Eco is a developer platform for programmable stablecoin infrastructure — "The Stablecoin Network That Makes Money Programmable." It provides real-time, non-custodial cross-chain stablecoin routing, liquidity, and orchestration across onchain markets through four products: Routes (intent-based cross-chain transfers and swaps fulfilled by competing solvers in 20-40 seconds), Programmable Addresses (deterministic CREATE2 deposit/withdrawal addresses with pre-programmed routing, via Solana Deposit Addresses and Circle Gateway), Programmable Transactions (single-transaction multi-contract "Sauce" execution, beta), and Orchestration (a composition layer over Routes, transactions, and compliance, beta). The Routes REST API exposes quote, intent, and solver operations across V1/V2/V3, requiring no authentication (a dAppID is passed in the request body for attribution). Eco supports 16+ chains and 240+ directional pairs and is used by stablecoin issuers, wallets, exchanges, payment
  platforms, DeFi protocols, treasury managers, and AI agents.'
image: https://cdn.prod.website-files.com/67af51ad91d062ee8ef52137/69c2cc38e52fc86cca6c5320_Stablecoin%20Economy%20OG%20(5)%20(1).jpg
layout: provider
modified: '2026-10-06'
name: Eco
nav: Providers
network: true
overview: 'Eco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Quotes V1 API, Quotes V2 API, and Quotes V3 API. Tagged areas include Company, Stablecoins, Cryptocurrency, Payments, and Blockchain.


  The Eco catalog on APIs.io includes 1 Spectral governance ruleset.


  Eco''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, CLI, authentication, and 25 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Eco API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 4
  slug: eco-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.23
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 49.9
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 44.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eco/eco-2026-07-25T212742.png
security:
- kind: authentication
  name: Eco Authentication
  slug: eco-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Eco Domain Security
  slug: eco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Quote and move a stablecoin cross-chain
  slug: eco-quote-and-move-stablecoin
  url: https://artifacts.apis.io/eco/skills/eco-quote-and-move-stablecoin.md
- name: Track cross-chain intents
  slug: eco-track-intents
  url: https://artifacts.apis.io/eco/skills/eco-track-intents.md
slug: eco
tags:
- Company
- Stablecoins
- Cryptocurrency
- Payments
- Blockchain
- Cross-Chain
- DeFi
- Web3
- Infrastructure
- Financial Services
website: https://www.eco.com/
---
