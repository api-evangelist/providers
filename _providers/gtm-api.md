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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 173
  human_in_the_loop: 7
  name: GTM API Agentic Access
  operation_count: 266
  slug: gtm-api-agentic-access
  summary_line: 266 operations · 173 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: Orchestration service API.
  name: Orchestration
  slug: orchestration
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/account_shares`, served on MCP mount `id.access`.
  name: GTM API Account Shares API
  slug: gtm-api-account-shares-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/antidetect_browser_logs`, served on MCP mount `linkedin.browsers`.
  name: GTM API Antidetect Browser Logs API
  slug: gtm-api-antidetect-browser-logs-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/antidetect_browser_proxies`, served on MCP mount `linkedin.browsers`.
  name: GTM API Antidetect Browser Proxies API
  slug: gtm-api-antidetect-browser-proxies-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/antidetect_browsers`, served on MCP mount `linkedin.browsers`.
  name: GTM API Antidetect Browsers API
  slug: gtm-api-antidetect-browsers-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/api_keys`, served on MCP mount `id.access`.
  name: GTM API API Keys API
  slug: gtm-api-api-keys-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/api_requests`, served on MCP mount `id.platform`.
  name: GTM API API Requests API
  slug: gtm-api-api-requests-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/billing_payment_methods`, served on MCP mount `id.billing`.
  name: GTM API Billing Payment Methods API
  slug: gtm-api-billing-payment-methods-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/billing_products`, served on MCP mount `id.billing`.
  name: GTM API Billing Products API
  slug: gtm-api-billing-products-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/billing_subscriptions`, served on MCP mount `id.billing`.
  name: GTM API Billing Subscriptions API
  slug: gtm-api-billing-subscriptions-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/billing_transactions`, served on MCP mount `id.billing`.
  name: GTM API Billing Transactions API
  slug: gtm-api-billing-transactions-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/cloud_browser_sessions`, served on MCP mount `linkedin.browsers`.
  name: GTM API Cloud Browser Sessions API
  slug: gtm-api-cloud-browser-sessions-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/cloud_browsers`, served on MCP mount `linkedin.browsers`.
  name: GTM API Cloud Browsers API
  slug: gtm-api-cloud-browsers-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/data_requests`, served on MCP mount `linkedin.data`.
  name: GTM API Data Requests API
  slug: gtm-api-data-requests-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_activity_log`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Activity Log API
  slug: gtm-api-linkedin-account-activity-log-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_block_log`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Block Log API
  slug: gtm-api-linkedin-account-block-log-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_quota_hits`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Quota Hits API
  slug: gtm-api-linkedin-account-quota-hits-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_smart_limits`, served on MCP mount `linkedin.accounts`.
  name: GTM API Linkedin Account Smart Limits API
  slug: gtm-api-linkedin-account-smart-limits-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_snapshots`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Snapshots API
  slug: gtm-api-linkedin-account-snapshots-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_sync_runs`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Sync Runs API
  slug: gtm-api-linkedin-account-sync-runs-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_accounts`, served on MCP mount `linkedin.accounts`.
  name: GTM API Linkedin Accounts API
  slug: gtm-api-linkedin-accounts-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_auto_scrape_results`, served on MCP mount `linkedin.auto-scrapes`.
  name: GTM API Linkedin Auto Scrape Results API
  slug: gtm-api-linkedin-auto-scrape-results-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_auto_scrape_runs`, served on MCP mount `linkedin.auto-scrapes`.
  name: GTM API Linkedin Auto Scrape Runs API
  slug: gtm-api-linkedin-auto-scrape-runs-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_auto_scrapes`, served on MCP mount `linkedin.auto-scrapes`.
  name: GTM API Linkedin Auto Scrapes API
  slug: gtm-api-linkedin-auto-scrapes-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_benchmarks`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Benchmarks API
  slug: gtm-api-linkedin-benchmarks-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_connection_invitations`, served on MCP mount `linkedin.network`.
  name: GTM API Linkedin Connection Invitations API
  slug: gtm-api-linkedin-connection-invitations-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_connection_requests`, served on MCP mount `linkedin.network`.
  name: GTM API Linkedin Connection Requests API
  slug: gtm-api-linkedin-connection-requests-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_connections`, served on MCP mount `linkedin.network`.
  name: GTM API Linkedin Connections API
  slug: gtm-api-linkedin-connections-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_conversations`, served on MCP mount `linkedin.messaging`.
  name: GTM API Linkedin Conversations API
  slug: gtm-api-linkedin-conversations-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_custom_requests`, served on MCP mount `linkedin.platform`.
  name: GTM API Linkedin Custom Requests API
  slug: gtm-api-linkedin-custom-requests-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_enrichment`, served on MCP mount `linkedin.enrichment`.
  name: GTM API Linkedin Enrichment API
  slug: gtm-api-linkedin-enrichment-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_followers`, served on MCP mount `linkedin.network`.
  name: GTM API Linkedin Followers API
  slug: gtm-api-linkedin-followers-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_messages`, served on MCP mount `linkedin.messaging`.
  name: GTM API Linkedin Messages API
  slug: gtm-api-linkedin-messages-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_posting`, served on MCP mount `linkedin.content`.
  name: GTM API Linkedin Posting API
  slug: gtm-api-linkedin-posting-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_scraping`, served on MCP mount `linkedin.scraping`.
  name: GTM API Linkedin Scraping API
  slug: gtm-api-linkedin-scraping-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/media_uploads`, served on MCP mount `id.platform`.
  name: GTM API Media Uploads API
  slug: gtm-api-media-uploads-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/notifications`, served on MCP mount `id.platform`.
  name: GTM API Notifications API
  slug: gtm-api-notifications-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/oauth_authorizations`, served on MCP mount `id.access`.
  name: GTM API OAUTH Authorizations API
  slug: gtm-api-oauth-authorizations-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/oauth_clients`, served on MCP mount `id.access`.
  name: GTM API OAUTH Clients API
  slug: gtm-api-oauth-clients-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/sessions`, served on MCP mount `id.identity`.
  name: GTM API Sessions API
  slug: gtm-api-sessions-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/ssl_certificates`, served on MCP mount `id.platform`.
  name: GTM API Ssl Certificates API
  slug: gtm-api-ssl-certificates-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/support_requests`, served on MCP mount `id.platform`.
  name: GTM API Support Requests API
  slug: gtm-api-support-requests-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/team_members`, served on MCP mount `id.identity`.
  name: GTM API Team Members API
  slug: gtm-api-team-members-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/teams`, served on MCP mount `id.identity`.
  name: GTM API Teams API
  slug: gtm-api-teams-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/users`, served on MCP mount `id.identity`.
  name: GTM API Users API
  slug: gtm-api-users-api
