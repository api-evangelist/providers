---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: partial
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
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 222
  human_in_the_loop: 6
  name: Logto Agentic Access
  operation_count: 335
  slug: logto-agentic-access
  summary_line: 335 operations · 222 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Customize your account API settings.
  name: Logto Account center API
  slug: logto-account-center-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Application represents your registered software program or service that has been authorized to access user information and perform actions on behalf of users within the system. Currently, Logto suppor
  name: Logto Applications API
  slug: logto-applications-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Audit logs are used to track end-user activities in Logto sign-in experience and other flows. It does not include activities in Logto Console.
  name: Logto Audit logs API
  slug: logto-audit-logs-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Authentication endpoints for third-party integrations and identity providers.
  name: Logto Authn API
  slug: logto-authn-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Setup the captcha provider.
  name: Logto Captcha provider API
  slug: logto-captcha-provider-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for managing Logto global configurations for the tenant, such as admin console config and OIDC signing keys. See [🔑 Signing keys](https://docs.logto.io/docs/recipes/signing-keys-rotation/) t
  name: Logto Configs API
  slug: logto-configs-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Connector factories are used to create connectors. They can be treated as preconfigured templates for connectors.
  name: Logto Connector factories API
  slug: logto-connector-factories-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Connectors are the bridge between Logto and other third-party vendors who provide short message service (SMS), email service, or user information on wildly accepted social media. To learn more about c
  name: Logto Connectors API
  slug: logto-connectors-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for managing custom phrases that allow you to customize the phrases displayed in the sign-in experience. See [Localized language](https://docs.logto.io/docs/recipes/customize-sie/localized-l
  name: Logto Custom phrases API
  slug: logto-custom-phrases-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: An admin feature used to create a customized user profile form, which is used to collect additional user information upon successful registrations.
  name: Logto Custom profile fields API
  slug: logto-custom-profile-fields-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints that power the dashboard page of Console to show the statistics of the current tenant.
  name: Logto Dashboard API
  slug: logto-dashboard-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Custom domain lets you present a consistent brand by having your own domain name on the sign-in and registration pages. See [🌍 Custom domain](https://docs.logto.io/docs/recipes/custom-domain/) for mor
  name: Logto Domains API
  slug: logto-domains-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Manage custom i18n email templates for various types of emails, such as sign-in verification codes and password resets.
  name: Logto Email templates API
  slug: logto-email-templates-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: The Experience endpoints allow end-users to interact with Logto for identity verification and profile completion.
  name: Logto Experience API
  slug: logto-experience-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Hook enables you to effortlessly receive real-time updates regarding specific events, such as user registration, sign-in, or password reset. See [🪝 Webhooks] to get started and learn more.
  name: Logto Hooks API
  slug: logto-hooks-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Account routes provide functionality for managing user profile for the end user to interact directly with access tokens.
  name: Logto My account API
  slug: logto-my-account-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: One-time tokens are used for various authentication and verification purposes. They are typically sent via email and have an expiration time.
  name: Logto One-time tokens API
  slug: logto-one-time-tokens-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Organization invitations are used to invite users to join an organization. They are sent via email and contain a link that the user can click to accept the invitation and join the organization.
  name: Logto Organization invitations API
  slug: logto-organization-invitations-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Organization roles are used to define a set of organization scopes that can be assigned to users. Every organization role is a part of the organization template. Organization roles will only be meanin
  name: Logto Organization roles API
  slug: logto-organization-roles-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: 'Organization scopes (permissions) are used to define actions that can be performed on a organization. Every organization scope is a part of the organization template. Organization scopes will only be '
  name: Logto Organization scopes API
  slug: logto-organization-scopes-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Organization is a concept that brings together multiple identities (mostly users). Logto supports multiple organizations, and each organization can have multiple users. Every organization shares the s
  name: Logto Organizations API
  slug: logto-organizations-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Resources (API resources) represent the APIs that you want to protect with Logto. Each resource has a unique indicator (URI) and a set of scopes (permissions). The resources will be used in the author
  name: Logto Resources API
  slug: logto-resources-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Role management for API resource RBAC (role-based access control). See [🔐 Role-based access control (RBAC)](https://docs.logto.io/docs/recipes/rbac/) to get started with role-based access control.
  name: Logto Roles API
  slug: logto-roles-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: SAML (Security Assertion Markup Language) applications represent applications that use SAML protocol for single sign-on (SSO). These endpoints allow you to manage SAML applications, including their co
  name: Logto SAML applications API
  slug: logto-saml-applications-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for SAML (Security Assertion Markup Language) applications auth flow.
  name: Logto SAML applications auth flow API
  slug: logto-saml-applications-auth-flow-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Secrets are used to store sensitive information such as API keys, third-party tokens, and other confidential data in Logto's Secret Vault.
  name: Logto Secrets API
  slug: logto-secrets-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Sentinel activities are used to track and manage user authentication attempts, including successful and failed attempts. Based on your sentinel policy settings, Logto will automatically block users af
  name: Logto Sentinel activities API
  slug: logto-sentinel-activities-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for customizing Logto sign-in experience. See [🎨 Customize sign-in experience](https://docs.logto.io/docs/recipes/customize-sie/) to learn more about how the configuration works and reflects
  name: Logto Sign-in experience API
  slug: logto-sign-in-experience-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for SSO (single sign-on) connector providers. SSO connector providers provide the metadata and configuration templates for creating SSO connectors.
  name: Logto SSO connector providers API
  slug: logto-sso-connector-providers-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for managing single sign-on (SSO) connectors. Your sign-in experience can use these well-configured SSO connectors to authenticate users and sync user attributes from external identity provi
  name: Logto SSO connectors API
  slug: logto-sso-connectors-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for health check.
  name: Logto Status API
  slug: logto-status-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: The subject token API provides the ability to create a new subject token for the use of impersonating the user.
  name: Logto Subject tokens API
  slug: logto-subject-tokens-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for the Swagger JSON document.
  name: Logto Swagger.json API
  slug: logto-swagger-json-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for system constants and information.
  name: Logto Systems API
  slug: logto-systems-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for managing user uploaded assets.
  name: Logto User assets API
  slug: logto-user-assets-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for user management. Including creating, updating, deleting, and querying users with flexible filters. In addition to the endpoints, see [🧑‍🚀 Manage users](https://docs.logto.io/docs/recipes
  name: Logto Users API
  slug: logto-users-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for handling verification codes. It is helpful when building a custom profile page in your app. See [👤 User profile](https://docs.logto.io/docs/recipes/user-profile/#optional-validate-verifi
  name: Logto Verification codes API
  slug: logto-verification-codes-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Endpoints for creating and validating verification records, which can be used in Profile routes.
  name: Logto Verifications API
  slug: logto-verifications-api
- baseURL: https://[tenant_id].logto.app/
  baseurl_source: spec
  description: Well-Known routes provide information and resources that can be discovered by clients without the need for authentication.
  name: Logto Well-known API
  slug: logto-well-known-api
artifact_total: 87
collections:
- collection_type: open
  name: Logto API references Account center API
  slug: open-logto-account-center-api
- collection_type: open
  name: Logto API references Account center Applications API
  slug: open-logto-applications-api
- collection_type: open
  name: Logto API references Account center Audit logs API
  slug: open-logto-audit-logs-api
- collection_type: open
  name: Logto API references Account center Authn API
  slug: open-logto-authn-api
- collection_type: open
  name: Logto API references Account center Captcha provider API
  slug: open-logto-captcha-provider-api
- collection_type: open
  name: Logto API references Account center Configs API
  slug: open-logto-configs-api
- collection_type: open
  name: Logto API references Account center Connector factories API
  slug: open-logto-connector-factories-api
- collection_type: open
  name: Logto API references Account center Connectors API
  slug: open-logto-connectors-api
- collection_type: open
  name: Logto API references Account center Custom phrases API
  slug: open-logto-custom-phrases-api
- collection_type: open
  name: Logto API references Account center Custom profile fields API
  slug: open-logto-custom-profile-fields-api
- collection_type: open
  name: Logto API references Account center Dashboard API
  slug: open-logto-dashboard-api
- collection_type: open
  name: Logto API references Account center Domains API
  slug: open-logto-domains-api
- collection_type: open
  name: Logto API references Account center Email templates API
  slug: open-logto-email-templates-api
- collection_type: open
  name: Logto API references Account center Experience API
  slug: open-logto-experience-api
- collection_type: open
  name: Logto API references Account center Hooks API
  slug: open-logto-hooks-api
- collection_type: open
  name: Logto API references Account center My account API
  slug: open-logto-my-account-api
- collection_type: open
  name: Logto API references Account center One-time tokens API
  slug: open-logto-one-time-tokens-api
- collection_type: open
  name: Logto API references Account center Organization invitations API
  slug: open-logto-organization-invitations-api
- collection_type: open
  name: Logto API references Account center Organization roles API
  slug: open-logto-organization-roles-api
- collection_type: open
  name: Logto API references Account center Organization scopes API
  slug: open-logto-organization-scopes-api
- collection_type: open
  name: Logto API references Account center Organizations API
  slug: open-logto-organizations-api
- collection_type: open
  name: Logto API references Account center Resources API
  slug: open-logto-resources-api
- collection_type: open
  name: Logto API references Account center Roles API
  slug: open-logto-roles-api
- collection_type: open
  name: Logto API references Account center SAML applications API
  slug: open-logto-saml-applications-api
- collection_type: open
  name: Logto API references Account center SAML applications auth flow API
  slug: open-logto-saml-applications-auth-flow-api
- collection_type: open
  name: Logto API references Account center Secrets API
  slug: open-logto-secrets-api
- collection_type: open
  name: Logto API references Account center Sentinel activities API
  slug: open-logto-sentinel-activities-api
- collection_type: open
  name: Logto API references Account center Sign-in experience API
  slug: open-logto-sign-in-experience-api
- collection_type: open
  name: Logto API references Account center SSO connector providers API
  slug: open-logto-sso-connector-providers-api
- collection_type: open
  name: Logto API references Account center SSO connectors API
  slug: open-logto-sso-connectors-api
- collection_type: open
  name: Logto API references Account center Status API
  slug: open-logto-status-api
- collection_type: open
  name: Logto API references Account center Subject tokens API
  slug: open-logto-subject-tokens-api
- collection_type: open
  name: Logto API references Account center Swagger.json API
  slug: open-logto-swagger-json-api
- collection_type: open
  name: Logto API references Account center Systems API
  slug: open-logto-systems-api
- collection_type: open
  name: Logto API references Account center User assets API
  slug: open-logto-user-assets-api
- collection_type: open
  name: Logto API references Account center Users API
  slug: open-logto-users-api
- collection_type: open
  name: Logto API references Account center Verification codes API
  slug: open-logto-verification-codes-api
- collection_type: open
  name: Logto API references Account center Verifications API
  slug: open-logto-verifications-api
- collection_type: open
  name: Logto API references Account center Well-known API
  slug: open-logto-well-known-api
common:
- group: commercial
  href: https://artifacts.apis.io/logto/finops/logto-finops.yml
  title: ''
  type: FinOps
  url: finops/logto-finops.yml
- group: operate
  href: https://artifacts.apis.io/logto/rate-limits/logto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logto-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://logto.io/pricing
- group: commercial
  href: https://artifacts.apis.io/logto/plans/logto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logto-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/logto/capabilities/logto-capability-edges.yml
  title: Logto Business Capability Map
  type: CapabilityMap
  url: capabilities/logto-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/logto-io/logto/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/logto-io/logto/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/logto-io/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/logto-io/logto/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: MPL-2.0
  type: License
  url: https://github.com/logto-io/logto/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/logto/agentic-access/logto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/logto/security/logto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/logto/authentication/logto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logto-authentication.yml
- group: auth
  href: https://artifacts.apis.io/logto/scopes/logto-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/logto-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/logto
- group: company
  title: ''
  type: Website
  url: https://logto.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.logto.io
- group: docs
  title: ''
  type: OpenAPI
  url: https://openapi.logto.io/source.yaml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logto-io
- group: agent
  title: ''
  type: LlmsText
  url: https://openapi.logto.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.logto.io/rss.xml
created: '2026-03-25'
description: Logto is an open source identity infrastructure platform with authentication, authorization, user management, and multi-tenancy supporting OIDC, OAuth, and SAML.
finops:
- has_sources: true
  method: derived
  name: Logto Finops
  primary_unit: subscription
  service_category: ''
  slug: logto-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/logto.png
layout: provider
modified: '2026-09-16'
name: Logto
nav: Providers
network: true
overview: 'Logto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Account center API, Applications API, Audit logs API, and 36 more. Tagged areas include Authentication, Authorization, Identity, OpenID Connect, and OAuth.


  The Logto catalog on APIs.io includes 1 Spectral governance ruleset.


  Logto''s developer surface includes pricing, authentication, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Logto Plans Pricing
  plan_count: 3
  slug: logto-plans-pricing
- name: Logto Price Estimates
  plan_count: 0
  slug: logto-price-estimates
random_paper: 29
rate_limits:
- limit_count: 1
  name: Logto Rate Limits
  slug: logto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Logto API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 8
  slug: logto-rules
scopes:
- name: Logto Scopes
  scope_count: 1
  slug: logto-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: base
      contribution: 3.51
      facet: open_source
      score: 73.2
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 38.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.5
    catalog_earned_first_party: 20.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 59.6
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 73.2
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 39
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/logto/logto-2026-06-20T184700.png
security:
- kind: authentication
  name: Logto Authentication
  slug: logto-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Logto Domain Security
  slug: logto-domain-security
  summary_line: TLSv1.3 · DMARC
slug: logto
tags:
- Authentication
- Authorization
- Identity
- OpenID Connect
- OAuth
- SAML
- Open Source
- Identity Federation
website: https://logto.io
---
