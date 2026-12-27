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
  - '{''url'': ''https://www.finicity.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.mastercard.com/us/en/business/open-finance.html — a different registrable domain (finicity.com -> mastercard.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 6
  name: Finicity Agentic Access
  operation_count: 157
  slug: finicity-agentic-access
  summary_line: 157 operations · 83 acting · 6 human-in-the-loop
api_count: 2
apis:
- description: Hosted, embeddable account-linking experience that lets a consumer authenticate to their financial institution and permission data sharing, returning the linked accounts to the partner application.
  name: Finicity Connect
  slug: finicity-connect
- description: Generates a consumer-permissioned Verification of Assets report from aggregated account and balance data for mortgage, lending and underwriting workflows, an FCRA-regulated consumer report product.
  name: Finicity Verification of Assets (VoA) API
  slug: finicity-verification-of-assets-api
- description: Derives income streams and employment signals from permissioned transaction and payroll data to produce Verification of Income and Verification of Employment reports for lending decisions.
  name: Finicity Verification of Income & Employment (VoIE) API
  slug: finicity-verification-of-income-employment-api
- description: Analyzes permissioned transaction history to produce cash-flow, income and expense insights used for prequalification, credit decisioning and financial-health scoring.
  name: Finicity Transaction Analysis (Cash Flow) API
  slug: finicity-transaction-analysis-api
- description: Validates account ownership and status for ACH and account-funding flows, returning account, routing and owner verification signals to reduce returned payments and fraud.
  name: Finicity Payments (Account Validation) API
  slug: finicity-payments-account-validation-api
- description: FDX-aligned, consumer-permissioned open-banking data-access surface through which Finicity, as a founding Financial Data Exchange participant, shares financial data on behalf of connected institutions
  name: Finicity Open Banking Data Access (FDX)
  slug: finicity-open-banking-data-access
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Micro entries and account verification
  name: Finicity Account Validation Assistance API
  slug: finicity-account-validation-assistance-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Fetch or refresh customer accounts
  name: Finicity Accounts API
  slug: finicity-accounts-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Fetch simple customer accounts
  name: Finicity Accounts (Simple) API
  slug: finicity-accounts-simple-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Register and assign apps to customers
  name: Finicity App Registration API
  slug: finicity-app-registration-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Generate authentication tokens and manage credentials
  name: Finicity Authentication API
  slug: finicity-authentication-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Balance Analytics for businesses
  name: Finicity Balance Analytics API
  slug: finicity-balance-analytics-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Fetch account statements and generate reports asynchronously
  name: Finicity Bank Statements API
  slug: finicity-bank-statements-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Create and manage business associated with customers in order to use Balance Analytics or Cash Flow Analytics
  name: Finicity Businesses API
  slug: finicity-businesses-api-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Cash Flow Analytics for business
  name: Finicity Cash Flow Analytics API
  slug: finicity-cash-flow-analytics-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Generate cash flow reports asynchronously
  name: Finicity Cash Flow API
  slug: finicity-cash-flow-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Allow customers to log into their financial institutions and grant Finicity authorization
  name: Finicity Connect API
  slug: finicity-connect-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Allow customers to log into their financial institutions and grant Finicity authorization
  name: Finicity Connect Components API
  slug: finicity-connect-components-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Generate consumer foresight analytics reports
  name: Finicity Consumer Foresight API
  slug: finicity-consumer-foresight-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Create and manage consumers associated with customers in order to use report services
  name: Finicity Consumers API
  slug: finicity-consumers-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: APIs to retrieve customer authorization details
  name: Finicity Customer Authorization Details API
  slug: finicity-customer-authorization-details-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Enroll and manage customers
  name: Finicity Customers API
  slug: finicity-customers-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Manage data sharing consents
  name: Finicity Data Sharing Consent API
  slug: finicity-data-sharing-consent-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Match the request details to the Institution account holder details
  name: Finicity Identity API
  slug: finicity-identity-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Search and fetch financial institutions
  name: Finicity Institutions API
  slug: finicity-institutions-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Upload pay statements
  name: Finicity Pay Statements API
  slug: finicity-pay-statements-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Any or all of the Payments endpoints in one API call
  name: Finicity Payment Enablement Bundle API
  slug: finicity-payment-enablement-bundle-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Payment History Report for business
  name: Finicity Payment History Report API
  slug: finicity-payment-history-report-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Predict a transaction's likelihood to settle
  name: Finicity Payment Success Indicator API
  slug: finicity-payment-success-indicator-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Fetch ACH details and account balances
  name: Finicity Payments API
  slug: finicity-payments-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Generate portfolios of the most recent reports
  name: Finicity Portfolios API
  slug: finicity-portfolios-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Fetch generated reports when ready
  name: Finicity Reports API
  slug: finicity-reports-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Fetch merchant location matches and generate reports
  name: Finicity Small Business Credit Analytics API
  slug: finicity-small-business-credit-analytics-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Generate and manage access keys for other partners
  name: Finicity Third Party Access API
  slug: finicity-third-party-access-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Enhance the transaction data set
  name: Finicity Transaction Data Enrichment API
  slug: finicity-transaction-data-enrichment-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Fetch customer and account transactions and generate reports asynchronously
  name: Finicity Transactions API
  slug: finicity-transactions-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Fetch details of the deposit and bill pay switches
  name: Finicity Transfer API
  slug: finicity-transfer-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Manage TxPush subscriptions
  name: Finicity Tx Push API
  slug: finicity-txpush-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Generate asset reports asynchronously
  name: Finicity Verify Assets API
  slug: finicity-verify-assets-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Generate income and employment reports asynchronously
  name: Finicity Verify Income and Employment API
  slug: finicity-verify-income-and-employment-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: APIs for Managing Partner Webhook Event Subscriptions
  name: Finicity Webhook Subscription API
  slug: finicity-webhook-subscription-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Streamline the onboarding process for new customers
  name: Finicity Instant Onboarding API
  slug: finicity-instant-onboarding-api
