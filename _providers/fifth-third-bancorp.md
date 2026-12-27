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
  band_gated_from: agent-native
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Fifth Third Bancorp Agentic Access
  operation_count: 53
  slug: fifth-third-bancorp-agentic-access
  summary_line: 53 operations · 19 acting
api_count: 1
apis:
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: The Authentication section explains how to securely interact with Newline's API using access tokens and static IP addresses. Learn how to generate and refresh tokens to access protected resources. **E
  name: Fifth Third Bancorp Auth API
  slug: fifth-third-bancorp-auth-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: The Combined Transfers endpoint allows clients to create both a transfer and a counterparty in a single API call. This simplifies the process by eliminating the need to first create an external synthe
  name: Fifth Third Bancorp Combined Transfers API
  slug: fifth-third-bancorp-combined-transfers-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: 'Fifth Third Bank holds Custodial Accounts and represents funds managed for Customers. Through these endpoints, you can manage balances and track account statuses. **Endpoints:** - GET [List Custodial '
  name: Fifth Third Bancorp Custodial Accounts API
  slug: fifth-third-bancorp-custodial-accounts-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: Customer Products link Customers to financial products. This section outlines how to onboard customers, manage their product relationships, and track statuses. **Endpoints:** - GET [List Customer Prod
  name: Fifth Third Bancorp Customer Products API
  slug: fifth-third-bancorp-customer-products-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: The Customers section provides details on managing end-user accounts. Learn how to create, update, and archive customer records and onboard them to financial products while meeting KYC/AML requirement
  name: Fifth Third Bancorp Customers API
  slug: fifth-third-bancorp-customers-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: 'Pools group multiple Customers for asset sharing and distributed account ownership. Each Pool is unique to a Customer or program. **Endpoints:** - GET [List Pools: GET /pools](https://developers.newli'
  name: Fifth Third Bancorp Pools API
  slug: fifth-third-bancorp-pools-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: 'Products represent financial services available in your program. Discover onboarding requirements, prerequisites, and detailed product configurations. **Endpoints:** - GET [List Products: GET /product'
  name: Fifth Third Bancorp Products API
  slug: fifth-third-bancorp-products-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: 'The Returns endpoints help initiate, track, and manage returns of received and originated payments. These endpoints are accessible within the Sandbox and Production environments. **Endpoints:** - GET '
  name: Fifth Third Bancorp Returns API
  slug: fifth-third-bancorp-returns-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: 'The Sandbox section provides tools to test and simulate interactions with the Newline API in a controlled environment. **Endpoints:** - POST [Simulate a Transaction: POST /sandbox/mock_transactions](h'
  name: Fifth Third Bancorp Sandbox API
  slug: fifth-third-bancorp-sandbox-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: 'Synthetic Accounts serve as the foundation for asset tracking in Newline. They allow for flexible configurations tailored to your program. **Endpoints:** - GET [List Synthetic Account Types: GET /synt'
  name: Fifth Third Bancorp Synthetic Accounts API
  slug: fifth-third-bancorp-synthetic-accounts-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: 'Transactions represent asset movements, such as ACH payments, wire transfers, or card purchases. Track transaction statuses and events through these endpoints. **Endpoints:** - GET [List Transactions:'
  name: Fifth Third Bancorp Transactions API
  slug: fifth-third-bancorp-transactions-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: 'Transfers facilitate the movement of assets between accounts, enabling transactions such as payments and withdrawals. **Endpoints:** - GET [List Transfers: GET /transfers](https://developers.newline53'
  name: Fifth Third Bancorp Transfers API
  slug: fifth-third-bancorp-transfers-api
- baseURL: https://sandbox.newline53.com/api/v1
  baseurl_source: declared
  description: 'VRNs act as aliases for accounts, enabling unique use cases like accounts receivable segmentation or reconciliation. **Endpoints:** - GET [List Virtual Reference Numbers: GET /virtual_reference_number'
  name: Fifth Third Bancorp Virtual Reference Numbers API
  slug: fifth-third-bancorp-virtual-reference-numbers-api
artifact_total: 20
asyncapis:
- description: ''
  name: Fifth Third Bancorp Newline Webhooks
  slug: fifth-third-bancorp-newline-webhooks
collections:
- collection_type: open
  name: Newline Platform API
  slug: open-newline-platform-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.53.com/blog/
- group: other
  href: https://artifacts.apis.io/fifth-third-bancorp/capabilities/fifth-third-bancorp-capability-edges.yml
  title: Fifth Third Bancorp Business Capability Map
  type: CapabilityMap
  url: capabilities/fifth-third-bancorp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fifth-third-bancorp/agentic-access/fifth-third-bancorp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fifth-third-bancorp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fifth-third-bancorp/authentication/fifth-third-bancorp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fifth-third-bancorp-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.53.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.newline53.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.newline53.com/docs/welcome
- group: docs
  title: ''
  type: OpenAPI
  url: https://developers.newline53.com/openapi/newline-platform-api.json
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/newline53
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/newline53
- group: operate
  title: ''
  type: StatusPage
  url: https://status.newline53.com
- group: operate
  title: ''
  type: Changelog
  url: https://developers.newline53.com/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.53.com/content/fifth-third/en/privacy-security.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fifth-third-bank
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.53.com/
- group: other
  title: ''
  type: TreasuryManagement
  url: https://www.53.com/content/fifth-third/en/commercial-banking/payments-and-treasury-management.html
- group: other
  title: ''
  type: EmbeddedFinance
  url: https://newline53.com/
- group: auth
  href: https://artifacts.apis.io/fifth-third-bancorp/security/fifth-third-bancorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fifth-third-bancorp-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fifth-third-bancorp/mcp/fifth-third-bancorp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fifth-third-bancorp-mcp.yml
- group: build
  href: https://artifacts.apis.io/fifth-third-bancorp/mcp/fifth-third-bancorp-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fifth-third-bancorp-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/fifth-third-bancorp/packages/fifth-third-bancorp-packages.yml
  title: ''
  type: Packages
  url: packages/fifth-third-bancorp-packages.yml
- group: build
  href: https://artifacts.apis.io/fifth-third-bancorp/packages/fifth-third-bancorp-packages.yml
  title: ''
  type: SDKs
  url: packages/fifth-third-bancorp-packages.yml
- group: agent
  href: https://artifacts.apis.io/fifth-third-bancorp/skills/_index.yml
  title: ''
  type: AgentSkills
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fifth-third-bancorp/asyncapi/fifth-third-bancorp-newline-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fifth-third-bancorp-newline-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fifth-third-bancorp/llms/fifth-third-bancorp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fifth-third-bancorp-llms.txt
- group: other
  href: https://artifacts.apis.io/fifth-third-bancorp/overlays/fifth-third-bancorp-newline-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fifth-third-bancorp-newline-platform-overlay.yaml
- group: design
  href: https://artifacts.apis.io/fifth-third-bancorp/conformance/fifth-third-bancorp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fifth-third-bancorp-conformance.yml
- group: design
  href: https://artifacts.apis.io/fifth-third-bancorp/errors/fifth-third-bancorp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fifth-third-bancorp-problem-types.yml
- group: build
  href: https://artifacts.apis.io/fifth-third-bancorp/errors/fifth-third-bancorp-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/fifth-third-bancorp-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/fifth-third-bancorp/lifecycle/fifth-third-bancorp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fifth-third-bancorp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fifth-third-bancorp/conventions/fifth-third-bancorp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fifth-third-bancorp-conventions.yml
- group: operate
  href: https://artifacts.apis.io/fifth-third-bancorp/changelog/fifth-third-bancorp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fifth-third-bancorp-changelog.yml
- group: start
  href: https://artifacts.apis.io/fifth-third-bancorp/sandbox/fifth-third-bancorp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fifth-third-bancorp-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fifth-third-bancorp/data-model/fifth-third-bancorp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fifth-third-bancorp-data-model.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.newline53.com/docs/quickstart-guide-completing-a-transfer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.newline53.com/docs/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/fifth-third-bancorp/terms/fifth-third-bancorp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fifth-third-bancorp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fifth-third-bancorp/eligibility/fifth-third-bancorp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fifth-third-bancorp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fifth-third-bancorp/data-license/fifth-third-bancorp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fifth-third-bancorp-data-license.yml
created: '2026-03-21'
description: 'Fifth Third Bancorp is a diversified super-regional financial services company providing commercial banking, branch banking, consumer lending, and wealth and asset management services across multiple U.S. states. Its embedded-finance arm, Newline by Fifth Third (built on the 2023 Rize Money acquisition), operates a documented, API-first Banking-as-a-Service platform: the Newline Platform API exposes payments (ACH, wire, Real-Time Payments/RTP, book transfers), FDIC-insured deposit and custodial accounts, synthetic accounts, virtual reference numbers, card issuing, customer/KYC onboarding, transactions, returns, and webhook/message-queue notifications so fintechs and enterprises can embed financial products directly with Fifth Third Bank.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fifth-third-bancorp.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 34 tools listed.
  name: Fifth Third Bancorp MCP Server
  slug: newline
modified: '2026-10-06'
name: Fifth Third Bancorp
nav: Providers
network: true
overview: 'Fifth Third Bancorp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Auth API, Combined Transfers API, Custodial Accounts API, and 10 more. Tagged areas include Banking, United States, Embedded Finance, Banking as a Service, and Payments.


  The Fifth Third Bancorp catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fifth Third Bancorp''s developer surface includes engineering blog, authentication, documentation, changelog, sandbox, getting-started guide, and 33 more developer resources.'
press:
- date: ''
  title: Fifth Third Bancorp Investor Meetings
  url: http://s23.q4cdn.com/252949160/files/doc_presentation/2025/2025-European-Roadshow-Deck-vF.pdf
- date: ''
  title: Fifth Third and Brex Partner to Bring AI-Powered Finance ...
  url: https://www.53.com/content/fifth-third/en/media-center/press-releases/2025/press-release-2025-12-09.html
- date: ''
  title: Fifth Third Sees 'Pretty Remarkable' AI Ability to Lower Costs
  url: https://www.bloomberg.com/news/articles/2026-03-11/fifth-third-sees-pretty-remarkable-outcome-of-ai-to-lower-cost
- date: ''
  title: Financial Information - Quarterly and Annual Reports
  url: https://ir.53.com/financial-information/quarterly-and-annual-reports/default.aspx
- date: ''
  title: Fifth Third Bank Welcomes Back Art Weston
  url: https://ir.53.com/news/news-details/2022/Fifth-Third-Bank-Welcomes-Back-Art-Weston/default.aspx
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Fifth Third Bancorp API Rules
  rule_count: 50
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 11
  slug: fifth-third-bancorp-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.29
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 64.1
    developer_ergonomics: 76.7
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fifth-third-bancorp/fifth-third-bancorp-2026-06-20T181156.png
security:
- kind: authentication
  name: Fifth Third Bancorp Authentication
  slug: fifth-third-bancorp-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fifth Third Bancorp Domain Security
  slug: fifth-third-bancorp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fifth-third-bancorp
tags:
- Banking
- United States
- Embedded Finance
- Banking as a Service
- Payments
- ACH
- Real-Time Payments
- Deposits
- Card Issuing
- Commercial Banking
- Consumer Lending
- Wealth Management
- Treasury Management
- Super-Regional Bank
- Fortune 500
website: https://www.53.com/
---
