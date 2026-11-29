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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 362
  human_in_the_loop: 20
  name: Frontegg Agentic Access
  operation_count: 532
  slug: frontegg-agentic-access
  summary_line: 532 operations · 362 acting · 20 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.frontegg.com
  baseurl_source: declared
  description: AsyncAPI 2.6 description of Frontegg's outbound webhook surface. Covers authentication, MFA, user lifecycle, tenant lifecycle, group, application, plan, API token, account security, and SCIM provision
  name: Frontegg Webhooks
  slug: frontegg-webhooks
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Invitations API from Frontegg — 4 operation(s) for account invitations.
  name: Frontegg Account Invitations API
  slug: frontegg-account-invitations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Invitations Settings API from Frontegg — 5 operation(s) for account invitations settings.
  name: Frontegg Account Invitations Settings API
  slug: frontegg-account-invitations-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Migration API from Frontegg — 2 operation(s) for account migration.
  name: Frontegg Account Migration API
  slug: frontegg-account-migration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Roles API from Frontegg — 3 operation(s) for account roles.
  name: Frontegg Account Roles API
  slug: frontegg-account-roles-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Account Settings API from Frontegg — 2 operation(s) for account settings.
  name: Frontegg Account Settings API
  slug: frontegg-account-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Accounts API from Frontegg — 6 operation(s) for accounts.
  name: Frontegg Accounts API
  slug: frontegg-accounts-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The API Access Control API from Frontegg — 4 operation(s) for api access control.
  name: Frontegg API Access Control API
  slug: frontegg-api-access-control-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The API Access Control Configurations API from Frontegg — 1 operation(s) for api access control configurations.
  name: Frontegg API Access Control Configurations API
  slug: frontegg-api-access-control-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The API Token API from Frontegg — 2 operation(s) for api token.
  name: Frontegg API Token API
  slug: frontegg-api-token-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The API Tokens API from Frontegg — 5 operation(s) for api tokens.
  name: Frontegg API Tokens API
  slug: frontegg-api-tokens-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Applications Settings API from Frontegg — 13 operation(s) for applications settings.
  name: Frontegg Applications Settings API
  slug: frontegg-applications-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Core Settings API from Frontegg — 7 operation(s) for core settings.
  name: Frontegg Core Settings API
  slug: frontegg-core-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Custom Social OAuth Provider API from Frontegg — 2 operation(s) for custom social oauth provider.
  name: Frontegg Custom Social OAuth Provider API
  slug: frontegg-custom-social-oauth-provider-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Data Migration API from Frontegg — 5 operation(s) for data migration.
  name: Frontegg Data Migration API
  slug: frontegg-data-migration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Delegation API from Frontegg — 1 operation(s) for delegation.
  name: Frontegg Delegation API
  slug: frontegg-delegation-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Domain Restrictions API from Frontegg — 4 operation(s) for domain restrictions.
  name: Frontegg Domain Restrictions API
  slug: frontegg-domain-restrictions-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Email Configuration API from Frontegg — 2 operation(s) for email configuration.
  name: Frontegg Email Configuration API
  slug: frontegg-email-configuration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Email Templates API from Frontegg — 3 operation(s) for email templates.
  name: Frontegg Email Templates API
  slug: frontegg-email-templates-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Entitlements API from Frontegg — 3 operation(s) for entitlements.
  name: Frontegg Entitlements API
  slug: frontegg-entitlements-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Entitlements Check API from Frontegg — 3 operation(s) for entitlements check.
  name: Frontegg Entitlements Check API
  slug: frontegg-entitlements-check-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Feature Flags API from Frontegg — 2 operation(s) for feature flags.
  name: Frontegg Feature Flags API
  slug: frontegg-feature-flags-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Features API from Frontegg — 4 operation(s) for features.
  name: Frontegg Features API
  slug: frontegg-features-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The General API from Frontegg — 5 operation(s) for general.
  name: Frontegg General API
  slug: frontegg-general-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The IP Restrictions API from Frontegg — 5 operation(s) for ip restrictions.
  name: Frontegg IP Restrictions API
  slug: frontegg-ip-restrictions-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Lockout Policy API from Frontegg — 1 operation(s) for lockout policy.
  name: Frontegg Lockout Policy API
  slug: frontegg-lockout-policy-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The M2M Tokens API from Frontegg — 3 operation(s) for m2m tokens.
  name: Frontegg M2M Tokens API
  slug: frontegg-m2m-tokens-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Main API from Frontegg — 6 operation(s) for main.
  name: Frontegg Main API
  slug: frontegg-main-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Metrics API from Frontegg — 1 operation(s) for metrics.
  name: Frontegg Metrics API
  slug: frontegg-metrics-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The MFA API from Frontegg — 26 operation(s) for mfa.
  name: Frontegg MFA API
  slug: frontegg-mfa-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The MFA Configuration API from Frontegg — 1 operation(s) for mfa configuration.
  name: Frontegg MFA Configuration API
  slug: frontegg-mfa-configuration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The MFA Settings API from Frontegg — 2 operation(s) for mfa settings.
  name: Frontegg MFA Settings API
  slug: frontegg-mfa-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The OIDC Configurations API from Frontegg — 1 operation(s) for oidc configurations.
  name: Frontegg OIDC Configurations API
  slug: frontegg-oidc-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Password Settings API from Frontegg — 11 operation(s) for password settings.
  name: Frontegg Password Settings API
  slug: frontegg-password-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Passwordless API from Frontegg — 6 operation(s) for passwordless.
  name: Frontegg Passwordless API
  slug: frontegg-passwordless-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Permissions API from Frontegg — 4 operation(s) for permissions.
  name: Frontegg Permissions API
  slug: frontegg-permissions-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Permissions Categories API from Frontegg — 2 operation(s) for permissions categories.
  name: Frontegg Permissions Categories API
  slug: frontegg-permissions-categories-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Personal Tokens API from Frontegg — 4 operation(s) for personal tokens.
  name: Frontegg Personal Tokens API
  slug: frontegg-personal-tokens-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Plans API from Frontegg — 6 operation(s) for plans.
  name: Frontegg Plans API
  slug: frontegg-plans-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The ReBAC API from Frontegg — 9 operation(s) for rebac.
  name: Frontegg ReBAC API
  slug: frontegg-rebac-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Roles API from Frontegg — 4 operation(s) for roles.
  name: Frontegg Roles API
  slug: frontegg-roles-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SAML Configurations API from Frontegg — 2 operation(s) for saml configurations.
  name: Frontegg SAML Configurations API
  slug: frontegg-saml-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SCIM Configurations API from Frontegg — 2 operation(s) for scim configurations.
  name: Frontegg SCIM Configurations API
  slug: frontegg-scim-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SCIM Settings API from Frontegg — 1 operation(s) for scim settings.
  name: Frontegg SCIM Settings API
  slug: frontegg-scim-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Sessions Configuration API from Frontegg — 1 operation(s) for sessions configuration.
  name: Frontegg Sessions Configuration API
  slug: frontegg-sessions-configuration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Sessions Management API from Frontegg — 1 operation(s) for sessions management.
  name: Frontegg Sessions Management API
  slug: frontegg-sessions-management-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SMS API from Frontegg — 7 operation(s) for sms.
  name: Frontegg SMS API
  slug: frontegg-sms-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SMS Configuration API from Frontegg — 1 operation(s) for sms configuration.
  name: Frontegg SMS Configuration API
  slug: frontegg-sms-configuration-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SMS Templates API from Frontegg — 4 operation(s) for sms templates.
  name: Frontegg SMS Templates API
  slug: frontegg-sms-templates-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SSO Configurations API from Frontegg — 12 operation(s) for sso configurations.
  name: Frontegg SSO Configurations API
  slug: frontegg-sso-configurations-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The SSO Settings API from Frontegg — 6 operation(s) for sso settings.
  name: Frontegg SSO Settings API
  slug: frontegg-sso-settings-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Sub-accounts and Hierarchy API from Frontegg — 1 operation(s) for sub-accounts and hierarchy.
  name: Frontegg Sub-accounts and Hierarchy API
  slug: frontegg-sub-accounts-and-hierarchy-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Tenants_other API from Frontegg — 1 operation(s) for tenants_other.
  name: Frontegg Tenants_other API
  slug: frontegg-tenants-other-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Emails Policy API from Frontegg — 1 operation(s) for user emails policy.
  name: Frontegg User Emails Policy API
  slug: frontegg-user-emails-policy-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Groups API from Frontegg — 7 operation(s) for user groups.
  name: Frontegg User Groups API
  slug: frontegg-user-groups-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Management API from Frontegg — 42 operation(s) for user management.
  name: Frontegg User Management API
  slug: frontegg-user-management-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Pools API from Frontegg — 15 operation(s) for user pools.
  name: Frontegg User Pools API
  slug: frontegg-user-pools-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The User Sessions API from Frontegg — 3 operation(s) for user sessions.
  name: Frontegg User Sessions API
  slug: frontegg-user-sessions-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Users API from Frontegg — 25 operation(s) for users.
  name: Frontegg Users API
  slug: frontegg-users-api
