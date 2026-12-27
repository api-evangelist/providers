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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 40.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: User account, sign-in, sessions, settings
  name: LaserData Account API
  phrasing_intents:
  - id: get_account
    intent: Get my full account profile and memberships
    question: Which tenant and division am I a member of, and what role do I hold?
  - id: auth_callback
    intent: Complete the OAuth sign-in or sign-up callback
    question: What happens after I sign in with Google or GitHub?
  - id: create_intent
    intent: Start an OAuth sign-in or sign-up intent
    question: How do I begin signing in with Google or GitHub?
  - id: export_user_data
    intent: Export all my personal data for GDPR
    question: Can I download all my personal data held in LaserData?
  - id: link_account
    intent: Link another identity provider to my account
    question: How do I sign in with both Google and GitHub?
  - id: get_sessions
    intent: List my active sessions
    question: Which devices am I signed in to right now?
  - id: refresh_session
    intent: Extend my current session's expiry
    question: Can I keep my session alive without logging in again?
  - id: delete_sessions
    intent: Sign out everywhere due to a suspected leak
    question: How do I sign out of every device after a credential leak?
  phrasing_ops: 12
  slug: laserdata-account-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant API key management
  name: LaserData API Keys API
  phrasing_intents:
  - id: get_api_keys
    intent: List a tenant's API keys
    question: Which API keys exist for my tenant?
  - id: create_api_key
    intent: Create a tenant API key
    question: How do I create an API key for my tenant?
  - id: get_api_key_context
    intent: Inspect the calling API key's role
    question: What role and permissions does my current key have?
  - id: get_api_key
    intent: Get an API key's full metadata
    question: What role and permissions does a specific API key have?
  - id: delete_api_key
    intent: Revoke an API key
    question: How do I immediately revoke an API key?
  - id: update_api_key_security
    intent: Change an API key's IP allowlist
    question: How do I restrict an API key to certain IPs?
  phrasing_ops: 6
  slug: laserdata-api-keys-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant audit log + user activity
  name: LaserData Audit API
  phrasing_intents:
  - id: get_tenant_audit
    intent: Query a tenant's audit log
    question: Who changed what in my tenant's console last week?
  - id: get_tenant_audit_types
    intent: List audit event types
    question: Which event types appear in the tenant audit log?
  - id: get_user_activity
    intent: List my activity across tenants
    question: What have I signed in to or changed across my tenants?
  phrasing_ops: 3
  slug: laserdata-audit-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  conformant_ops: 0
  description: Pricing, billing reports, invoices
  name: LaserData Billing API
  phrasing_intents:
  - id: get_pricing
    intent: Get public pricing
    question: What plans and prices does LaserData offer?
  - id: get_billing_info
    intent: Get a tenant's billing recipient
    question: Who is the billing recipient on my account?
  - id: update_billing_info
    intent: Update a tenant's billing recipient
    question: How do I change the billing address on my account?
  - id: get_invoices
    intent: List a tenant's invoices
    question: What invoices have been issued to my account?
  - id: get_invoice
    intent: Get one invoice
    question: How much do I owe on a specific invoice?
  - id: download_invoice_pdf
    intent: Download an invoice as PDF
    question: Can I download an invoice as a PDF?
  - id: get_billing_reports
    intent: List a tenant's billing reports
    question: What usage and cost reports are available for my tenant?
  - id: get_billing_report
    intent: Get one billing report
    question: How much did each deployment cost me?
  phrasing_ops: 8
  slug: laserdata-billing-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: BYOC cloud accounts
  name: LaserData Cloud Accounts API
  phrasing_intents:
  - id: get_cloud_accounts
    intent: List a tenant's cloud accounts
    question: Which cloud accounts are registered for my tenant?
  - id: create_cloud_account
    intent: Register a cloud account for BYOC
    question: How do I register an AWS or GCP account for bring-your-own-cloud deployments?
  - id: get_cloud_account
    intent: Get a cloud account's details
    question: What provider type and settings does a registered cloud account have?
  - id: update_cloud_account
    intent: Update a cloud account
    question: Can I rename a cloud account or change its region?
  - id: delete_cloud_account
    intent: Delete a cloud account
    question: How do I remove a cloud account I no longer use?
  phrasing_ops: 5
  slug: laserdata-cloud-accounts-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Available clouds, regions, clusters, storages, tiers
  name: LaserData Clouds API
  phrasing_intents:
  - id: get_clouds
    intent: List cloud providers available to a tenant
    question: Which cloud providers, like AWS or GCP, can I deploy into for my tenant?
  - id: get_regions
    intent: List regions available in a cloud
    question: Which regions can I deploy into on AWS or GCP?
  - id: get_clusters
    intent: List cluster kinds available in a region
    question: Which cluster sizes and node counts can I deploy into a region?
  - id: get_storages
    intent: List storage options available in a region
    question: Which storage classes can I choose for a region's deployments?
  - id: get_tiers
    intent: List deployment tiers available in a region
    question: Which deployment tiers, like starter or enterprise, are available for a region?
  phrasing_ops: 5
  slug: laserdata-clouds-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Deployment connectors
  name: LaserData Connectors API
  phrasing_intents:
  - id: get_connectors
    intent: List connectors available to a deployment
    question: Which source and sink connectors can I activate on a deployment?
  - id: activate_connector
    intent: Activate a connector instance on a deployment
    question: How do I activate a new connector instance on a deployment?
  phrasing_ops: 2
  slug: laserdata-connectors-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Deployment lifecycle
  name: LaserData Deployments API
  phrasing_intents:
  - id: deploy_starter
    intent: Create a starter environment
    question: How do I get a starter environment up and running for my division?
  - id: get_deployments
    intent: List deployments in an environment
    question: Which deployments exist in my environment?
  - id: deploy_to_your_own_cloud
    intent: Deploy into my own AWS or GCP account
    question: Can I deploy LaserData into my own AWS or GCP account?
  - id: generate_byoc_setup
    intent: Get setup instructions for a BYOC deployment
    question: What do I need to provide before I can deploy into my own cloud?
  - id: deploy_to_managed_cloud
    intent: Create a managed deployment in an environment
    question: How do I create a LaserData-managed deployment inside an existing environment?
  - id: preview_deployment
    intent: Estimate the cost of a deployment
    question: How much would a deployment cost before I create it?
  - id: get_deployment
    intent: Get a deployment's details
    question: What cluster size, region and storage does my deployment use?
  - id: update_deployment
    intent: Protect or describe a deployment
    question: Can I turn on deletion hardening for a deployment?
  phrasing_ops: 13
  slug: laserdata-deployments-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant divisions
  name: LaserData Divisions API
  phrasing_intents:
  - id: get_divisions
    intent: List a tenant's divisions
    question: Which divisions exist inside my tenant?
  - id: create_division
    intent: Create a division
    question: How do I create a new division inside a tenant?
  - id: get_division
    intent: Get a division's details
    question: What is the description and billing email of one division?
  - id: update_division
    intent: Update a division
    question: Can I change a division's name or billing email?
  - id: delete_division
    intent: Delete a division
    question: How do I delete a division that still has environments or deployments?
  - id: get_division_summary
    intent: Summarize a division's environments and deployments
    question: How many environments and deployments does a division have?
  phrasing_ops: 6
  slug: laserdata-divisions-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Environments within a division
  name: LaserData Environments API
  phrasing_intents:
  - id: get_environments
    intent: List a division's environments
    question: Which environments exist in my division?
  - id: create_environment
    intent: Create an environment
    question: How do I create a new environment for API key scoping?
  - id: get_environment
    intent: Get an environment's details
    question: How many deployments are in an environment?
  - id: update_environment
    intent: Rename or protect an environment
    question: Can I rename an existing environment?
  - id: delete_environment
    intent: Delete an environment
    question: How do I delete an environment?
  phrasing_ops: 5
  slug: laserdata-environments-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant invitations
  name: LaserData Invitations API
  phrasing_intents:
  - id: get_invitations
    intent: List pending invitations to me
    question: Which tenant invitations have been sent to my email?
  - id: accept_invitation
    intent: Accept an invitation to a tenant
    question: How do I accept an invitation to join a tenant?
  - id: reject_invitation
    intent: Decline an invitation to a tenant
    question: Can I decline an invitation to a tenant without joining?
  - id: get_tenant_invitations
    intent: List invitations from a tenant
    question: Which invitations has my tenant sent out?
  - id: invite_member
    intent: Invite a member to a tenant
    question: How do I invite someone to a tenant?
  - id: delete_invitation
    intent: Revoke an outstanding invitation
    question: Can I revoke an invitation before it expires?
  phrasing_ops: 6
  slug: laserdata-invitations-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant members
  name: LaserData Members API
  phrasing_intents:
  - id: get_members
    intent: List members with roles and permissions
    question: Who are the active members of my tenant and what roles do they hold?
  - id: get_all_members
    intent: List all members for a picker
    question: Can I get every member of my tenant in one list for a user picker?
  - id: get_permissions
    intent: Get the tenant's permission catalog
    question: What permissions can I assign to members in my tenant?
  - id: update_member
    intent: Activate, deactivate or re-role a member
    question: How do I deactivate a member without deleting them?
  - id: delete_member
    intent: Remove a member's tenant membership
    question: How do I remove a member from my tenant?
  phrasing_ops: 5
  slug: laserdata-members-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Notification channels (email, slack, webhook)
  name: LaserData Notification Channels API
  phrasing_intents:
  - id: get_tenant_channels
    intent: List a tenant's notification channels
    question: Which Slack, webhook, email or SMS channels does my tenant own?
  - id: create_tenant_channel
    intent: Create a tenant notification channel
    question: How do I add a Slack channel for my tenant to receive notifications?
  - id: get_tenant_channel
    intent: Get a tenant notification channel
    question: What are the settings of one tenant-owned notification channel?
  - id: update_tenant_channel
    intent: Update a tenant notification channel
    question: Can I disable a tenant-owned notification channel without deleting it?
  - id: delete_tenant_channel
    intent: Delete a tenant notification channel
    question: How do I remove a tenant-owned channel and all its subscriptions?
  - id: test_tenant_channel
    intent: Send a test notification through a tenant channel
    question: Can I send a test message through a tenant-owned notification channel?
  - id: get_division_channels
    intent: List a division's notification channels
    question: Which channels does a division own?
  - id: create_division_channel
    intent: Create a division notification channel
    question: How do I add a webhook channel for a division?
  phrasing_ops: 12
  slug: laserdata-notification-channels-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Channel subscriptions to notification types
  name: LaserData Notification Subscriptions API
  phrasing_intents:
  - id: get_tenant_subscriptions
    intent: List a tenant's channel subscriptions
    question: Which tenants, divisions or environments subscribe to a tenant-owned channel?
  - id: set_tenant_subscriptions
    intent: Replace a tenant's channel subscriptions
    question: How do I overwrite every subscription on a tenant-owned channel?
  - id: create_tenant_subscription
    intent: Subscribe tenants to a tenant-owned channel
    question: How do I subscribe specific tenants to a tenant-owned channel?
  - id: get_tenant_subscription
    intent: Get a tenant-owned channel subscription
    question: What does one subscription on a tenant-owned channel look like?
  - id: delete_tenant_subscription
    intent: Unsubscribe tenants from a tenant-owned channel
    question: How do I stop tenants from receiving notifications on a tenant-owned channel?
  - id: get_division_subscriptions
    intent: List a division's channel subscriptions
    question: Which tenants or environments subscribe to a division-owned channel?
  - id: set_division_subscriptions
    intent: Replace a division's channel subscriptions
    question: How do I overwrite every subscription on a division-owned channel?
  - id: create_division_subscription
    intent: Subscribe tenants to a division-owned channel
    question: How do I subscribe specific tenants to a division-owned channel?
  phrasing_ops: 10
  slug: laserdata-notification-subscriptions-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Notifications listing
  name: LaserData Notifications API
  phrasing_intents:
  - id: get_notification_types
    intent: List notification event types
    question: Which notification event types can I subscribe to?
  - id: get_tenant_notifications
    intent: List notifications delivered to a tenant channel
    question: What notifications have been delivered to my tenant-owned channel?
  - id: get_division_notifications
    intent: List notifications delivered to a division channel
    question: What notifications has my division received on its channel?
  - id: get_user_notifications
    intent: List notifications delivered to a user channel
    question: What notifications has a specific user received on their channel?
  phrasing_ops: 4
  slug: laserdata-notifications-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Payment methods (Stripe)
  name: LaserData Payments API
  phrasing_intents:
  - id: create_setup_intent
    intent: Create a payment setup intent
    question: How do I collect a new card for a tenant?
  - id: get_payment_info
    intent: Get a tenant's payment method
    question: Which card is a tenant's current payment method?
  - id: remove_payment_method
    intent: Remove a tenant's payment method
    question: How do I remove a saved card from a tenant?
  phrasing_ops: 3
  slug: laserdata-payments-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant roles and permissions
  name: LaserData Roles API
  phrasing_intents:
  - id: get_roles
    intent: List roles in a tenant
    question: Which roles exist for my tenant?
  - id: add_role
    intent: Create a custom role
    question: How do I create a custom role with its own permission tree?
  - id: get_role
    intent: Get a role's details
    question: What permissions does a particular role grant?
  - id: update_role
    intent: Update a custom role
    question: Can I rename a custom role or change its permissions?
  - id: delete_role
    intent: Delete a custom role
    question: How do I delete a custom role I no longer need?
  - id: get_role_members
    intent: List members assigned to a role
    question: Who are the users assigned to a given role?
  - id: assign_role_members
    intent: Add users to a role
    question: How do I add existing users to a role?
  - id: revoke_role_members
    intent: Remove users from a role
    question: How do I take a user off a role without removing them from the tenant?
  phrasing_ops: 8
  slug: laserdata-roles-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant CRUD, config, structure
  name: LaserData Tenants API
  phrasing_intents:
  - id: get_tenants
    intent: List the tenants I belong to
    question: Which LaserData tenants am I a member of?
  - id: create_tenant
    intent: Create a new tenant
    question: How do I create a new tenant with myself as owner?
  - id: get_tenant
    intent: Get a tenant's details
    question: What is the status, plan and billing email of a tenant?
  - id: update_tenant
    intent: Update a tenant's details
    question: How do I rename a tenant or change its description?
  - id: delete_tenant
    intent: Permanently delete a tenant
    question: How do I permanently delete a tenant and everything in it?
  - id: get_tenant_config
    intent: Get a tenant's join and invitation policy
    question: Who can join my tenant and how?
  - id: update_tenant_config
    intent: Update a tenant's join and invitation policy
    question: How do I make my tenant invite-only?
  - id: leave_tenant
    intent: Leave a tenant
    question: How do I leave a tenant I no longer need?
  phrasing_ops: 11
  slug: laserdata-tenants-api
