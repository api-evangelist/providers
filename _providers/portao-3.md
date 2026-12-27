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
    agent_card: conformant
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 199
  human_in_the_loop: 1
  name: Portão 3 Agentic Access
  operation_count: 423
  slug: portao-3-agentic-access
  summary_line: 423 operations · 199 acting · 1 human-in-the-loop
api_count: 12
apis:
- description: 'Remote Model Context Protocol server hosted on the Portão 3 developer portal (Mintlify) that lets agents search the Portão 3 documentation and OpenAPI reference, query the docs as a read-only virtual '
  name: Portão 3 Documentation MCP Server
  slug: portao-3-docs-mcp
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Account Limits API from Portão 3, for account limits.
  name: Portão 3 Account Limits API
  slug: portao-3-account-limits-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Accounts API from Portão 3, for accounts.
  name: Portão 3 Accounts API
  slug: portao-3-accounts-api
- baseURL: https://api.travel.v2.portao3.com.br/
  baseurl_source: declared
  description: The Air search API from Portão 3, for air search.
  name: Portão 3 Air search API
  slug: portao-3-air-search-api
- baseURL: https://api.identity.v2.portao3.com.br/
  baseurl_source: declared
  description: The API Clients API from Portão 3, for api clients.
  name: Portão 3 API Clients API
  slug: portao-3-api-clients-api
- baseURL: https://api.attachment.v2.portao3.com.br/
  baseurl_source: declared
  description: The Attachments API from Portão 3, for attachments.
  name: Portão 3 Attachments API
  slug: portao-3-attachments-api
- baseURL: https://api.identity.v2.portao3.com.br/
  baseurl_source: declared
  description: The Authentication API from Portão 3, for authentication.
  name: Portão 3 Authentication API
  slug: portao-3-authentication-api
- baseURL: https://api.platform.v2.portao3.com.br/
  baseurl_source: declared
  description: The Billing API from Portão 3, for billing.
  name: Portão 3 Billing API
  slug: portao-3-billing-api
- baseURL: https://api.platform.v2.portao3.com.br/
  baseurl_source: declared
  description: The Boleto API from Portão 3, for boleto.
  name: Portão 3 Boleto API
  slug: portao-3-boleto-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Boleto Billing API from Portão 3, for boleto billing.
  name: Portão 3 Boleto Billing API
  slug: portao-3-boleto-billing-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Boleto Payments API from Portão 3, for boleto payments.
  name: Portão 3 Boleto Payments API
  slug: portao-3-boleto-payments-api
- baseURL: https://api.travel.v2.portao3.com.br/
  baseurl_source: declared
  description: The Bus search API from Portão 3, for bus search.
  name: Portão 3 Bus search API
  slug: portao-3-bus-search-api
- baseURL: https://api.ruleengine.v2.portao3.com.br/
  baseurl_source: declared
  description: The Business Policies API from Portão 3, for business policies.
  name: Portão 3 Business Policies API
  slug: portao-3-business-policies-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Card Limits API from Portão 3, for card limits.
  name: Portão 3 Card Limits API
  slug: portao-3-card-limits-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Cards 3DS API from Portão 3, for cards 3ds.
  name: Portão 3 Cards 3DS API
  slug: portao-3-cards-3ds-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Cashback API from Portão 3, for cashback.
  name: Portão 3 Cashback API
  slug: portao-3-cashback-api
- baseURL: https://api.registry.v2.portao3.com.br/
  baseurl_source: declared
  description: The Companies API from Portão 3, for companies.
  name: Portão 3 Companies API
  slug: portao-3-companies-api
- baseURL: https://api.travel.v2.portao3.com.br/
  baseurl_source: declared
  description: The Configurations API from Portão 3, for configurations.
  name: Portão 3 Configurations API
  slug: portao-3-configurations-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Currency Codes API from Portão 3, for currency codes.
  name: Portão 3 Currency Codes API
  slug: portao-3-currency-codes-api
- baseURL: https://api.identity.v2.portao3.com.br/
  baseurl_source: declared
  description: The Current User API from Portão 3, for current user.
  name: Portão 3 Current User API
  slug: portao-3-current-user-api
- baseURL: https://api.identity.v2.portao3.com.br/
  baseurl_source: declared
  description: The Custom Fields API from Portão 3, for custom fields.
  name: Portão 3 Custom Fields API
  slug: portao-3-custom-fields-api
- baseURL: https://api.registry.v2.portao3.com.br/
  baseurl_source: declared
  description: The Customers API from Portão 3, for customers.
  name: Portão 3 Customers API
  slug: portao-3-customers-api
