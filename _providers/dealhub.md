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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-12'
api_count: 11
apis:
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Start, track, inspect and retry asynchronous imports of buyer accounts and contacts from a tenant's connected CRM into DealHub, with per-id lookup and aggregate success/failure counts.
  name: DealHub CRM Import API
  slug: dealhub-crm-import-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Account API from DealHub — 6 operation(s) for account.
  name: DealHub Account API
  slug: dealhub-account-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Accounting API from DealHub — 7 operation(s) for accounting.
  name: DealHub Accounting API
  slug: dealhub-accounting-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Accounts API from DealHub — 10 operation(s) for accounts.
  name: DealHub Accounts API
  slug: dealhub-accounts-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The AI Agent API from DealHub — 7 operation(s) for ai agent.
  name: DealHub AI Agent API
  slug: dealhub-ai-agent-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The AI Summary API from DealHub — 3 operation(s) for ai summary.
  name: DealHub AI Summary API
  slug: dealhub-ai-summary-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Approvals API from DealHub — 13 operation(s) for approvals.
  name: DealHub Approvals API
  slug: dealhub-approvals-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for tracking the status of asynchronous requests.
  name: DealHub Asynchronous Operations API
  slug: dealhub-asynchronous-operations-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Attachments API from DealHub — 4 operation(s) for attachments.
  name: DealHub Attachments API
  slug: dealhub-attachments-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Authentication API from DealHub — 5 operation(s) for authentication.
  name: DealHub Authentication API
  slug: dealhub-authentication-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Billing API from DealHub — 38 operation(s) for billing.
  name: DealHub Billing API
  slug: dealhub-billing-api
