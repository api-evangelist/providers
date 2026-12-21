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
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Mesh Connect Agentic Access
  operation_count: 50
  slug: mesh-connect-agentic-access
  summary_line: 50 operations · 23 acting
api_count: 2
apis:
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The Assets API from Mesh Connect — 2 operation(s) for assets.
  name: Mesh Connect Assets API
  slug: mesh-connect-assets-api
- baseURL: https://admin-api.meshconnect.com
  baseurl_source: contract
  description: The Auth token API from Mesh Connect — 1 operation(s) for auth token.
  name: Mesh Connect Auth token API
  slug: mesh-connect-auth-token-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: '### Supported integrations: ```Robinhood``` ```ETrade``` ```Alpaca``` ```WeBull``` ```Stash``` ```InteractiveBrokers``` ```Public``` ```Coinbase``` ```Kraken``` ```CoinbasePro``` ```CryptoCom``` ```Bi'
  name: Mesh Connect Balance API
  slug: mesh-connect-balance-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The BrokerAccountDetail API from Mesh Connect — 1 operation(s) for brokeraccountdetail.
  name: Mesh Connect BrokerAccountDetail API
  slug: mesh-connect-brokeraccountdetail-api
- baseURL: https://admin-api.meshconnect.com
  baseurl_source: contract
  description: The Main Clients API from Mesh Connect — 1 operation(s) for main clients.
  name: Mesh Connect Main Clients API
  slug: mesh-connect-main-clients-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The recommended approach for account authentication. Front manages multiple authentication flows and handles all authentication steps such as MFA codes and OAuth redirect through our web and mobile SD
  name: Mesh Connect Managed Account Authentication API
  slug: mesh-connect-managed-account-authentication-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The Managed Transfers API from Mesh Connect — 10 operation(s) for managed transfers.
  name: Mesh Connect Managed Transfers API
  slug: mesh-connect-managed-transfers-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: '### Supported integrations: ```Robinhood``` ```ETrade``` ```Alpaca``` ```WeBull``` ```Stash``` ```InteractiveBrokers``` ```Public``` ```Coinbase``` ```Kraken``` ```CoinbasePro``` ```CryptoCom``` ```Op'
  name: Mesh Connect Portfolio API
  slug: mesh-connect-portfolio-api
- baseURL: https://admin-api.meshconnect.com
  baseurl_source: contract
  description: The Registered Clients API from Mesh Connect — 3 operation(s) for registered clients.
  name: Mesh Connect Registered Clients API
  slug: mesh-connect-registered-clients-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: Not recommended approach. Using this approach, the API client is responsible for handling multiple authentication flows and supporting future updates and changes.
  name: Mesh Connect Self Managed Account Authentication API
  slug: mesh-connect-self-managed-account-authentication-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: '### Supported integrations: ```Robinhood``` ```ETrade``` ```Alpaca``` ```WeBull``` ```Stash``` ```InteractiveBrokers``` ```Public``` ```Coinbase``` ```Kraken``` ```CoinbasePro``` ```CryptoCom``` ```Bi'
  name: Mesh Connect Transactions API
  slug: mesh-connect-transactions-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: '### Supported integrations: ```Robinhood``` ```Coinbase``` ```Kraken``` ```CoinbasePro``` ```CryptoCom``` ```Binance``` ```Gemini``` ```OkCoin``` ```KuCoin``` ```BinanceInternational``` ```Bitstamp```'
  name: Mesh Connect Transfers API
  slug: mesh-connect-transfers-api
artifact_total: 32
asyncapis:
- description: ''
  name: Mesh Connect Transfers Webhooks
  slug: mesh-connect-transfers-webhooks
collections:
- collection_type: open
  name: Admin Assets API
  slug: open-mesh-connect-assets-api
- collection_type: open
  name: Admin Assets Auth token API
  slug: open-mesh-connect-auth-token-api
- collection_type: open
  name: Admin Assets Balance API
  slug: open-mesh-connect-balance-api
- collection_type: open
  name: Admin Assets BrokerAccountDetail API
  slug: open-mesh-connect-brokeraccountdetail-api
- collection_type: open
  name: Admin Assets Main Clients API
  slug: open-mesh-connect-main-clients-api
- collection_type: open
  name: Admin Assets Managed Account Authentication API
  slug: open-mesh-connect-managed-account-authentication-api
- collection_type: open
  name: Admin Assets Managed Transfers API
  slug: open-mesh-connect-managed-transfers-api
- collection_type: open
  name: Admin Assets Portfolio API
  slug: open-mesh-connect-portfolio-api
- collection_type: open
  name: Admin Assets Registered Clients API
  slug: open-mesh-connect-registered-clients-api
- collection_type: open
  name: Admin Assets Self Managed Account Authentication API
  slug: open-mesh-connect-self-managed-account-authentication-api
- collection_type: open
  name: Admin Assets Transactions API
  slug: open-mesh-connect-transactions-api
- collection_type: open
  name: Admin Assets Transfers API
  slug: open-mesh-connect-transfers-api
