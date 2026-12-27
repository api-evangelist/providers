---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Workday Security Agentic Access
  operation_count: 17
  slug: workday-security-agentic-access
  summary_line: 17 operations · 1 acting
api_count: 4
apis:
- description: 'REST API for retrieving user activity logs and signon data from a Workday tenant. Returns detailed JSON records of user actions including task information, timestamps, IP addresses, activity actions, '
  name: Workday User Activity Logging API
  slug: workday-user-activity-logging-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Retrieve and monitor Workday account signon events where the username corresponds to a valid Workday account. Provides detailed signon history including timestamps, IP addresses, and authentication me
  name: Workday Security Account Signons API
  phrasing_intents:
  - id: listAccountSignons
    intent: List signon events for a time range
    question: Which users signed in to Workday over a given period?
  - id: getAccountSignon
    intent: Get one signon event
    question: What IP address and device did a specific signon come from?
  phrasing_ops: 2
  slug: workday-security-account-signons-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Retrieve audit log entries that record system events, configuration changes, and administrative actions for compliance monitoring.
  name: Workday Security Audit Logs API
  phrasing_intents:
  - id: listAuditLogs
    intent: List audit log entries
    question: Who changed a configuration setting in Workday recently?
  - id: getAuditLogEntry
    intent: Get a single audit log entry
    question: What exactly happened in a specific audit log entry?
  phrasing_ops: 2
  slug: workday-security-audit-logs-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Manage authentication policies and configurations including SSO, SAML, and multi-factor authentication settings.
  name: Workday Security Authentication Configuration API
  phrasing_intents:
  - id: listAuthenticationPolicies
    intent: List authentication policies
    question: What SSO and MFA policies are configured for my tenant?
  phrasing_ops: 1
  slug: workday-security-authentication-configuration-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Generate and retrieve compliance reports summarizing audit activity, policy adherence, and regulatory compliance status.
  name: Workday Security Compliance Reports API
  phrasing_intents:
  - id: listComplianceReports
    intent: List compliance reports
    question: What compliance reports are available for my tenant?
  phrasing_ops: 1
  slug: workday-security-compliance-reports-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Manage domain security policies that define which security groups have access to specific Workday functional domains and the permission levels granted.
  name: Workday Security Domain Security Policies API
  phrasing_intents:
  - id: listDomainSecurityPolicies
    intent: List domain security policies
    question: Which security groups have access to a given functional domain?
  - id: getDomainSecurityPolicy
    intent: Get a domain security policy
    question: What security groups and permission levels does a domain security policy grant?
  phrasing_ops: 2
  slug: workday-security-domain-security-policies-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Obtain and manage OAuth 2.0 access tokens for authenticating REST API requests to Workday services.
  name: Workday Security OAuth Tokens API
  phrasing_intents:
  - id: requestAccessToken
    intent: Request an OAuth 2.0 access token
    question: How do I exchange an authorization code for a bearer access token?
  phrasing_ops: 1
  slug: workday-security-oauth-tokens-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Access security-specific audit records including permission changes, security group modifications, and access control events.
  name: Workday Security Audit API
  phrasing_intents:
  - id: listPermissionChanges
    intent: List security permission changes
    question: Who changed security group memberships in our tenant recently?
  phrasing_ops: 1
  slug: workday-security-security-audit-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Manage the membership of users and integration system users within security groups.
  name: Workday Security Group Members API
  phrasing_intents:
  - id: listSecurityGroupMembers
    intent: List members of a security group
    question: Who are the users in a given security group?
  phrasing_ops: 1
  slug: workday-security-security-group-members-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Create, retrieve, and manage security groups that control access to Workday domains, business processes, and securable items.
  name: Workday Security Groups API
  phrasing_intents:
  - id: listSecurityGroups
    intent: List security groups
    question: Which security groups exist in my Workday tenant?
  - id: getSecurityGroup
    intent: Get a security group
    question: What type and members does a particular security group have?
  phrasing_ops: 2
  slug: workday-security-security-groups-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Retrieve and manage active authentication sessions including signon history and session metadata.
  name: Workday Security Sessions API
  phrasing_intents:
  - id: listActiveSessions
    intent: List active authentication sessions
    question: Which users are currently signed in to my tenant?
  phrasing_ops: 1
  slug: workday-security-sessions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Retrieve and monitor unidentified signon attempts where the provided username does not correspond to a valid Workday account. Used for detecting potential unauthorized access attempts.
  name: Workday Security Unidentified Signons API
  phrasing_intents:
  - id: listUnidentifiedSignons
    intent: List failed signons for invalid usernames
    question: How do I find failed signon attempts with usernames that don't exist?
  phrasing_ops: 1
  slug: workday-security-unidentified-signons-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/
  baseurl_source: declared
  description: Manage Workday user accounts including account status, credentials, and associated security configurations.
  name: Workday Security User Accounts API
  phrasing_intents:
  - id: listUserAccounts
    intent: List user accounts
    question: Which user accounts exist in Workday and what are their statuses?
  - id: getUserAccount
    intent: Get a user account
    question: When did a specific user last sign on?
  phrasing_ops: 2
  slug: workday-security-user-accounts-api
