---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: BANKSapi Agentic Access
  operation_count: 87
  slug: banksapi-io-agentic-access
  summary_line: 87 operations · 41 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: 'Public, unauthenticated remote MCP server (Streamable HTTP) that lets AI assistants search the BANKSapi documentation, fetch docs pages as Markdown, read the llms.txt index and retrieve OpenAPI specs '
  name: BANKSapi Documentation MCP Server
  slug: docs-mcp
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Identifies user interests and lifestyle patterns by analyzing spending behavior, contract relationships, and life stages to determine specific affinities for targeted product recommendations and perso
  name: BANKSapi Affinities API
  slug: banksapi-io-affinities-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: 'Provides comprehensive affordability analysis by evaluating income, expenses, and financial behavior patterns to assess a user''s creditworthiness and financial stability. ### Practical Applications - '
  name: BANKSapi Affordability API
  slug: banksapi-io-affordability-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Auth API from BANKSapi, for auth.
  name: BANKSapi Auth API
  slug: banksapi-io-auth-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Identifies normalized business partners and returns detailed information such as address and website. A business partner is the financial entity or individual that provides the good or service that th
  name: BANKSapi Business Partners API
  slug: banksapi-io-business-partners-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Provides cashflow statistics and predictions based on a user's full transaction history. This endpoint analyzes a user's transaction history to generate comprehensive cashflow insights, including inco
  name: BANKSapi Cashflow API
  slug: banksapi-io-cashflow-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: 'Provides categorized transactions based on everyday spending types such as groceries shopping or rental payments. The categories are a two-level hierarchy, where the first level is the main category, '
  name: BANKSapi Categories API
  slug: banksapi-io-categories-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Identifies recurring transactions, broadly referred to as "contracts", by analyzing the user's full transaction history across all connected accounts and banks. It categorizes each transaction using t
  name: BANKSapi Contracts API
  slug: banksapi-io-contracts-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Provides comprehensive credit risk assessment by analyzing financial behavior patterns, income stability, expense patterns, and creditworthiness indicators to evaluate a user's financial profile for l
  name: BANKSapi Credit Attributes API
  slug: banksapi-io-credit-attributes-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Customer API from BANKSapi, for customer.
  name: BANKSapi Customer API
  slug: banksapi-io-customer-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Customer Bank Access API from BANKSapi, for customer bank access.
  name: BANKSapi Customer Bank Access API
  slug: banksapi-io-customer-bank-access-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Customer Bank Access Builder API from BANKSapi, for customer bank access builder.
  name: BANKSapi Customer Bank Access Builder API
  slug: banksapi-io-customer-bank-access-builder-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Customer Bank Access Consent API from BANKSapi, for customer bank access consent.
  name: BANKSapi Customer Bank Access Consent API
  slug: banksapi-io-customer-bank-access-consent-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Customer Bank Access Payment API from BANKSapi, for customer bank access payment.
  name: BANKSapi Customer Bank Access Payment API
  slug: banksapi-io-customer-bank-access-payment-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Customer Consent API from BANKSapi, for customer consent.
  name: BANKSapi Customer Consent API
  slug: banksapi-io-customer-consent-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Customer Payment API from BANKSapi, for customer payment.
  name: BANKSapi Customer Payment API
  slug: banksapi-io-customer-payment-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Customer REG/Protect API from BANKSapi, for customer reg/protect.
  name: BANKSapi Customer REG/Protect API
  slug: banksapi-io-customer-reg-protect-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Estimates a user's currently disposable money by analyzing their financial activity within the current salary cycle, from the last salary payment up to the next expected one. The endpoint processes tr
  name: BANKSapi Disposable Money API
  slug: banksapi-io-disposable-money-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Encrypt API from BANKSapi, for encrypt.
  name: BANKSapi Encrypt API
  slug: banksapi-io-encrypt-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Gives detailed freelancer transactions categories in accordance with the Einnahmenüberschussrechnung (EÜR). This endpoint provides specialized categorization for freelancers and self-employed individu
  name: BANKSapi Freelancer Categories API
  slug: banksapi-io-freelancer-categories-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Identifies insurance division and product in insurance-related transactions. We use a sophisticated classification model to identify insurance types in transaction data. The model combines pattern mat
  name: BANKSapi Insurance Types API
  slug: banksapi-io-insurance-types-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: 'Matches invoices against the transactions of a user and returns ranked match candidates per invoice, built for automated invoice reconciliation. This endpoint is in beta. Request and response formats '
  name: BANKSapi Invoice Matching API
  slug: banksapi-io-invoice-matching-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Analyzes a user's life journey by detecting both current life stages and significant life events through comprehensive transaction analysis. The following two endpoints provide complementary perspecti
  name: BANKSapi Life API
  slug: banksapi-io-life-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The PayConnect API from BANKSapi, for payconnect.
  name: BANKSapi Pay Connect API
  slug: banksapi-io-payconnect-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: The Providers API from BANKSapi, for providers.
  name: BANKSapi Providers API
  slug: banksapi-io-providers-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Identifies sales opportunities by analyzing a user's financial profile, life events, and insurance gaps to detect when they may be receptive to specific financial products or services. This endpoint l
  name: BANKSapi Sales Triggers API
  slug: banksapi-io-sales-triggers-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Provides user-defined tagging rules that categorize transactions automatically. A tagging rule takes precedence over the AI-based classification. When a transaction matches a rule, it gets the tag tre
  name: BANKSapi Tagging Rules API
  slug: banksapi-io-tagging-rules-api