- baseURL: https://api.frontegg.com/identity
  baseurl_source: declared
  description: The Users-applications Management API from Frontegg — 4 operation(s) for users-applications management.
  name: Frontegg Users-applications Management API
  slug: frontegg-users-applications-management-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Account Hierarchy API from Frontegg, for account hierarchy.
  name: Frontegg Account Hierarchy API
  slug: frontegg-account-hierarchy-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Accounts Settings API from Frontegg, for accounts settings.
  name: Frontegg Accounts Settings API
  slug: frontegg-accounts-settings-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The API (tenant) tokens API from Frontegg, for api (tenant) tokens.
  name: Frontegg API (tenant) tokens API
  slug: frontegg-api-tenant-tokens-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The env-auth_other API from Frontegg, for env-auth_other.
  name: Frontegg Env Auth Other API
  slug: frontegg-env-auth-other-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The M2M API from Frontegg, for m2m.
  name: Frontegg M2M API
  slug: frontegg-m2m-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The OIDC Configurations Details API from Frontegg, for oidc configurations details.
  name: Frontegg OIDC Configurations Details API
  slug: frontegg-oidc-configurations-details-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Permission categories API from Frontegg, for permission categories.
  name: Frontegg Permission categories API
  slug: frontegg-permission-categories-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Plans (Formerly Bundles) API from Frontegg, for plans (formerly bundles).
  name: Frontegg Plans (Formerly Bundles) API
  slug: frontegg-plans-formerly-bundles-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The SAML Configurations Details API from Frontegg, for saml configurations details.
  name: Frontegg SAML Configurations Details API
  slug: frontegg-saml-configurations-details-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The SCIM Setup API from Frontegg, for scim setup.
  name: Frontegg SCIM Setup API
  slug: frontegg-scim-setup-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Sub-accounts API from Frontegg, for sub-accounts.
  name: Frontegg Sub Accounts API
  slug: frontegg-sub-accounts-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Tenants (Accounts) API from Frontegg, for tenants (accounts).
  name: Frontegg Tenants (Accounts) API
  slug: frontegg-tenants-accounts-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Tenants migration API from Frontegg, for tenants migration.
  name: Frontegg Tenants migration API
  slug: frontegg-tenants-migration-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The User management (multi-app) API from Frontegg, for user management (multi-app).
  name: Frontegg User management (multi-app) API
  slug: frontegg-user-management-multi-app-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The User Phone Numbers API from Frontegg, for user phone numbers.
  name: Frontegg User Phone Numbers API
  slug: frontegg-user-phone-numbers-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The User sources (pools) API from Frontegg, for user sources (pools).
  name: Frontegg User sources (pools) API
  slug: frontegg-user-sources-pools-api
