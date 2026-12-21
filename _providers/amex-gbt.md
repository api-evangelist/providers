---
access_model:
  confidence: high
  label: Public OpenAPI contracts - client credentials issued only after onboarding
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - openapi
  - developer-portal
  - terms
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: American Express Global Business Travel Agentic Access
  operation_count: 84
  slug: amex-gbt-agentic-access
  summary_line: 84 operations · 37 acting
api_count: 18
apis:
- description: SCIM user provisioning API for Egencia.
  name: American Express Global Business Travel User Sync API
  slug: user-sync-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: The Agent Assist Notes API from American Express Global Business Travel — 1 operation(s) for agent assist notes.
  name: American Express Global Business Travel Agent Assist Notes API
  slug: amex-gbt-agent-assist-notes-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: Approval interface that will get approval custom detail from external client based on the booking data passed in request
  name: American Express Global Business Travel Approval API
  slug: amex-gbt-approval-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: The bookings v1 API from American Express Global Business Travel — 12 operation(s) for bookings v1.
  name: American Express Global Business Travel bookings v1 API
  slug: amex-gbt-bookings-v1-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: The bookings v2 API from American Express Global Business Travel — 2 operation(s) for bookings v2.
  name: American Express Global Business Travel bookings v2 API
  slug: amex-gbt-bookings-v2-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: The Company Details API from American Express Global Business Travel — 2 operation(s) for company details.
  name: American Express Global Business Travel Company Details API
  slug: amex-gbt-company-details-api
- baseURL: https://apis.egencia.com/bi/api
  baseurl_source: contract
  description: The custom-data-field-cleanup-controller API from American Express Global Business Travel — 1 operation(s) for custom-data-field-cleanup-controller.
  name: American Express Global Business Travel Custom Data Field Cleanup Controller API
  slug: amex-gbt-custom-data-field-cleanup-controller-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: CDF APIs to retrieve Definitions and Manage Values.
  name: American Express Global Business Travel Custom Data Fields (CDF) API
  slug: amex-gbt-custom-data-fields-cdf-api
- baseURL: https://apis.egencia.com/dutyofcare/api
  baseurl_source: contract
  description: The doc-audit-clean-up-controller API from American Express Global Business Travel — 1 operation(s) for doc-audit-clean-up-controller.
  name: American Express Global Business Travel Doc Audit Clean Up Controller API
  slug: amex-gbt-doc-audit-clean-up-controller-api
- baseURL: https://apis.egencia.com/dutyofcare/api
  baseurl_source: contract
  description: The DutyOfCare Data API from American Express Global Business Travel — 2 operation(s) for dutyofcare data.
  name: American Express Global Business Travel DutyOfCare Data API
  slug: amex-gbt-dutyofcare-data-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: The ecommerce-settings-controller API from American Express Global Business Travel — 2 operation(s) for ecommerce-settings-controller.
  name: American Express Global Business Travel Ecommerce Settings Controller API
  slug: amex-gbt-ecommerce-settings-controller-api
- baseURL: https://apis.egencia.com/openconnect-expensestream-service
  baseurl_source: contract
  description: Push Expense and Subscription Operation. This is only an example. The path and the host are specific for each implementor. However, the model is fixed and versioned.
  name: American Express Global Business Travel Expense SPI API
  slug: amex-gbt-expense-spi-api
- baseURL: https://apis.egencia.com/bi/api
  baseurl_source: contract
  description: The pos-iata-controller API from American Express Global Business Travel — 1 operation(s) for pos-iata-controller.
  name: American Express Global Business Travel Pos Iata Controller API
  slug: amex-gbt-pos-iata-controller-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: The receipts API from American Express Global Business Travel — 1 operation(s) for receipts.
  name: American Express Global Business Travel Receipts API
  slug: amex-gbt-receipts-api