- baseURL: https://api.identity.v2.portao3.com.br/
  baseurl_source: declared
  description: The Groups API from Portão 3, for groups.
  name: Portão 3 Groups API
  slug: portao-3-groups-api
- baseURL: https://api.travel.v2.portao3.com.br/
  baseurl_source: declared
  description: The Hotel search API from Portão 3, for hotel search.
  name: Portão 3 Hotel search API
  slug: portao-3-hotel-search-api
- baseURL: https://api.billing.v2.portao3.com.br/
  baseurl_source: declared
  description: The Invoice Entries API from Portão 3, for invoice entries.
  name: Portão 3 Invoice Entries API
  slug: portao-3-invoice-entries-api
- baseURL: https://api.billing.v2.portao3.com.br/
  baseurl_source: declared
  description: The Invoice Statements API from Portão 3, for invoice statements.
  name: Portão 3 Invoice Statements API
  slug: portao-3-invoice-statements-api
- baseURL: https://api.billing.v2.portao3.com.br/
  baseurl_source: declared
  description: The NFSe Configuration API from Portão 3, for nfse configuration.
  name: Portão 3 NFSe Configuration API
  slug: portao-3-nfse-configuration-api
- baseURL: https://api.platform.v2.portao3.com.br/
  baseurl_source: declared
  description: The Notifications API from Portão 3, for notifications.
  name: Portão 3 Notifications API
  slug: portao-3-notifications-api
- baseURL: https://api.identity.v2.portao3.com.br/
  baseurl_source: declared
  description: The Organization Documents API from Portão 3, for organization documents.
  name: Portão 3 Organization Documents API
  slug: portao-3-organization-documents-api
- baseURL: https://api.identity.v2.portao3.com.br/
  baseurl_source: declared
  description: The Organizations API from Portão 3, for organizations.
  name: Portão 3 Organizations API
  slug: portao-3-organizations-api
- baseURL: https://api.travel.v2.portao3.com.br/
  baseurl_source: declared
  description: The Passengers API from Portão 3, for passengers.
  name: Portão 3 Passengers API
  slug: portao-3-passengers-api
- baseURL: https://api.billing.v2.portao3.com.br/
  baseurl_source: declared
  description: The Payment Links API from Portão 3, for payment links.
  name: Portão 3 Payment Links API
  slug: portao-3-payment-links-api
- baseURL: https://api.registry.v2.portao3.com.br/
  baseurl_source: declared
  description: The People API from Portão 3, for people.
  name: Portão 3 People API
  slug: portao-3-people-api
- baseURL: https://api.platform.v2.portao3.com.br/
  baseurl_source: declared
  description: The PIX API from Portão 3, for pix.
  name: Portão 3 PIX API
  slug: portao-3-pix-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The PIX Automatic API from Portão 3, for pix automatic.
  name: Portão 3 PIX Automatic API
  slug: portao-3-pix-automatic-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Pix Billing API from Portão 3, for pix billing.
  name: Portão 3 Pix Billing API
  slug: portao-3-pix-billing-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The PIX Infractions (MED) API from Portão 3, for pix infractions (med).
  name: Portão 3 PIX Infractions (MED) API
  slug: portao-3-pix-infractions-med-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Pix Keys API from Portão 3, for pix keys.
  name: Portão 3 Pix Keys API
  slug: portao-3-pix-keys-api
- baseURL: https://api.platform.v2.portao3.com.br/
  baseurl_source: declared
  description: The PIX Keys (DICT) API from Portão 3, for pix keys (dict).
  name: Portão 3 PIX Keys (DICT) API
  slug: portao-3-pix-keys-dict-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Pix Payments API from Portão 3, for pix payments.
  name: Portão 3 Pix Payments API
  slug: portao-3-pix-payments-api
- baseURL: https://api.ruleengine.v2.portao3.com.br/
  baseurl_source: declared
  description: The Policy Requests API from Portão 3, for policy requests.
  name: Portão 3 Policy Requests API
  slug: portao-3-policy-requests-api
- baseURL: https://api.registry.v2.portao3.com.br/
  baseurl_source: declared
  description: The Products API from Portão 3, for products.
  name: Portão 3 Products API
  slug: portao-3-products-api
- baseURL: https://api.identity.v2.portao3.com.br/
  baseurl_source: declared
  description: The Realms API from Portão 3, for realms.
  name: Portão 3 Realms API
  slug: portao-3-realms-api
- baseURL: https://api.platform.v2.portao3.com.br/
  baseurl_source: declared
  description: The Scheduled Payments API from Portão 3, for scheduled payments.
  name: Portão 3 Scheduled Payments API
  slug: portao-3-scheduled-payments-api