artifact_total: 130
asyncapis:
- description: ''
  name: Gtm Api Webhooks
  slug: gtm-api-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/gtm-api/mcp/gtm-api-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/gtm-api-hosted-mcp.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gtm-api.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gtm-api.com/legal/privacy/
- group: agent
  href: https://artifacts.apis.io/gtm-api/agentic-access/gtm-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gtm-api-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gtm-api/plans/gtm-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gtm-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/rules/gtm-api-rules.yml
  title: ''
  type: Spectral
  url: rules/gtm-api-rules.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/json-ld/gtm-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gtm-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/gtm-api/vocabulary/gtm-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gtm-api-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gtm-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/asyncapi/gtm-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gtm-api-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/data-model/gtm-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gtm-api-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gtm-api/changelog/gtm-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gtm-api-changelog.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/conventions/gtm-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gtm-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/conventions/gtm-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gtm-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/errors/gtm-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gtm-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/conformance/gtm-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gtm-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gtm-api/llms/gtm-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtm-api-llms.txt
- group: other
  href: https://artifacts.apis.io/gtm-api/a2a/gtm-api-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gtm-api-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gtm-api/well-known/gtm-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gtm-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/gtm-api/hosts/gtm-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gtm-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/gtm-api/vendors/gtm-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gtm-api-vendors.yml
- group: build
  href: https://artifacts.apis.io/gtm-api/packages/gtm-api-packages.yml
  title: ''
  type: SDKs
  url: packages/gtm-api-packages.yml
