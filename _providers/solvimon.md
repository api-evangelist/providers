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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 268
  human_in_the_loop: 4
  name: Solvimon Agentic Access
  operation_count: 438
  slug: solvimon-agentic-access
  summary_line: 438 operations · 268 acting · 4 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The alerts API from Solvimon — 2 operation(s) for alerts.
  name: Solvimon Alerts API
  slug: solvimon-alerts-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The approvalPolicy API from Solvimon — 5 operation(s) for approvalpolicy.
  name: Solvimon Approval Policy API
  slug: solvimon-approvalpolicy-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The attachments API from Solvimon — 2 operation(s) for attachments.
  name: Solvimon Attachments API
  slug: solvimon-attachments-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The authentication API from Solvimon — 9 operation(s) for authentication.
  name: Solvimon Authentication API
  slug: solvimon-authentication-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The contacts API from Solvimon — 2 operation(s) for contacts.
  name: Solvimon Contacts API
  slug: solvimon-contacts-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The coupons API from Solvimon — 7 operation(s) for coupons.
  name: Solvimon Coupons API
  slug: solvimon-coupons-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The creditTypes API from Solvimon — 6 operation(s) for credittypes.
  name: Solvimon Credit Types API
  slug: solvimon-credittypes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The customers API from Solvimon — 10 operation(s) for customers.
  name: Solvimon Customers API
  slug: solvimon-customers-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The documents API from Solvimon — 3 operation(s) for documents.
  name: Solvimon Documents API
  slug: solvimon-documents-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The features API from Solvimon — 2 operation(s) for features.
  name: Solvimon Features API
  slug: solvimon-features-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The fileProcessingSettings API from Solvimon — 2 operation(s) for fileprocessingsettings.
  name: Solvimon File Processing Settings API
  slug: solvimon-fileprocessingsettings-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The files API from Solvimon — 3 operation(s) for files.
  name: Solvimon Files API
  slug: solvimon-files-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The ingest API from Solvimon — 15 operation(s) for ingest.
  name: Solvimon Ingest API
  slug: solvimon-ingest-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The integrations API from Solvimon — 7 operation(s) for integrations.
  name: Solvimon Integrations API
  slug: solvimon-integrations-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The invoices API from Solvimon — 26 operation(s) for invoices.
  name: Solvimon Invoices API
  slug: solvimon-invoices-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The meterProperties API from Solvimon — 2 operation(s) for meterproperties.
  name: Solvimon Meter Properties API
  slug: solvimon-meterproperties-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The meters API from Solvimon — 3 operation(s) for meters.
  name: Solvimon Meters API
  slug: solvimon-meters-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The meterValueCalculations API from Solvimon — 2 operation(s) for metervaluecalculations.
  name: Solvimon Meter Value Calculations API
  slug: solvimon-metervaluecalculations-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The meterValues API from Solvimon — 2 operation(s) for metervalues.
  name: Solvimon Meter Values API
  slug: solvimon-metervalues-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The paymentAcceptors API from Solvimon — 3 operation(s) for paymentacceptors.
  name: Solvimon Payment Acceptors API
  slug: solvimon-paymentacceptors-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The payments API from Solvimon — 8 operation(s) for payments.
  name: Solvimon Payments API
  slug: solvimon-payments-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The platforms API from Solvimon — 4 operation(s) for platforms.
  name: Solvimon Platforms API
  slug: solvimon-platforms-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The portalUrls API from Solvimon — 3 operation(s) for portalurls.
  name: Solvimon Portal URLs API
  slug: solvimon-portalurls-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingGroups API from Solvimon — 2 operation(s) for pricinggroups.
  name: Solvimon Pricing Groups API
  slug: solvimon-pricinggroups-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingPlanSchedules API from Solvimon — 5 operation(s) for pricingplanschedules.
  name: Solvimon Pricing Plan Schedules API
  slug: solvimon-pricingplanschedules-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingPlanSubscriptionGroups API from Solvimon — 2 operation(s) for pricingplansubscriptiongroups.
  name: Solvimon Pricing Plan Subscription Groups API
  slug: solvimon-pricingplansubscriptiongroups-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingPlanSubscriptions API from Solvimon — 9 operation(s) for pricingplansubscriptions.
  name: Solvimon Pricing Plan Subscriptions API
  slug: solvimon-pricingplansubscriptions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingPlanVersions API from Solvimon — 2 operation(s) for pricingplanversions.
  name: Solvimon Pricing Plan Versions API
  slug: solvimon-pricingplanversions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricings API from Solvimon — 2 operation(s) for pricings.
  name: Solvimon Pricings API
  slug: solvimon-pricings-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The productItems API from Solvimon — 6 operation(s) for productitems.
  name: Solvimon Product Items API
  slug: solvimon-productitems-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The products API from Solvimon — 6 operation(s) for products.
  name: Solvimon Products API
  slug: solvimon-products-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The quotes API from Solvimon — 5 operation(s) for quotes.
  name: Solvimon Quotes API
  slug: solvimon-quotes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The reports API from Solvimon — 11 operation(s) for reports.
  name: Solvimon Reports API
  slug: solvimon-reports-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The reprocess API from Solvimon — 2 operation(s) for reprocess.
  name: Solvimon Reprocess API
  slug: solvimon-reprocess-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The roles API from Solvimon — 2 operation(s) for roles.
  name: Solvimon Roles API
  slug: solvimon-roles-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The taxIdTypes API from Solvimon — 1 operation(s) for taxidtypes.
  name: Solvimon Tax ID Types API
  slug: solvimon-taxidtypes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The teams API from Solvimon — 3 operation(s) for teams.
  name: Solvimon Teams API
  slug: solvimon-teams-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The users API from Solvimon — 8 operation(s) for users.
  name: Solvimon Users API
  slug: solvimon-users-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The walletGrants API from Solvimon — 2 operation(s) for walletgrants.
  name: Solvimon Wallet Grants API
  slug: solvimon-walletgrants-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The wallets API from Solvimon — 7 operation(s) for wallets.
  name: Solvimon Wallets API
  slug: solvimon-wallets-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The walletTypes API from Solvimon — 6 operation(s) for wallettypes.
  name: Solvimon Wallet Types API
  slug: solvimon-wallettypes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The webhooks API from Solvimon — 7 operation(s) for webhooks.
  name: Solvimon Webhooks API
  slug: solvimon-webhooks-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The workflows API from Solvimon — 6 operation(s) for workflows.
  name: Solvimon Workflows API
  slug: solvimon-workflows-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Alert Rules API from Solvimon — 2 operation(s) for alert rules.
  name: Solvimon Alert Rules API
  slug: solvimon-alert-rules-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The API Keys API from Solvimon — 4 operation(s) for api keys.
  name: Solvimon API Keys API
  slug: solvimon-api-keys-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Approval Request API from Solvimon — 5 operation(s) for approval request.
  name: Solvimon Approval Request API
  slug: solvimon-approval-request-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Audit Records API from Solvimon — 2 operation(s) for audit records.
  name: Solvimon Audit Records API
  slug: solvimon-audit-records-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Authentication Providers API from Solvimon — 3 operation(s) for authentication providers.
  name: Solvimon Authentication Providers API
  slug: solvimon-authentication-providers-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Billing/Entities API from Solvimon — 2 operation(s) for billing/entities.
  name: Solvimon Billing/Entities API
  slug: solvimon-billing-entities-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Bulk Actions API from Solvimon — 5 operation(s) for bulk actions.
  name: Solvimon Bulk Actions API
  slug: solvimon-bulk-actions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Custom Fields API from Solvimon — 2 operation(s) for custom fields.
  name: Solvimon Custom Fields API
  slug: solvimon-custom-fields-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Payment Methods API from Solvimon — 4 operation(s) for payment methods.
  name: Solvimon Payment Methods API
  slug: solvimon-payment-methods-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Payment Schedules API from Solvimon — 6 operation(s) for payment schedules.
  name: Solvimon Payment Schedules API
  slug: solvimon-payment-schedules-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Pricing Plans API from Solvimon — 3 operation(s) for pricing plans.
  name: Solvimon Pricing Plans API
  slug: solvimon-pricing-plans-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Product Categories API from Solvimon — 3 operation(s) for product categories.
  name: Solvimon Product Categories API
  slug: solvimon-product-categories-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Promotion Codes API from Solvimon — 7 operation(s) for promotion codes.
  name: Solvimon Promotion Codes API
  slug: solvimon-promotion-codes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Quote Templates API from Solvimon — 4 operation(s) for quote templates.
  name: Solvimon Quote Templates API
  slug: solvimon-quote-templates-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The quote Versions API from Solvimon — 9 operation(s) for quote versions.
  name: Solvimon quote Versions API
  slug: solvimon-quote-versions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Report Configurations API from Solvimon — 2 operation(s) for report configurations.
  name: Solvimon Report Configurations API
  slug: solvimon-report-configurations-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Report Definitions API from Solvimon — 1 operation(s) for report definitions.
  name: Solvimon Report Definitions API
  slug: solvimon-report-definitions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Report Subscriptions API from Solvimon — 3 operation(s) for report subscriptions.
  name: Solvimon Report Subscriptions API
  slug: solvimon-report-subscriptions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Signature Requests API from Solvimon — 3 operation(s) for signature requests.
  name: Solvimon Signature Requests API
  slug: solvimon-signature-requests-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The workflow Actions API from Solvimon — 2 operation(s) for workflow actions.
  name: Solvimon workflow Actions API
  slug: solvimon-workflow-actions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Workflow Triggers API from Solvimon — 3 operation(s) for workflow triggers.
  name: Solvimon Workflow Triggers API
  slug: solvimon-workflow-triggers-api