- baseURL: https://api.frontegg.com/auth/vendor
  baseurl_source: declared
  description: The Vendor-only user management API from Frontegg, for vendor-only user management.
  name: Frontegg Vendor-only user management API
  slug: frontegg-vendor-only-user-management-api
artifact_total: 212
asyncapis:
- description: AsyncAPI 2.6 description of Frontegg's outbound webhook surface. Frontegg signs each delivery with an `x-webhook-secret` header containing the configured signing secret, and treats any 2XX HTTP respon
  name: Frontegg Webhooks
  slug: frontegg-webhooks-asyncapi
collections:
- collection_type: open
  name: Multi-Apps Overview Account Invitations API
  slug: open-frontegg-account-invitations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Account Invitations Settings API
  slug: open-frontegg-account-invitations-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Account Migration API
  slug: open-frontegg-account-migration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Account Roles API
  slug: open-frontegg-account-roles-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Account Settings API
  slug: open-frontegg-account-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Accounts API
  slug: open-frontegg-accounts-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations API Access Control API
  slug: open-frontegg-api-access-control-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations API Access Control Configurations API
  slug: open-frontegg-api-access-control-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations API Token API
  slug: open-frontegg-api-token-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations API Tokens API
  slug: open-frontegg-api-tokens-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Applications Settings API
  slug: open-frontegg-applications-settings-api