common:
- group: other
  href: https://artifacts.apis.io/mesh-connect/capabilities/mesh-connect-capability-edges.yml
  title: Mesh Connect Business Capability Map
  type: CapabilityMap
  url: capabilities/mesh-connect-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mesh-connect/overlays/mesh-connect-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mesh-connect-admin-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mesh-connect/agentic-access/mesh-connect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mesh-connect-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.meshpay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.meshconnect.com/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meshconnect.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.meshconnect.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.meshconnect.com/build/15min-quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.meshpay.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FrontFin
- group: operate
  title: ''
  type: StatusPage
  url: https://status.meshconnect.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.meshconnect.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meshpay.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meshpay.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.meshpay.com/security
- group: auth
  href: https://artifacts.apis.io/mesh-connect/security/mesh-connect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mesh-connect-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mesh-connect/security/mesh-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesh-connect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mesh-connect/authentication/mesh-connect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mesh-connect-authentication.yml
- group: build
  href: https://artifacts.apis.io/mesh-connect/packages/mesh-connect-packages.yml
  title: ''
  type: Packages
  url: packages/mesh-connect-packages.yml
- group: build
  href: https://artifacts.apis.io/mesh-connect/packages/mesh-connect-packages.yml
  title: ''
  type: SDKs
  url: packages/mesh-connect-packages.yml
- group: agent
  href: https://artifacts.apis.io/mesh-connect/llms/mesh-connect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mesh-connect-llms.txt
- group: agent
  href: https://artifacts.apis.io/mesh-connect/mcp/mesh-connect-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mesh-connect-mcp.yml
- group: start
  href: https://artifacts.apis.io/mesh-connect/sandbox/mesh-connect-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mesh-connect-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/mesh-connect/changelog/mesh-connect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mesh-connect-changelog.yml
- group: design
  href: https://artifacts.apis.io/mesh-connect/lifecycle/mesh-connect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mesh-connect-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mesh-connect/conventions/mesh-connect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mesh-connect-conventions.yml
- group: design
  href: https://artifacts.apis.io/mesh-connect/conformance/mesh-connect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mesh-connect-conformance.yml
- group: design
  href: https://artifacts.apis.io/mesh-connect/errors/mesh-connect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mesh-connect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mesh-connect/data-model/mesh-connect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mesh-connect-data-model.yml
- group: design
  href: https://artifacts.apis.io/mesh-connect/components/mesh-connect-components.yml
  title: ''
  type: Components
  url: components/mesh-connect-components.yml
- group: design
  href: https://artifacts.apis.io/mesh-connect/asyncapi/mesh-connect-transfers-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mesh-connect-transfers-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mesh-connect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/mesh-connect/terms/mesh-connect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mesh-connect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mesh-connect/privacy/mesh-connect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mesh-connect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mesh-connect/compliance/mesh-connect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mesh-connect-compliance.yml
- group: other
  href: https://artifacts.apis.io/mesh-connect/eligibility/mesh-connect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mesh-connect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mesh-connect/ai-preferences/mesh-connect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mesh-connect-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mesh-connect/data-license/mesh-connect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mesh-connect-data-license.yml
created: '2026-07-17'
description: Mesh (formerly Mesh Connect) is a global crypto payments network that lets businesses accept crypto payments from 300+ wallets and exchanges and settle in stablecoins or local currency through a single integration. The Mesh Integration API and embeddable Link SDK handle account connection, credential validation, MFA, portfolio and balance aggregation, and managed crypto transfers across exchanges and self-custody wallets. Mesh is backed by Paradigm and operates in the crypto-infrastructure sector.
image: https://cdn.prod.website-files.com/656cc624086b77872a31a084/68d80ffccc987492d4bd2e0a_Untitled%20design%20(81).png
layout: provider
modified: '2026-07-20'
name: Mesh Connect
nav: Providers
network: true
overview: 'Mesh Connect publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Assets API, Auth token API, Balance API, and 9 more. Tagged areas include Company, Crypto Infrastructure, Crypto Payments, Digital Assets, and Wallets.


  The Mesh Connect catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mesh Connect''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, sandbox, changelog, and 31 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Mesh Connect API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 9
  slug: mesh-connect-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.87
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 60.9
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mesh-connect/mesh-connect-2026-08-07T172619.png
security:
- kind: authentication
  name: Mesh Connect Authentication
  slug: mesh-connect-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Mesh Connect Domain Security
  slug: mesh-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Mesh Connect Trust Center
  slug: mesh-connect-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Connect an account and read its portfolio
  slug: mesh-connect-connect-and-read-portfolio
- name: Quote, preview, and execute a managed crypto transfer
  slug: mesh-connect-execute-managed-transfer
slug: mesh-connect
tags:
- Company
- Crypto Infrastructure
- Crypto Payments
- Digital Assets
- Wallets
- Exchange
- Embedded Finance
- Stablecoins
- Payments
website: https://www.meshpay.com
---