- baseURL: https://apis.egencia.com/openconnect-sso-service
  baseurl_source: contract
  description: The redirection-controller API from American Express Global Business Travel — 2 operation(s) for redirection-controller.
  name: American Express Global Business Travel Redirection Controller API
  slug: amex-gbt-redirection-controller-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: The resolve-controller API from American Express Global Business Travel — 1 operation(s) for resolve-controller.
  name: American Express Global Business Travel Resolve Controller API
  slug: amex-gbt-resolve-controller-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: The schemas-controller API from American Express Global Business Travel — 2 operation(s) for schemas-controller.
  name: American Express Global Business Travel Schemas Controller API
  slug: amex-gbt-schemas-controller-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: SCIM 2.0 compliant user sync APIs
  name: American Express Global Business Travel SCIM User Sync V1 API
  slug: amex-gbt-scim-user-sync-v1-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: SCIM 2.0 compliant user sync APIs version 2.
  name: American Express Global Business Travel SCIM User Sync V2 API
  slug: amex-gbt-scim-user-sync-v2-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: SCIM 2.0 compliant user sync APIs version 3.
  name: American Express Global Business Travel SCIM User Sync V3 API
  slug: amex-gbt-scim-user-sync-v3-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: SCIM 2.0 compliant admin-users sync APIs
  name: American Express Global Business Travel SCIM V1 Admin Users API
  slug: amex-gbt-scim-v1-admin-users-api
- baseURL: https://apis.egencia.com/openconnect/api
  baseurl_source: declared
  description: The Third Party Acknowledgement API from American Express Global Business Travel — 1 operation(s) for third party acknowledgement.
  name: American Express Global Business Travel Third Party Acknowledgement API
  slug: amex-gbt-third-party-acknowledgement-api
- baseURL: https://apis.egencia.com/bi/api
  baseurl_source: contract
  description: Transaction data operations
  name: American Express Global Business Travel Transaction Service Controller API
  slug: amex-gbt-transaction-service-controller-api
- baseURL: https://apis.egencia.com/openconnect-validation-service
  baseurl_source: contract
  description: Validation interface that will request authorization of booking based on the data provided at checkout time.This is only an example. The path and the host are specific for each implementor. However, t
  name: American Express Global Business Travel Validation API
  slug: amex-gbt-validation-api
- baseURL: https://apis.egencia.com/bi/api
  baseurl_source: declared
  description: The availability-probes-controller API from American Express Global Business Travel — 2 operation(s) for availability-probes-controller.
  name: American Express Global Business Travel Availability Probes Controller API
  slug: amex-gbt-availability-probes-controller-api
- baseURL: https://apis.egencia.com/bi/api
  baseurl_source: declared
  description: The gdpr-controller API from American Express Global Business Travel — 1 operation(s) for gdpr-controller.
  name: American Express Global Business Travel Gdpr Controller API
  slug: amex-gbt-gdpr-controller-api
- baseURL: https://apis.egencia.com/bi/api
  baseurl_source: declared
  description: The version-controller API from American Express Global Business Travel — 1 operation(s) for version-controller.
  name: American Express Global Business Travel Version Controller API
  slug: amex-gbt-version-controller-api
artifact_total: 103
asyncapis:
- description: ''
  name: Amex Gbt Webhooks
  slug: amex-gbt-webhooks
collections:
- collection_type: open
  name: Openconnect Approval Service
  slug: open-amex-gbt-approval-customisation-spi
- collection_type: open
  name: Egencia Approval Workflow API
  slug: open-amex-gbt-approval-workflow-api
- collection_type: open
  name: Egencia Get Booking API
  slug: open-amex-gbt-booking-api
- collection_type: open
  name: Egencia Cancellation/Deletion API
  slug: open-amex-gbt-cancellation-deletion-api
- collection_type: open
  name: Egencia Company CDF API
  slug: open-amex-gbt-company-cdf-api
- collection_type: open
  name: Company Details API
  slug: open-amex-gbt-company-info-api
- collection_type: open
  name: Duty Of Care API
  slug: open-amex-gbt-duty-of-care-api
- collection_type: open
  name: Expense SPI
  slug: open-amex-gbt-expense-spi
- collection_type: open
  name: Egencia Receipt API
  slug: open-amex-gbt-receipt-api
- collection_type: open
  name: BI API
  slug: open-amex-gbt-reporting-api
- collection_type: open
  name: BI API
  slug: open-amex-gbt-service-bi
- collection_type: open
  name: OpenAPI definition
  slug: open-amex-gbt-service-company
- collection_type: open
  name: Duty Of Care API
  slug: open-amex-gbt-service-dutyofcare
- collection_type: open
  name: OpenAPI definition
  slug: open-amex-gbt-service-openconnect
- collection_type: open
  name: SSO Context API
  slug: open-amex-gbt-sso-context-api