- baseURL: https://api.finicity.com
  baseurl_source: declared
  description: Real-time payment feedback submission and acknowledgements
  name: Finicity Pay Feedback API
  slug: finicity-pay-feedback-api
artifact_total: 53
asyncapis:
- description: ''
  name: Finicity Webhooks
  slug: finicity-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/finicity/agentic-access/finicity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finicity-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/finicity/rules/finicity-rules.yml
  title: ''
  type: Spectral
  url: rules/finicity-rules.yml
- group: design
  href: https://artifacts.apis.io/finicity/json-ld/finicity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finicity-context.jsonld
- group: design
  href: https://artifacts.apis.io/finicity/vocabulary/finicity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finicity-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/finicity/hosts/finicity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finicity-hosts.yml
- group: build
  href: https://artifacts.apis.io/finicity/integrations/finicity-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/finicity-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/finicity/vendors/finicity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finicity-vendors.yml
- group: other
  title: Mastercard
  type: ParentCompany
  url: https://apis.io/providers/mastercard/
- group: other
  href: https://artifacts.apis.io/finicity/capabilities/finicity-capability-edges.yml
  title: Finicity Business Capability Map
  type: CapabilityMap
  url: capabilities/finicity-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/finicity/authentication/finicity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finicity-authentication.yml
- group: auth
  href: https://artifacts.apis.io/finicity/security/finicity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finicity-domain-security.yml
- group: build
  href: https://artifacts.apis.io/finicity/packages/finicity-packages.yml
  title: ''
  type: Packages
  url: packages/finicity-packages.yml
- group: build
  href: https://artifacts.apis.io/finicity/packages/finicity-packages.yml
  title: ''
  type: SDKs
  url: packages/finicity-packages.yml
- group: agent
  href: https://artifacts.apis.io/finicity/well-known/finicity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finicity-well-known.yml
- group: agent
  href: https://artifacts.apis.io/finicity/mcp/finicity-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/finicity-mcp.yml
- group: agent
  href: https://artifacts.apis.io/finicity/llms/finicity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finicity-llms.txt
- group: other
  href: https://artifacts.apis.io/finicity/overlays/finicity-openbanking-us-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finicity-openbanking-us-overlay.yaml
- group: design
  href: https://artifacts.apis.io/finicity/conformance/finicity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finicity-conformance.yml
- group: design
  href: https://artifacts.apis.io/finicity/errors/finicity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finicity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finicity/lifecycle/finicity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finicity-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.mastercard.com/open-banking-us/documentation/status/