artifact_total: 143
collections:
- collection_type: open
  name: Configuration alertRules API
  slug: open-solvimon-alertrules-api
- collection_type: open
  name: Configuration alertRules alerts API
  slug: open-solvimon-alerts-api
- collection_type: open
  name: Configuration alertRules apiKeys API
  slug: open-solvimon-apikeys-api
- collection_type: open
  name: Configuration alertRules approvalPolicy API
  slug: open-solvimon-approvalpolicy-api
- collection_type: open
  name: Configuration alertRules approvalRequest API
  slug: open-solvimon-approvalrequest-api
- collection_type: open
  name: Configuration alertRules attachments API
  slug: open-solvimon-attachments-api
- collection_type: open
  name: Configuration alertRules auditRecords API
  slug: open-solvimon-auditrecords-api
- collection_type: open
  name: Configuration alertRules authentication API
  slug: open-solvimon-authentication-api
- collection_type: open
  name: Configuration alertRules authenticationProviders API
  slug: open-solvimon-authenticationproviders-api
- collection_type: open
  name: Configuration alertRules billingEntities API
  slug: open-solvimon-billingentities-api
- collection_type: open
  name: Configuration alertRules bulkActions API
  slug: open-solvimon-bulkactions-api
- collection_type: open
  name: Configuration alertRules contacts API
  slug: open-solvimon-contacts-api