- collection_type: open
  name: Egencia User Sync API
  slug: open-amex-gbt-user-sync-api
- collection_type: open
  name: Validation SPI
  slug: open-amex-gbt-validation-spi
common:
- group: design
  href: https://artifacts.apis.io/amex-gbt/rules/amex-gbt-rules.yml
  title: ''
  type: Spectral
  url: rules/amex-gbt-rules.yml
- group: design
  href: https://artifacts.apis.io/amex-gbt/json-ld/amex-gbt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amex-gbt-context.jsonld
- group: design
  href: https://artifacts.apis.io/amex-gbt/vocabulary/amex-gbt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amex-gbt-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/amex-gbt/hosts/amex-gbt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amex-gbt-hosts.yml
- group: build
  href: https://artifacts.apis.io/amex-gbt/integrations/amex-gbt-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amex-gbt-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amex-gbt/vendors/amex-gbt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amex-gbt-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.amexglobalbusinesstravel.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.amexglobalbusinesstravel.com/about/leadership/
- group: other
  href: https://artifacts.apis.io/amex-gbt/capabilities/amex-gbt-capability-edges.yml
  title: American Express Global Business Travel Business Capability Map
  type: CapabilityMap
  url: capabilities/amex-gbt-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-sso-context-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-sso-context-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-company-info-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-company-info-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-company-cdf-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-company-cdf-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-validation-spi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-validation-spi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-expense-spi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-expense-spi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-booking-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-booking-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-cancellation-deletion-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-cancellation-deletion-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-approval-workflow-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-approval-workflow-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-approval-customisation-spi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-approval-customisation-spi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-receipt-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-receipt-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-duty-of-care-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amex-gbt-duty-of-care-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amex-gbt/mcp/amex-gbt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amex-gbt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amex-gbt/agentic-access/amex-gbt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amex-gbt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amex-gbt/security/amex-gbt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amex-gbt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amex-gbt/authentication/amex-gbt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amex-gbt-authentication.yml
- group: design
  href: https://artifacts.apis.io/amex-gbt/conventions/amex-gbt-conventions.yml
  title: Cross-cutting request/response semantics - auth style, pagination (three distinct styles), error envelopes (four), media types, tracing, rate-limit signalling
  type: Conventions
  url: conventions/amex-gbt-conventions.yml
- group: design
  href: https://artifacts.apis.io/amex-gbt/errors/amex-gbt-error-codes.yml
  title: The EGE-ER-* error code registry across the openconnect and dutyofcare services
  type: ErrorCatalog
  url: errors/amex-gbt-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amex-gbt/errors/amex-gbt-problem-types.yml
  title: HTTP status catalog derived from every 4xx/5xx response in the estate
  type: ErrorCatalog
  url: errors/amex-gbt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amex-gbt/lifecycle/amex-gbt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amex-gbt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/amex-gbt/changelog/amex-gbt-changelog.yml
  title: Deprecation is announced in the dated per-API change feeds with named attributes and stated removal windows; no standalone policy page and no Sunset header
  type: Deprecation
  url: changelog/amex-gbt-changelog.yml
- group: operate
  href: https://artifacts.apis.io/amex-gbt/changelog/amex-gbt-changelog.yml
  title: Dated change feed harvested from the api_updates[] arrays of the Egencia api-info documents (42 entries on the Reporting API alone, back to 2023-12-21)
  type: ChangeLog
  url: changelog/amex-gbt-changelog.yml
- group: operate
  title: Live Reporting API change feed (api_updates)
  type: ChangeLog
  url: https://apis.egencia.com/bi/v1/api-info
- group: design
  href: https://artifacts.apis.io/amex-gbt/conformance/amex-gbt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amex-gbt-conformance.yml
- group: design
  href: https://artifacts.apis.io/amex-gbt/data-model/amex-gbt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amex-gbt-data-model.yml
- group: design
  href: https://artifacts.apis.io/amex-gbt/asyncapi/amex-gbt-webhooks.yml
  title: The five Egencia SPI/webhook surfaces - Expense push, Get Booking push, Receipt push, and the two blocking checkout callbacks (Validation, Approval Customisation)
  type: Webhooks
  url: asyncapi/amex-gbt-webhooks.yml
