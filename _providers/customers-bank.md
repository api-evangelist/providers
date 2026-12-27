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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 84
  human_in_the_loop: 4
  name: Customers Bank Agentic Access
  operation_count: 211
  slug: customers-bank-agentic-access
  summary_line: 211 operations · 84 acting · 4 human-in-the-loop
api_count: 10
apis:
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: Allows for querying and managing of the Control Type (Dual or Single) on various accounts within the system
  name: Customers Bank Account Control Type API
  slug: customers-bank-accountcontroltype-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The AccountEntitlements API from Customers Bank — 2 operation(s) for accountentitlements.
  name: Customers Bank Account Entitlements API
  slug: customers-bank-accountentitlements-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Accounts API from Customers Bank — 5 operation(s) for accounts.
  name: Customers Bank Accounts API
  slug: customers-bank-accounts-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: Provides endpoints to enable authentication to the Cubi api's
  name: Customers Bank Authenticate API
  slug: customers-bank-authenticate-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Banks API from Customers Bank — 6 operation(s) for banks.
  name: Customers Bank Banks API
  slug: customers-bank-banks-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The BookTransferSearch API from Customers Bank — 2 operation(s) for booktransfersearch.
  name: Customers Bank Book Transfer Search API
  slug: customers-bank-booktransfersearch-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The CorrespondentInstructions API from Customers Bank — 2 operation(s) for correspondentinstructions.
  name: Customers Bank Correspondent Instructions API
  slug: customers-bank-correspondentinstructions-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Customers API from Customers Bank — 2 operation(s) for customers.
  name: Customers Bank Customers API
  slug: customers-bank-customers-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The EventHistory API from Customers Bank — 4 operation(s) for eventhistory.
  name: Customers Bank Event History API
  slug: customers-bank-eventhistory-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The HomeRealmDiscovery API from Customers Bank — 2 operation(s) for homerealmdiscovery.
  name: Customers Bank Home Realm Discovery API
  slug: customers-bank-homerealmdiscovery-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: Allow for querying and management of incoming ACH payments
  name: Customers Bank Incoming Ach API
  slug: customers-bank-incomingach-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The IncomingPayments API from Customers Bank — 8 operation(s) for incomingpayments.
  name: Customers Bank Incoming Payments API
  slug: customers-bank-incomingpayments-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The IncomingWiresV API from Customers Bank — 3 operation(s) for incomingwiresv.
  name: Customers Bank Incoming Wires V API
  slug: customers-bank-incomingwiresv-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The InterestPayments API from Customers Bank — 2 operation(s) for interestpayments.
  name: Customers Bank Interest Payments API
  slug: customers-bank-interestpayments-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Loan API from Customers Bank — 6 operation(s) for loan.
  name: Customers Bank Loan API
  slug: customers-bank-loan-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The LoanApplication API from Customers Bank — 2 operation(s) for loanapplication.
  name: Customers Bank Loan Application API
  slug: customers-bank-loanapplication-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Messages API from Customers Bank — 2 operation(s) for messages.
  name: Customers Bank Messages API
  slug: customers-bank-messages-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The NonAdmin API from Customers Bank — 4 operation(s) for nonadmin.
  name: Customers Bank Non Admin API
  slug: customers-bank-nonadmin-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The NotificationEmail API from Customers Bank — 3 operation(s) for notificationemail.
  name: Customers Bank Notification Email API
  slug: customers-bank-notificationemail-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: Allows for querying and management of outgoing ACH payments
  name: Customers Bank Outgoing Ach API
  slug: customers-bank-outgoingach-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The OutgoingPayments API from Customers Bank — 15 operation(s) for outgoingpayments.
  name: Customers Bank Outgoing Payments API
  slug: customers-bank-outgoingpayments-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The OutgoingWiresV API from Customers Bank — 7 operation(s) for outgoingwiresv.
  name: Customers Bank Outgoing Wires V API
  slug: customers-bank-outgoingwiresv-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: Allows for the querying of ACH partner programs available for use within the system. Partner programs are used when sending a payment in order to specify pre-built configurations under which the payme
  name: Customers Bank Partner Program API
  slug: customers-bank-partnerprogram-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Partners API from Customers Bank — 4 operation(s) for partners.
  name: Customers Bank Partners API
  slug: customers-bank-partners-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The SearchIncomingWiresV API from Customers Bank — 1 operation(s) for searchincomingwiresv.
  name: Customers Bank Search Incoming Wires V API
  slug: customers-bank-searchincomingwiresv-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The SearchOutgoingWiresV API from Customers Bank — 1 operation(s) for searchoutgoingwiresv.
  name: Customers Bank Search Outgoing Wires V API
  slug: customers-bank-searchoutgoingwiresv-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Subaccounts API from Customers Bank — 5 operation(s) for subaccounts.
  name: Customers Bank Subaccounts API
  slug: customers-bank-subaccounts-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Tags API from Customers Bank — 2 operation(s) for tags.
  name: Customers Bank Tags API
  slug: customers-bank-tags-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Users API from Customers Bank — 6 operation(s) for users.
  name: Customers Bank Users API
  slug: customers-bank-users-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Webhooks API from Customers Bank — 8 operation(s) for webhooks.
  name: Customers Bank Webhooks API
  slug: customers-bank-webhooks-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Account Access API from Customers Bank — 8 operation(s) for account access.
  name: Customers Bank Account Access API
  slug: customers-bank-account-access-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Address Book API from Customers Bank — 15 operation(s) for address book.
  name: Customers Bank Address Book API
  slug: customers-bank-address-book-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Book Transfers API from Customers Bank — 6 operation(s) for book transfers.
  name: Customers Bank Book Transfers API
  slug: customers-bank-book-transfers-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Client Credentials API from Customers Bank — 5 operation(s) for client credentials.
  name: Customers Bank Client Credentials API
  slug: customers-bank-client-credentials-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Event Types API from Customers Bank — 2 operation(s) for event types.
  name: Customers Bank Event Types API
  slug: customers-bank-event-types-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: Returns accounts related codes and definitions
  name: Customers Bank Reference Data API
  slug: customers-bank-reference-data-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The User Settings API from Customers Bank — 1 operation(s) for user settings.
  name: Customers Bank User Settings API
  slug: customers-bank-user-settings-api
