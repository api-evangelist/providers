---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.forgerock.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.pingidentity.com/en.html?utm_source=forgerock.com&utm_medium=referral&utm_campaign=fr-blanket-redirect — a different registrable domain (forgerock.com -> pingidentity.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 77
  human_in_the_loop: 1
  name: ForgeRock Agentic Access
  operation_count: 176
  slug: forgerock-agentic-access
  summary_line: 176 operations · 77 acting · 1 human-in-the-loop
api_count: 8
apis:
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Request and approve access to resources
  name: ForgeRock Access Requests API
  slug: forgerock-access-requests-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Conduct and manage access review items
  name: ForgeRock Access Reviews API
  slug: forgerock-access-reviews-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Analytics pipeline status and results
  name: ForgeRock Analytics API
  slug: forgerock-analytics-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Query onboarded application data
  name: ForgeRock Applications API
  slug: forgerock-applications-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Access audit log records
  name: ForgeRock Audit API
  slug: forgerock-audit-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Authenticate users via authentication trees and modules
  name: ForgeRock Authentication API
  slug: forgerock-authentication-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage access certification campaigns
  name: ForgeRock Certifications API
  slug: forgerock-certifications-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Company-wide analytics and dashboards
  name: ForgeRock Company View API
  slug: forgerock-company-view-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Read and update IDM configuration
  name: ForgeRock Configuration API
  slug: forgerock-configuration-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Query entitlements and confidence scores
  name: ForgeRock Entitlements API
  slug: forgerock-entitlements-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Generic LDAP entry operations via HDAP
  name: ForgeRock Entries API
  slug: forgerock-entries-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage group entries in the directory
  name: ForgeRock Groups API
  slug: forgerock-groups-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Health and status monitoring
  name: ForgeRock Health API
  slug: forgerock-health-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: CRUD operations on managed identity objects
  name: ForgeRock Managed Objects API
  slug: forgerock-managed-objects-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: CRUD operations on managed role objects
  name: ForgeRock Managed Roles API
  slug: forgerock-managed-roles-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: CRUD operations on managed user objects
  name: ForgeRock Managed Users API
  slug: forgerock-managed-users-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Health check and monitoring endpoints
  name: ForgeRock Monitoring API
  slug: forgerock-monitoring-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage OAuth 2.0 client registrations
  name: ForgeRock OAuth2 Clients API
  slug: forgerock-oauth2-clients-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Inspect live IG configuration objects
  name: ForgeRock Objects API
  slug: forgerock-objects-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: OpenID Connect discovery and userinfo
  name: ForgeRock OpenID Connect API
  slug: forgerock-openid-connect-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage authorization policies
  name: ForgeRock Policies API
  slug: forgerock-policies-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage AM realms
  name: ForgeRock Realms API
  slug: forgerock-realms-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Trigger and manage reconciliation operations
  name: ForgeRock Reconciliation API
  slug: forgerock-reconciliation-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage resource types for authorization
  name: ForgeRock Resource Types API
  slug: forgerock-resource-types-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage identity governance roles
  name: ForgeRock Roles API
  slug: forgerock-roles-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage IG route configurations
  name: ForgeRock Routes API
  slug: forgerock-routes-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Access entitlement assignment rules and justifications
  name: ForgeRock Rules API
  slug: forgerock-rules-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage scheduled tasks and jobs
  name: ForgeRock Scheduler API
  slug: forgerock-scheduler-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage AM scripts
  name: ForgeRock Scripts API
  slug: forgerock-scripts-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Retrieve server information and configuration
  name: ForgeRock Server Info API
  slug: forgerock-server-info-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Query, validate, and manage authenticated sessions
  name: ForgeRock Sessions API
  slug: forgerock-sessions-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: IG Studio route design endpoints
  name: ForgeRock Studio API
  slug: forgerock-studio-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Trigger on-demand synchronization
  name: ForgeRock Synchronization API
  slug: forgerock-synchronization-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Access objects in connected remote systems
  name: ForgeRock System Objects API
  slug: forgerock-system-objects-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Query user entitlement data and recommendations
  name: ForgeRock Users API
  slug: forgerock-users-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage policy violations and segregation of duties
  name: ForgeRock Violations API
  slug: forgerock-violations-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage BPMN workflow processes and tasks
  name: ForgeRock Workflow API
  slug: forgerock-workflow-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: OAuth 2.0 token and authorization endpoints
  name: ForgeRock O Auth2 API
  slug: forgerock-oauth2-api
artifact_total: 213
collections:
- collection_type: postman
  name: ForgeRock Access Management Access Requests API
  slug: postman-forgerock-access-requests-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Access Reviews API
  slug: postman-forgerock-access-reviews-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Analytics API
  slug: postman-forgerock-analytics-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Applications API
  slug: postman-forgerock-applications-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Audit API
  slug: postman-forgerock-audit-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Authentication API
  slug: postman-forgerock-authentication-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Certifications API
  slug: postman-forgerock-certifications-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Company View API
  slug: postman-forgerock-company-view-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Configuration API
  slug: postman-forgerock-configuration-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Entitlements API
  slug: postman-forgerock-entitlements-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Entries API
  slug: postman-forgerock-entries-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Groups API
  slug: postman-forgerock-groups-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Health API
  slug: postman-forgerock-health-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Managed Objects API
  slug: postman-forgerock-managed-objects-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Managed Roles API
  slug: postman-forgerock-managed-roles-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Managed Users API
  slug: postman-forgerock-managed-users-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Monitoring API
  slug: postman-forgerock-monitoring-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests OAuth2 API
  slug: postman-forgerock-oauth2-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests OAuth2 Clients API
  slug: postman-forgerock-oauth2-clients-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Objects API
  slug: postman-forgerock-objects-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests OpenID Connect API
  slug: postman-forgerock-openid-connect-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Policies API
  slug: postman-forgerock-policies-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Realms API
  slug: postman-forgerock-realms-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Reconciliation API
  slug: postman-forgerock-reconciliation-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Resource Types API
  slug: postman-forgerock-resource-types-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Roles API
  slug: postman-forgerock-roles-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Routes API
  slug: postman-forgerock-routes-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Rules API
  slug: postman-forgerock-rules-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Scheduler API
  slug: postman-forgerock-scheduler-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Scripts API
  slug: postman-forgerock-scripts-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Server Info API
  slug: postman-forgerock-server-info-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Sessions API
  slug: postman-forgerock-sessions-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Studio API
  slug: postman-forgerock-studio-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Synchronization API
  slug: postman-forgerock-synchronization-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests System Objects API
  slug: postman-forgerock-system-objects-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Users API
  slug: postman-forgerock-users-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Violations API
  slug: postman-forgerock-violations-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Workflow API
  slug: postman-forgerock-workflow-api
- collection_type: open
  name: ForgeRock Access Management API
  slug: open-forgerock-access-management
- collection_type: open
  name: ForgeRock Access Management Access Requests API
  slug: open-forgerock-access-requests-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Analytics API
  slug: open-forgerock-analytics-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Applications API
  slug: open-forgerock-applications-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Audit API
  slug: open-forgerock-audit-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Authentication API
  slug: open-forgerock-authentication-api
- collection_type: open
  name: ForgeRock Autonomous Identity API
  slug: open-forgerock-autonomous-identity
- collection_type: open
  name: ForgeRock Access Management Access Requests Certifications API
  slug: open-forgerock-certifications-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Company View API
  slug: open-forgerock-company-view-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Configuration API
  slug: open-forgerock-configuration-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Entitlements API
  slug: open-forgerock-entitlements-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Entries API
  slug: open-forgerock-entries-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Groups API
  slug: open-forgerock-groups-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Health API
  slug: open-forgerock-health-api
- collection_type: open
  name: ForgeRock Identity Cloud REST API
  slug: open-forgerock-identity-cloud
- collection_type: open
  name: ForgeRock Identity Gateway API
  slug: open-forgerock-identity-gateway
- collection_type: open
  name: ForgeRock Identity Governance API
  slug: open-forgerock-identity-governance
- collection_type: open
  name: ForgeRock Identity Management API
  slug: open-forgerock-identity-management
- collection_type: open
  name: ForgeRock Access Management Access Requests Managed Objects API
  slug: open-forgerock-managed-objects-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Managed Roles API
  slug: open-forgerock-managed-roles-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Managed Users API
  slug: open-forgerock-managed-users-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Monitoring API
  slug: open-forgerock-monitoring-api
- collection_type: open
  name: ForgeRock Access Management Access Requests OAuth2 API
  slug: open-forgerock-oauth2-api
- collection_type: open
  name: ForgeRock Access Management Access Requests OAuth2 Clients API
  slug: open-forgerock-oauth2-clients-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Objects API
  slug: open-forgerock-objects-api
- collection_type: open
  name: ForgeRock Access Management Access Requests OpenID Connect API
  slug: open-forgerock-openid-connect-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Policies API
  slug: open-forgerock-policies-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Realms API
  slug: open-forgerock-realms-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Reconciliation API
  slug: open-forgerock-reconciliation-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Resource Types API
  slug: open-forgerock-resource-types-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Roles API
  slug: open-forgerock-roles-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Routes API
  slug: open-forgerock-routes-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Rules API
  slug: open-forgerock-rules-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Scheduler API
  slug: open-forgerock-scheduler-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Scripts API
  slug: open-forgerock-scripts-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Server Info API
  slug: open-forgerock-server-info-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Sessions API
  slug: open-forgerock-sessions-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Studio API
  slug: open-forgerock-studio-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Synchronization API
  slug: open-forgerock-synchronization-api
- collection_type: open
  name: ForgeRock Access Management Access Requests System Objects API
  slug: open-forgerock-system-objects-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Users API
  slug: open-forgerock-users-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Violations API
  slug: open-forgerock-violations-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Workflow API
  slug: open-forgerock-workflow-api
common:
- group: operate
  href: https://artifacts.apis.io/forgerock/rate-limits/forgerock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forgerock-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forgerock/finops/forgerock-finops.yml
  title: ''
  type: FinOps
  url: finops/forgerock-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pingidentity.com/en/platform/pricing.html
- group: commercial
  href: https://artifacts.apis.io/forgerock/plans/forgerock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forgerock-plans-pricing.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/ping-identity/
- group: other
  href: https://artifacts.apis.io/forgerock/capabilities/forgerock-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/forgerock-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/forgerock/overview
- group: agent
  href: https://artifacts.apis.io/forgerock/agentic-access/forgerock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forgerock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/forgerock/security/forgerock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forgerock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forgerock/security/forgerock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forgerock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forgerock/authentication/forgerock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forgerock-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forgerock
- group: start
  title: ''
  type: Portal
  url: https://backstage.forgerock.com
- group: docs
  title: ''
  type: Documentation
  url: https://backstage.forgerock.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://community.forgerock.com/c/getting-started-guides/36
- group: auth
  title: ''
  type: Authentication
  url: https://backstage.forgerock.com/docs/idcloud/latest/developer-docs/authenticate-to-rest-api-overview.html
- group: company
  title: ''
  type: Blog
  url: https://www.forgerock.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.id.forgerock.io
- group: operate
  title: ''
  type: Support
  url: https://backstage.forgerock.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forgerock.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forgerock.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ForgeRock
- group: operate
  title: ''
  type: Community
  url: https://community.forgerock.com/
- group: company
  title: ''
  type: Website
  url: https://www.forgerock.com
- group: start
  title: ''
  type: Login
  url: https://backstage.forgerock.com/account
- group: start
  title: ''
  type: Signup
  url: https://backstage.forgerock.com/account/register
- group: build
  title: ''
  type: SDKs
  url: https://docs.pingidentity.com/sdks/latest/index.html
- group: design
  href: https://artifacts.apis.io/forgerock/json-ld/forgerock-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/forgerock-context.jsonld
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-managed-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-managed-user-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-session-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-session-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-policy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-policy-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-oauth2-token-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-oauth2-token-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-managed-role-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-managed-role-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-entitlement-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-entitlement-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-directory-entry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-directory-entry-schema.json
- group: other
  href: https://artifacts.apis.io/forgerock/privacy/forgerock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forgerock-privacy-policy.yml
created: '2024'
description: ForgeRock, now part of Ping Identity, provides digital identity and access management solutions for secure authentication, authorization, and identity governance across cloud and hybrid environments.
finops:
- has_sources: true
  method: derived
  name: ForgeRock Finops
  primary_unit: user
  service_category: ''
  slug: forgerock-finops
  template: false
image: https://www.forgerock.com/themes/custom/forgerock/logo.svg
json_schemas:
- name: AccessRequest
  property_count: 9
  slug: forgerock-accessrequest
- name: AccessRequestList
  property_count: 3
  slug: forgerock-accessrequestlist
- name: AnalyticsReportList
  property_count: 2
  slug: forgerock-analyticsreportlist
- name: AnalyticsStatus
  property_count: 6
  slug: forgerock-analyticsstatus
- name: Application
  property_count: 6
  slug: forgerock-application
- name: ApplicationList
  property_count: 2
  slug: forgerock-applicationlist
- name: AuditEntry
  property_count: 13
  slug: forgerock-auditentry
- name: AuditQueryResult
  property_count: 3
  slug: forgerock-auditqueryresult
- name: AuthenticationCallbackRequest
  property_count: 2
  slug: forgerock-authenticationcallbackrequest
- name: AuthenticationRequest
  property_count: 2
  slug: forgerock-authenticationrequest
- name: AuthenticationResponse
  property_count: 5
  slug: forgerock-authenticationresponse
- name: Callback
  property_count: 3
  slug: forgerock-callback
- name: Certification
  property_count: 9
  slug: forgerock-certification
- name: CertificationItem
  property_count: 9
  slug: forgerock-certificationitem
- name: CertificationItemList
  property_count: 3
  slug: forgerock-certificationitemlist
- name: CertificationList
  property_count: 3
  slug: forgerock-certificationlist
- name: CompanyView
  property_count: 6
  slug: forgerock-companyview
- name: ConfigObject
  property_count: 4
  slug: forgerock-configobject
- name: ForgeRock Directory Entry
  property_count: 15
  slug: forgerock-directory-entry
- name: EndpointMonitoring
  property_count: 5
  slug: forgerock-endpointmonitoring
- name: ForgeRock Entitlement
  property_count: 10
  slug: forgerock-entitlement
- name: EntitlementDetail
  property_count: 8
  slug: forgerock-entitlementdetail
- name: EntitlementList
  property_count: 3
  slug: forgerock-entitlementlist
- name: EntitlementUserList
  property_count: 2
  slug: forgerock-entitlementuserlist
- name: EntryQueryResult
  property_count: 4
  slug: forgerock-entryqueryresult
- name: ErrorResponse
  property_count: 3
  slug: forgerock-errorresponse
- name: GovernanceRole
  property_count: 6
  slug: forgerock-governancerole
- name: GovernanceRoleList
  property_count: 2
  slug: forgerock-governancerolelist
- name: Group
  property_count: 5
  slug: forgerock-group
- name: GroupQueryResult
  property_count: 4
  slug: forgerock-groupqueryresult
- name: ForgeRock Managed Role
  property_count: 8
  slug: forgerock-managed-role
- name: ForgeRock Managed User
  property_count: 21
  slug: forgerock-managed-user
- name: ManagedObject
  property_count: 2
  slug: forgerock-managedobject
- name: ManagedRole
  property_count: 6
  slug: forgerock-managedrole
- name: ManagedRoleList
  property_count: 4
  slug: forgerock-managedrolelist
- name: ManagedUser
  property_count: 11
  slug: forgerock-manageduser
- name: ManagedUserList
  property_count: 6
  slug: forgerock-manageduserlist
- name: MonitoringSummary
  property_count: 4
  slug: forgerock-monitoringsummary
- name: ForgeRock OAuth 2.0 Token Response
  property_count: 6
  slug: forgerock-oauth2-token
- name: OAuthError
  property_count: 2
  slug: forgerock-oautherror
- name: OAuthErrorResponse
  property_count: 2
  slug: forgerock-oautherrorresponse
- name: ObjectList
  property_count: 2
  slug: forgerock-objectlist
- name: OIDCConfiguration
  property_count: 13
  slug: forgerock-oidcconfiguration
- name: PatchOperations
  property_count: 0
  slug: forgerock-patchoperations
- name: ForgeRock Authorization Policy
  property_count: 14
  slug: forgerock-policy
- name: PolicyDecision
  property_count: 4
  slug: forgerock-policydecision
- name: PolicyEvaluationRequest
  property_count: 4
  slug: forgerock-policyevaluationrequest
- name: PolicyList
  property_count: 3
  slug: forgerock-policylist
- name: ProcessDefinition
  property_count: 6
  slug: forgerock-processdefinition
- name: ProcessDefinitionList
  property_count: 2
  slug: forgerock-processdefinitionlist
- name: ProcessInstance
  property_count: 6
  slug: forgerock-processinstance
- name: ProcessInstanceList
  property_count: 2
  slug: forgerock-processinstancelist
- name: QueryResult
  property_count: 6
  slug: forgerock-queryresult
- name: Realm
  property_count: 4
  slug: forgerock-realm
- name: RealmList
  property_count: 2
  slug: forgerock-realmlist
- name: RecommendationList
  property_count: 2
  slug: forgerock-recommendationlist
- name: ReconciliationList
  property_count: 2
  slug: forgerock-reconciliationlist
- name: ReconciliationResult
  property_count: 9
  slug: forgerock-reconciliationresult
- name: ResourceType
  property_count: 5
  slug: forgerock-resourcetype
- name: ResourceTypeList
  property_count: 2
  slug: forgerock-resourcetypelist
- name: Route
  property_count: 7
  slug: forgerock-route
- name: RouteList
  property_count: 2
  slug: forgerock-routelist
- name: Rule
  property_count: 6
  slug: forgerock-rule
- name: RuleList
  property_count: 2
  slug: forgerock-rulelist
- name: SchedulerJob
  property_count: 8
  slug: forgerock-schedulerjob
- name: SchedulerJobList
  property_count: 2
  slug: forgerock-schedulerjoblist
- name: Script
  property_count: 10
  slug: forgerock-script
- name: ScriptList
  property_count: 2
  slug: forgerock-scriptlist
- name: ServerInfo
  property_count: 8
  slug: forgerock-serverinfo
- name: ForgeRock Session
  property_count: 10
  slug: forgerock-session
- name: SessionActionResult
  property_count: 3
  slug: forgerock-sessionactionresult
- name: SessionInfo
  property_count: 6
  slug: forgerock-sessioninfo
- name: SessionQueryResult
  property_count: 3
  slug: forgerock-sessionqueryresult
- name: TaskInstance
  property_count: 9
  slug: forgerock-taskinstance
- name: TaskInstanceList
  property_count: 2
  slug: forgerock-taskinstancelist
- name: TokenInfo
  property_count: 7
  slug: forgerock-tokeninfo
- name: TokenResponse
  property_count: 6
  slug: forgerock-tokenresponse
- name: User
  property_count: 11
  slug: forgerock-user
- name: UserEntitlementList
  property_count: 2
  slug: forgerock-userentitlementlist
- name: UserInfo
  property_count: 8
  slug: forgerock-userinfo
- name: UserQueryResult
  property_count: 4
  slug: forgerock-userqueryresult
- name: Violation
  property_count: 8
  slug: forgerock-violation
- name: ViolationList
  property_count: 3
  slug: forgerock-violationlist
json_structures:
- name: ForgeRock Structure
  property_count: 0
  slug: forgerock-structure
jsonld:
- class_count: 0
  name: Forgerock Context
  property_count: 11
  slug: forgerock-context
layout: provider
modified: '2026-05-19'
name: ForgeRock
nav: Providers
network: true
overview: 'ForgeRock publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Access Requests API, Access Reviews API, Analytics API, and 35 more. Tagged areas include Identity and Access Management, Authentication, Authorization, Identity Governance, and OAuth.


  The ForgeRock catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ForgeRock''s developer surface includes pricing, authentication, developer portal, documentation, getting-started guide, engineering blog, support, and 29 more developer resources.'
plans:
- name: ForgeRock Plans Pricing
  plan_count: 5
  slug: forgerock-plans-pricing
- name: ForgeRock Price Estimates
  plan_count: 0
  slug: forgerock-price-estimates
random_paper: 0
rate_limits:
- limit_count: 2
  name: ForgeRock Rate Limits
  slug: forgerock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ForgeRock — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: forgerock-jsonschema-spectral-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.14
  coverage:
    artifact_dirs: 27
    catalog_earned: 63.3
    catalog_earned_first_party: 12.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 9.8
    contract_quality: 64.3
    developer_ergonomics: 65.5
    discoverability: 62.5
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 31.6
      derived: 0
      marker_coverage: 0.0
      total: 51
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/forgerock/forgerock-2026-06-20T181426.png
security:
- kind: authentication
  name: ForgeRock Authentication
  slug: forgerock-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: ForgeRock Domain Security
  slug: forgerock-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ForgeRock Vulnerability Disclosure
  slug: forgerock-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: forgerock
tags:
- Identity and Access Management
- Authentication
- Authorization
- Identity Governance
- OAuth
- OpenID Connect
- Identity Federation
website: https://www.forgerock.com
---