- collection_type: open
  name: Multi-Apps Overview
  slug: open-frontegg-applications
- collection_type: open
  name: Multi-Apps Overview Account Invitations Approval Flows API
  slug: open-frontegg-approval-flows-api
- collection_type: open
  name: Audits Overview
  slug: open-frontegg-audits
- collection_type: open
  name: Multi-Apps Overview Account Invitations Authenticate With Env Credentials API
  slug: open-frontegg-authenticate-with-env-credentials-api
- collection_type: open
  name: Entitlements Agent (PDP)
  slug: open-frontegg-combined
- collection_type: open
  name: Multi-Apps Overview Account Invitations Core Settings API
  slug: open-frontegg-core-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Custom Social OAuth Provider API
  slug: open-frontegg-custom-social-oauth-provider-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Data Migration API
  slug: open-frontegg-data-migration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Delegation API
  slug: open-frontegg-delegation-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Domain Restrictions API
  slug: open-frontegg-domain-restrictions-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Email Configuration API
  slug: open-frontegg-email-configuration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Email Templates API
  slug: open-frontegg-email-templates-api
- collection_type: open
  name: Entitlements Agent (PDP)
  slug: open-frontegg-entitlements-agent
- collection_type: open
  name: Multi-Apps Overview Account Invitations Entitlements API
  slug: open-frontegg-entitlements-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Entitlements Check API
  slug: open-frontegg-entitlements-check-api
- collection_type: open
  name: Entitlements Overview
  slug: open-frontegg-entitlements
- collection_type: open
  name: Authenticate with env credentials
  slug: open-frontegg-env-auth
- collection_type: open
  name: Multi-Apps Overview Account Invitations Feature Flags API
  slug: open-frontegg-feature-flags-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Features API
  slug: open-frontegg-features-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations General API
  slug: open-frontegg-general-api
- collection_type: open
  name: Authentication and Identity Management
  slug: open-frontegg-identity
- collection_type: open
  name: Multi-Apps Overview Account Invitations IP Restrictions API
  slug: open-frontegg-ip-restrictions-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Lockout Policy API
  slug: open-frontegg-lockout-policy-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations M2M Tokens API
  slug: open-frontegg-m2m-tokens-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Main API
  slug: open-frontegg-main-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Metrics API
  slug: open-frontegg-metrics-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations MFA API
  slug: open-frontegg-mfa-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations MFA Configuration API
  slug: open-frontegg-mfa-configuration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations MFA Settings API
  slug: open-frontegg-mfa-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations OIDC Configurations API
  slug: open-frontegg-oidc-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Password Settings API
  slug: open-frontegg-password-settings-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Passwordless API
  slug: open-frontegg-passwordless-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Permissions API
  slug: open-frontegg-permissions-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Permissions Categories API
  slug: open-frontegg-permissions-categories-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Personal Tokens API
  slug: open-frontegg-personal-tokens-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Plans API
  slug: open-frontegg-plans-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations ReBAC API
  slug: open-frontegg-rebac-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Resources API
  slug: open-frontegg-resources-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Roles API
  slug: open-frontegg-roles-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SAML Configurations API
  slug: open-frontegg-saml-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SCIM Configurations API
  slug: open-frontegg-scim-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SCIM Settings API
  slug: open-frontegg-scim-settings-api