- collection_type: open
  name: Configuration alertRules coupons API
  slug: open-solvimon-coupons-api
- collection_type: open
  name: Configuration alertRules creditTypes API
  slug: open-solvimon-credittypes-api
- collection_type: open
  name: Configuration alertRules customers API
  slug: open-solvimon-customers-api
- collection_type: open
  name: Configuration alertRules customFields API
  slug: open-solvimon-customfields-api
- collection_type: open
  name: Configuration alertRules documents API
  slug: open-solvimon-documents-api
- collection_type: open
  name: Configuration alertRules features API
  slug: open-solvimon-features-api
- collection_type: open
  name: Configuration alertRules fileProcessingSettings API
  slug: open-solvimon-fileprocessingsettings-api
- collection_type: open
  name: Configuration alertRules files API
  slug: open-solvimon-files-api
- collection_type: open
  name: Configuration alertRules ingest API
  slug: open-solvimon-ingest-api
- collection_type: open
  name: Configuration alertRules integrations API
  slug: open-solvimon-integrations-api
- collection_type: open
  name: Configuration alertRules invoices API
  slug: open-solvimon-invoices-api
- collection_type: open
  name: Configuration alertRules meterProperties API
  slug: open-solvimon-meterproperties-api
- collection_type: open
  name: Configuration alertRules meters API
  slug: open-solvimon-meters-api