- baseURL: https://cubi-sandbox-api.customersbank.com/accounts/v1
  baseurl_source: declared
  description: The Web Pub Sub API from Customers Bank — 1 operation(s) for web pub sub.
  name: Customers Bank Web Pub Sub API
  slug: customers-bank-web-pub-sub-api
artifact_total: 59
asyncapis:
- description: ''
  name: Customers Bank Webhooks
  slug: customers-bank-webhooks
collections:
- collection_type: open
  name: Accounts
  slug: open-customers-bank-accounts
- collection_type: open
  name: ACH
  slug: open-customers-bank-ach
- collection_type: open
  name: ConsumerLending
  slug: open-customers-bank-consumerlending
- collection_type: open
  name: InstantPayments
  slug: open-customers-bank-instantpayments
- collection_type: open
  name: IT Operations
  slug: open-customers-bank-itoperations
- collection_type: open
  name: Partners
  slug: open-customers-bank-partners
- collection_type: open
  name: Security
  slug: open-customers-bank-security
- collection_type: open
  name: Transfers
  slug: open-customers-bank-transfers
- collection_type: open
  name: Webhooks
  slug: open-customers-bank-webhooks
- collection_type: open
  name: Wires
  slug: open-customers-bank-wires
common:
- group: other
  href: https://artifacts.apis.io/customers-bank/capabilities/customers-bank-capability-edges.yml
  title: Customers Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/customers-bank-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-accounts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-ach-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-ach-overlay.yaml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-consumerlending-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-consumerlending-overlay.yaml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-instantpayments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-instantpayments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-itoperations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-itoperations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-partners-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-partners-overlay.yaml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-security-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-security-overlay.yaml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-transfers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-transfers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-webhooks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/customers-bank/overlays/customers-bank-wires-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customers-bank-wires-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/customers-bank/skills/customers-bank-authenticate-and-list-accounts.md
  title: ''
  type: AgentSkill
  url: skills/customers-bank-authenticate-and-list-accounts.md
- group: agent
  href: https://artifacts.apis.io/customers-bank/agentic-access/customers-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/customers-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/customers-bank/security/customers-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customers-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.customersbank.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cubiapi.readme.io
- group: docs
  title: ''
  type: Documentation
  url: https://cubiapi.readme.io/docs/getting-started
- group: agent
  title: ''
  type: MCPServer
  url: https://cubiapi.readme.io/mcp
- group: agent
  href: https://artifacts.apis.io/customers-bank/mcp/customers-bank-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/customers-bank-mcp.yml
- group: build
  href: https://artifacts.apis.io/customers-bank/mcp/customers-bank-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/customers-bank-tool-crosswalk.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CustomersBank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/customers-bank