- baseURL: https://your-external-system.com/api/pricing
  baseurl_source: contract
  description: The Callouts API from DealHub — 1 operation(s) for callouts.
  name: DealHub Callouts API
  slug: dealhub-callouts-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Credit Memo API from DealHub — 8 operation(s) for credit memo.
  name: DealHub Credit Memo API
  slug: dealhub-credit-memo-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The CRM field mapping API from DealHub — 6 operation(s) for crm field mapping.
  name: DealHub CRM field mapping API
  slug: dealhub-crm-field-mapping-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for integrating external CRM systems with DealHub.
  name: DealHub CRM Integration API
  slug: dealhub-crm-integration-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Custom Field API from DealHub — 7 operation(s) for custom field.
  name: DealHub Custom Field API
  slug: dealhub-custom-field-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Customization API from DealHub — 2 operation(s) for customization.
  name: DealHub Customization API
  slug: dealhub-customization-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Deal Pulse API from DealHub — 3 operation(s) for deal pulse.
  name: DealHub Deal Pulse API
  slug: dealhub-deal-pulse-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Discounts API from DealHub — 3 operation(s) for discounts.
  name: DealHub Discounts API
  slug: dealhub-discounts-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Documents API from DealHub — 5 operation(s) for documents.
  name: DealHub Documents API
  slug: dealhub-documents-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Email API from DealHub — 1 operation(s) for email.
  name: DealHub Email API
  slug: dealhub-email-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Entities API from DealHub — 3 operation(s) for entities.
  name: DealHub Entities API
  slug: dealhub-entities-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The ERP API from DealHub — 9 operation(s) for erp.
  name: DealHub ERP API
  slug: dealhub-erp-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Experimental API from DealHub — 17 operation(s) for experimental.
  name: DealHub Experimental API
  slug: dealhub-experimental-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Foreign Exchange API from DealHub — 4 operation(s) for foreign exchange.
  name: DealHub Foreign Exchange API
  slug: dealhub-foreign-exchange-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: The Get Products Information API from DealHub — 2 operation(s) for get products information.
  name: DealHub Get Products Information API
  slug: dealhub-get-products-information-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for programmatic quote simulation, generation, and lifecycle actions.
  name: DealHub Headless Quoting API
  slug: dealhub-headless-quoting-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Health API from DealHub — 1 operation(s) for health.
  name: DealHub Health API
  slug: dealhub-health-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Import API from DealHub — 10 operation(s) for import.
  name: DealHub Import API
  slug: dealhub-import-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Integrations API from DealHub — 35 operation(s) for integrations.
  name: DealHub Integrations API
  slug: dealhub-integrations-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Intelligent Sales Room API from DealHub — 41 operation(s) for intelligent sales room.
  name: DealHub Intelligent Sales Room API
  slug: dealhub-intelligent-sales-room-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Invoice API from DealHub — 1 operation(s) for invoice.
  name: DealHub Invoice API
  slug: dealhub-invoice-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Jobs API from DealHub — 4 operation(s) for jobs.
  name: DealHub Jobs API
  slug: dealhub-jobs-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Notifications API from DealHub — 3 operation(s) for notifications.
  name: DealHub Notifications API
  slug: dealhub-notifications-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Opportunity API from DealHub — 4 operation(s) for opportunity.
  name: DealHub Opportunity API
  slug: dealhub-opportunity-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Order API from DealHub — 3 operation(s) for order.
  name: DealHub Order API
  slug: dealhub-order-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Orders API from DealHub — 22 operation(s) for orders.
  name: DealHub Orders API
  slug: dealhub-orders-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for integrating Partner Relationship Management (PRM) systems.
  name: DealHub Partner Integration API
  slug: dealhub-partner-integration-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Payments API from DealHub — 17 operation(s) for payments.
  name: DealHub Payments API
  slug: dealhub-payments-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Platform Feature API from DealHub — 1 operation(s) for platform feature.
  name: DealHub Platform Feature API
  slug: dealhub-platform-feature-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for exporting Playbook configuration and data in JSON format, and for generating a Generate Quote API request template based on the Playbook structure.
  name: DealHub Playbook API
  slug: dealhub-playbook-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Prismatic API from DealHub — 6 operation(s) for prismatic.
  name: DealHub Prismatic API
  slug: dealhub-prismatic-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Product Catalog API from DealHub — 29 operation(s) for product catalog.
  name: DealHub Product Catalog API
  slug: dealhub-product-catalog-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: The Product Hierarchy (Beta) API from DealHub — 1 operation(s) for product hierarchy (beta).
  name: DealHub Product Hierarchy (Beta) API
  slug: dealhub-product-hierarchy-beta-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Product Provisioning API from DealHub — 1 operation(s) for product provisioning.
  name: DealHub Product Provisioning API
  slug: dealhub-product-provisioning-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for retrieving and managing quotes, opportunities, and related documents.
  name: DealHub Quote Management API
  slug: dealhub-quote-management-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Refunds API from DealHub — 2 operation(s) for refunds.
  name: DealHub Refunds API
  slug: dealhub-refunds-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Reports API from DealHub — 4 operation(s) for reports.
  name: DealHub Reports API
  slug: dealhub-reports-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Revenue Enablement API from DealHub — 8 operation(s) for revenue enablement.
  name: DealHub Revenue Enablement API
  slug: dealhub-revenue-enablement-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Revenue Recognition API from DealHub — 9 operation(s) for revenue recognition.
  name: DealHub Revenue Recognition API
  slug: dealhub-revenue-recognition-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Search API from DealHub — 1 operation(s) for search.
  name: DealHub Search API
  slug: dealhub-search-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Settings API from DealHub — 22 operation(s) for settings.
  name: DealHub Settings API
  slug: dealhub-settings-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Subscriptions API from DealHub — 20 operation(s) for subscriptions.
  name: DealHub Subscriptions API
  slug: dealhub-subscriptions-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The TemplateScript API from DealHub — 1 operation(s) for templatescript.
  name: DealHub Template Script API
  slug: dealhub-templatescript-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Tenant API from DealHub — 1 operation(s) for tenant.
  name: DealHub Tenant API
  slug: dealhub-tenant-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Usage API from DealHub — 11 operation(s) for usage.
  name: DealHub Usage API
  slug: dealhub-usage-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for retrieving and managing user data.
  name: DealHub User Management API
  slug: dealhub-user-management-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Users API from DealHub — 10 operation(s) for users.
  name: DealHub Users API
  slug: dealhub-users-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for retrieving, creating, and managing versions.
  name: DealHub Version Management API
  slug: dealhub-version-management-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Bank Transactions API from DealHub — 3 operation(s) for bank transactions.
  name: DealHub Bank Transactions API
  slug: dealhub-bank-transactions-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Metrics/Reporting API from DealHub — 3 operation(s) for metrics/reporting.
  name: DealHub Metrics/Reporting API
  slug: dealhub-metrics-reporting-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Rate Card API from DealHub — 5 operation(s) for rate card.
  name: DealHub Rate Card API
  slug: dealhub-rate-card-api