- collection_type: open
  name: Configuration alertRules meterValueCalculations API
  slug: open-solvimon-metervaluecalculations-api
- collection_type: open
  name: Configuration alertRules meterValues API
  slug: open-solvimon-metervalues-api
- collection_type: open
  name: Configuration alertRules paymentAcceptors API
  slug: open-solvimon-paymentacceptors-api
- collection_type: open
  name: Configuration alertRules paymentMethods API
  slug: open-solvimon-paymentmethods-api
- collection_type: open
  name: Configuration alertRules payments API
  slug: open-solvimon-payments-api
- collection_type: open
  name: Configuration alertRules paymentSchedules API
  slug: open-solvimon-paymentschedules-api
- collection_type: open
  name: Configuration alertRules platforms API
  slug: open-solvimon-platforms-api
- collection_type: open
  name: Configuration alertRules portalUrls API
  slug: open-solvimon-portalurls-api
- collection_type: open
  name: Configuration alertRules pricingGroups API
  slug: open-solvimon-pricinggroups-api
- collection_type: open
  name: Configuration alertRules pricingPlans API
  slug: open-solvimon-pricingplans-api
- collection_type: open
  name: Configuration alertRules pricingPlanSchedules API
  slug: open-solvimon-pricingplanschedules-api
- collection_type: open
  name: Configuration alertRules pricingPlanSubscriptionGroups API
  slug: open-solvimon-pricingplansubscriptiongroups-api
- collection_type: open
  name: Configuration alertRules pricingPlanSubscriptions API
  slug: open-solvimon-pricingplansubscriptions-api
- collection_type: open
  name: Configuration alertRules pricingPlanVersions API
  slug: open-solvimon-pricingplanversions-api
- collection_type: open
  name: Configuration alertRules pricings API
  slug: open-solvimon-pricings-api
- collection_type: open
  name: Configuration alertRules productCategories API
  slug: open-solvimon-productcategories-api
- collection_type: open
  name: Configuration alertRules productItems API
  slug: open-solvimon-productitems-api
- collection_type: open
  name: Configuration alertRules products API
  slug: open-solvimon-products-api
- collection_type: open
  name: Configuration alertRules promotionCodes API
  slug: open-solvimon-promotioncodes-api
- collection_type: open
  name: Configuration alertRules quotes API
  slug: open-solvimon-quotes-api
- collection_type: open
  name: Configuration alertRules quoteTemplates API
  slug: open-solvimon-quotetemplates-api
- collection_type: open
  name: Configuration alertRules quoteVersions API
  slug: open-solvimon-quoteversions-api
- collection_type: open
  name: Configuration alertRules reportConfigurations API
  slug: open-solvimon-reportconfigurations-api
- collection_type: open
  name: Configuration alertRules reportDefinitions API
  slug: open-solvimon-reportdefinitions-api
- collection_type: open
  name: Configuration alertRules reports API
  slug: open-solvimon-reports-api
- collection_type: open
  name: Configuration alertRules reportSubscriptions API
  slug: open-solvimon-reportsubscriptions-api