- group: operate
  href: https://artifacts.apis.io/finicity/lifecycle/finicity-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/finicity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/finicity/conventions/finicity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finicity-conventions.yml
- group: design
  href: https://artifacts.apis.io/finicity/components/finicity-components.yml
  title: ''
  type: Components
  url: components/finicity-components.yml
- group: design
  href: https://artifacts.apis.io/finicity/data-model/finicity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finicity-data-model.yml
- group: start
  href: https://artifacts.apis.io/finicity/sandbox/finicity-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/finicity-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/finicity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.mastercard.com/us/en/business/open-finance.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mastercard.com/open-banking-us/documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mastercard.com/open-banking-us/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.mastercard.com/open-banking-us/documentation/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mastercard.com/open-banking-us/documentation/test-the-apis/
- group: build
  title: ''
  type: Postman
  url: https://github.com/Mastercard/open-banking-us-postman
- group: operate
  title: ''
  type: Support
  url: https://developer.mastercard.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://developer.mastercard.com/product/open-banking/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mastercard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finicity/
- group: company
  title: ''
  type: Blog
  url: https://developer.mastercard.com/blog/
coverage:
  checked: '2026-12-08'
  detail: Finicity's website redirects to Mastercard and blocks access, and the developer page returns errors, preventing retrieval of any OpenAPI/GraphQL spec.
  evidence:
  - status: '403'
    url: https://www.finicity.com
  - status: error
    url: https://developer.mastercard.com/finicity
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-23'
description: Finicity, LLC is a Utah-based financial-data aggregator and open-finance technology provider acquired by Mastercard in 2020 and now operating as Mastercard Open Banking (US) within Mastercard Open Finance. It is not a chartered bank but a consumer-permissioned data-access and decisioning platform (and an FCRA-regulated consumer reporting agency for its verification products), providing account and transaction aggregation, Verification of Assets, Income and Employment, transaction and cash-flow analysis, statements, and account validation for ACH payments. Finicity runs a first-party developer portal (developer.mastercard.com/open-banking-us, formerly developer.finicity.com and docs.finicity.com, both of which now redirect) over the live api.finicity.com host, is a founding participant in the Financial Data Exchange (FDX) with FDX-aligned data-sharing APIs, and positions its platform as an enabler of CFPB Section 1033 personal financial data rights. Public product documentation
  is openly reachable, but the full API reference and any machine-readable OpenAPI specification are partner-gated behind Mastercard Developers credentials.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
jsonld:
- class_count: 120
  name: Finicity Context
  property_count: 409
  slug: finicity-context
layout: provider
modified: '2026-07-23'
name: Finicity
nav: Providers
network: true
overview: 'Finicity publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Account Validation Assistance API, Accounts API, Accounts (Simple) API, and 40 more. Tagged areas include Financial Services, Data Aggregation, Open Finance, Open Banking, and FDX.


  The Finicity catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Finicity''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, signup flow, and 31 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Finicity API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 11
  slug: finicity-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 20.4
      score: 22.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.62
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 76.2
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fdx
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finicity/finicity-2026-07-25T214523.png
security:
- kind: authentication
  name: Finicity Authentication
  slug: finicity-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Finicity Domain Security
  slug: finicity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: generate-a-verification-of-assets-voa-report
  slug: finicity-generate-voa-report
  url: https://artifacts.apis.io/finicity/skills/finicity-generate-voa-report.md
- name: link-a-customer-s-accounts-with-finicity-connect
  slug: finicity-link-accounts-with-connect
  url: https://artifacts.apis.io/finicity/skills/finicity-link-accounts-with-connect.md
- name: pull-a-customer-s-transactions
  slug: finicity-pull-transactions
  url: https://artifacts.apis.io/finicity/skills/finicity-pull-transactions.md
- name: subscribe-to-transaction-and-balance-events
  slug: finicity-subscribe-webhooks
  url: https://artifacts.apis.io/finicity/skills/finicity-subscribe-webhooks.md
slug: finicity
tags:
- Financial Services
- Data Aggregation
- Open Finance
- Open Banking
- FDX
- United States
- Payments
- Financial Data
website: https://www.mastercard.com/us/en/business/open-finance.html
---
