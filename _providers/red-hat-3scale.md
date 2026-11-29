---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 160
  human_in_the_loop: 4
  name: Red Hat 3scale Agentic Access
  operation_count: 284
  slug: red-hat-3scale-agentic-access
  summary_line: 284 operations · 160 acting · 4 human-in-the-loop
api_count: 19
apis:
- description: 3scale Webhooks allow API providers to receive real-time HTTP callbacks about account, application, user, and plan events within the 3scale platform. Webhooks can be configured to trigger external sys
  name: Red Hat 3scale Webhooks
  slug: webhooks-api
- description: The 3scale Toolbox is a command-line interface for automating 3scale configuration tasks. It wraps the 3scale Admin REST API to support copying APIs between tenants, promoting configurations between s
  name: Red Hat 3scale Toolbox CLI
  slug: toolbox-cli
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Retrieve and update APIcast gateway configuration
  name: Red Hat 3scale Configuration API
  slug: red-hat-3scale-configuration-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Inspect and manage DNS cache state
  name: Red Hat 3scale DNS API
  slug: red-hat-3scale-dns-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Health check and liveness/readiness probes
  name: Red Hat 3scale Health API
  slug: red-hat-3scale-health-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Bootstrap and initialization endpoints
  name: Red Hat 3scale Initialization API
  slug: red-hat-3scale-initialization-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: View payment transactions associated with invoices
  name: Red Hat 3scale Payment Transactions API
  slug: red-hat-3scale-payment-transactions-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: Manage application plans and their features and limits
  name: Red Hat 3scale Plans API
  slug: red-hat-3scale-plans-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: OAuth 2.0 token authorization endpoints
  name: Red Hat 3scale O Auth API
  slug: red-hat-3scale-oauth-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Access Tokens API from Red Hat 3scale — 3 operation(s) for access tokens.
  name: Red Hat 3scale Access Tokens API
  slug: red-hat-3scale-access-tokens-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Account Applications API from Red Hat 3scale — 12 operation(s) for account applications.
  name: Red Hat 3scale Account Applications API
  slug: red-hat-3scale-account-applications-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Account Features API from Red Hat 3scale — 2 operation(s) for account features.
  name: Red Hat 3scale Account Features API
  slug: red-hat-3scale-account-features-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Account Plans API from Red Hat 3scale — 5 operation(s) for account plans.
  name: Red Hat 3scale Account Plans API
  slug: red-hat-3scale-account-plans-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Active Docs API from Red Hat 3scale — 2 operation(s) for active docs.
  name: Red Hat 3scale Active Docs API
  slug: red-hat-3scale-active-docs-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Admin Portal Authentication Providers API from Red Hat 3scale — 2 operation(s) for admin portal authentication providers.
  name: Red Hat 3scale Admin Portal Authentication Providers API
  slug: red-hat-3scale-admin-portal-authentication-providers-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: The API Key and App ID / App Key API from Red Hat 3scale — 3 operation(s) for api key and app id / app key.
  name: Red Hat 3scale API Key and App ID / App Key API
  slug: red-hat-3scale-api-key-and-app-id-app-key-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The APIcast Policies API from Red Hat 3scale — 1 operation(s) for apicast policies.
  name: Red Hat 3scale APIcast Policies API
  slug: red-hat-3scale-apicast-policies-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Application Analytics API from Red Hat 3scale — 1 operation(s) for application analytics.
  name: Red Hat 3scale Application Analytics API
  slug: red-hat-3scale-application-analytics-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Application Plans API from Red Hat 3scale — 12 operation(s) for application plans.
  name: Red Hat 3scale Application Plans API
  slug: red-hat-3scale-application-plans-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Backend Analytics API from Red Hat 3scale — 1 operation(s) for backend analytics.
  name: Red Hat 3scale Backend Analytics API
  slug: red-hat-3scale-backend-analytics-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Backend APIs API from Red Hat 3scale — 8 operation(s) for backend apis.
  name: Red Hat 3scale Backend APIs API
  slug: red-hat-3scale-backend-apis-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Backends API from Red Hat 3scale — 2 operation(s) for backends.
  name: Red Hat 3scale Backends API
  slug: red-hat-3scale-backends-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Developer Portal Authentication Providers API from Red Hat 3scale — 2 operation(s) for developer portal authentication providers.
  name: Red Hat 3scale Developer Portal Authentication Providers API
  slug: red-hat-3scale-developer-portal-authentication-providers-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Fields Definitions API from Red Hat 3scale — 2 operation(s) for fields definitions.
  name: Red Hat 3scale Fields Definitions API
  slug: red-hat-3scale-fields-definitions-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Files API from Red Hat 3scale — 2 operation(s) for files.
  name: Red Hat 3scale Files API
  slug: red-hat-3scale-files-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Gateway API from Red Hat 3scale — 10 operation(s) for gateway.
  name: Red Hat 3scale Gateway API
  slug: red-hat-3scale-gateway-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Invoice Line Items API from Red Hat 3scale — 2 operation(s) for invoice line items.
  name: Red Hat 3scale Invoice Line Items API
  slug: red-hat-3scale-invoice-line-items-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Invoices by Account API from Red Hat 3scale — 2 operation(s) for invoices by account.
  name: Red Hat 3scale Invoices by Account API
  slug: red-hat-3scale-invoices-by-account-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Notification Preferences API from Red Hat 3scale — 1 operation(s) for notification preferences.
  name: Red Hat 3scale Notification Preferences API
  slug: red-hat-3scale-notification-preferences-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Object Deletion Status API from Red Hat 3scale — 1 operation(s) for object deletion status.
  name: Red Hat 3scale Object Deletion Status API
  slug: red-hat-3scale-object-deletion-status-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Policies API from Red Hat 3scale — 2 operation(s) for policies.
  name: Red Hat 3scale Policies API
  slug: red-hat-3scale-policies-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Provider Account API from Red Hat 3scale — 1 operation(s) for provider account.
  name: Red Hat 3scale Provider Account API
  slug: red-hat-3scale-provider-account-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Provider Users API from Red Hat 3scale — 8 operation(s) for provider users.
  name: Red Hat 3scale Provider Users API
  slug: red-hat-3scale-provider-users-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Proxy Configs for Provider API from Red Hat 3scale — 1 operation(s) for proxy configs for provider.
  name: Red Hat 3scale Proxy Configs for Provider API
  slug: red-hat-3scale-proxy-configs-for-provider-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Sections API from Red Hat 3scale — 2 operation(s) for sections.
  name: Red Hat 3scale Sections API
  slug: red-hat-3scale-sections-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Analytics API from Red Hat 3scale — 2 operation(s) for service analytics.
  name: Red Hat 3scale Service Analytics API
  slug: red-hat-3scale-service-analytics-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Applications API from Red Hat 3scale — 2 operation(s) for service applications.
  name: Red Hat 3scale Service Applications API
  slug: red-hat-3scale-service-applications-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Features API from Red Hat 3scale — 2 operation(s) for service features.
  name: Red Hat 3scale Service Features API
  slug: red-hat-3scale-service-features-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Plans API from Red Hat 3scale — 6 operation(s) for service plans.
  name: Red Hat 3scale Service Plans API
  slug: red-hat-3scale-service-plans-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Subscriptions API from Red Hat 3scale — 4 operation(s) for service subscriptions.
  name: Red Hat 3scale Service Subscriptions API
  slug: red-hat-3scale-service-subscriptions-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Settings API from Red Hat 3scale — 1 operation(s) for settings.
  name: Red Hat 3scale Settings API
  slug: red-hat-3scale-settings-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Templates API from Red Hat 3scale — 3 operation(s) for templates.
  name: Red Hat 3scale Templates API
  slug: red-hat-3scale-templates-api