- group: start
  href: https://artifacts.apis.io/amex-gbt/sandbox/amex-gbt-sandbox.yml
  title: No first-party client library exists in any public package registry
  type: Sandbox
  url: sandbox/amex-gbt-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/amex-gbt/well-known/amex-gbt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amex-gbt-well-known.yml
- group: agent
  href: https://artifacts.apis.io/amex-gbt/skills/_index.yml
  title: Six packaged agent skills grounded in real operationIds - authenticate, export transactions, provision travellers over SCIM, approve/service bookings, duty-of-care tracking, receive the Expense SPI push
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/amex-gbt/security/amex-gbt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amex-gbt-vulnerability-disclosure.yml
- group: auth
  title: Amex GBT Responsible Disclosure programme (Synack-operated); 48-business-hour acknowledgement and researcher safe harbour
  type: Security
  url: https://amexgbt.responsibledisclosure.com/hc/en-us
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-reporting-api-overlay.yaml
  title: API Evangelist enhancements for the BI Transactions (Reporting) API
  type: Overlay
  url: overlays/amex-gbt-reporting-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-user-sync-api-overlay.yaml
  title: API Evangelist enhancements for the User Sync API
  type: Overlay
  url: overlays/amex-gbt-user-sync-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amex-gbt/overlays/amex-gbt-service-openconnect-overlay.yaml
  title: API Evangelist enhancements for the OpenConnect service definition
  type: Overlay
  url: overlays/amex-gbt-service-openconnect-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.amexglobalbusinesstravel.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.amexglobalbusinesstravel.com/egencia-developer-center/
- group: docs
  title: ''
  type: Documentation
  url: https://www.amexglobalbusinesstravel.com/egencia-developer-center/api-overview
- group: docs
  title: OpenConnect service API reference (Swagger UI over the published OpenAPI)
  type: APIReference
  url: https://apis.egencia.com/openconnect/docs/api-docs
- group: start
  title: Reporting API developer guidelines - the estate's onboarding, token-lifetime, incremental pull, optional-attribute and support-routing instructions, published verbatim
  type: GettingStarted
  url: https://apis.egencia.com/bi/v1/api-info
- group: operate
  title: Egencia contact and help centre; technical API support is raised as a community case
  type: Support
  url: https://www.egencia.com/en/contact-questions
- group: company
  title: ''
  type: Blog
  url: https://www.amexglobalbusinesstravel.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amexglobalbusinesstravel.com/terms-of-service/
- group: commercial
  title: Egencia US Terms of Use
  type: TermsOfUse
  url: https://www.amexglobalbusinesstravel.com/egencia/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amexglobalbusinesstravel.com/egencia/privacy/
- group: docs
  href: https://artifacts.apis.io/amex-gbt/openapi/_original/amex-gbt-service-openconnect-openapi.json
  title: Egencia OpenConnect service definition (all user, booking, approval, CDF and receipt operations plus /gdpr erasure and health probes)
  type: OpenAPI
  url: openapi/_original/amex-gbt-service-openconnect-openapi.json
- group: docs
  href: https://artifacts.apis.io/amex-gbt/openapi/_original/amex-gbt-service-bi-openapi.json
  title: Egencia BI service definition (all transaction and IATA operations plus /gdpr erasure and health probes)
  type: OpenAPI
  url: openapi/_original/amex-gbt-service-bi-openapi.json
- group: docs
  href: https://artifacts.apis.io/amex-gbt/openapi/_original/amex-gbt-service-dutyofcare-openapi.json
  title: Egencia Duty of Care service definition
  type: OpenAPI
  url: openapi/_original/amex-gbt-service-dutyofcare-openapi.json
- group: docs
  href: https://artifacts.apis.io/amex-gbt/openapi/_original/amex-gbt-service-company-openapi.json
  title: Egencia Company service definition
  type: OpenAPI
  url: openapi/_original/amex-gbt-service-company-openapi.json
- group: build
  title: Egencia API public Postman workspace (168 requests, publisher handle egenciaapi, not Postman-verified)
  type: PostmanCollection
  url: https://www.postman.com/egenciaapi/egencia-api/collection/n9n3gk7/egencia-api
- group: other
  title: ''
  type: Company
  url: https://www.amexglobalbusinesstravel.com/about/