- group: build
  href: https://artifacts.apis.io/gtm-api/packages/gtm-api-packages.yml
  title: ''
  type: Packages
  url: packages/gtm-api-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gtm-api.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gtm-api.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gtm-api
- group: auth
  href: https://artifacts.apis.io/gtm-api/authentication/gtm-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gtm-api-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gtm-api/security/gtm-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtm-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gtm-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gtm-api.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gtm-api.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gtm-api.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://gtm-api.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gtm-api.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.gtm-api.com/signup
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/gtm-api/workspace/gtm-api
- group: commercial
  href: https://artifacts.apis.io/gtm-api/terms/gtm-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gtm-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gtm-api/privacy/gtm-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gtm-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gtm-api/eligibility/gtm-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gtm-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gtm-api/ai-preferences/gtm-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gtm-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gtm-api/data-license/gtm-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gtm-api-data-license.yml
created: '2026-10-17'
description: GTM API provides a LinkedIn API and MCP server tailored for AI agents, offering endpoints for cloud browser automation, smart limits, account snapshots, activity logs, messaging, and data enrichment. The platform enables integration with LinkedIn services, supporting automated browsing, messaging, and comprehensive data extraction for AI-driven applications.
finops:
- has_sources: true
  method: derived
  name: GTM API Finops
  primary_unit: seat
  service_category: ''
  slug: gtm-api-finops
  template: false
image: https://gtm-api.com/wp-content/uploads/2026/07/og-image.png
json_schemas:
- name: AddBillingSubscriptionAddonResponse
  property_count: 6
  slug: gtm-api-add-billing-subscription-addon-response
- name: ApplyBillingSubscriptionResponse
  property_count: 6
  slug: gtm-api-apply-billing-subscription-response
- name: CancelBillingSubscriptionResponse
  property_count: 6
  slug: gtm-api-cancel-billing-subscription-response
- name: ChangeBillingSubscriptionResponse
  property_count: 6
  slug: gtm-api-change-billing-subscription-response
- name: CheckAntidetectBrowserProxyConnectivityRequest
  property_count: 2
  slug: gtm-api-check-antidetect-browser-proxy-connectivity-request
- name: CheckAntidetectBrowserProxyConnectivityResponse
  property_count: 6
  slug: gtm-api-check-antidetect-browser-proxy-connectivity-response
- name: CheckAntidetectBrowserProxyLocationRequest
  property_count: 2
  slug: gtm-api-check-antidetect-browser-proxy-location-request
- name: CheckAntidetectBrowserProxyLocationResponse
  property_count: 6
  slug: gtm-api-check-antidetect-browser-proxy-location-response
- name: CreateApiKeyResponse
  property_count: 5
  slug: gtm-api-create-api-key-response
- name: DeleteBillingPaymentMethodResponse
  property_count: 7
  slug: gtm-api-delete-billing-payment-method-response
- name: GenerateCloudBrowserAccessKeyResponse
  property_count: 6
  slug: gtm-api-generate-cloud-browser-access-key-response
- name: GetApiKeyResponse
  property_count: 6
  slug: gtm-api-get-api-key-response
- name: GetApiRequestMetricsRequest
  property_count: 4
  slug: gtm-api-get-api-request-metrics-request
- name: GetBillingPaymentMethodAddLinkResponse
  property_count: 6
  slug: gtm-api-get-billing-payment-method-add-link-response
- name: GetBillingTransactionInvoiceResponse
  property_count: 6
  slug: gtm-api-get-billing-transaction-invoice-response
- name: GetBillingTransactionResponse
  property_count: 6
  slug: gtm-api-get-billing-transaction-response
- name: GetBillingTransactionsMetricsRequest
  property_count: 2
  slug: gtm-api-get-billing-transactions-metrics-request
- name: GetBillingTransactionsMetricsResponse
  property_count: 5
  slug: gtm-api-get-billing-transactions-metrics-response
- name: GetCloudBrowserSessionsMetricsRequest
  property_count: 3
  slug: gtm-api-get-cloud-browser-sessions-metrics-request