artifact_total: 60
asyncapis:
- description: ''
  name: Laserdata Notifications Webhooks
  slug: laserdata-notifications-webhooks
- description: ''
  name: Laserdata Webhooks
  slug: laserdata-webhooks
collections:
- collection_type: open
  name: LaserData Cloud Audit Account API
  slug: open-laserdata-account-api
- collection_type: open
  name: LaserData Cloud Audit Account API Keys API
  slug: open-laserdata-api-keys-api
- collection_type: open
  name: LaserData Cloud Account Audit API
  slug: open-laserdata-audit-api
- collection_type: open
  name: LaserData Cloud Audit Account Billing API
  slug: open-laserdata-billing-api
- collection_type: open
  name: LaserData Cloud Audit Account Cloud Accounts API
  slug: open-laserdata-cloud-accounts-api
- collection_type: open
  name: LaserData Cloud Audit Account Clouds API
  slug: open-laserdata-clouds-api
- collection_type: open
  name: LaserData Cloud Audit Account Connectors API
  slug: open-laserdata-connectors-api
- collection_type: open
  name: LaserData Cloud Audit Account Deployments API
  slug: open-laserdata-deployments-api
- collection_type: open
  name: LaserData Cloud Audit Account Divisions API
  slug: open-laserdata-divisions-api