artifact_total: 86
asyncapis:
- description: ''
  name: Dealhub Webhooks
  slug: dealhub-webhooks
collections:
- collection_type: open
  name: Callout API
  slug: open-dealhub-callout-api
- collection_type: open
  name: CRM API
  slug: open-dealhub-crm-api
- collection_type: open
  name: CRM Import API
  slug: open-dealhub-crm-import-api
- collection_type: open
  name: External Query
  slug: open-dealhub-external-query
- collection_type: open
  name: Headless API
  slug: open-dealhub-headless-api
- collection_type: open
  name: Partner API
  slug: open-dealhub-partner-api
- collection_type: open
  name: Pricing API
  slug: open-dealhub-pricing-api
- collection_type: open
  name: Quote API
  slug: open-dealhub-quote-api
- collection_type: open
  name: Subskribe API
  slug: open-dealhub-subskribe-api
- collection_type: open
  name: User API
  slug: open-dealhub-user-api
- collection_type: open
  name: Version API
  slug: open-dealhub-version-api
common:
- group: other
  href: https://artifacts.apis.io/dealhub/capabilities/dealhub-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/dealhub-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-quote-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-quote-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-headless-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-headless-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-crm-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-crm-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-user-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-user-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-partner-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-pricing-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-pricing-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-version-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-version-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-subskribe-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-subskribe-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-external-query-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-external-query-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-callout-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-callout-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/dealhub/security/dealhub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dealhub-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://dealhub.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.dealhub.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dealhub.io/docs/introduction-to-dealhub-apis
- group: docs
  title: ''
  type: APIReference
  url: https://developers.dealhub.io/reference/getquotebyid
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.dealhub.io/docs/introduction-to-dealhub-apis
- group: auth
  href: https://artifacts.apis.io/dealhub/authentication/dealhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dealhub-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://dealhub.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://dealhub.io/pricing/
- group: commercial
  href: https://artifacts.apis.io/dealhub/plans/dealhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealhub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dealhub/rate-limits/dealhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dealhub-rate-limits.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dealhub.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dealhub.io/enterprise-subscription-agreement-msa/
- group: auth
  title: ''
  type: Trust
  url: https://trust.dealhub.io/
- group: auth
  title: ''
  type: Compliance
  url: https://dealhub.io/security/
- group: auth
  title: ''
  type: Security
  url: https://dealhub.io/security/
- group: auth
  href: https://artifacts.apis.io/dealhub/security/dealhub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dealhub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dealhub/security/dealhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealhub-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://support.dealhub.io/support/home/
- group: start
  title: ''
  type: Login
  url: https://login.dealhub.io/
- group: design
  href: https://artifacts.apis.io/dealhub/asyncapi/dealhub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dealhub-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dealhub/errors/dealhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dealhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dealhub/lifecycle/dealhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dealhub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dealhub/conventions/dealhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dealhub-conventions.yml
- group: design
  href: https://artifacts.apis.io/dealhub/data-model/dealhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dealhub-data-model.yml
- group: design
  href: https://artifacts.apis.io/dealhub/conformance/dealhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dealhub-conformance.yml