- baseURL: https://banksapi.io
  baseurl_source: declared
  description: Provides access to the foundational taxonomy system that powers classification across all AI endpoints. The Tags system serves as the central repository for hierarchical classification vocabularies us
  name: BANKSapi Tags API
  slug: banksapi-io-tags-api
artifact_total: 58
common:
- group: auth
  href: https://artifacts.apis.io/banksapi-io/well-known/banksapi-io-banksapi-atlassian-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/banksapi-io-banksapi-atlassian-net-security.txt
- group: agent
  href: https://artifacts.apis.io/banksapi-io/agentic-access/banksapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/banksapi-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/banksapi-io/plans/banksapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/banksapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/banksapi-io/rules/banksapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/banksapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/banksapi-io/json-ld/banksapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/banksapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/banksapi-io/vocabulary/banksapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/banksapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/banksapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/banksapi-io/data-model/banksapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/banksapi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/banksapi-io/components/banksapi-io-components.yml
  title: ''
  type: Components
  url: components/banksapi-io-components.yml
- group: design
  href: https://artifacts.apis.io/banksapi-io/conventions/banksapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/banksapi-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/banksapi-io/sandbox/banksapi-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/banksapi-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://banksapi.de/
- group: operate
  href: https://artifacts.apis.io/banksapi-io/lifecycle/banksapi-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/banksapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/banksapi-io/lifecycle/banksapi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/banksapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/banksapi-io/errors/banksapi-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/banksapi-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/banksapi-io/errors/banksapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/banksapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/banksapi-io/conformance/banksapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/banksapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/banksapi-io/llms/banksapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banksapi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/banksapi-io/mcp/banksapi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/banksapi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/banksapi-io/mcp/banksapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/banksapi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/banksapi-io/well-known/banksapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banksapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/banksapi-io/hosts/banksapi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/banksapi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/banksapi-io/integrations/banksapi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/banksapi-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/banksapi-io/packages/banksapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/banksapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/banksapi-io/packages/banksapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/banksapi-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.banksapi.de/
- group: auth
  href: https://artifacts.apis.io/banksapi-io/authentication/banksapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/banksapi-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://banksapi.de/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.banksapi.de/guide/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.banksapi.de/api/banks-connect.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.banksapi.de/guide/quickstart.html
- group: operate
  title: ''
  type: Support
  url: https://banksapi.atlassian.net/servicedesk/customer/portal/1
- group: company
  title: ''
  type: Blog
  url: https://banksapi.de/en/expert-articles/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BANKSapi
- group: start
  title: ''
  type: SignUp
  url: https://banksapi.de/en/free-trial/
- group: commercial
  title: ''
  type: Pricing
  url: https://banksapi.de/en/one-connect-en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://banksapi.de/datenschutz/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/banksapi/
- group: auth
  href: https://artifacts.apis.io/banksapi-io/security/banksapi-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/banksapi-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/banksapi-io/security/banksapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banksapi-io-domain-security.yml
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://banksapi.de/en/accessibility/
- group: other
  title: ''
  type: DataResidency
  url: https://banksapi.de/en/security/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://banksapi.de/datenschutz/