- baseURL: https://api.scheduling.v2.portao3.com.br/
  baseurl_source: declared
  description: The Schedules API from Portão 3, for schedules.
  name: Portão 3 Schedules API
  slug: portao-3-schedules-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Spend Review API from Portão 3, for spend review.
  name: Portão 3 Spend Review API
  slug: portao-3-spend-review-api
- baseURL: https://api.registry.v2.portao3.com.br/
  baseurl_source: declared
  description: The Suppliers API from Portão 3, for suppliers.
  name: Portão 3 Suppliers API
  slug: portao-3-suppliers-api
- baseURL: https://api.accounting.v2.portao3.com.br/
  baseurl_source: declared
  description: The Tax Codes API from Portão 3, for tax codes.
  name: Portão 3 Tax Codes API
  slug: portao-3-tax-codes-api
- baseURL: https://api.accounting.v2.portao3.com.br/
  baseurl_source: declared
  description: The Tax Documents (NFSe) API from Portão 3, for tax documents (nfse).
  name: Portão 3 Tax Documents (NFSe) API
  slug: portao-3-tax-documents-nfse-api
- baseURL: https://api.accounting.v2.portao3.com.br/
  baseurl_source: declared
  description: The Tax Issuers API from Portão 3, for tax issuers.
  name: Portão 3 Tax Issuers API
  slug: portao-3-tax-issuers-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The TED Payments API from Portão 3, for ted payments.
  name: Portão 3 TED Payments API
  slug: portao-3-ted-payments-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Transaction Limits API from Portão 3, for transaction limits.
  name: Portão 3 Transaction Limits API
  slug: portao-3-transaction-limits-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Transaction Reversals API from Portão 3, for transaction reversals.
  name: Portão 3 Transaction Reversals API
  slug: portao-3-transaction-reversals-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Transactions API from Portão 3, for transactions.
  name: Portão 3 Transactions API
  slug: portao-3-transactions-api
- baseURL: https://api.travel.v2.portao3.com.br/
  baseurl_source: declared
  description: The Trips API from Portão 3, for trips.
  name: Portão 3 Trips API
  slug: portao-3-trips-api
- baseURL: https://api.travel.v2.portao3.com.br/
  baseurl_source: declared
  description: The Vehicle search API from Portão 3, for vehicle search.
  name: Portão 3 Vehicle search API
  slug: portao-3-vehicle-search-api
- baseURL: https://api.platform.v2.portao3.com.br/
  baseurl_source: declared
  description: The Vehicles API from Portão 3, for vehicles.
  name: Portão 3 Vehicles API
  slug: portao-3-vehicles-api
- baseURL: https://api.notification.v2.portao3.com.br/
  baseurl_source: declared
  description: The Webhooks API from Portão 3, for webhooks.
  name: Portão 3 Webhooks API
  slug: portao-3-webhooks-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Cards API from Portão 3, for cards.
  name: Portão 3 Cards API
  slug: portao-3-cards-api
- baseURL: https://api.billing.v2.portao3.com.br/
  baseurl_source: declared
  description: The Deals API from Portão 3, for deals.
  name: Portão 3 Deals API
  slug: portao-3-deals-api
- baseURL: https://api.billing.v2.portao3.com.br/
  baseurl_source: declared
  description: The Invoices API from Portão 3, for invoices.
  name: Portão 3 Invoices API
  slug: portao-3-invoices-api
- baseURL: https://api.platform.v2.portao3.com.br/
  baseurl_source: declared
  description: The Transactions and Statements API from Portão 3, for transactions and statements.
  name: Portão 3 Transactions and Statements API
  slug: portao-3-transactions-and-statements-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Transfers API from Portão 3, for transfers.
  name: Portão 3 Transfers API
  slug: portao-3-transfers-api
- baseURL: https://api.identity.v2.portao3.com.br/
  baseurl_source: declared
  description: The Users API from Portão 3, for users.
  name: Portão 3 Users API
  slug: portao-3-users-api
- baseURL: https://api.banking.v2.portao3.com.br/
  baseurl_source: declared
  description: The Wallets API from Portão 3, for wallets.
  name: Portão 3 Wallets API
  slug: portao-3-wallets-api
artifact_total: 77
asyncapis:
- description: ''
  name: Portao 3 Webhooks
  slug: portao-3-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/portao-3/agentic-access/portao-3-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portao-3-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/portao-3/rules/portao-3-rules.yml
  title: ''
  type: Spectral
  url: rules/portao-3-rules.yml
- group: design
  href: https://artifacts.apis.io/portao-3/vocabulary/portao-3-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portao-3-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/portao-3/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/portao-3/asyncapi/portao-3-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/portao-3-webhooks.yml