- collection_type: open
  name: LaserData Cloud Audit Account Environments API
  slug: open-laserdata-environments-api
- collection_type: open
  name: LaserData Cloud Audit Account Invitations API
  slug: open-laserdata-invitations-api
- collection_type: open
  name: LaserData Cloud Audit Account Members API
  slug: open-laserdata-members-api
- collection_type: open
  name: LaserData Cloud Audit Account Notification Channels API
  slug: open-laserdata-notification-channels-api
- collection_type: open
  name: LaserData Cloud Audit Account Notification Subscriptions API
  slug: open-laserdata-notification-subscriptions-api
- collection_type: open
  name: LaserData Cloud Audit Account Notifications API
  slug: open-laserdata-notifications-api
- collection_type: open
  name: LaserData Cloud Audit Account Payments API
  slug: open-laserdata-payments-api
- collection_type: open
  name: LaserData Cloud Audit Account Roles API
  slug: open-laserdata-roles-api
- collection_type: open
  name: LaserData Cloud Audit Account Tenants API
  slug: open-laserdata-tenants-api
common:
- group: commercial
  href: https://artifacts.apis.io/laserdata/plans/laserdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laserdata-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/laserdata/overview
- group: other
  href: https://artifacts.apis.io/laserdata/capabilities/laserdata-capability-edges.yml
  title: LaserData Business Capability Map
  type: CapabilityMap
  url: capabilities/laserdata-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/laserdata/overlays/laserdata-audit-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/laserdata-audit-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://laserdata.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.laserdata.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://docs.laserdata.cloud