- collection_type: open
  name: Configuration alertRules reprocess API
  slug: open-solvimon-reprocess-api
- collection_type: open
  name: Configuration alertRules roles API
  slug: open-solvimon-roles-api
- collection_type: open
  name: Configuration alertRules signatureRequests API
  slug: open-solvimon-signaturerequests-api
- collection_type: open
  name: Configuration alertRules taxIdTypes API
  slug: open-solvimon-taxidtypes-api
- collection_type: open
  name: Configuration alertRules teams API
  slug: open-solvimon-teams-api
- collection_type: open
  name: Configuration alertRules users API
  slug: open-solvimon-users-api
- collection_type: open
  name: Configuration alertRules walletGrants API
  slug: open-solvimon-walletgrants-api
- collection_type: open
  name: Configuration alertRules wallets API
  slug: open-solvimon-wallets-api
- collection_type: open
  name: Configuration alertRules walletTypes API
  slug: open-solvimon-wallettypes-api
- collection_type: open
  name: Configuration alertRules webhooks API
  slug: open-solvimon-webhooks-api
- collection_type: open
  name: Configuration alertRules workflowActions API
  slug: open-solvimon-workflowactions-api
- collection_type: open
  name: Configuration alertRules workflows API
  slug: open-solvimon-workflows-api
- collection_type: open
  name: Configuration alertRules workflowTriggers API
  slug: open-solvimon-workflowtriggers-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.solvimon.com/blog/feed.xml
- group: operate
  href: https://artifacts.apis.io/solvimon/rate-limits/solvimon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solvimon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solvimon/plans/solvimon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solvimon-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/solvimon/capabilities/solvimon-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/solvimon-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/solvimon/overlays/solvimon-configuration-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solvimon-configuration-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.solvimon.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.solvimon.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.solvimon.com/platform-guides/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.solvimon.com/api-docs/solvimon-api/base-url
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.solvimon.com/platform-guides/getting-started/onboarding-and-tutorials/api-quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.solvimon.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.solvimon.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solvimon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solvimon.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.solvimon.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solvimon
- group: auth
  href: https://artifacts.apis.io/solvimon/authentication/solvimon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solvimon-authentication.yml
- group: agent
  href: https://artifacts.apis.io/solvimon/agentic-access/solvimon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solvimon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/solvimon/security/solvimon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solvimon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/solvimon/security/solvimon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/solvimon-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.solvimon.com/
- group: design
  href: https://artifacts.apis.io/solvimon/conformance/solvimon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solvimon-conformance.yml
- group: design
  href: https://artifacts.apis.io/solvimon/conventions/solvimon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solvimon-conventions.yml
- group: design
  href: https://artifacts.apis.io/solvimon/conventions/solvimon-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/solvimon-conventions.yml
- group: design
  href: https://artifacts.apis.io/solvimon/errors/solvimon-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/solvimon-error-codes.yml
- group: design
  href: https://artifacts.apis.io/solvimon/webhooks/solvimon-webhooks.yml
  title: ''
  type: Webhooks
  url: webhooks/solvimon-webhooks.yml
- group: design
  href: https://artifacts.apis.io/solvimon/lifecycle/solvimon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solvimon-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/solvimon/changelog/solvimon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solvimon-changelog.yml
- group: build
  href: https://artifacts.apis.io/solvimon/packages/solvimon-packages.yml
  title: ''
  type: Packages
  url: packages/solvimon-packages.yml
- group: build
  href: https://artifacts.apis.io/solvimon/packages/solvimon-packages.yml
  title: ''
  type: SDKs
  url: packages/solvimon-packages.yml
- group: design
  href: https://artifacts.apis.io/solvimon/components/solvimon-components.yml
  title: ''
  type: Components
  url: components/solvimon-components.yml
- group: agent
  href: https://artifacts.apis.io/solvimon/mcp/solvimon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/solvimon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/solvimon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/solvimon/llms/solvimon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solvimon-llms.txt