- baseURL: https://master.3scale.net
  baseurl_source: declared
  description: The Tenant Billing API from Red Hat 3scale — 2 operation(s) for tenant billing.
  name: Red Hat 3scale Tenant Billing API
  slug: red-hat-3scale-tenant-billing-api
- baseURL: https://master.3scale.net
  baseurl_source: declared
  description: The Tenants API from Red Hat 3scale — 2 operation(s) for tenants.
  name: Red Hat 3scale Tenants API
  slug: red-hat-3scale-tenants-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Users API from Red Hat 3scale — 7 operation(s) for users.
  name: Red Hat 3scale Users API
  slug: red-hat-3scale-users-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Webhooks API from Red Hat 3scale — 2 operation(s) for webhooks.
  name: Red Hat 3scale Webhooks API
  slug: red-hat-3scale-webhooks-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Manage developer accounts in the 3scale developer portal
  name: Red Hat 3scale Accounts API
  slug: red-hat-3scale-accounts-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Manage applications and their API keys and credentials
  name: Red Hat 3scale Applications API
  slug: red-hat-3scale-applications-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Manage billing invoices for developer accounts
  name: Red Hat 3scale Invoices API
  slug: red-hat-3scale-invoices-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Manage API services and their settings
  name: Red Hat 3scale Services API
  slug: red-hat-3scale-services-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Authorize API calls and check access permissions
  name: Red Hat 3scale Authorization API
  slug: red-hat-3scale-authorization-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Report API usage back to 3scale for analytics and rate limiting
  name: Red Hat 3scale Reporting API
  slug: red-hat-3scale-reporting-api