- group: docs
  title: ''
  type: APIReference
  url: https://api.laserdata.cloud/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.laserdata.cloud/getting-started/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://laserdata.cloud
- group: operate
  title: ''
  type: Support
  url: mailto:hey@laserdata.com
- group: company
  title: ''
  type: Blog
  url: https://laserdata.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laserdata
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laserdata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laserdata.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.laserdata.cloud
- group: agent
  href: https://artifacts.apis.io/laserdata/llms/laserdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laserdata-llms.txt
- group: build
  href: https://artifacts.apis.io/laserdata/packages/laserdata-packages.yml
  title: ''
  type: Packages
  url: packages/laserdata-packages.yml
- group: build
  href: https://artifacts.apis.io/laserdata/packages/laserdata-packages.yml
  title: ''
  type: SDKs
  url: packages/laserdata-packages.yml
- group: build
  href: https://artifacts.apis.io/laserdata/cli/laserdata-cli.yml
  title: ''
  type: CLI
  url: cli/laserdata-cli.yml
- group: auth
  href: https://artifacts.apis.io/laserdata/authentication/laserdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/laserdata-authentication.yml
- group: design
  href: https://artifacts.apis.io/laserdata/conventions/laserdata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/laserdata-conventions.yml
- group: design
  href: https://artifacts.apis.io/laserdata/conventions/laserdata-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/laserdata-conventions.yml