- group: agent
  href: https://artifacts.apis.io/solvimon/well-known/solvimon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solvimon-well-known.yml
- group: other
  href: https://artifacts.apis.io/solvimon/well-known/solvimon-well-known.yml
  title: ''
  type: APICatalog
  url: well-known/solvimon-well-known.yml
- group: start
  href: https://artifacts.apis.io/solvimon/sandbox/solvimon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/solvimon-sandbox.yml
- group: design
  href: https://artifacts.apis.io/solvimon/data-model/solvimon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solvimon-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/solvimon/terms/solvimon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solvimon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solvimon/privacy/solvimon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solvimon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solvimon/compliance/solvimon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/solvimon-compliance.yml
- group: other
  href: https://artifacts.apis.io/solvimon/eligibility/solvimon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solvimon-eligibility.yml
created: '2026-07-17'
description: Solvimon is an IPO-ready billing and monetization platform for usage-based and hybrid pricing that unifies metering, CPQ (quote-to-cash), subscriptions, invoicing, payments and revenue recognition in a single system. It is PSP-agnostic (Stripe, Adyen, Checkout.com) with multi-currency support, and exposes four REST APIs - Configuration, Transaction, Identity and Event - secured with an X-API-KEY header, plus header-based idempotency, HMAC-signed webhooks, an official hosted MCP server, an embeddable Frontend SDK and two TypeScript client libraries. It targets AI-native usage-based startups through IPO-ready enterprises.
finops:
- has_sources: true
  method: derived
  name: Solvimon Finops
  primary_unit: transaction
  service_category: ''
  slug: solvimon-finops
  template: false
image: https://framerusercontent.com/images/7tUuus9NQ4rez9L2CYG3YjWDk.png
layout: provider
mcp_servers:
- description: Solvimon publishes an official hosted MCP server that exposes its billing API as 13 tools, letting an AI agent build pricing plans, meters, customers, subscriptions and hosted checkout links and query
  name: Solvimon MCP Server
  slug: solvimon
modified: '2026-10-06'
name: Solvimon
nav: Providers
network: true
overview: 'Solvimon publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Alerts API, Approval Policy API, Attachments API, and 61 more. Tagged areas include Company, Fintech, Billing, Payments, and Monetization.


  The Solvimon catalog on APIs.io includes 1 Spectral governance ruleset.


  Solvimon''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, authentication, and 35 more developer resources.'
plans:
- name: Solvimon Plans Pricing
  plan_count: 9
  slug: solvimon-plans-pricing
- name: Solvimon Price Estimates
  plan_count: 0
  slug: solvimon-price-estimates
random_paper: 3
rate_limits:
- limit_count: 0
  name: Solvimon Rate Limits
  slug: solvimon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Solvimon API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 9
  slug: solvimon-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 57.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.54
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 50.4
    developer_ergonomics: 73.2
    discoverability: 80.0
    operational_transparency: 26.2
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 23.4
      total: 64
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/solvimon/solvimon-2026-08-17T082000.png
security:
- kind: authentication
  name: Solvimon Authentication
  slug: solvimon-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Solvimon Domain Security
  slug: solvimon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Solvimon Trust Center
  slug: solvimon-trust-center
  summary_line: SOC 2, GDPR
skill_count: 5
skills:
- name: Configure and secure a webhook
  slug: solvimon-configure-webhooks
- name: Create a customer and issue an invoice
  slug: solvimon-create-customer-and-invoice
- name: Mint a hosted checkout / portal session
  slug: solvimon-hosted-checkout
- name: Ingest usage events against a meter
  slug: solvimon-ingest-usage-events
- name: Create a pricing plan and subscribe a customer
  slug: solvimon-price-and-subscribe
slug: solvimon
tags:
- Company
- Fintech
- Billing
- Payments
- Monetization
- Usage-Based Pricing
- Subscription
- Invoicing
- Metering
- Revenue Recognition
website: https://www.solvimon.com
---