artifact_total: 161
asyncapis:
- description: ''
  name: Red Hat 3Scale Webhooks
  slug: red-hat-3scale-webhooks
collections:
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts API
  slug: postman-red-hat-3scale-accounts-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Applications API
  slug: postman-red-hat-3scale-applications-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Authorization API
  slug: postman-red-hat-3scale-authorization-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Configuration API
  slug: postman-red-hat-3scale-configuration-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts DNS API
  slug: postman-red-hat-3scale-dns-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Health API
  slug: postman-red-hat-3scale-health-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Initialization API
  slug: postman-red-hat-3scale-initialization-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Invoices API
  slug: postman-red-hat-3scale-invoices-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts OAuth API
  slug: postman-red-hat-3scale-oauth-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Payment Transactions API
  slug: postman-red-hat-3scale-payment-transactions-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Plans API
  slug: postman-red-hat-3scale-plans-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Reporting API
  slug: postman-red-hat-3scale-reporting-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Services API
  slug: postman-red-hat-3scale-services-api
- collection_type: open
  name: Red Hat 3scale Account Management API
  slug: open-red-hat-3scale-account-management
- collection_type: open
  name: Red Hat 3scale Account Management Accounts API
  slug: open-red-hat-3scale-accounts-api
- collection_type: open
  name: Red Hat 3scale Analytics API
  slug: open-red-hat-3scale-analytics
- collection_type: open
  name: Red Hat 3scale APIcast Management API
  slug: open-red-hat-3scale-apicast-management
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Applications API
  slug: open-red-hat-3scale-applications-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Authorization API
  slug: open-red-hat-3scale-authorization-api
- collection_type: open
  name: Red Hat 3scale Billing API
  slug: open-red-hat-3scale-billing
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Configuration API
  slug: open-red-hat-3scale-configuration-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts DNS API
  slug: open-red-hat-3scale-dns-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Health API
  slug: open-red-hat-3scale-health-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Initialization API
  slug: open-red-hat-3scale-initialization-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Invoices API
  slug: open-red-hat-3scale-invoices-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts OAuth API
  slug: open-red-hat-3scale-oauth-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Payment Transactions API
  slug: open-red-hat-3scale-payment-transactions-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Plans API
  slug: open-red-hat-3scale-plans-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Reporting API
  slug: open-red-hat-3scale-reporting-api
- collection_type: open
  name: Red Hat 3scale Service Management API
  slug: open-red-hat-3scale-service-management
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Services API
  slug: open-red-hat-3scale-services-api
common:
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/rules/red-hat-3scale-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-3scale-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/rules/red-hat-3scale-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-3scale-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/json-ld/red-hat-3scale-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-3scale-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/asyncapi/red-hat-3scale-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/red-hat-3scale-webhooks.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/data-model/red-hat-3scale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/red-hat-3scale-data-model.yml
- group: build
  href: https://artifacts.apis.io/red-hat-3scale/cli/red-hat-3scale-cli.yml
  title: ''
  type: CLI
  url: cli/red-hat-3scale-cli.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/conventions/red-hat-3scale-conventions.yml
  title: ''
  type: Conventions
  url: conventions/red-hat-3scale-conventions.yml
- group: operate
  href: https://artifacts.apis.io/red-hat-3scale/lifecycle/red-hat-3scale-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/red-hat-3scale-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/lifecycle/red-hat-3scale-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/red-hat-3scale-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/errors/red-hat-3scale-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/red-hat-3scale-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/conformance/red-hat-3scale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/red-hat-3scale-conformance.yml
- group: agent
  href: https://artifacts.apis.io/red-hat-3scale/llms/red-hat-3scale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-hat-3scale-llms.txt
- group: auth
  href: https://artifacts.apis.io/red-hat-3scale/well-known/red-hat-3scale-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/red-hat-3scale-security.txt