- group: other
  title: ''
  type: Egencia
  url: https://www.amexglobalbusinesstravel.com/egencia/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/american-express-global-business-travel/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.amexglobalbusinesstravel.com/
- group: commercial
  href: https://artifacts.apis.io/amex-gbt/terms/amex-gbt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amex-gbt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amex-gbt/privacy/amex-gbt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amex-gbt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amex-gbt/eligibility/amex-gbt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amex-gbt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amex-gbt/ai-preferences/amex-gbt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amex-gbt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amex-gbt/data-license/amex-gbt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amex-gbt-data-license.yml
created: '2026-07-28'
description: American Express Global Business Travel (Amex GBT, NYSE GBTG, headquartered in New York) is the largest business-to-business travel platform in the world, operating in more than 140 countries under the Amex GBT, Egencia and Ovation brands, with CWT acquired in September 2025. Its home market is the United States. In the travel distribution chain Amex GBT is an intermediary rather than a supplier - a travel management company that aggregates air, hotel, rail, car and ground content sourced through the GDS layer, through NDC and through direct supplier connections, then resells it to corporate travel programmes with policy, approval, duty-of-care and reporting wrapped around it. It holds no inventory of its own, but it does hold the booking record, and that is where the switching cost lives. Its API posture is genuinely open at the documentation layer and firmly closed at the runtime layer. The Egencia Developer Center publishes thirteen named APIs and SPIs, and every one of them
  serves a real, anonymously retrievable OpenAPI 3.1.0 document from apis.egencia.com - no login, no key, no click-through. The identity surface is standards-based (SCIM 2.0 user provisioning over OAuth 2.0 client credentials); the booking, approval, expense, receipt, duty-of-care and reporting surfaces are proprietary Egencia shapes with no OpenTravel, HTNG or IATA NDC schema anywhere in them. Runtime access is customer-account gated - Egencia's own documentation states that "the values for client id and client secret will be provided to the Client after on-boarding to Egencia API platform", and every production endpoint returns 401 to an anonymous caller. So - public contracts, gated runtime, a real documented bulk data export in the BI Transactions API, and API terms Egencia reserves the right to change in its sole discretion.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Agent_Assist_Notes
  property_count: 2
  slug: amex-gbt-agent-assist-notes
- name: Air_transaction_response
  property_count: 73
  slug: amex-gbt-air-transaction-response
- name: ApprovalRequest
  property_count: 3
  slug: amex-gbt-approval-request
- name: BookingProduct
  property_count: 7
  slug: amex-gbt-booking-product
- name: Car
  property_count: 39
  slug: amex-gbt-car
- name: Car_transaction_response
  property_count: 57
  slug: amex-gbt-car-transaction-response
- name: CDFDefinitions
  property_count: 1
  slug: amex-gbt-cdf-definitions
- name: CdfValueLinks
  property_count: 6
  slug: amex-gbt-cdf-value-links
- name: CDFValueResponse
  property_count: 5
  slug: amex-gbt-cdf-value
- name: CDFValuesResponse
  property_count: 2
  slug: amex-gbt-cdf-values-response
- name: Validation Request
  property_count: 7
  slug: amex-gbt-cdfvalidation-request
- name: Validation Response
  property_count: 2
  slug: amex-gbt-cdfvalidation-response
- name: Company_Display_Name
  property_count: 20
  slug: amex-gbt-company-display-name
- name: Company_Search_Response
  property_count: 4
  slug: amex-gbt-company-search-response
- name: Duty_of_Care_Request_Bean
  property_count: 4
  slug: amex-gbt-duty-of-care-request-bean
- name: Duty_Of_Care_Response_Bean
  property_count: 3
  slug: amex-gbt-duty-of-care-response-bean
- name: ECommerceAuditApiResponse
  property_count: 2
  slug: amex-gbt-ecommerce-audit-api-response
- name: ECommerceSettingsApiResponse
  property_count: 1
  slug: amex-gbt-ecommerce-settings-api-response
- name: ErrorNode
  property_count: 2
  slug: amex-gbt-error-node
- name: Expense
  property_count: 30
  slug: amex-gbt-expense
- name: ExternalApprovalDetailsResponse
  property_count: 1
  slug: amex-gbt-external-approval-details-response
- name: Fee_transaction_response
  property_count: 53
  slug: amex-gbt-fee-transaction-response
