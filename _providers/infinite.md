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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 92
  human_in_the_loop: 2
  name: Infinite Agentic Access
  operation_count: 159
  slug: infinite-agentic-access
  summary_line: 159 operations · 92 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: Virtual and external account management
  name: Infinite Accounts API
  slug: infinite-accounts-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The Agents API from Infinite, for agents.
  name: Infinite Agents API
  slug: infinite-agents-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The assistant API from Infinite, for assistant.
  name: Infinite Assistant API
  slug: infinite-assistant-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The balance-accounts API from Infinite, for balance-accounts.
  name: Infinite Balance Accounts API
  slug: infinite-balance-accounts-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The cases API from Infinite, for cases.
  name: Infinite Cases API
  slug: infinite-cases-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The Compliance API from Infinite, for compliance.
  name: Infinite Compliance API
  slug: infinite-compliance-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The Counterparties API from Infinite, for counterparties.
  name: Infinite Counterparties API
  slug: infinite-counterparties-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: Customer identity management
  name: Infinite Customers API
  slug: infinite-customers-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: Document upload and management
  name: Infinite Documents API
  slug: infinite-documents-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: External bank account management
  name: Infinite External Bank Accounts API
  slug: infinite-external-bank-accounts-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: External wallet management
  name: Infinite External Wallets API
  slug: infinite-external-wallets-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The fixed-routes API from Infinite, for fixed-routes.
  name: Infinite Fixed Routes API
  slug: infinite-fixed-routes-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The FX API from Infinite, for fx.
  name: Infinite FX API
  slug: infinite-fx-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: System health and monitoring
  name: Infinite Health API
  slug: infinite-health-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The Liquidity API from Infinite, for liquidity.
  name: Infinite Liquidity API
  slug: infinite-liquidity-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The Mandates API from Infinite, for mandates.
  name: Infinite Mandates API
  slug: infinite-mandates-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The organizations API from Infinite, for organizations.
  name: Infinite Organizations API
  slug: infinite-organizations-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The Payment outcome intents API from Infinite, for payment outcome intents.
  name: Infinite Payment outcome intents API
  slug: infinite-payment-outcome-intents-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: Quote creation and management
  name: Infinite Quotes API
  slug: infinite-quotes-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The RFIs API from Infinite, for rfis.
  name: Infinite RFIs API
  slug: infinite-rfis-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: Sandbox utilities
  name: Infinite Sandbox API
  slug: infinite-sandbox-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: Terms of Service acceptance
  name: Infinite Terms of Service API
  slug: infinite-terms-of-service-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The Transfer drafts API from Infinite, for transfer drafts.
  name: Infinite Transfer drafts API
  slug: infinite-transfer-drafts-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: Money movement and transaction tracking
  name: Infinite Transfers API
  slug: infinite-transfers-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: Identity verification workflows
  name: Infinite Verification API
  slug: infinite-verification-api
- baseURL: https://api.infinite.dev
  baseurl_source: declared
  description: The Webhooks API from Infinite, for webhooks.
  name: Infinite Webhooks API
  slug: infinite-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Infinite Webhooks
  slug: infinite-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/infinite/agentic-access/infinite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infinite-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/infinite/plans/infinite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infinite-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infinite/rules/infinite-rules.yml
  title: ''
  type: Spectral
  url: rules/infinite-rules.yml
- group: design
  href: https://artifacts.apis.io/infinite/json-ld/infinite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infinite-context.jsonld
- group: design
  href: https://artifacts.apis.io/infinite/vocabulary/infinite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infinite-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infinite/asyncapi/infinite-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/infinite-webhooks.yml
- group: design
  href: https://artifacts.apis.io/infinite/data-model/infinite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infinite-data-model.yml
- group: design
  href: https://artifacts.apis.io/infinite/conventions/infinite-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/infinite-conventions.yml
- group: design
  href: https://artifacts.apis.io/infinite/conventions/infinite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infinite-conventions.yml
- group: auth
  href: https://artifacts.apis.io/infinite/authentication/infinite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infinite-authentication.yml
- group: design
  href: https://artifacts.apis.io/infinite/errors/infinite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infinite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infinite/conformance/infinite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infinite/llms/infinite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinite-llms.txt
- group: other
  href: https://artifacts.apis.io/infinite/a2a/infinite-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/infinite-a2a.yml
- group: auth
  href: https://artifacts.apis.io/infinite/well-known/infinite-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infinite-security.txt
- group: agent
  href: https://artifacts.apis.io/infinite/well-known/infinite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infinite-well-known.yml
- group: other
  href: https://artifacts.apis.io/infinite/hosts/infinite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infinite-hosts.yml
- group: other
  href: https://artifacts.apis.io/infinite/vendors/infinite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infinite-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://infinite.net/resources/learn/glossary/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infinite.net/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://infinite.net/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infinite.net/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://infinite.net/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://infinite.net/news
- group: start
  title: ''
  type: Login
  url: https://infinite.net/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infiniteagents
- group: company
  title: ''
  type: Blog
  url: https://infinite.net/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.infinite.net/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infinite.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.infinite.dev/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.infinite.net/welcome
- group: auth
  href: https://artifacts.apis.io/infinite/security/infinite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infinite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infinite/security/infinite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infinite.net
created: '2026-12-17'
description: 'Infinite is the AI-native financial platform for global USD commerce: Compliance AI, USD accounts, and money movement on one network. It provides AI-driven compliance, KYC/KYB, transaction monitoring, sanctions screening, and supports stablecoin and SWIFT payments, enabling global mass payments, treasury management, and virtual accounts.'
image: https://infinite.net/og?title=AI-native+payments+and+compliance+layer+for+global+business
jsonld:
- class_count: 120
  name: Infinite Context
  property_count: 429
  slug: infinite-context
layout: provider
modified: '2026-12-17'
name: Infinite
nav: Providers
network: true
overview: 'Infinite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Accounts API, Agents API, Assistant API, and 23 more. Tagged areas include Fintech, Payments, Compliance, Artificial Intelligence, and Banking.


  The Infinite catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Infinite''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 28 more developer resources.'
plans:
- name: Infinite Plans Pricing
  plan_count: 3
  slug: infinite-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Infinite API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 11
  slug: infinite-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 20.4
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 51.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 51.2
    discoverability: 76.8
    operational_transparency: 21.4
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Infinite Authentication
  slug: infinite-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Infinite Domain Security
  slug: infinite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Infinite Vulnerability Disclosure
  slug: infinite-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: infinite
tags:
- Fintech
- Payments
- Compliance
- Artificial Intelligence
- Banking
website: https://infinite.net
---