- group: agent
  href: https://artifacts.apis.io/red-hat-3scale/well-known/red-hat-3scale-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-hat-3scale-well-known.yml
- group: other
  href: https://artifacts.apis.io/red-hat-3scale/hosts/red-hat-3scale-hosts.yml
  title: ''
  type: Hosts
  url: hosts/red-hat-3scale-hosts.yml
- group: build
  href: https://artifacts.apis.io/red-hat-3scale/integrations/red-hat-3scale-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/red-hat-3scale-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/red-hat-3scale/vendors/red-hat-3scale-vendors.yml
  title: ''
  type: Vendors
  url: vendors/red-hat-3scale-vendors.yml
- group: build
  href: https://artifacts.apis.io/red-hat-3scale/packages/red-hat-3scale-packages.yml
  title: ''
  type: SDKs
  url: packages/red-hat-3scale-packages.yml
- group: build
  href: https://artifacts.apis.io/red-hat-3scale/packages/red-hat-3scale-packages.yml
  title: ''
  type: Packages
  url: packages/red-hat-3scale-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://access.redhat.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redhat.com/zh-cn/technologies/management/ansible/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.redhat.com/en/about/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://access.redhat.com/management
- group: commercial
  href: https://artifacts.apis.io/red-hat-3scale/plans/red-hat-3scale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/red-hat-3scale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/red-hat-3scale/rate-limits/red-hat-3scale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/red-hat-3scale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat-3scale/finops/red-hat-3scale-finops.yml
  title: ''
  type: FinOps
  url: finops/red-hat-3scale-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://developers.redhat.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://developers.redhat.com/blog/feed
- group: other
  href: https://artifacts.apis.io/red-hat-3scale/capabilities/red-hat-3scale-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/red-hat-3scale-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/3scale/APIcast/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/3scale/APIcast/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/3scale/APIcast/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/3scale/APIcast/blob/master/LICENSE
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.redhat.com/en/trust
- group: auth
  title: ''
  type: Compliance
  url: https://access.redhat.com/compliance/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/red-hat-3scale/overview
- group: agent
  href: https://artifacts.apis.io/red-hat-3scale/agentic-access/red-hat-3scale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red-hat-3scale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-3scale/security/red-hat-3scale-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/red-hat-3scale-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-3scale/security/red-hat-3scale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-hat-3scale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-3scale/authentication/red-hat-3scale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/red-hat-3scale-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/3scale
- group: company
  title: ''
  type: Website
  url: https://www.redhat.com/en/technologies/jboss-middleware/3scale
- group: docs
  title: ''
  type: Documentation
  url: https://access.redhat.com/documentation/en-us/red_hat_3scale_api_management
- group: start
  title: ''
  type: GettingStarted
  url: https://access.redhat.com/documentation/en-us/red_hat_3scale_api_management/2.14/html/getting_started/index
- group: start
  title: ''
  type: Portal
  url: https://access.redhat.com/products/red-hat-3scale-api-management
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/3scale
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/3scale/APIcast
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/3scale/porta
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/3scale/3scale_toolbox
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redhat.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://access.redhat.com/documentation/en-us/red_hat_3scale_api_management/2.14/html/release_notes/index
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-service-management-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-service-management-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-account-management-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-account-management-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-analytics-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-analytics-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-billing-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-billing-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-apicast-management-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-apicast-management-openapi.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/json-ld/red-hat-3scale-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/red-hat-3scale-context.jsonld
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/json-schema/red-hat-3scale-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-3scale-account-schema.json
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/json-schema/red-hat-3scale-application-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-3scale-application-schema.json
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/json-structure/red-hat-3scale-account-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/red-hat-3scale-account-structure.json
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/rules/red-hat-3scale-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/red-hat-3scale-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/vocabulary/red-hat-3scale-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red-hat-3scale-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat-3scale/terms/red-hat-3scale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/red-hat-3scale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/red-hat-3scale/compliance/red-hat-3scale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/red-hat-3scale-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat-3scale/data-license/red-hat-3scale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/red-hat-3scale-data-license.yml
created: '2026-03-16'
description: Red Hat 3scale API Management is an enterprise-grade API management platform that enables organizations to share, secure, distribute, control, and monetize APIs across internal and external teams. It provides a developer portal, analytics, access control, policy enforcement, and billing for REST, SOAP, GraphQL, and other API types. 3scale runs on-premises via OpenShift or as a hosted managed service, and is fully Kubernetes-native.
examples:
- key_count: 2
  name: Red Hat 3scale Authorize Transaction Example
  slug: red-hat-3scale-authorize-transaction-example