- name: GetCloudBrowserSessionsMetricsResponse
  property_count: 5
  slug: gtm-api-get-cloud-browser-sessions-metrics-response
- name: GetDataRequestResponse
  property_count: 6
  slug: gtm-api-get-data-request-response
- name: GetLinkedinAccountActivityLogMetricsRequest
  property_count: 3
  slug: gtm-api-get-linkedin-account-activity-log-metrics-request
- name: GetLinkedinAccountActivityLogMetricsResponse
  property_count: 5
  slug: gtm-api-get-linkedin-account-activity-log-metrics-response
- name: GetLinkedinAccountMyCatchUpResponse
  property_count: 7
  slug: gtm-api-get-linkedin-account-my-catch-up-response
- name: GetLinkedinAccountMyProfileViewsResponse
  property_count: 7
  slug: gtm-api-get-linkedin-account-my-profile-views-response
- name: GetLinkedinAccountMyRecruiterSeatResponse
  property_count: 7
  slug: gtm-api-get-linkedin-account-my-recruiter-seat-response
- name: GetLinkedinAccountMySalesNavNotificationsResponse
  property_count: 7
  slug: gtm-api-get-linkedin-account-my-sales-nav-notifications-response
- name: ListBillingPaymentMethodsResponse
  property_count: 8
  slug: gtm-api-list-billing-payment-methods-response
- name: ListCloudBrowserTeamOccupancyResponse
  property_count: 6
  slug: gtm-api-list-cloud-browser-team-occupancy-response
- name: ListReceivedAccountSharesResponse
  property_count: 8
  slug: gtm-api-list-received-account-shares-response
- name: RecallAccountShareResponse
  property_count: 6
  slug: gtm-api-recall-account-share-response
- name: ReplaceAntidetectBrowserProxyResponse
  property_count: 6
  slug: gtm-api-replace-antidetect-browser-proxy-response
- name: ResetLinkedinAccountSmartLimitHoldResponse
  property_count: 6
  slug: gtm-api-reset-linkedin-account-smart-limit-hold-response
- name: ReturnAccountShareResponse
  property_count: 6
  slug: gtm-api-return-account-share-response
- name: RevokeCloudBrowserAccessKeyResponse
  property_count: 6
  slug: gtm-api-revoke-cloud-browser-access-key-response
- name: RotateApiKeyResponse
  property_count: 6
  slug: gtm-api-rotate-api-key-response
- name: RunAntidetectBrowserResponse
  property_count: 6
  slug: gtm-api-run-antidetect-browser-response
- name: ScrapeLinkedinBuildSearchUrlRequest
  property_count: 6
  slug: gtm-api-scrape-linkedin-build-search-url-request
- name: ScrapeLinkedinSearchRecruiterPeopleRequest
  property_count: 5
  slug: gtm-api-scrape-linkedin-search-recruiter-people-request
- name: SearchAccountSharesResponse
  property_count: 8
  slug: gtm-api-search-account-shares-response
- name: SearchAntidetectBrowserLogsRequest
  property_count: 5
  slug: gtm-api-search-antidetect-browser-logs-request
- name: SearchAntidetectBrowserLogsResponse
  property_count: 8
  slug: gtm-api-search-antidetect-browser-logs-response
- name: SearchAntidetectBrowserProxiesRequest
  property_count: 4
  slug: gtm-api-search-antidetect-browser-proxies-request
- name: SearchAntidetectBrowserProxiesResponse
  property_count: 8
  slug: gtm-api-search-antidetect-browser-proxies-response
- name: SearchAntidetectBrowsersResponse
  property_count: 8
  slug: gtm-api-search-antidetect-browsers-response
- name: SearchApiKeysRequest
  property_count: 5
  slug: gtm-api-search-api-keys-request
- name: SearchApiKeysResponse
  property_count: 8
  slug: gtm-api-search-api-keys-response
- name: SearchApiRequestsRequest
  property_count: 4
  slug: gtm-api-search-api-requests-request
- name: SearchBillingProductsRequest
  property_count: 5
  slug: gtm-api-search-billing-products-request