- collection_type: open
  name: SCIM Provisioning Overview
  slug: open-frontegg-scim
- collection_type: open
  name: Multi-Apps Overview Account Invitations Sessions Configuration API
  slug: open-frontegg-sessions-configuration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Sessions Management API
  slug: open-frontegg-sessions-management-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SMS API
  slug: open-frontegg-sms-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SMS Configuration API
  slug: open-frontegg-sms-configuration-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SMS Templates API
  slug: open-frontegg-sms-templates-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SSO Configurations API
  slug: open-frontegg-sso-configurations-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations SSO Settings API
  slug: open-frontegg-sso-settings-api
- collection_type: open
  name: Single Sign-On Overview
  slug: open-frontegg-sso
- collection_type: open
  name: Multi-Apps Overview Account Invitations Sub-accounts and Hierarchy API
  slug: open-frontegg-sub-accounts-and-hierarchy-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Sub-accounts API
  slug: open-frontegg-sub-accounts-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Tenants_other API
  slug: open-frontegg-tenants-other-api
- collection_type: open
  name: Account Management Overview
  slug: open-frontegg-tenants
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Emails Policy API
  slug: open-frontegg-user-emails-policy-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Groups API
  slug: open-frontegg-user-groups-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Management API
  slug: open-frontegg-user-management-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Pools API
  slug: open-frontegg-user-pools-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations User Sessions API
  slug: open-frontegg-user-sessions-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Users API
  slug: open-frontegg-users-api
- collection_type: open
  name: Multi-Apps Overview Account Invitations Users-applications Management API
  slug: open-frontegg-users-applications-management-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.frontegg.com/
- group: other
  href: https://artifacts.apis.io/frontegg/capabilities/frontegg-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/frontegg-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/frontegg/openapi-public/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/frontegg/openapi-public/releases
- group: agent
  href: https://artifacts.apis.io/frontegg/agentic-access/frontegg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frontegg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/frontegg/security/frontegg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontegg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/frontegg/authentication/frontegg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frontegg-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://frontegg.com
- group: start
  title: ''
  type: Signup
  url: https://frontegg-prod.us.frontegg.com/oauth/account/sign-up
- group: docs
  title: ''
  type: Documentation
  url: https://developers.frontegg.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.frontegg.com/ciam/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.frontegg.com/guides/getting-started/home
- group: commercial
  title: ''
  type: Pricing
  url: https://frontegg.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://frontegg.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.frontegg.com
- group: operate
  title: ''
  type: StatusAtom
  url: https://status.frontegg.com/history.atom
- group: operate
  title: ''
  type: StatusRSS
  url: https://status.frontegg.com/history.rss
- group: build
  title: ''
  type: GitHub
  url: https://github.com/frontegg
- group: docs
  title: ''
  type: OpenAPIRepository
  url: https://github.com/frontegg/openapi-public
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/frontegg-react
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/frontegg-nextjs
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/frontegg-angular
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/frontegg-vue
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/nodejs-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/python-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/frontegg-flutter
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/frontegg-ios-swift
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/frontegg-android-kotlin
- group: build
  title: ''
  type: SDKs
  url: https://github.com/frontegg/frontegg-ionic-capacitor
- group: build
  title: ''
  type: Tools
  url: https://github.com/frontegg/terraform-provider-frontegg
- group: build
  title: ''
  type: Tools
  url: https://github.com/frontegg/frontegg-mcp-server