- key_count: 2
  name: Red Hat 3scale Create Account Example
  slug: red-hat-3scale-create-account-example
- key_count: 2
  name: Red Hat 3scale List Applications Example
  slug: red-hat-3scale-list-applications-example
finops:
- has_sources: true
  method: generated
  name: Red Hat 3scale Finops
  primary_unit: ''
  service_category: API Management
  slug: red-hat-3scale-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/red-hat-3scale.png
json_schemas:
- name: AccountList
  property_count: 1
  slug: red-hat-3scale-account-list
- name: Red Hat 3scale Account
  property_count: 6
  slug: red-hat-3scale-account
- name: AccountUpdateRequest
  property_count: 4
  slug: red-hat-3scale-account-update-request
- name: AccountList
  property_count: 1
  slug: red-hat-3scale-accountlist
- name: ApplicationCreateRequest
  property_count: 10
  slug: red-hat-3scale-application-create-request
- name: ApplicationList
  property_count: 1
  slug: red-hat-3scale-application-list
- name: ApplicationPlanList
  property_count: 1
  slug: red-hat-3scale-application-plan-list
- name: Red Hat 3scale Application
  property_count: 9
  slug: red-hat-3scale-application
- name: ApplicationUpdateRequest
  property_count: 7
  slug: red-hat-3scale-application-update-request
- name: ApplicationList
  property_count: 1
  slug: red-hat-3scale-applicationlist
- name: ApplicationPlan
  property_count: 7
  slug: red-hat-3scale-applicationplan
- name: ApplicationPlanList
  property_count: 1
  slug: red-hat-3scale-applicationplanlist
- name: AuthorizeResponse
  property_count: 3
  slug: red-hat-3scale-authorize-response
- name: AuthorizeErrorResponse
  property_count: 3
  slug: red-hat-3scale-authorizeerrorresponse
- name: AuthorizeResponse
  property_count: 3
  slug: red-hat-3scale-authorizeresponse
- name: BootResponse
  property_count: 2
  slug: red-hat-3scale-boot-response
- name: BootResponse
  property_count: 2
  slug: red-hat-3scale-bootresponse
- name: CreateAccountRequest
  property_count: 4
  slug: red-hat-3scale-create-account-request
- name: CreateApplicationRequest
  property_count: 3
  slug: red-hat-3scale-create-application-request
- name: CreateAccountRequest
  property_count: 4
  slug: red-hat-3scale-createaccountrequest
- name: CreateApplicationRequest
  property_count: 3
  slug: red-hat-3scale-createapplicationrequest
- name: DnsCacheResponse
  property_count: 1
  slug: red-hat-3scale-dns-cache-response
- name: DnsCacheResponse
  property_count: 1
  slug: red-hat-3scale-dnscacheresponse
- name: GatewayConfig
  property_count: 1
  slug: red-hat-3scale-gateway-config
- name: GatewayConfig
  property_count: 1
  slug: red-hat-3scale-gatewayconfig
- name: InvoiceList
  property_count: 1
  slug: red-hat-3scale-invoice-list
- name: Invoice
  property_count: 11
  slug: red-hat-3scale-invoice
- name: InvoiceLineItem
  property_count: 5
  slug: red-hat-3scale-invoicelineitem
- name: InvoiceList
  property_count: 1
  slug: red-hat-3scale-invoicelist
- name: LivenessStatus
  property_count: 1
  slug: red-hat-3scale-liveness-status
- name: LivenessStatus
  property_count: 1
  slug: red-hat-3scale-livenessstatus
- name: OAuthAuthorizeResponse
  property_count: 2
  slug: red-hat-3scale-oauth-authorize-response
- name: OAuthAuthorizeResponse
  property_count: 2
  slug: red-hat-3scale-oauthauthorizeresponse
- name: PaymentTransactionList
  property_count: 1
  slug: red-hat-3scale-payment-transaction-list
- name: PaymentTransaction
  property_count: 8
  slug: red-hat-3scale-paymenttransaction
- name: PaymentTransactionList
  property_count: 1
  slug: red-hat-3scale-paymenttransactionlist
- name: ReadinessStatus
  property_count: 2
  slug: red-hat-3scale-readiness-status