- group: design
  href: https://artifacts.apis.io/laserdata/errors/laserdata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/laserdata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/laserdata/lifecycle/laserdata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/laserdata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/laserdata/conformance/laserdata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laserdata-conformance.yml
- group: design
  href: https://artifacts.apis.io/laserdata/data-model/laserdata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/laserdata-data-model.yml
- group: start
  href: https://artifacts.apis.io/laserdata/sandbox/laserdata-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/laserdata-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/laserdata/changelog/laserdata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/laserdata-changelog.yml
- group: design
  href: https://artifacts.apis.io/laserdata/asyncapi/laserdata-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/laserdata-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/laserdata/well-known/laserdata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laserdata-well-known.yml
- group: agent
  href: https://artifacts.apis.io/laserdata/mcp/laserdata-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/laserdata-mcp.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/laserdata/laser-sdk/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/laserdata/security/laserdata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/laserdata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/laserdata/security/laserdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laserdata-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/laserdata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/laserdata/terms/laserdata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/laserdata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/laserdata/privacy/laserdata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/laserdata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/laserdata/eligibility/laserdata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/laserdata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/laserdata/ai-preferences/laserdata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/laserdata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/laserdata/data-license/laserdata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/laserdata-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/laserdata/laser-sdk-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/laserdata/laser-cli-claude
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://laserdata.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: LaserData is a hyper-efficient data streaming platform built in Rust for AI-native, real-time, and latency-sensitive workloads. Founded by the creators of Apache Iggy, LaserData packages the Iggy message-streaming engine — io_uring, thread-per-core, zero-copy deserialization, no garbage collection — as a managed cloud, BYOC, and on-premise product with sub-millisecond p99 latency and millions of messages per second per node. LaserData Cloud exposes a public REST control plane across three OpenAPI 3.1 services (Core, Audit, Notifier) covering tenants, divisions, environments, deployments, connectors, networking, API keys, roles and permissions, billing, notifications, and an immutable audit log, plus a per-deployment Supervisor API for configs, metrics, logs, diagnostic snapshots, and backups. The platform ships a first-party Rust SDK, a single-binary CLI with an interactive TUI, and an official Claude Code Agent Skill pack.
finops:
- has_sources: true
  method: derived
  name: LaserData Finops
  primary_unit: shared infrastructure deployment
  service_category: ''
  slug: laserdata-finops
  template: false