created: '2026-12-24'
description: BANKSapi (BANKSapi Technology GmbH, Munich) is a BaFin-licensed German Open Banking platform that provides account information and payment initiation services for banks in Germany, Austria and Switzerland through a single REST API at banksapi.io. Its products include BANKS/Connect (multi-tenant AIS and PIS with the REG/Protect hosted credential and SCA flow), ONE/Connect (access to a company's own accounts), PAY/Connect (Pay by Bank for eCommerce checkout), AI/Connect (transaction categorization, contracts, cashflow and credit analytics), WEB/Connect embeddable banking web components, EBICS corporate banking and LLM/Connect, plus a public documentation MCP server for AI coding assistants.
image: https://banksapi.de/wp-content/themes/banksapi/img/social/og-default-de.jpg
json_schemas:
- name: AiConnectInvoiceMatchingRequest
  property_count: 5
  slug: banksapi-io-ai-connect-invoice-matching-request
- name: AiConnectRule
  property_count: 8
  slug: banksapi-io-ai-connect-rule
- name: AiConnectTransaction
  property_count: 19
  slug: banksapi-io-ai-connect-transaction
- name: BankAccess
  property_count: 14
  slug: banksapi-io-bank-access
- name: BulkTransferResult
  property_count: 6
  slug: banksapi-io-bulk-transfer-result
- name: ExtensiveTagTreeItem
  property_count: 16
  slug: banksapi-io-extensive-tag-tree-item
- name: ListOfBankAccesses
  property_count: 0
  slug: banksapi-io-list-of-bank-accesses
- name: Product
  property_count: 32
  slug: banksapi-io-product
- name: Session
  property_count: 2
  slug: banksapi-io-session
- name: TaggingRule
  property_count: 10
  slug: banksapi-io-tagging-rule
- name: TagsTagTree
  property_count: 7
  slug: banksapi-io-tags-tag-tree
- name: Token
  property_count: 13
  slug: banksapi-io-token
- name: Transaction Data
  property_count: 15
  slug: banksapi-io-transaction-data
- name: TransactionDB
  property_count: 18
  slug: banksapi-io-transaction-db
- name: Transaction
  property_count: 11
  slug: banksapi-io-transaction
jsonld:
- class_count: 120
  name: Banksapi Io Context
  property_count: 403
  slug: banksapi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at banksapi.io over streamable HTTP; 4 tools listed.
  name: BANKSapi Documentation MCP Server
  slug: banksapi-docs-mcp
modified: '2026-12-24'
name: BANKSapi
nav: Providers
network: true
overview: 'BANKSapi publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Affinities API, Affordability API, Auth API, and 25 more. Tagged areas include Company, Open Banking, Banking, PSD2, and Payments.


  The BANKSapi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BANKSapi''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: BANKSapi Plans Pricing
  plan_count: 2
  slug: banksapi-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: BANKSapi Rate Limits
  slug: banksapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: BANKSapi API Rules
  rule_count: 51
  severity_counts:
    error: 34
    hint: 0
    info: 7
    warn: 10
  slug: banksapi-io-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 20.4
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.2
    catalog_earned_first_party: 8.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 71.5
    discoverability: 90.0
    operational_transparency: 21.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BANKSapi Authentication
  slug: banksapi-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: BANKSapi Domain Security
  slug: banksapi-io-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: BANKSapi Trust Center
  slug: banksapi-io-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 6
skills:
- name: banksapi-io-analyze-transactions
  slug: banksapi-io-analyze-transactions
  url: https://artifacts.apis.io/banksapi-io/skills/banksapi-io-analyze-transactions.md
- name: banksapi-io-connect-bank-account
  slug: banksapi-io-connect-bank-account
  url: https://artifacts.apis.io/banksapi-io/skills/banksapi-io-connect-bank-account.md
- name: banksapi-io-initiate-sepa-transfer
  slug: banksapi-io-initiate-sepa-transfer
  url: https://artifacts.apis.io/banksapi-io/skills/banksapi-io-initiate-sepa-transfer.md
- name: banksapi-io-pay-by-bank-checkout
  slug: banksapi-io-pay-by-bank-checkout
  url: https://artifacts.apis.io/banksapi-io/skills/banksapi-io-pay-by-bank-checkout.md
- name: diagnose
  slug: banksapi-io-provider-diagnose
  url: https://artifacts.apis.io/banksapi-io/skills/banksapi-io-provider-diagnose.md
- name: integrate
  slug: banksapi-io-provider-integrate
  url: https://artifacts.apis.io/banksapi-io/skills/banksapi-io-provider-integrate.md
slug: banksapi-io
tags:
- Company
- Open Banking
- Banking
- PSD2
- Payments
- Account Information
- Payment Initiation
- Financial Data
- Germany
- MCP
website: https://banksapi.de/
---