- name: ReadinessStatus
  property_count: 2
  slug: red-hat-3scale-readinessstatus
- name: ReportRequest
  property_count: 3
  slug: red-hat-3scale-report-request
- name: ReportRequest
  property_count: 3
  slug: red-hat-3scale-reportrequest
- name: ServiceCreateRequest
  property_count: 6
  slug: red-hat-3scale-service-create-request
- name: ServiceList
  property_count: 1
  slug: red-hat-3scale-service-list
- name: Service
  property_count: 6
  slug: red-hat-3scale-service
- name: ServiceUpdateRequest
  property_count: 6
  slug: red-hat-3scale-service-update-request
- name: ServiceList
  property_count: 1
  slug: red-hat-3scale-servicelist
- name: SignupExpressRequest
  property_count: 8
  slug: red-hat-3scale-signup-express-request
- name: StatusInfo
  property_count: 2
  slug: red-hat-3scale-status-info
- name: StatusInfo
  property_count: 2
  slug: red-hat-3scale-statusinfo
- name: TenantCreateRequest
  property_count: 5
  slug: red-hat-3scale-tenant-create-request
- name: TenantUpdateRequest
  property_count: 6
  slug: red-hat-3scale-tenant-update-request
- name: TopApplicationsList
  property_count: 1
  slug: red-hat-3scale-top-applications-list
- name: TopApplication
  property_count: 2
  slug: red-hat-3scale-topapplication
- name: TopApplicationsList
  property_count: 1
  slug: red-hat-3scale-topapplicationslist
- name: Transactions
  property_count: 0
  slug: red-hat-3scale-transactions
- name: TriggerBillingRequest
  property_count: 2
  slug: red-hat-3scale-trigger-billing-request
- name: UpdateAccountRequest
  property_count: 2
  slug: red-hat-3scale-update-account-request
- name: UpdateApplicationRequest
  property_count: 3
  slug: red-hat-3scale-update-application-request
- name: UpdateAccountRequest
  property_count: 2
  slug: red-hat-3scale-updateaccountrequest
- name: UpdateApplicationRequest
  property_count: 3
  slug: red-hat-3scale-updateapplicationrequest
- name: UsageStats
  property_count: 6
  slug: red-hat-3scale-usage-stats
- name: UsageReport
  property_count: 6
  slug: red-hat-3scale-usagereport
- name: UsageStats
  property_count: 6
  slug: red-hat-3scale-usagestats
json_structures:
- name: Red Hat 3scale Account Structure
  property_count: 0
  slug: red-hat-3scale-account-structure
- name: Red Hat 3scale Structure
  property_count: 0
  slug: red-hat-3scale-structure
jsonld:
- class_count: 3
  name: Red Hat 3Scale Context
  property_count: 20
  slug: red-hat-3scale-context
layout: provider
modified: '2026-11-25'
name: Red Hat 3scale
nav: Providers
network: true
overview: 'Red Hat 3scale publishes 19 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Configuration API, DNS API, Health API, and 49 more. Tagged areas include API Gateway, API Management, Developer Portal, Developer Tools, and Enterprise.


  The Red Hat 3scale catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Red Hat 3scale''s developer surface includes CLI, pricing, engineering blog, authentication, documentation, getting-started guide, developer portal, and 61 more developer resources.'
plans:
- name: Red Hat 3scale Plans Pricing
  plan_count: 2
  slug: red-hat-3scale-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Red Hat 3scale Rate Limits
  slug: red-hat-3scale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Red Hat 3scale — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: red-hat-3scale-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Red Hat 3scale API Rules
  rule_count: 12
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 7
  slug: red-hat-3scale-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: base
      contribution: -0.79
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.43
  coverage:
    artifact_dirs: 44
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.2
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 70.2
    discoverability: 83.9
    operational_transparency: 47.6
  open_source:
    applies: true
    score: 50.0
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 84.8
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/red-hat-3scale/red-hat-3scale-2026-06-20T192716.png
security:
- kind: authentication
  name: Red Hat 3scale Authentication
  slug: red-hat-3scale-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Red Hat 3scale Domain Security
  slug: red-hat-3scale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Red Hat 3scale Vulnerability Disclosure
  slug: red-hat-3scale-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: red-hat-3scale
tags:
- API Gateway
- API Management
- Developer Portal
- Developer Tools
- Enterprise
- Red Hat
website: https://www.redhat.com/en/technologies/jboss-middleware/3scale
---