- group: design
  href: https://artifacts.apis.io/portao-3/conventions/portao-3-conventions.yml
  title: ''
  type: Conventions
  url: conventions/portao-3-conventions.yml
- group: start
  href: https://artifacts.apis.io/portao-3/sandbox/portao-3-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/portao-3-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/portao-3/lifecycle/portao-3-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/portao-3-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/portao-3/lifecycle/portao-3-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/portao-3-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/portao-3/errors/portao-3-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/portao-3-problem-types.yml
- group: design
  href: https://artifacts.apis.io/portao-3/conformance/portao-3-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portao-3-conformance.yml
- group: agent
  href: https://artifacts.apis.io/portao-3/llms/portao-3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portao-3-llms.txt
- group: other
  href: https://artifacts.apis.io/portao-3/a2a/portao-3-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/portao-3-a2a.yml
- group: build
  href: https://artifacts.apis.io/portao-3/mcp/portao-3-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/portao-3-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/portao-3/hosts/portao-3-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/portao-3-hosts.yml
- group: other
  href: https://artifacts.apis.io/portao-3/vendors/portao-3-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/portao-3-vendors.yml
- group: auth
  href: https://artifacts.apis.io/portao-3/authentication/portao-3-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portao-3-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://portao3.com.br
- group: auth
  href: https://artifacts.apis.io/portao-3/security/portao-3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portao-3-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.portao3.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.portao3.com.br/guides/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.portao3.com.br/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.portao3.com.br/quickstart
- group: operate
  title: ''
  type: Support
  url: https://portao3.com.br/help
- group: company
  title: ''
  type: Blog
  url: https://portao3.com.br/blog
- group: start
  title: ''
  type: Login
  url: https://portal.portao3.com.br/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/portao.3/
created: '2026-12-23'
description: 'Portão 3 is a Brazilian corporate payments, banking and expense-management platform backed by Y Combinator. Its site sells smart expense management ("Gestão de despesas inteligentes") that centralizes corporate cards, travel, reimbursements and company expenses. Developers integrate through a family of REST services, each on its own api.<service>.v2.portao3.com.br host: Identity, Banking (wallets, cards, PIX, boleto, TED), Billing (deals, invoices, payment links, checkout), Accounting (NFSe), Registry, Platform, Notification (webhooks), Rule Engine, Scheduling, Travel, Vehicle and Attachment, all authenticated with JWT bearer tokens obtained by client-credentials sign-in, with OpenAPI 3.0 definitions, llms.txt, an agent skill and a documentation MCP server published on developers.portao3.com.br.'
image: https://portao3.com.br/__l5e/assets-v1/a8e063cc-e6ef-4b39-9ace-b1ef2db8766b/logo-p3-square.png
layout: provider
mcp_servers:
- description: Remote MCP server hosted by the Portão 3 developer portal (Mintlify). It exposes documentation search, a read-only virtual filesystem of the docs and OpenAPI pages, and a docs feedback tool. It does n
  name: Portão 3 Documentation MCP Server
  slug: port-o-3-documentation-mcp-server
modified: '2026-12-23'
name: Portão 3
nav: Providers
network: true
overview: 'Portão 3 publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Account Limits API, Accounts API, Air search API, and 62 more. Tagged areas include Company, Payments, Banking, Fintech, and Expense Management.


  The Portão 3 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Portão 3''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 20 more developer resources.'
plans:
- name: Portão 3 Plans Pricing
  plan_count: 0
  slug: portao-3-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Portão 3 Rate Limits
  slug: portao-3-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Portão 3 API Rules
  rule_count: 49
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 6
  slug: portao-3-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 19.5
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.98
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 56.1
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 92.2
      total: 64
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Portão 3 Authentication
  slug: portao-3-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Portão 3 Domain Security
  slug: portao-3-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: portao-3-charge-with-pix
  slug: portao-3-charge-with-pix
  url: https://artifacts.apis.io/portao-3/skills/portao-3-charge-with-pix.md
- name: portao-3-issue-virtual-card
  slug: portao-3-issue-virtual-card
  url: https://artifacts.apis.io/portao-3/skills/portao-3-issue-virtual-card.md
- name: portao3
  slug: portao-3-portao3-provider-skill
  url: https://artifacts.apis.io/portao-3/skills/portao-3-portao3-provider-skill.md
- name: portao-3-send-pix
  slug: portao-3-send-pix
  url: https://artifacts.apis.io/portao-3/skills/portao-3-send-pix.md
slug: portao-3
tags:
- Company
- Payments
- Banking
- Fintech
- Expense Management
- Corporate Cards
- Pix
- Boleto
- Brazil
- Travel
website: https://portao3.com.br
---