- group: build
  title: ''
  type: Tools
  url: https://github.com/frontegg/harmor
- group: commercial
  href: https://artifacts.apis.io/frontegg/plans/frontegg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frontegg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/frontegg/rate-limits/frontegg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/frontegg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/frontegg/finops/frontegg-finops.yml
  title: ''
  type: FinOps
  url: finops/frontegg-finops.yml
- group: design
  href: https://artifacts.apis.io/frontegg/vocabulary/frontegg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frontegg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/frontegg/json-ld/frontegg-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/frontegg-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.frontegg.com/llms.txt
created: '2026-05-22'
description: Frontegg is a customer identity and access management (CIAM) platform for B2B SaaS. It provides self-serve authentication, multi-tenancy, role-based access control, single sign-on, SCIM provisioning, entitlements, and an admin portal that ships with the product. Frontegg publishes OpenAPI specifications for its Authentication and Identity, Account Management, Single Sign-On, SCIM Provisioning, Applications, Audits, Entitlements, Entitlements Agent (PDP), and Environment Authentication APIs, all served from regional gateway endpoints (api.frontegg.com, api.us.frontegg.com, api.au.frontegg.com, api.ca.frontegg.com).
examples:
- key_count: 7
  name: Frontegg Application Example
  slug: frontegg-application-example
- key_count: 9
  name: Frontegg Audit Event Example
  slug: frontegg-audit-event-example
- key_count: 4
  name: Frontegg Entitlement Check Request Example
  slug: frontegg-entitlement-check-request-example
- key_count: 4
  name: Frontegg Entitlement Check Response Example
  slug: frontegg-entitlement-check-response-example
- key_count: 6
  name: Frontegg Feature Flag Example
  slug: frontegg-feature-flag-example
- key_count: 4
  name: Frontegg Invite User Example
  slug: frontegg-invite-user-example
- key_count: 3
  name: Frontegg Login Request Example
  slug: frontegg-login-request-example
- key_count: 4
  name: Frontegg Login Response Example
  slug: frontegg-login-response-example
- key_count: 4
  name: Frontegg Mfa Enroll Example
  slug: frontegg-mfa-enroll-example
- key_count: 5
  name: Frontegg Permission Example
  slug: frontegg-permission-example
- key_count: 5
  name: Frontegg Plan Example
  slug: frontegg-plan-example
- key_count: 7
  name: Frontegg Role Example
  slug: frontegg-role-example
- key_count: 6
  name: Frontegg Scim Config Example
  slug: frontegg-scim-config-example
- key_count: 6
  name: Frontegg Sso Config Example
  slug: frontegg-sso-config-example
- key_count: 6
  name: Frontegg Tenant Example
  slug: frontegg-tenant-example
- key_count: 10
  name: Frontegg User Example
  slug: frontegg-user-example
- key_count: 3
  name: Frontegg Vendor Auth Example
  slug: frontegg-vendor-auth-example
finops:
- has_sources: true
  method: derived
  name: Frontegg Finops
  primary_unit: monthly active users
  service_category: ''
  slug: frontegg-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frontegg.png
json_schemas:
- name: ApplicationsResponse
  property_count: 18
  slug: frontegg-applications-applicationsresponse
- name: ApplicationsTenantAssignmentResponseV1
  property_count: 2
  slug: frontegg-applications-applicationstenantassignmentresponsev1
- name: AuditRequest
  property_count: 1
  slug: frontegg-audits-auditrequest
- name: EntitlementPlan
  property_count: 7
  slug: frontegg-entitlements-entitlementplan
- name: FeatureFlagDtoThin
  property_count: 8
  slug: frontegg-entitlements-featureflagdtothin
- name: PlanFeatureDto
  property_count: 4
  slug: frontegg-entitlements-planfeaturedto
- name: AddRolesToPermissionRequest
  property_count: 1
  slug: frontegg-identity-addrolestopermissionrequest
- name: CreateUserAccessTokenRequest
  property_count: 2
  slug: frontegg-identity-createuseraccesstokenrequest