- name: SearchBillingProductsResponse
  property_count: 8
  slug: gtm-api-search-billing-products-response
- name: SearchBillingSubscriptionsRequest
  property_count: 5
  slug: gtm-api-search-billing-subscriptions-request
- name: SearchBillingSubscriptionsResponse
  property_count: 8
  slug: gtm-api-search-billing-subscriptions-response
- name: SearchBillingTransactionsRequest
  property_count: 5
  slug: gtm-api-search-billing-transactions-request
- name: SearchBillingTransactionsResponse
  property_count: 8
  slug: gtm-api-search-billing-transactions-response
- name: SearchCloudBrowserSessionsRequest
  property_count: 4
  slug: gtm-api-search-cloud-browser-sessions-request
- name: SearchCloudBrowserSessionsResponse
  property_count: 8
  slug: gtm-api-search-cloud-browser-sessions-response
- name: SearchDataRequestsRequest
  property_count: 5
  slug: gtm-api-search-data-requests-request
- name: SearchDataRequestsResponse
  property_count: 8
  slug: gtm-api-search-data-requests-response
- name: SearchLinkedinAccountActivityLogRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-activity-log-request
- name: SearchLinkedinAccountActivityLogResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-activity-log-response
- name: SearchLinkedinAccountBlockLogRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-block-log-request
- name: SearchLinkedinAccountBlockLogResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-block-log-response
- name: SearchLinkedinAccountQuotaHitsRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-quota-hits-request
- name: SearchLinkedinAccountQuotaHitsResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-quota-hits-response
- name: SearchLinkedinAccountSmartLimitsRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-smart-limits-request
- name: SearchLinkedinAccountSmartLimitsResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-smart-limits-response
- name: SearchLinkedinAccountSnapshotsRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-snapshots-request
- name: SearchLinkedinAccountSnapshotsResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-snapshots-response
- name: UpdateAntidetectBrowserProxyResponse
  property_count: 6
  slug: gtm-api-update-antidetect-browser-proxy-response
- name: UpdateApiKeyResponse
  property_count: 6
  slug: gtm-api-update-api-key-response
- name: UpdateLinkedinAccountSmartLimitRequest
  property_count: 5
  slug: gtm-api-update-linkedin-account-smart-limit-request
- name: UpdateLinkedinAccountSmartLimitResponse
  property_count: 6
  slug: gtm-api-update-linkedin-account-smart-limit-response
jsonld:
- class_count: 120
  name: Gtm Api Context
  property_count: 72
  slug: gtm-api-context
layout: provider
modified: '2026-10-17'
name: GTM API
nav: Providers
network: true
overview: 'GTM API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Account Shares API, Antidetect Browser Logs API, Antidetect Browser Proxies API, and 42 more. Tagged areas include Company, LinkedIn, Artificial Intelligence, and Automation.


  The GTM API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GTM API''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: GTM API Plans Pricing
  plan_count: 3
  slug: gtm-api-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: GTM API API Rules
  rule_count: 74
  severity_counts:
    error: 63
    hint: 0
    info: 4
    warn: 7
  slug: gtm-api-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.33
  coverage:
    artifact_dirs: 39
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 56.5
    discoverability: 76.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/gtm-api/gtm-api-2026-11-03T133112.png
security:
- kind: authentication
  name: GTM API Authentication
  slug: gtm-api-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: GTM API Domain Security
  slug: gtm-api-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: gtm-api-create-and-apply-billing-subscription
  slug: gtm-api-create-and-apply-billing-subscription
- name: gtm-api-get-billing-transaction-invoice
  slug: gtm-api-get-billing-transaction-invoice
- name: gtm-api-get-metrics-and-search-api-requests
  slug: gtm-api-get-metrics-and-search-api-requests
- name: gtm-api-manage-billing-payment-methods
  slug: gtm-api-manage-billing-payment-methods
- name: gtm-api-notification-workflow
  slug: gtm-api-notification-workflow
slug: gtm-api
tags:
- Company
- LinkedIn
- Artificial Intelligence
- Automation
website: https://gtm-api.com/
---