image: https://assets.laserdata.com/laserdata_dark.png
layout: provider
modified: '2026-07-19'
name: LaserData
nav: Providers
network: true
overview: 'LaserData publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, API Keys API, Audit API, and 15 more. Tagged areas include Streaming, Message Streaming, Event Streaming, Data Infrastructure, and Real-Time.


  The LaserData catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  LaserData''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, CLI, and 37 more developer resources.'
plans:
- name: LaserData Plans Pricing
  plan_count: 5
  slug: laserdata-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: LaserData Rate Limits
  slug: laserdata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: LaserData API Rules
  rule_count: 73
  severity_counts:
    error: 60
    hint: 0
    info: 4
    warn: 9
  slug: laserdata-rules
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.4
  coverage:
    artifact_dirs: 45
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 72.0
    developer_ergonomics: 87.2
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 68.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/laserdata/laserdata-2026-07-25T224540.png
security:
- kind: authentication
  name: LaserData Authentication
  slug: laserdata-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: LaserData Domain Security
  slug: laserdata-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LaserData Vulnerability Disclosure
  slug: laserdata-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: LaserData Trust Center
  slug: laserdata-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 14
skills:
- name: laser-access
  slug: laserdata-access
  url: https://artifacts.apis.io/laserdata/skills/laserdata-access.md
- name: laser-audit
  slug: laserdata-audit
  url: https://artifacts.apis.io/laserdata/skills/laserdata-audit.md
- name: laser-backup
  slug: laserdata-backup
  url: https://artifacts.apis.io/laserdata/skills/laserdata-backup.md
- name: laser-billing
  slug: laserdata-billing
  url: https://artifacts.apis.io/laserdata/skills/laserdata-billing.md
- name: laser-channel
  slug: laserdata-channel
  url: https://artifacts.apis.io/laserdata/skills/laserdata-channel.md
- name: laser-config
  slug: laserdata-config
  url: https://artifacts.apis.io/laserdata/skills/laserdata-config.md
- name: laser-context
  slug: laserdata-context
  url: https://artifacts.apis.io/laserdata/skills/laserdata-context.md
- name: laser-credentials
  slug: laserdata-credentials
  url: https://artifacts.apis.io/laserdata/skills/laserdata-credentials.md
- name: laser-debug
  slug: laserdata-debug
  url: https://artifacts.apis.io/laserdata/skills/laserdata-debug.md
- name: laser-deploy
  slug: laserdata-deploy
  url: https://artifacts.apis.io/laserdata/skills/laserdata-deploy.md
- name: laser-iam
  slug: laserdata-iam
  url: https://artifacts.apis.io/laserdata/skills/laserdata-iam.md
- name: laser-onboard
  slug: laserdata-onboard
  url: https://artifacts.apis.io/laserdata/skills/laserdata-onboard.md
- name: laser-snapshot
  slug: laserdata-snapshot
  url: https://artifacts.apis.io/laserdata/skills/laserdata-snapshot.md
- name: laser-troubleshoot
  slug: laserdata-troubleshoot
  url: https://artifacts.apis.io/laserdata/skills/laserdata-troubleshoot.md
slug: laserdata
tags:
- Streaming
- Message Streaming
- Event Streaming
- Data Infrastructure
- Real-Time
- Apache Iggy
- Rust
- Cloud Infrastructure
- AI Agents
- Observability
- Company
website: https://laserdata.com
---