- name: PasswordlessAuthenticationSmsOTCPreloginResponseDto
  property_count: 2
  slug: frontegg-identity-passwordlessauthenticationsmsotcpreloginresponsedto
- name: PermissionResponse
  property_count: 9
  slug: frontegg-identity-permissionresponse
- name: CreateSSOConfigurationRequestDto
  property_count: 14
  slug: frontegg-sso-createssoconfigurationrequestdto
- name: VendorSamlConfigurationResponse
  property_count: 0
  slug: frontegg-sso-vendorsamlconfigurationresponse
- name: CreateTenantRequest
  property_count: 14
  slug: frontegg-tenants-createtenantrequest
- name: UpdateSubTenantHierarchySettingsRequest
  property_count: 0
  slug: frontegg-tenants-updatesubtenanthierarchysettingsrequest
- name: UpdateTenantRequest
  property_count: 0
  slug: frontegg-tenants-updatetenantrequest
json_structures:
- name: Frontegg Application Structure
  property_count: 8
  slug: frontegg-application-structure
- name: Frontegg Audit Event Structure
  property_count: 10
  slug: frontegg-audit-event-structure
- name: Frontegg Entitlement Structure
  property_count: 7
  slug: frontegg-entitlement-structure
- name: Frontegg Permission Structure
  property_count: 6
  slug: frontegg-permission-structure
- name: Frontegg Plan Structure
  property_count: 7
  slug: frontegg-plan-structure
- name: Frontegg Role Structure
  property_count: 7
  slug: frontegg-role-structure
- name: Frontegg Scim Config Structure
  property_count: 6
  slug: frontegg-scim-config-structure
- name: Frontegg Sso Config Structure
  property_count: 7
  slug: frontegg-sso-config-structure
- name: Frontegg Tenant Structure
  property_count: 8
  slug: frontegg-tenant-structure
- name: Frontegg User Structure
  property_count: 12
  slug: frontegg-user-structure
- name: Frontegg Vendor Token Structure
  property_count: 3
  slug: frontegg-vendor-token-structure
jsonld:
- class_count: 34
  name: Frontegg Context
  property_count: 34
  slug: frontegg-context
layout: provider
modified: '2026-09-16'
name: Frontegg
nav: Providers
network: true
overview: 'Frontegg publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 77 APIs, including Webhooks, Account Invitations API, Account Invitations Settings API, and 74 more. Tagged areas include Authentication, Authorization, Identity and Access Management, CIAM, and B2B SaaS.


  The Frontegg catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 11 Spectral governance rulesets.


  Frontegg''s developer surface includes authentication, developer portal, signup flow, documentation, API reference, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: Frontegg Plans Pricing
  plan_count: 2
  slug: frontegg-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 8
  name: Frontegg Rate Limits
  slug: frontegg-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — applications rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-applications-rules
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Frontegg — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: frontegg-asyncapi-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — audits rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-audits-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — entitlements agent rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-entitlements-agent-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — entitlements rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-entitlements-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — env auth rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-env-auth-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — identity rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-identity-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Frontegg — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: frontegg-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — scim rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-scim-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — sso rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-sso-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Frontegg — tenants rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: frontegg-tenants-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 51.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.18
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.0
    catalog_earned_first_party: 8.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 42.6
    contract_governance: 27.3
    contract_quality: 60.3
    developer_ergonomics: 57.1
    discoverability: 78.6
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 37.2
      derived: 0
      marker_coverage: 25.9
      total: 224
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/frontegg/frontegg-2026-08-17T083542.png
security:
- kind: authentication
  name: Frontegg Authentication
  slug: frontegg-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Frontegg Domain Security
  slug: frontegg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frontegg
tags:
- Authentication
- Authorization
- Identity and Access Management
- CIAM
- B2B SaaS
- Multi-Tenancy
- RBAC
- SSO
- SCIM
- Entitlements
- OAuth
- OpenID Connect
- Identity Federation
website: https://www.frontegg.com/
---
