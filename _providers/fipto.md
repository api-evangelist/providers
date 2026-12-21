---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Fipto Agentic Access
  operation_count: 52
  slug: fipto-agentic-access
  summary_line: 52 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: Endpoints for AISP/PISP.
  name: Fipto AISP/PISP API
  slug: fipto-aisp-pisp-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: Retrieve information about assets supported by Fipto.
  name: Fipto Assets API
  slug: fipto-assets-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: The Automations API from Fipto — 2 operation(s) for automations.
  name: Fipto Automations API
  slug: fipto-automations-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: Manage your beneficiaries to whitelist addresses for payout.
  name: Fipto Beneficiaries API
  slug: fipto-beneficiaries-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: Manage information and settings of a company.
  name: Fipto Companies API
  slug: fipto-companies-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: Manage conversions.
  name: Fipto Conversions API
  slug: fipto-conversions-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: The Internal Transfers API from Fipto — 1 operation(s) for internal transfers.
  name: Fipto Internal Transfers API
  slug: fipto-internal-transfers-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: The Payin Simulation API from Fipto — 1 operation(s) for payin simulation.
  name: Fipto Payin Simulation API
  slug: fipto-payin-simulation-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: Manage payment links.
  name: Fipto Payment links API
  slug: fipto-payment-links-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: Initiate payout and retrieve information about ongoing and completed transactions.
  name: Fipto Transactions API
  slug: fipto-transactions-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: The Travel Rule API from Fipto — 1 operation(s) for travel rule.
  name: Fipto Travel Rule API
  slug: fipto-travel-rule-api
- baseURL: https://api.fipto.app
  baseurl_source: declared
  description: Manage wallets and their related wallet details.
  name: Fipto Wallets API
  slug: fipto-wallets-api
artifact_total: 27
asyncapis:
- description: ''
  name: Fipto Webhooks
  slug: fipto-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fipto/capabilities/fipto-capability-edges.yml
  title: Fipto Business Capability Map
  type: CapabilityMap
  url: capabilities/fipto-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fipto/agentic-access/fipto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fipto-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://fipto.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fipto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fipto.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fipto.com/reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fipto.com/docs/introduction
- group: auth
  href: https://artifacts.apis.io/fipto/authentication/fipto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fipto-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://www.fipto.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.fipto.com/company/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.fipto.com/demo
- group: start
  title: ''
  type: Login
  url: https://fipto.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fipto.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fipto.com/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/galactic-meadow-917828/workspace/fipto-api-demo-environment/collection/24959087-42b9da95-ca00-4b9a-89cc-52d84d432d5f
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fipto.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.fipto.com/company/compliance
- group: agent
  href: https://artifacts.apis.io/fipto/llms/fipto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fipto-llms.txt
- group: agent
  href: https://artifacts.apis.io/fipto/mcp/fipto-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fipto-mcp.yml
- group: build
  href: https://artifacts.apis.io/fipto/packages/fipto-packages.yml
  title: ''
  type: Packages
  url: packages/fipto-packages.yml
- group: other
  href: https://artifacts.apis.io/fipto/overlays/fipto-customer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fipto-customer-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/fipto/conformance/fipto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fipto-conformance.yml
- group: design
  href: https://artifacts.apis.io/fipto/errors/fipto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fipto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fipto/lifecycle/fipto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fipto-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fipto/security/fipto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fipto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fipto/security/fipto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fipto-trust-center.yml
- group: start
  href: https://artifacts.apis.io/fipto/sandbox/fipto-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fipto-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fipto/conventions/fipto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fipto-conventions.yml
- group: design
  href: https://artifacts.apis.io/fipto/components/fipto-components.yml
  title: ''
  type: Components
  url: components/fipto-components.yml
- group: design
  href: https://artifacts.apis.io/fipto/data-model/fipto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fipto-data-model.yml
- group: design
  href: https://artifacts.apis.io/fipto/asyncapi/fipto-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fipto-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fipto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/fipto/plans/fipto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fipto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fipto/rate-limits/fipto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fipto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fipto/terms/fipto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fipto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fipto/privacy/fipto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fipto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fipto/compliance/fipto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fipto-compliance.yml
- group: other
  href: https://artifacts.apis.io/fipto/eligibility/fipto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fipto-eligibility.yml
created: '2026-08-17'
description: Fipto is a Paris-based enterprise stablecoin payments and multi-currency accounts platform that lets businesses send and receive both fiat and stablecoin payments, hold multi-asset wallets with EUR and USD named accounts, convert between fiat and digital currencies, and automate treasury and reconciliation. It is licensed as a Payment Institution by France's ACPR (code 17908) and as a Crypto-Asset Service Provider by the AMF under MiCA (authorization A2026-009), and is ISO/IEC 27001:2022 certified. Fipto publishes a REST API (OpenAPI 3.0.3) covering wallets, beneficiaries, payouts, transactions, conversions, payment links, automation rules and an AISP/PISP access surface, plus signed webhooks and an open-source Model Context Protocol server for AI agents.
finops:
- has_sources: true
  method: derived
  name: Fipto Finops
  primary_unit: ''
  service_category: ''
  slug: fipto-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 3 tools listed.
  name: Fipto MCP Server
  slug: fipto
modified: '2026-08-17'
name: Fipto
nav: Providers
network: true
overview: 'Fipto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including AISP/PISP API, Assets API, Automations API, and 9 more. Tagged areas include Company, Blockchain, Payments, Stablecoins, and Banking.


  The Fipto catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fipto''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 31 more developer resources.'
plans:
- name: Fipto Plans Pricing
  plan_count: 0
  slug: fipto-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Fipto Rate Limits
  slug: fipto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Fipto API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 6
  slug: fipto-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.21
  coverage:
    artifact_dirs: 39
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 54.7
    developer_ergonomics: 57.6
    discoverability: 71.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fipto/fipto-2026-09-02T145515.png
security:
- kind: authentication
  name: Fipto Authentication
  slug: fipto-authentication
  summary_line: httpSignature · 1 scheme
- kind: domain-security
  name: Fipto Domain Security
  slug: fipto-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Fipto Trust Center
  slug: fipto-trust-center
  summary_line: ISO/IEC 27001:2022
skill_count: 5
skills:
- name: Automate conversions and payouts on Fipto
  slug: fipto-automate-treasury
- name: Collect a stablecoin payment with a Fipto payment link
  slug: fipto-collect-with-a-payment-link
- name: Convert between fiat and digital currency on Fipto
  slug: fipto-convert-currency
- name: Pay a beneficiary from a Fipto wallet
  slug: fipto-pay-a-beneficiary
- name: Receive a payment into a Fipto wallet
  slug: fipto-receive-a-payment
slug: fipto
tags:
- Company
- Blockchain
- Payments
- Stablecoins
- Banking
- Treasury
- Cross-Border Payments
- Digital Currency
- Fintech
- Wallets
website: https://fipto.com
---