- group: build
  href: https://artifacts.apis.io/dealhub/packages/dealhub-packages.yml
  title: ''
  type: Packages
  url: packages/dealhub-packages.yml
- group: agent
  href: https://artifacts.apis.io/dealhub/mcp/dealhub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dealhub-mcp.yml
- group: build
  href: https://artifacts.apis.io/dealhub/mcp/dealhub-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dealhub-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dealhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dealhub/llms/dealhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealhub-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dealhub/terms/dealhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dealhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dealhub/privacy/dealhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dealhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dealhub/compliance/dealhub-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dealhub-compliance.yml
- group: other
  href: https://artifacts.apis.io/dealhub/eligibility/dealhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dealhub-eligibility.yml
created: '2026-08-12'
description: 'DealHub is an agentic quote-to-revenue platform that unifies CPQ (Configure, Price, Quote), CLM (contract lifecycle management), DealRoom digital sales rooms, subscription management, usage-based billing and revenue recognition. The platform is governed by the customer''s CRM — with native connectors for Salesforce, HubSpot and Microsoft Dynamics — and centers the quoting experience on a guided-selling Playbook that generates products, calculates pricing and applies discount and approval workflows automatically. DealHub publishes a public developer portal at developers.dealhub.io covering eleven OpenAPI 3.0.3 contracts: Quote, Headless Quote, Actions, CRM, CRM Import, User, Partner, Pricing and Version APIs on api.dealhub.io, the Subskribe billing and revenue API acquired with Subskribe on api.app.subskribe.com, plus two inbound callback contracts (External Query and Callouts) that customers implement so DealHub can pull real-time data and pricing from an external system during
  quote generation.'
finops:
- has_sources: true
  method: derived
  name: DealHub Finops
  primary_unit: ''
  service_category: ''
  slug: dealhub-finops
  template: true
image: https://cms.dealhub.io/wp-content/uploads/2026/02/HP-Thumbnail-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.dealhub.io over HTTP.
  name: DealHub MCP Server
  slug: dealhub-developer-docs
modified: '2026-08-12'
name: DealHub
nav: Providers
network: true
overview: 'DealHub publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including CRM Import API, Account API, Accounting API, and 59 more. Tagged areas include Company, CPQ, Quote-to-Cash, Contract Lifecycle Management, and Subscription Management.


  The DealHub catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  DealHub''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, pricing, support, and 39 more developer resources.'
plans:
- name: DealHub Plans Pricing
  plan_count: 2
  slug: dealhub-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: DealHub Rate Limits
  slug: dealhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: DealHub API Rules
  rule_count: 50
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 16
  slug: dealhub-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 50.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.64
  coverage:
    artifact_dirs: 37
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 50.6
    discoverability: 80.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    conformance: derived
    contracts:
      callable: 98.4
      derived: 0
      marker_coverage: 0.0
      total: 62
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/dealhub/dealhub-2026-08-17T080848.png
security:
- kind: authentication
  name: DealHub Authentication
  slug: dealhub-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: DealHub Domain Security
  slug: dealhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DealHub Vulnerability Disclosure
  slug: dealhub-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: DealHub Trust Center
  slug: dealhub-trust-center
  summary_line: ISO 42001, ISO 27701, ISO 27001, ISO 22301, SOC 1 Type II, SOC 2 Type II, CSA STAR Level 1, CSA STAR for AI Level 1
skill_count: 3
skills:
- name: Hand a CRM user into DealHub and import CRM accounts
  slug: dealhub-crm-handoff-and-import
- name: Generate and publish a DealHub quote headlessly
  slug: dealhub-headless-quote-generation
- name: Manage DealHub Versions and the product catalog
  slug: dealhub-version-and-catalog-management
slug: dealhub
tags:
- Company
- CPQ
- Quote-to-Cash
- Contract Lifecycle Management
- Subscription Management
- Billing
- Revenue Operations
- Sales
- Pricing
- Usage-Based Billing
- Revenue Recognition
- Sales Enablement
website: https://dealhub.io/
---
