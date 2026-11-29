---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 408
  human_in_the_loop: 13
  name: The Co-operative Bank Agentic Access
  operation_count: 776
  slug: co-operative-bank-agentic-access
  summary_line: 776 operations · 408 acting · 13 human-in-the-loop
api_count: 1
apis:
- description: 'OBIE Read/Write Account & Transaction Information (AISP) API for The Co-operative Bank and smile brands — account-access consents, accounts, balances, transactions, direct debits, standing orders and '
  name: The Co-operative Bank Account Information API (AIS)
  slug: account-information-api
- description: 'OBIE Read/Write Payment Initiation (PISP) API for The Co-operative Bank and smile brands — domestic payments, domestic scheduled payments and domestic standing orders, with their associated consents. '
  name: The Co-operative Bank Payment Initiation API (PIS)
  slug: payment-initiation-api
- description: OBIE Read/Write Confirmation of Funds (CBPII / Card-Based Payment Instrument) API — funds-confirmation consent and funds-confirmation checks for The Co-operative Bank and smile brands. FAPI-secured (O
  name: The Co-operative Bank Confirmation of Funds API (CBPII)
  slug: confirmation-of-funds-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Streaming a11y-fix agent proxy
  name: The Co-operative Bank Accessibility Agent API
  slug: co-operative-bank-accessibility-agent-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Endpoints that perform operations related to validating accessibility in content.
  name: The Co-operative Bank Accessibility Checker API
  slug: co-operative-bank-accessibility-checker-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: System administration and management tools
  name: The Co-operative Bank Administration API
  slug: co-operative-bank-administration-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: AI-powered content generation and analysis endpoints
  name: The Co-operative Bank AI API
  slug: co-operative-bank-ai-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: System announcements and notifications
  name: The Co-operative Bank Announcements API
  slug: co-operative-bank-announcements-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: API token management and authentication
  name: The Co-operative Bank API Token API
  slug: co-operative-bank-api-token-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Third-party application integration and configuration
  name: The Co-operative Bank Apps API
  slug: co-operative-bank-apps-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Authentication API from The Co-operative Bank — 6 operation(s) for authentication.
  name: The Co-operative Bank Authentication API
  slug: co-operative-bank-authentication-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: File and folder browser tree operations
  name: The Co-operative Bank Browser Tree API
  slug: co-operative-bank-browser-tree-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Creating several assets in one background run
  name: The Co-operative Bank Bulk Upload API
  slug: co-operative-bank-bulk-upload-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content bundle management and deployment
  name: The Co-operative Bank Bundle API
  slug: co-operative-bank-bundle-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Cache provider management and operations
  name: The Co-operative Bank Cache Management API
  slug: co-operative-bank-cache-management-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content categorization and taxonomy
  name: The Co-operative Bank Categories API
  slug: co-operative-bank-categories-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Cluster nodes and distributed system management
  name: The Co-operative Bank Cluster Management API
  slug: co-operative-bank-cluster-management-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Endpoints for managing Container objects and their content
  name: The Co-operative Bank Containers API
  slug: co-operative-bank-containers-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Proxy endpoints that forward analytics requests to the dot-ca-event-manager service.
  name: The Co-operative Bank Content Analytics API
  slug: co-operative-bank-content-analytics-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Endpoints for managing content and contentlets - the core data objects in dotCMS
  name: The Co-operative Bank Content API
  slug: co-operative-bank-content-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content retrieval and manipulation endpoints
  name: The Co-operative Bank Content Delivery API
  slug: co-operative-bank-content-delivery-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Content Import API from The Co-operative Bank — 11 operation(s) for content import.
  name: The Co-operative Bank Content Import API
  slug: co-operative-bank-content-import-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content reporting and analytics
  name: The Co-operative Bank Content Report API
  slug: co-operative-bank-content-report-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content type definitions and schema management
  name: The Co-operative Bank Content Type API
  slug: co-operative-bank-content-type-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content type field definitions and configuration
  name: The Co-operative Bank Content Type Field API
  slug: co-operative-bank-content-type-field-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Data integrity checking and conflict resolution
  name: The Co-operative Bank Data Integrity API
  slug: co-operative-bank-data-integrity-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: 'OAuth/OIDC and SAML authentication: per-site configuration (SYSTEM_HOST is the global default) and headless OIDC token exchange'
  name: The Co-operative Bank Dot Auth API
  slug: co-operative-bank-dotauth-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Backend Elasticsearch search endpoints for portlet context
  name: The Co-operative Bank Elasticsearch Content Search API
  slug: co-operative-bank-elasticsearch-content-search-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Publishing environment management and configuration
  name: The Co-operative Bank Environment API
  slug: co-operative-bank-environment-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Experiment API from The Co-operative Bank — 15 operation(s) for experiment.
  name: The Co-operative Bank Experiment API
  slug: co-operative-bank-experiment-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: File asset management and download operations
  name: The Co-operative Bank File Assets API
  slug: co-operative-bank-file-assets-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Endpoints for managing folder structure and organization
  name: The Co-operative Bank Folders API
  slug: co-operative-bank-folders-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Form management and processing
  name: The Co-operative Bank Forms API
  slug: co-operative-bank-forms-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Returns the content types valid for a page based on the container/types on the layout
  name: The Co-operative Bank Get Pages Content Types API
  slug: co-operative-bank-getpagescontenttypes-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Health management and monitoring endpoints for administrative dashboards
  name: The Co-operative Bank Health API
  slug: co-operative-bank-health-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Language management and localization
  name: The Co-operative Bank Internationalization API
  slug: co-operative-bank-internationalization-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: JavaScript execution and server-side scripting
  name: The Co-operative Bank JavaScript API
  slug: co-operative-bank-javascript-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Endpoints for managing background jobs and job queues
  name: The Co-operative Bank Job Queue API
  slug: co-operative-bank-job-queue-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Language configuration and management
  name: The Co-operative Bank Language API
  slug: co-operative-bank-language-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Layout API from The Co-operative Bank — 1 operation(s) for layout.
  name: The Co-operative Bank Layout API
  slug: co-operative-bank-layout-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: License management and validation
  name: The Co-operative Bank License API
  slug: co-operative-bank-license-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: System maintenance and administration operations
  name: The Co-operative Bank Maintenance API
  slug: co-operative-bank-maintenance-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Site navigation tree endpoints
  name: The Co-operative Bank Navigation API
  slug: co-operative-bank-navigation-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: User notifications and alerts management
  name: The Co-operative Bank Notifications API
  slug: co-operative-bank-notifications-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: OSGi plugin management and dynamic deployment
  name: The Co-operative Bank OSGi Plugins API
  slug: co-operative-bank-osgi-plugins-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Page rendering, layout management, and content operations
  name: The Co-operative Bank Page API
  slug: co-operative-bank-page-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Permission management and access control
  name: The Co-operative Bank Permissions API
  slug: co-operative-bank-permissions-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content personalization and persona management
  name: The Co-operative Bank Personalization API
  slug: co-operative-bank-personalization-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content persona management and targeting
  name: The Co-operative Bank Personas API
  slug: co-operative-bank-personas-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Portlet management and administration
  name: The Co-operative Bank Portlets API
  slug: co-operative-bank-portlets-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Push publishing job management endpoints
  name: The Co-operative Bank Publishing API
  slug: co-operative-bank-publishing-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content relationship management
  name: The Co-operative Bank Relationships API
  slug: co-operative-bank-relationships-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: User role and permission management
  name: The Co-operative Bank Roles API
  slug: co-operative-bank-roles-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Business rules and conditional logic management
  name: The Co-operative Bank Rules Engine API
  slug: co-operative-bank-rules-engine-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: SAML SSO authentication and integration
  name: The Co-operative Bank SAML Authentication API
  slug: co-operative-bank-saml-authentication-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Elasticsearch index management and operations
  name: The Co-operative Bank Search Index API
  slug: co-operative-bank-search-index-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Site management, lifecycle, and configuration endpoints
  name: The Co-operative Bank Site API
  slug: co-operative-bank-site-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: System-level operations and Redis management
  name: The Co-operative Bank System API
  slug: co-operative-bank-system-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: System configuration and company settings
  name: The Co-operative Bank System Configuration API
  slug: co-operative-bank-system-configuration-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: System logging configuration and management
  name: The Co-operative Bank System Logging API
  slug: co-operative-bank-system-logging-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: System monitoring and health checks
  name: The Co-operative Bank System Monitoring API
  slug: co-operative-bank-system-monitoring-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Storage providers and data replication management
  name: The Co-operative Bank System Storage API
  slug: co-operative-bank-system-storage-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Legacy tag management endpoints (deprecated - use v2 TagResource instead)
  name: The Co-operative Bank Tag (v1) API
  slug: co-operative-bank-tag-v1-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Content tagging and labeling
  name: The Co-operative Bank Tags API
  slug: co-operative-bank-tags-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Server log file monitoring and real-time viewing
  name: The Co-operative Bank Tail Log API
  slug: co-operative-bank-taillog-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Template CRUD, publish, archive, and layout management endpoints
  name: The Co-operative Bank Template API
  slug: co-operative-bank-template-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Template design and management
  name: The Co-operative Bank Templates API
  slug: co-operative-bank-templates-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Temporary file upload and management for content creation
  name: The Co-operative Bank Temporary Files API
  slug: co-operative-bank-temporary-files-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The TestResource API from The Co-operative Bank — 2 operation(s) for testresource.
  name: The Co-operative Bank Test Resource API
  slug: co-operative-bank-testresource-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Theme browsing and management
  name: The Co-operative Bank Theme API
  slug: co-operative-bank-theme-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Provides business intelligence metrics for dashboard usage
  name: The Co-operative Bank Usage API
  slug: co-operative-bank-usage-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: User account management and administration
  name: The Co-operative Bank Users API
  slug: co-operative-bank-users-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Endpoints for managing content variants
  name: The Co-operative Bank Variants API
  slug: co-operative-bank-variants-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Web asset management and operations
  name: The Co-operative Bank Web Assets API
  slug: co-operative-bank-web-assets-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Widget development and rendering
  name: The Co-operative Bank Widgets API
  slug: co-operative-bank-widgets-api
- baseURL: https://openbanking-retail.apis.co-operativebank.co.uk/apis/retail/open-banking/v3.1/aisp
  baseurl_source: declared
  description: Endpoints that perform operations related to workflows.
  name: The Co-operative Bank Workflow API
  slug: co-operative-bank-workflow-api
artifact_total: 83
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-open-data-api-standard-swagger
common:
- group: other
  href: https://artifacts.apis.io/co-operative-bank/capabilities/co-operative-bank-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/co-operative-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/co-operative-bank/security/co-operative-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/co-operative-bank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/co-operative-bank/security/co-operative-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/co-operative-bank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/co-operative-bank/agentic-access/co-operative-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/co-operative-bank-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.co-operativebank.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.developer.co-operativebank.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.developer.co-operativebank.co.uk/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.developer.co-operativebank.co.uk/get-started/
- group: auth
  title: ''
  type: Authentication
  url: https://www.developer.co-operativebank.co.uk/apis/general-specifications/
- group: start
  title: ''
  type: Sandbox
  url: https://www.developer.co-operativebank.co.uk/help-and-support/sandbox-environment/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.developer.co-operativebank.co.uk/help-and-support/service-status/
- group: operate
  title: ''
  type: Support
  url: https://www.developer.co-operativebank.co.uk/help-and-support/frequently-asked-questions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.developer.co-operativebank.co.uk/help-and-support/privacy-cookie-policies/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-co-operative-bank
- group: start
  title: ''
  type: SignUp
  url: https://www.developer.co-operativebank.co.uk/get-started/
- group: auth
  href: https://artifacts.apis.io/co-operative-bank/authentication/co-operative-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/co-operative-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/co-operative-bank/scopes/co-operative-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/co-operative-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/co-operative-bank/conventions/co-operative-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/co-operative-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/co-operative-bank/conventions/co-operative-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/co-operative-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/co-operative-bank/errors/co-operative-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/co-operative-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/co-operative-bank/lifecycle/co-operative-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/co-operative-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/co-operative-bank/conformance/co-operative-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/co-operative-bank-conformance.yml
- group: start
  href: https://artifacts.apis.io/co-operative-bank/sandbox/co-operative-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/co-operative-bank-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/co-operative-bank/well-known/co-operative-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/co-operative-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/co-operative-bank/well-known/co-operative-bank-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/co-operative-bank-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.co-operativebank.co.uk/help-and-support/fraud-and-security/responsible-security-disclosure/
- group: agent
  href: https://artifacts.apis.io/co-operative-bank/llms/co-operative-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/co-operative-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/co-operative-bank/overlays/co-operative-bank-open-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/co-operative-bank-open-data-overlay.yaml
created: '2026-07-23'
description: The Co-operative Bank plc is a UK high-street retail and commercial bank, headquartered in Manchester and long known for its customer-led ethical banking policy. Following its 2013-2017 recapitalisation it was owned by institutional bondholders, and in January 2025 it completed its acquisition by Coventry Building Society, becoming part of the member-owned Coventry Building Society Group; it also operates the online-only "smile" brand. Authorised by the PRA and regulated by the FCA and PRA, it is an FCA-authorised ASPSP under PSD2 and the UK Open Banking regime. While it is not one of the nine CMA-mandated banks (CMA9), it implements the Open Banking Implementation Entity (OBIE) Read/Write API Standard (v3.1) and publishes a public developer portal at developer.co-operativebank.co.uk exposing Account Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (CBPII) APIs for both the Co-operative Bank and smile brands, secured with FAPI-grade OAuth2/OIDC, mutual-TLS
  client authentication using Open Banking directory certificates, and PSD2 strong customer authentication, with a manual TPP onboarding process and a sandbox for testing before production.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: The Co-operative Bank
nav: Providers
network: true
overview: 'The Co-operative Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 76 APIs, including Accessibility Agent API, Accessibility Checker API, Administration API, and 73 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The The Co-operative Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  The Co-operative Bank''s developer surface includes documentation, getting-started guide, authentication, sandbox, support, signup flow, and 22 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: The Co-operative Bank API Rules
  rule_count: 43
  severity_counts:
    error: 23
    hint: 0
    info: 2
    warn: 18
  slug: co-operative-bank-rules
scopes:
- name: The Co-operative Bank Scopes
  scope_count: 6
  slug: co-operative-bank-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.8
      facet: regulatory
      mean: 20.4
      score: 45.7
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 42.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 31.8
    contract_quality: 46.5
    developer_ergonomics: 61.9
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 91.3
      total: 80
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 45.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/co-operative-bank/co-operative-bank-2026-07-25T205806.png
security:
- kind: authentication
  name: The Co-operative Bank Authentication
  slug: co-operative-bank-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: The Co-operative Bank Domain Security
  slug: co-operative-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: The Co-operative Bank Vulnerability Disclosure
  slug: co-operative-bank-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: co-operative-bank
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- Confirmation of Funds
- Fintech
website: https://www.co-operativebank.co.uk/
---