- name: Flight
  property_count: 33
  slug: amex-gbt-flight
- name: GbtCapAckRequest
  property_count: 6
  slug: amex-gbt-gbt-cap-ack-request
- name: GlobalGround
  property_count: 36
  slug: amex-gbt-global-ground
- name: Ground_transaction_response
  property_count: 62
  slug: amex-gbt-ground-transaction-response
- name: Health
  property_count: 3
  slug: amex-gbt-health
- name: Hotel
  property_count: 37
  slug: amex-gbt-hotel
- name: Hotel_transaction_response
  property_count: 62
  slug: amex-gbt-hotel-transaction-response
- name: IATA_Code_response
  property_count: 2
  slug: amex-gbt-iata-code-response
- name: JsonPatchRequest
  property_count: 3
  slug: amex-gbt-json-patch-request
- name: User Search Response schema
  property_count: 6
  slug: amex-gbt-list-response
- name: ResolveInfoResponse
  property_count: 2
  slug: amex-gbt-resolve-info-response
- name: SchemaResource
  property_count: 7
  slug: amex-gbt-schema-resource
- name: ScimPatchSchema
  property_count: 3
  slug: amex-gbt-scim-patch-schema
- name: User Search schema
  property_count: 3
  slug: amex-gbt-search-request-schema
- name: SearchRequest
  property_count: 3
  slug: amex-gbt-search-request
- name: SubscriptionEvent
  property_count: 2
  slug: amex-gbt-subscription-event
- name: Train
  property_count: 32
  slug: amex-gbt-train
- name: Train_transaction_response
  property_count: 74
  slug: amex-gbt-train-transaction-response
- name: UserGDPRValidationResponseBean
  property_count: 3
  slug: amex-gbt-user-gdprvalidation-response-bean
- name: User schema
  property_count: 6
  slug: amex-gbt-user-schema
- name: UserSchemaV2
  property_count: 16
  slug: amex-gbt-user-schema-v2
- name: Version
  property_count: 10
  slug: amex-gbt-version
jsonld:
- class_count: 120
  name: Amex Gbt Context
  property_count: 336
  slug: amex-gbt-context
layout: provider
mcp_servers:
- description: ''
  name: American Express Global Business Travel MCP Server
  slug: amex-gbt-mcp-yml
modified: '2026-09-16'
name: American Express Global Business Travel
nav: Providers
network: true
overview: 'American Express Global Business Travel publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Agent Assist Notes API, Approval API, bookings v1 API, and 24 more. Tagged areas include Travel, United States, Corporate Travel, Travel Management, and Business Travel.


  The American Express Global Business Travel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  American Express Global Business Travel''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, support, and 59 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: American Express Global Business Travel API Rules
  rule_count: 47
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 11
  slug: amex-gbt-rules
scopes:
- name: American Express Global Business Travel Scopes
  scope_count: 0
  slug: amex-gbt-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 53.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.44
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 57.6
    discoverability: 80.4
    operational_transparency: 38.1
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
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/amex-gbt/amex-gbt-2026-10-11T093848.png
security:
- kind: authentication
  name: American Express Global Business Travel Authentication
  slug: amex-gbt-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: American Express Global Business Travel Domain Security
  slug: amex-gbt-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: American Express Global Business Travel Vulnerability Disclosure
  slug: amex-gbt-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 6
skills:
- name: approve-deny-cancel-and-delete-egencia-bookings
  slug: amex-gbt-approve-and-service-bookings
- name: authenticate-against-the-egencia-api-platform
  slug: amex-gbt-authenticate
- name: export-booking-transaction-history-from-the-reporting-api
  slug: amex-gbt-export-transactions
- name: provision-travellers-into-egencia-over-scim-2-0
  slug: amex-gbt-provision-travelers-scim
- name: receive-the-egencia-expense-and-booking-spi-push-then-fetch-rece
  slug: amex-gbt-receive-expense-push
- name: locate-travellers-with-the-duty-of-care-api
  slug: amex-gbt-track-travelers-duty-of-care
slug: amex-gbt
tags:
- Travel
- United States
- Corporate Travel
- Travel Management
- Business Travel
- Distribution
- Booking
- Aviation
- Hotels
- Rail
- Car Rental
- Expenses
- Duty of Care
- Reporting
website: https://www.amexglobalbusinesstravel.com/
---