artifact_total: 72
collections:
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons API
  slug: postman-workday-security-account-signons-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons Audit Logs API
  slug: postman-workday-security-audit-logs-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons Authentication Configuration API
  slug: postman-workday-security-authentication-configuration-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons Compliance Reports API
  slug: postman-workday-security-compliance-reports-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons Domain Security Policies API
  slug: postman-workday-security-domain-security-policies-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons OAuth Tokens API
  slug: postman-workday-security-oauth-tokens-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons Security Audit API
  slug: postman-workday-security-security-audit-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons Security Group Members API
  slug: postman-workday-security-security-group-members-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons Security Groups API
  slug: postman-workday-security-security-groups-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons Sessions API
  slug: postman-workday-security-sessions-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons Unidentified Signons API
  slug: postman-workday-security-unidentified-signons-api
- collection_type: postman
  name: Workday Security Workday Audit and Compliance Account Signons User Accounts API
  slug: postman-workday-security-user-accounts-api
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons API
  slug: open-workday-security-account-signons-api
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons Audit Logs API
  slug: open-workday-security-audit-logs-api
- collection_type: open
  name: Workday Security Workday Audit and Compliance API
  slug: open-workday-security-audit
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons Authentication Configuration API
  slug: open-workday-security-authentication-configuration-api
- collection_type: open
  name: Workday Security Workday Authentication API
  slug: open-workday-security-authentication
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons Compliance Reports API
  slug: open-workday-security-compliance-reports-api
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons Domain Security Policies API
  slug: open-workday-security-domain-security-policies-api
- collection_type: open
  name: Workday Security Workday Identity Management API
  slug: open-workday-security-identity-management
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons OAuth Tokens API
  slug: open-workday-security-oauth-tokens-api
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons Security Audit API
  slug: open-workday-security-security-audit-api
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons Security Group Members API
  slug: open-workday-security-security-group-members-api
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons Security Groups API
  slug: open-workday-security-security-groups-api
- collection_type: open
  name: Workday Security Groups API
  slug: open-workday-security-security-groups
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons Sessions API
  slug: open-workday-security-sessions-api
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons Unidentified Signons API
  slug: open-workday-security-unidentified-signons-api
- collection_type: open
  name: Workday Security Workday Audit and Compliance Account Signons User Accounts API
  slug: open-workday-security-user-accounts-api
common:
- group: commercial
  href: https://artifacts.apis.io/workday-security/plans/workday-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-security-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/workday-security/finops/workday-security-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-security-finops.yml
- group: other
  href: https://artifacts.apis.io/workday-security/capabilities/workday-security-capability-edges.yml
  title: Workday Security Business Capability Map
  type: CapabilityMap
  url: capabilities/workday-security-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-security/overview
- group: agent
  href: https://artifacts.apis.io/workday-security/agentic-access/workday-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-security-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-security/security/workday-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-security/security/workday-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday-security/authentication/workday-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-security-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workday-security/scopes/workday-security-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workday-security-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://community.workday.com
- group: start
  title: ''
  type: GettingStarted
  url: https://community.workday.com/articles/1317963
- group: docs
  title: ''
  type: Authentication Guide
  url: https://community.workday.com/articles/1311418
- group: auth
  title: ''
  type: Authentication
  url: https://doc.workday.com/admin-guide/en-us/workday-rest-api/workday-rest-api-authentication.html
- group: other
  title: ''
  type: Best Practices
  url: https://community.workday.com/articles/security-best-practices
- group: docs
  title: ''
  type: Documentation
  url: https://community.workday.com/api
- group: docs
  title: ''
  type: Reference
  url: https://community.workday.com/sites/default/files/file-hosting/productionapi/index.html