- group: start
  title: ''
  type: GettingStarted
  url: https://cubiapi.readme.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://cubiapi.readme.io/reference
- group: auth
  href: https://artifacts.apis.io/customers-bank/authentication/customers-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/customers-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/customers-bank/conventions/customers-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/customers-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/customers-bank/conventions/customers-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/customers-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/customers-bank/errors/customers-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/customers-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/customers-bank/conformance/customers-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/customers-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/customers-bank/lifecycle/customers-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/customers-bank-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/customers-bank/changelog/customers-bank-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/customers-bank-changelog.yml
- group: start
  href: https://artifacts.apis.io/customers-bank/sandbox/customers-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/customers-bank-sandbox.yml
- group: design
  href: https://artifacts.apis.io/customers-bank/asyncapi/customers-bank-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/customers-bank-webhooks.yml
- group: design
  href: https://artifacts.apis.io/customers-bank/data-model/customers-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/customers-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/customers-bank/llms/customers-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/customers-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/customers-bank/skills/_index.yml
  title: ''
  type: AgentSkills
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.customersbank.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.customersbank.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/customers-bank/terms/customers-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/customers-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/customers-bank/privacy/customers-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/customers-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/customers-bank/eligibility/customers-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/customers-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/customers-bank/data-license/customers-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/customers-bank-data-license.yml
created: '2026-07-23'
description: Customers Bank is a Pennsylvania state-chartered, FDIC-insured full-service commercial bank and the principal subsidiary of Customers Bancorp, Inc. (NYSE CUBI), a super-regional bank holding company with roughly $22 billion in assets headquartered in West Reading, Pennsylvania. Beyond traditional commercial and consumer banking it operates a national embedded-banking / Banking-as-a-Service platform, exposing a first-party, OAuth2-secured REST API surface (accounts, ACH, wires, instant payments, book transfers, consumer lending, plus partner, IT-operations and webhook management) to fintech and corporate partners through a public ReadMe developer portal at cubiapi.readme.io, complete with a hosted Model Context Protocol (MCP) server for AI agents. This is proprietary, partner-gated integration infrastructure rather than an FDX or CFPB Section 1033 consumer-permissioned data-sharing API; no FDX-conformant or Section 1033 data-access endpoint is publicly documented, and the surface
  is a sandbox-first partner API secured by OAuth2 client-credentials with HMAC-signed webhooks.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: ''
  name: Customers Bank MCP Server
  slug: mcp
modified: '2026-07-23'
name: Customers Bank
nav: Providers
network: true
overview: 'Customers Bank publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Account Control Type API, Account Entitlements API, Accounts API, and 35 more. Tagged areas include Financial Services, Banking, United States, Banking as a Service, and Embedded Finance.


  The Customers Bank catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Customers Bank''s developer surface includes documentation, getting-started guide, API reference, authentication, changelog, sandbox, and 36 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Customers Bank API Rules
  rule_count: 44
  severity_counts:
    error: 33
    hint: 0
    info: 5
    warn: 6
  slug: customers-bank-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.52
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 55.4
    developer_ergonomics: 51.7
    discoverability: 80.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/customers-bank/customers-bank-2026-07-25T211012.png
security:
- kind: authentication
  name: Customers Bank Authentication
  slug: customers-bank-authentication
  summary_line: oauth2/http-bearer/hmac · 3 schemes
- kind: domain-security
  name: Customers Bank Domain Security
  slug: customers-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: Authenticate and list accounts
  slug: customers-bank-authenticate-and-list-accounts
  url: https://artifacts.apis.io/customers-bank/skills/customers-bank-authenticate-and-list-accounts.md
- name: Create and approve a book transfer
  slug: customers-bank-book-transfer
  url: https://artifacts.apis.io/customers-bank/skills/customers-bank-book-transfer.md
- name: Originate an ACH payment
  slug: customers-bank-originate-ach-payment
  url: https://artifacts.apis.io/customers-bank/skills/customers-bank-originate-ach-payment.md
- name: Originate a consumer loan
  slug: customers-bank-originate-loan
  url: https://artifacts.apis.io/customers-bank/skills/customers-bank-originate-loan.md
- name: Subscribe to webhooks and verify HMAC
  slug: customers-bank-subscribe-webhooks
  url: https://artifacts.apis.io/customers-bank/skills/customers-bank-subscribe-webhooks.md
slug: customers-bank
tags:
- Financial Services
- Banking
- United States
- Banking as a Service
- Embedded Finance
- Payments
- Commercial Banking
website: https://www.customersbank.com
---