- group: operate
  title: ''
  type: RateLimits
  url: https://community.workday.com/articles/api-rate-limits
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workday.com
- group: operate
  title: ''
  type: Support
  url: https://www.workday.com/en-us/customer-experience/support.html
- group: company
  title: ''
  type: Website
  url: https://www.workday.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: auth
  title: ''
  type: Security
  url: https://www.workday.com/en-us/why-workday/trust/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://www.workday.com/en-us/why-workday/trust/compliance.html
- group: company
  title: ''
  type: Blog
  url: https://blog.workday.com/en-us/application-development.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workday
- group: start
  title: ''
  type: Signup
  url: https://resourcecenter.workday.com/
- group: start
  title: ''
  type: Login
  url: https://www.myworkday.com
- group: other
  href: https://artifacts.apis.io/workday-security/privacy/workday-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-security/compliance/workday-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-security-compliance.yml
created: '2024-01-15'
description: Collection of Workday Security APIs for managing authentication, authorization, and security configurations including identity management, security groups, audit logging, privacy, and user activity monitoring.
finops:
- has_sources: true
  method: generated
  name: Workday Security Finops
  primary_unit: ''
  service_category: HR / Finance SaaS
  slug: workday-security-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-security.png
json_schemas:
- name: AccountRef
  property_count: 3
  slug: workday-security-accountref
- name: AccountSignon
  property_count: 21
  slug: workday-security-accountsignon
- name: ActorRef
  property_count: 3
  slug: workday-security-actorref
- name: AuditLogEntry
  property_count: 12
  slug: workday-security-auditlogentry
- name: AuthenticationPolicy
  property_count: 8
  slug: workday-security-authenticationpolicy
- name: ComplianceReport
  property_count: 9
  slug: workday-security-compliancereport
- name: DomainSecurityPolicy
  property_count: 6
  slug: workday-security-domainsecuritypolicy
- name: DomainSecurityPolicyRef
  property_count: 3
  slug: workday-security-domainsecuritypolicyref
- name: Error
  property_count: 2
  slug: workday-security-error
- name: OAuthError
  property_count: 2
  slug: workday-security-oautherror
- name: PermissionChange
  property_count: 10
  slug: workday-security-permissionchange
- name: PolicyPermission
  property_count: 2
  slug: workday-security-policypermission
- name: SecurityGroup
  property_count: 9
  slug: workday-security-securitygroup
- name: SecurityGroupMember
  property_count: 4
  slug: workday-security-securitygroupmember
- name: SecurityGroupRef
  property_count: 3
  slug: workday-security-securitygroupref
- name: Session
  property_count: 14
  slug: workday-security-session
- name: TargetRef
  property_count: 4
  slug: workday-security-targetref
- name: TokenResponse
  property_count: 5
  slug: workday-security-tokenresponse
- name: UnidentifiedSignon
  property_count: 7
  slug: workday-security-unidentifiedsignon
- name: UserAccount
  property_count: 10
  slug: workday-security-useraccount
- name: WorkerRef
  property_count: 3
  slug: workday-security-workerref
json_structures:
- name: Workday Security Structure
  property_count: 0
  slug: workday-security-structure
layout: provider
modified: '2026-09-16'
name: Workday Security
nav: Providers
network: true
overview: 'Workday Security publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account Signons API, Audit Logs API, Authentication Configuration API, and 10 more. Tagged areas include Access Control, Audit, Authentication, Compliance, and Enterprise.


  The Workday Security catalog on APIs.io includes 1 Spectral governance ruleset.


  Workday Security''s developer surface includes authentication, developer portal, getting-started guide, documentation, support, engineering blog, signup flow, and 23 more developer resources.'
plans:
- name: Workday Security Plans Pricing
  plan_count: 1
  slug: workday-security-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Workday Security Rate Limits
  slug: workday-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Workday Security — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: workday-security-jsonschema-spectral-rules
scopes:
- name: Workday Security Scopes
  scope_count: 3
  slug: workday-security-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.99
  coverage:
    artifact_dirs: 26
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 9.8
    contract_quality: 58.0
    developer_ergonomics: 33.7
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workday-security/workday-security-2026-06-20T201611.png
security:
- kind: authentication
  name: Workday Security Authentication
  slug: workday-security-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Workday Security Domain Security
  slug: workday-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Security Trust Center
  slug: workday-security-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: workday-security
tags:
- Access Control
- Audit
- Authentication
- Compliance
- Enterprise
- Identity and Access Management
- Privacy
- SAML
- Security
- SSO
- Identity Federation
website: https://www.workday.com
---
