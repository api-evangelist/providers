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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 1
  name: Koyeb Agentic Access
  operation_count: 177
  slug: koyeb-agentic-access
  summary_line: 177 operations · 98 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The activity API from Koyeb — 3 operation(s) for activity.
  name: Koyeb Activity API
  phrasing_intents:
  - id: GetAccountActivities
    intent: List my account's activity
    question: What has happened on my Koyeb account recently?
  - id: ListActivities
    intent: List activities across the account
    question: Can I filter account-wide activities by type?
  - id: ListNotifications
    intent: List notifications
    question: Which notifications are unread?
  phrasing_ops: 3
  slug: koyeb-activity-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Apps API from Koyeb — 5 operation(s) for apps.
  name: Koyeb Apps API
  phrasing_intents:
  - id: ListAppEvents
    intent: List events for an app
    question: What events have happened on my app recently?
  - id: ListApps
    intent: List apps in a project
    question: Which apps do I have in a project?
  - id: CreateApp
    intent: Create an app
    question: How do I create a new app?
  - id: GetApp
    intent: Get an app
    question: How do I look up one app by ID?
  - id: DeleteApp
    intent: Delete an app
    question: How do I delete an app?
  - id: UpdateApp
    intent: Update an app (PUT)
    question: Can I rename an app with a full update?
  - id: UpdateApp2
    intent: Update an app (PATCH)
    question: Can I pause an app with a partial update?
  - id: PauseApp
    intent: Pause an app
    question: Can I pause an app that is healthy or degraded?
  phrasing_ops: 9
  slug: koyeb-apps-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Archives API from Koyeb — 1 operation(s) for archives.
  name: Koyeb Archives API
  phrasing_intents:
  - id: CreateArchive
    intent: Get a signed URL to upload an archive
    question: How do I upload a new archive to Koyeb?
  phrasing_ops: 1
  slug: koyeb-archives-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The billing API from Koyeb — 3 operation(s) for billing.
  name: Koyeb Billing API
  phrasing_intents:
  - id: HasUnpaidInvoices
    intent: Check whether I have unpaid invoices
    question: Do I have any unpaid invoices?
  - id: Manage
    intent: Open the billing management page
    question: How do I manage my billing?
  - id: NextInvoice
    intent: Preview my next invoice
    question: What will my next invoice look like?
  phrasing_ops: 3
  slug: koyeb-billing-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  conformant_ops: 1
  description: The CatalogDatacenters API from Koyeb — 1 operation(s) for catalogdatacenters.
  name: Koyeb CatalogDatacenters API
  phrasing_intents:
  - id: ListDatacenters
    intent: List available datacenters
    question: Which datacenters can I deploy to?
  phrasing_ops: 1
  slug: koyeb-catalogdatacenters-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  conformant_ops: 0
  description: The CatalogInstances API from Koyeb — 2 operation(s) for cataloginstances.
  name: Koyeb CatalogInstances API
  phrasing_intents:
  - id: ListCatalogInstances
    intent: List public catalog instances
    question: What public catalog instances are available to deploy?
  - id: GetCatalogInstance
    intent: Get a public catalog instance
    question: What details does a specific public catalog instance offer?
  phrasing_ops: 2
  slug: koyeb-cataloginstances-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  conformant_ops: 1
  description: The CatalogInstanceUsage API from Koyeb — 1 operation(s) for cataloginstanceusage.
  name: Koyeb CatalogInstanceUsage API
  phrasing_intents:
  - id: ListUsage
    intent: List catalog usage
    question: How much have I used catalog instances in a region?
  phrasing_ops: 1
  slug: koyeb-cataloginstanceusage-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  conformant_ops: 1
  description: The CatalogRegions API from Koyeb — 2 operation(s) for catalogregions.
  name: Koyeb CatalogRegions API
  phrasing_intents:
  - id: ListRegions
    intent: List available regions
    question: Which regions can I deploy to?
  - id: GetRegion
    intent: Get a region's details
    question: What does a specific region offer?
  phrasing_ops: 2
  slug: koyeb-catalogregions-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Compose API from Koyeb — 1 operation(s) for compose.
  name: Koyeb Compose API
  phrasing_intents:
  - id: Compose
    intent: Create an app from a compose file
    question: How do I deploy an app from a compose file?
  phrasing_ops: 1
  slug: koyeb-compose-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Coupons API from Koyeb — 1 operation(s) for coupons.
  name: Koyeb Coupons API
  phrasing_intents:
  - id: RedeemCoupon
    intent: Redeem a coupon code
    question: How do I apply a coupon code to my account?
  - id: CheckCoupon
    intent: Check a coupon code
    question: Is a coupon code still valid?
  phrasing_ops: 2
  slug: koyeb-coupons-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Credentials API from Koyeb — 2 operation(s) for credentials.
  name: Koyeb Credentials API
  phrasing_intents:
  - id: ListCredentials
    intent: List API credentials
    question: Which API keys and tokens have I stored in Koyeb?
  - id: CreateCredential
    intent: Create an API credential
    question: How do I generate a new API key for my Koyeb organization?
  - id: GetCredential
    intent: Get an API credential
    question: What are the details of one credential?
  - id: DeleteCredential
    intent: Delete an API credential
    question: How do I revoke an API key?
  - id: UpdateCredential
    intent: Replace an API credential
    question: How do I overwrite an existing credential's token?
  - id: UpdateCredential2
    intent: Patch an API credential
    question: Can I rotate an existing credential's token without replacing the whole credential?
  phrasing_ops: 6
  slug: koyeb-credentials-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Deployments API from Koyeb — 5 operation(s) for deployments.
  name: Koyeb Deployments API
  phrasing_intents:
  - id: GetDeploymentScaling
    intent: Get a deployment's scaling settings
    question: How do I see the scaling configuration of a deployment?
  - id: ListDeploymentEvents
    intent: List events for a deployment
    question: What happened during a deployment's rollout?
  - id: ListDeployments
    intent: List deployments
    question: Which deployments are running on my app?
  - id: GetDeployment
    intent: Get a deployment
    question: How do I look up one deployment by id?
  - id: CancelDeployment
    intent: Cancel a pending deployment
    question: Can I cancel a deployment that is still provisioning?
  phrasing_ops: 5
  slug: koyeb-deployments-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The DockerHelper API from Koyeb — 1 operation(s) for dockerhelper.
  name: Koyeb DockerHelper API
  phrasing_intents:
  - id: VerifyDockerImage
    intent: Check whether a Docker image is reachable
    question: Is a Docker image I want to deploy reachable from Koyeb?
  phrasing_ops: 1
  slug: koyeb-dockerhelper-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Domains API from Koyeb — 3 operation(s) for domains.
  name: Koyeb Domains API
  phrasing_intents:
  - id: ListDomains
    intent: List custom domains
    question: Which custom domains do I have attached to my apps?
  - id: CreateDomain
    intent: Add a custom domain
    question: How do I point a custom domain at my app?
  - id: GetDomain
    intent: Get a custom domain
    question: What app and status does a specific domain have?
  - id: DeleteDomain
    intent: Remove a custom domain
    question: How do I detach a custom domain from my app?
  - id: UpdateDomain
    intent: Attach or detach a custom domain
    question: How do I point a custom domain at a different app?
  - id: RefreshDomainStatus
    intent: Refresh a custom domain's status
    question: How do I force Koyeb to recheck a custom domain's DNS?
  phrasing_ops: 6
  slug: koyeb-domains-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Instances API from Koyeb — 4 operation(s) for instances.
  name: Koyeb Instances API
  phrasing_intents:
  - id: ListInstanceEvents
    intent: List events for instances
    question: What events have happened on my instances recently?
  - id: ListInstances
    intent: List instances
    question: Which instances are running on my app?
  - id: GetInstance
    intent: Get an instance
    question: What is the status of a specific instance?
  - id: ExecCommand
    intent: Run a command on an instance over a websocket
    question: How do I run a shell command on an instance through a websocket?
  phrasing_ops: 4
  slug: koyeb-instances-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Intercom API from Koyeb — 1 operation(s) for intercom.
  name: Koyeb Intercom API
  phrasing_intents:
  - id: GetIntercomProfile
    intent: Get my Intercom profile
    question: What Intercom profile does my Koyeb account use?
  phrasing_ops: 1
  slug: koyeb-intercom-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The invite API from Koyeb — 1 operation(s) for invite.
  name: Koyeb Invite API
  phrasing_intents:
  - id: CreateInvite
    intent: Invite a user to my account (deprecated)
    question: Can I still invite people to my Koyeb account with the old invite endpoint?
  phrasing_ops: 1
  slug: koyeb-invite-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Logs API from Koyeb — 2 operation(s) for logs.
  name: Koyeb Logs API
  phrasing_intents:
  - id: QueryLogs
    intent: Query historical logs
    question: Can I search my app's logs for a keyword?
  - id: TailLogs
    intent: Follow logs in real time
    question: How do I stream logs as they arrive?
  phrasing_ops: 2
  slug: koyeb-logs-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Metrics API from Koyeb — 1 operation(s) for metrics.
  name: Koyeb Metrics API
  phrasing_intents:
  - id: GetMetrics
    intent: Get metrics for a service instance
    question: How do I pull CPU and memory metrics for one of my services?
  phrasing_ops: 1
  slug: koyeb-metrics-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The organization API from Koyeb — 12 operation(s) for organization.
  name: Koyeb Organization API
  phrasing_intents:
  - id: GetGithubInstallation
    intent: Get the GitHub installation configuration
    question: What is the current GitHub installation configuration for my organization?
  - id: GithubInstallation
    intent: Start the GitHub installation
    question: How do I install the GitHub app on my organization?
  - id: CreateOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: GetOrganization
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: DeleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: UpdateOrganization
    intent: Update an organization's details
    question: How do I change an organization's address or VAT number?
  - id: UpdateOrganization2
    intent: Patch an organization's details
    question: Can I patch an organization's address fields without touching the rest?
  - id: CreateAccessToken
    intent: Create a short-lived access token
    question: How do I generate a short-lived token scoped to an organization?
  phrasing_ops: 20
  slug: koyeb-organization-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The OrganizationConfirmations API from Koyeb — 1 operation(s) for organizationconfirmations.
  name: Koyeb OrganizationConfirmations API
  phrasing_intents:
  - id: ConfirmOrganizationAction
    intent: Confirm an organization confirmation
    question: How do I confirm a pending organization action?
  phrasing_ops: 1
  slug: koyeb-organizationconfirmations-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The PersistentVolumes API from Koyeb — 3 operation(s) for persistentvolumes.
  name: Koyeb PersistentVolumes API
  phrasing_intents:
  - id: ListPersistentVolumeEvents
    intent: List events for persistent volumes
    question: What happened to my persistent volumes over time?
  - id: ListPersistentVolumes
    intent: List persistent volumes
    question: Which persistent volumes exist in my project?
  - id: CreatePersistentVolume
    intent: Create a persistent volume
    question: How do I create a persistent volume for my service?
  - id: GetPersistentVolume
    intent: Get a persistent volume
    question: What is the size and status of one persistent volume?
  - id: DeletePersistentVolume
    intent: Delete a persistent volume
    question: How do I delete a persistent volume I no longer need?
  - id: UpdatePersistentVolume
    intent: Resize or rename a persistent volume
    question: How do I resize an existing persistent volume?
  phrasing_ops: 6
  slug: koyeb-persistentvolumes-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Profile API from Koyeb — 17 operation(s) for profile.
  name: Koyeb Profile API
  phrasing_intents:
  - id: GetIdenfyToken
    intent: Start an ID verification session
    question: How do I begin an iDenfy identity verification session?
  - id: ClearIdenfyVerificationResult
    intent: Mark an ID verification result as superseded
    question: How do I clear a previous iDenfy verification result?
  - id: LoginMethod
    intent: Check how an email logs in
    question: Which login method is set for my email address?
  - id: GetOAuthOptions
    intent: List OAuth providers for login
    question: Which OAuth providers can I sign in with?
  - id: OAuthCallback
    intent: Complete OAuth login with a provider
    question: How do I finish signing in with Google or GitHub?
  - id: GetCurrentOrganization
    intent: Get the user's current organization
    question: Which organization is my account currently in?
  - id: ListUserOrganizationInvitations
    intent: List organization invitations
    question: Which organization invitations have I received?
  - id: GetUserOrganizationInvitation
    intent: Get one organization invitation
    question: What are the details of a specific organization invitation?
  phrasing_ops: 23
  slug: koyeb-profile-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Projects API from Koyeb — 2 operation(s) for projects.
  name: Koyeb Projects API
  phrasing_intents:
  - id: ListProjects
    intent: List my Koyeb projects
    question: Which projects do I have in Koyeb?
  - id: CreateProject
    intent: Create a new project
    question: How do I create a new project?
  - id: GetProject
    intent: Get a project
    question: What are the details of one project?
  - id: DeleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: UpdateProject
    intent: Replace a project's details
    question: How do I overwrite a project's name and description?
  - id: UpdateProject2
    intent: Patch a project's details
    question: Can I change just a project's name without resending everything?
  phrasing_ops: 6
  slug: koyeb-projects-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Provisioning API from Koyeb — 2 operation(s) for provisioning.
  name: Koyeb Provisioning API
  phrasing_intents:
  - id: CreateStageAttempt
    intent: Start a provisioning stage attempt
    question: How do I record the start of a provisioning stage attempt?
  - id: DeclareStageProgress
    intent: Report a provisioning stage attempt's outcome
    question: How do I mark a provisioning stage attempt as failed?
  - id: DeclareStepProgress
    intent: Report progress on a provisioning step
    question: How do I report that a single step in a provisioning stage has finished?
  phrasing_ops: 3
  slug: koyeb-provisioning-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Quotas API from Koyeb — 1 operation(s) for quotas.
  name: Koyeb Quotas API
  phrasing_intents:
  - id: ReviewOrganizationCapacity
    intent: Review organization capacity (deprecated)
    question: Can I check my organization's capacity limits with the deprecated capacity endpoint?
  phrasing_ops: 1
  slug: koyeb-quotas-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The RegionalDeployments API from Koyeb — 3 operation(s) for regionaldeployments.
  name: Koyeb RegionalDeployments API
  phrasing_intents:
  - id: ListRegionalDeploymentEvents
    intent: List events for a regional deployment
    question: What happened during a regional deployment rollout?
  - id: ListRegionalDeployments
    intent: List regional deployments
    question: Which regions is my deployment replicated to?
  - id: GetRegionalDeployment
    intent: Get a regional deployment
    question: What is the status of one regional deployment?
  phrasing_ops: 3
  slug: koyeb-regionaldeployments-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Repositories API from Koyeb — 3 operation(s) for repositories.
  name: Koyeb Repositories API
  phrasing_intents:
  - id: ListBranches
    intent: List branches of a Git repository
    question: What branches exist in one of my Git repositories?
  - id: ListRepositories
    intent: List Git repositories
    question: Which Git repositories are connected to my Koyeb organization?
  - id: ResyncOrganization
    intent: Resync the organization's Git repositories
    question: How do I force Koyeb to refresh the list of Git repositories for my organization?
  phrasing_ops: 3
  slug: koyeb-repositories-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Search API from Koyeb — 1 operation(s) for search.
  name: Koyeb Search API
  phrasing_intents:
  - id: Search
    intent: Search the Koyeb platform
    question: How do I search my apps, services and deployments on Koyeb?
  phrasing_ops: 1
  slug: koyeb-search-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Secrets API from Koyeb — 3 operation(s) for secrets.
  name: Koyeb Secrets API
  phrasing_intents:
  - id: ListSecrets
    intent: List secrets
    question: Which secrets are stored in my Koyeb project?
  - id: CreateSecret
    intent: Create a secret
    question: How do I store a password or API key as a secret?
  - id: GetSecret
    intent: Get a secret
    question: What value is stored in a particular secret?
  - id: DeleteSecret
    intent: Delete a secret
    question: How do I remove a secret I no longer need?
  - id: UpdateSecret
    intent: Replace a secret's value
    question: How do I rotate a secret by overwriting its value?
  - id: UpdateSecret2
    intent: Patch a secret's value
    question: Can I change just a secret's value without touching the rest?
  - id: RevealSecret
    intent: Reveal a secret's value
    question: How do I read the actual value of a secret?
  phrasing_ops: 7
  slug: koyeb-secrets-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Services API from Koyeb — 8 operation(s) for services.
  name: Koyeb Services API
  phrasing_intents:
  - id: ListServiceEvents
    intent: List events for a service
    question: What happened to a service over time, like deployments or crashes?
  - id: ListServices
    intent: List services in an app or project
    question: Which services are running in my Koyeb app?
  - id: CreateService
    intent: Create a service
    question: How do I deploy a new service to Koyeb?
  - id: Autocomplete
    intent: Autocomplete a service definition
    question: Can Koyeb suggest a service definition from a partial one?
  - id: GetService
    intent: Get a service
    question: What is the definition of a specific service?
  - id: DeleteService
    intent: Delete a service
    question: How do I delete a service?
  - id: UpdateService
    intent: Replace a service's definition
    question: How do I fully replace a service's definition?
  - id: UpdateService2
    intent: Patch a service's fields
    question: Can I change just a service's metadata without replacing its definition?
  phrasing_ops: 14
  slug: koyeb-services-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Sessions API from Koyeb — 4 operation(s) for sessions.
  name: Koyeb Sessions API
  phrasing_intents:
  - id: Login
    intent: Log in to Koyeb
    question: How do I log in to Koyeb with my email and password?
  - id: Logout
    intent: Log out of Koyeb
    question: How do I log out of my Koyeb session?
  - id: RefreshToken
    intent: Refresh the session token
    question: Can I refresh my session token without logging in again?
  - id: NewSession
    intent: Start a session without an organization
    question: How do I create a session for the current user without switching organizations?
  phrasing_ops: 4
  slug: koyeb-sessions-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Snapshots API from Koyeb — 2 operation(s) for snapshots.
  name: Koyeb Snapshots API
  phrasing_intents:
  - id: ListSnapshots
    intent: List volume snapshots
    question: Which snapshots exist for a volume?
  - id: CreateSnapshot
    intent: Create a snapshot of a volume
    question: How do I take a snapshot of a volume?
  - id: GetSnapshot
    intent: Get a snapshot
    question: What is the status of a snapshot?
  - id: DeleteSnapshot
    intent: Delete a snapshot
    question: How do I delete a snapshot?
  - id: UpdateSnapshot
    intent: Rename a snapshot
    question: Can I rename an existing snapshot?
  phrasing_ops: 5
  slug: koyeb-snapshots-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The sso API from Koyeb — 2 operation(s) for sso.
  name: Koyeb SSO API
  phrasing_intents:
  - id: CannyAuth
    intent: Log in to Canny via SSO
    question: How do I sign in to Canny using SSO?
  - id: DiscourseAuth
    intent: Log in to Discourse via SSO
    question: How do I sign in to Discourse using SSO?
  phrasing_ops: 2
  slug: koyeb-sso-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Subscriptions API from Koyeb — 1 operation(s) for subscriptions.
  name: Koyeb Subscriptions API
  phrasing_intents:
  - id: GetSubscription
    intent: Get a subscription
    question: What are the details of a subscription?
  phrasing_ops: 1
  slug: koyeb-subscriptions-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Summary API from Koyeb — 1 operation(s) for summary.
  name: Koyeb Summary API
  phrasing_intents:
  - id: GetOrganizationSummary
    intent: Get an organization's usage summary
    question: How much has my organization used of its quota?
  phrasing_ops: 1
  slug: koyeb-summary-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Usages API from Koyeb — 2 operation(s) for usages.
  name: Koyeb Usages API
  phrasing_intents:
  - id: GetOrganizationUsage
    intent: Get overall organization usage
    question: How much has my organization used across all resources?
  - id: GetOrganizationUsageDetails
    intent: Get detailed usage breakdown
    question: Which resources consumed the most in my organization?
  phrasing_ops: 2
  slug: koyeb-usages-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Users API from Koyeb — 2 operation(s) for users.
  name: Koyeb Users API
  phrasing_intents:
  - id: DeleteUser
    intent: Delete a user (v1)
    question: How do I delete a user from Koyeb using the v1 API?
  - id: DeleteUserV2
    intent: Delete a user (v2)
    question: How do I delete a user with the v2 API?
  phrasing_ops: 2
  slug: koyeb-users-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The InstanceSnapshots API from Koyeb — 3 operation(s) for instancesnapshots.
  name: Koyeb Instance Snapshots API
  phrasing_intents:
  - id: ListInstanceSnapshotEvents
    intent: List events for an instance snapshot
    question: What happened during the creation of an instance snapshot?
  - id: ListInstanceSnapshots
    intent: List instance snapshots
    question: Which instance snapshots exist for my app?
  - id: CreateInstanceSnapshot
    intent: Take a snapshot of an instance
    question: How do I take a backup of an instance?
  - id: GetInstanceSnapshot
    intent: Get an instance snapshot
    question: What is the status of a particular instance snapshot?
  - id: DeleteInstanceSnapshot
    intent: Delete an instance snapshot
    question: How do I delete an old instance snapshot?
  phrasing_ops: 5
  slug: koyeb-instancesnapshots-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Test API from Koyeb — 2 operation(s) for test.
  name: Koyeb Test API
  phrasing_intents:
  - id: TestAnon
    intent: Test an anonymous call
    question: Can I call an endpoint without logging in?
  - id: TestAuth
    intent: Test an authenticated call
    question: How do I test a request that needs a token?
  phrasing_ops: 2
  slug: koyeb-test-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Organization Invitations API from Koyeb — 3 operation(s) for organization invitations.
  name: Koyeb Organization Invitations API
  phrasing_intents:
  - id: ListOrganizationInvitations
    intent: List organization invitations
    question: Which pending invitations have been sent to a user?
  - id: CreateOrganizationInvitation
    intent: Invite a user to an organization
    question: How do I invite a teammate to my organization by email?
  - id: GetOrganizationInvitation
    intent: Get an organization invitation
    question: What is the status of a specific organization invitation?
  - id: DeleteOrganizationInvitation
    intent: Revoke an organization invitation
    question: How do I cancel an invitation I sent to someone?
  - id: ResendOrganizationInvitation
    intent: Resend an organization invitation
    question: How do I send an invitation again to someone who didn't accept it?
  phrasing_ops: 5
  slug: koyeb-organization-invitations-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Organization Members API from Koyeb — 2 operation(s) for organization members.
  name: Koyeb Organization Members API
  phrasing_intents:
  - id: ListOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: RemoveOrganizationMember
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  phrasing_ops: 2
  slug: koyeb-organization-members-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Organization Quotas API from Koyeb — 1 operation(s) for organization quotas.
  name: Koyeb Organization Quotas API
  phrasing_intents:
  - id: GetQuotas
    intent: Get an organization's resource quotas
    question: What are my organization's resource quotas?
  phrasing_ops: 1
  slug: koyeb-organization-quotas-api
- baseURL: https://app.koyeb.com
  baseurl_source: declared
  description: The Payment Methods API from Koyeb — 3 operation(s) for payment methods.
  name: Koyeb Payment Methods API
  phrasing_intents:
  - id: ListPaymentMethods
    intent: List saved payment methods
    question: Which credit cards or bank accounts have I saved for payments?
  - id: CreatePaymentAuthorization
    intent: Authorize a new payment method
    question: How do I add a new credit card to my account?
  - id: GetPaymentMethod
    intent: Get a saved payment method
    question: What card details are saved on a particular payment method?
  - id: DeletePaymentMethod
    intent: Remove a saved payment method
    question: How do I delete a card I no longer use?
  - id: ConfirmPaymentAuthorization
    intent: Confirm a payment authorization
    question: How do I finish authorizing a card I just added?
  phrasing_ops: 5
  slug: koyeb-payment-methods-api
artifact_total: 97
collections:
- collection_type: open
  name: Koyeb Rest activity API
  slug: open-koyeb-activity-api
- collection_type: open
  name: Koyeb Rest activity Apps API
  slug: open-koyeb-apps-api
- collection_type: open
  name: Koyeb Rest activity Archives API
  slug: open-koyeb-archives-api
- collection_type: open
  name: Koyeb Rest activity billing API
  slug: open-koyeb-billing-api
- collection_type: open
  name: Koyeb Rest activity CatalogDatacenters API
  slug: open-koyeb-catalogdatacenters-api
- collection_type: open
  name: Koyeb Rest activity CatalogInstances API
  slug: open-koyeb-cataloginstances-api
- collection_type: open
  name: Koyeb Rest activity CatalogInstanceUsage API
  slug: open-koyeb-cataloginstanceusage-api
- collection_type: open
  name: Koyeb Rest activity CatalogRegions API
  slug: open-koyeb-catalogregions-api
- collection_type: open
  name: Koyeb Rest activity Compose API
  slug: open-koyeb-compose-api
- collection_type: open
  name: Koyeb Rest activity Coupons API
  slug: open-koyeb-coupons-api
- collection_type: open
  name: Koyeb Rest activity Credentials API
  slug: open-koyeb-credentials-api
- collection_type: open
  name: Koyeb Rest activity Deployments API
  slug: open-koyeb-deployments-api
- collection_type: open
  name: Koyeb Rest activity DockerHelper API
  slug: open-koyeb-dockerhelper-api
- collection_type: open
  name: Koyeb Rest activity Domains API
  slug: open-koyeb-domains-api
- collection_type: open
  name: Koyeb Rest activity Instances API
  slug: open-koyeb-instances-api
- collection_type: open
  name: Koyeb Rest activity Intercom API
  slug: open-koyeb-intercom-api
- collection_type: open
  name: Koyeb Rest activity invite API
  slug: open-koyeb-invite-api
- collection_type: open
  name: Koyeb Rest activity Logs API
  slug: open-koyeb-logs-api
- collection_type: open
  name: Koyeb Rest activity Metrics API
  slug: open-koyeb-metrics-api
- collection_type: open
  name: Koyeb Rest activity organization API
  slug: open-koyeb-organization-api
- collection_type: open
  name: Koyeb Rest activity OrganizationConfirmations API
  slug: open-koyeb-organizationconfirmations-api
- collection_type: open
  name: Koyeb Rest activity OrganizationInvitations API
  slug: open-koyeb-organizationinvitations-api
- collection_type: open
  name: Koyeb Rest activity OrganizationMembers API
  slug: open-koyeb-organizationmembers-api
- collection_type: open
  name: Koyeb Rest activity OrganizationQuotas API
  slug: open-koyeb-organizationquotas-api
- collection_type: open
  name: Koyeb Rest activity PaymentMethods API
  slug: open-koyeb-paymentmethods-api
- collection_type: open
  name: Koyeb Rest activity PersistentVolumes API
  slug: open-koyeb-persistentvolumes-api
- collection_type: open
  name: Koyeb Rest activity Profile API
  slug: open-koyeb-profile-api
- collection_type: open
  name: Koyeb Rest activity Projects API
  slug: open-koyeb-projects-api
- collection_type: open
  name: Koyeb Rest activity Provisioning API
  slug: open-koyeb-provisioning-api
- collection_type: open
  name: Koyeb Rest activity Quotas API
  slug: open-koyeb-quotas-api
- collection_type: open
  name: Koyeb Rest activity RegionalDeployments API
  slug: open-koyeb-regionaldeployments-api
- collection_type: open
  name: Koyeb Rest activity Repositories API
  slug: open-koyeb-repositories-api
- collection_type: open
  name: Koyeb Rest activity Search API
  slug: open-koyeb-search-api
- collection_type: open
  name: Koyeb Rest activity Secrets API
  slug: open-koyeb-secrets-api
- collection_type: open
  name: Koyeb Rest activity Services API
  slug: open-koyeb-services-api
- collection_type: open
  name: Koyeb Rest activity Sessions API
  slug: open-koyeb-sessions-api
- collection_type: open
  name: Koyeb Rest activity Snapshots API
  slug: open-koyeb-snapshots-api
- collection_type: open
  name: Koyeb Rest activity sso API
  slug: open-koyeb-sso-api
- collection_type: open
  name: Koyeb Rest activity Subscriptions API
  slug: open-koyeb-subscriptions-api
- collection_type: open
  name: Koyeb Rest activity Summary API
  slug: open-koyeb-summary-api
- collection_type: open
  name: Koyeb Rest activity Usages API
  slug: open-koyeb-usages-api
- collection_type: open
  name: Koyeb Rest activity Users API
  slug: open-koyeb-users-api
- collection_type: open
  name: Koyeb Rest API
  slug: open-koyeb
common:
- group: other
  href: https://artifacts.apis.io/koyeb/overlays/koyeb-organizationinvitations-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koyeb-organizationinvitations-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/koyeb/overlays/koyeb-organizationmembers-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koyeb-organizationmembers-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/koyeb/overlays/koyeb-organizationquotas-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koyeb-organizationquotas-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/koyeb/overlays/koyeb-paymentmethods-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koyeb-paymentmethods-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/koyeb/capabilities/koyeb-capability-edges.yml
  title: Koyeb Business Capability Map
  type: CapabilityMap
  url: capabilities/koyeb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/koyeb/agentic-access/koyeb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/koyeb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/koyeb/security/koyeb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koyeb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/koyeb/authentication/koyeb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/koyeb-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/koyeb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/koyeb
- group: company
  title: ''
  type: Website
  url: https://www.koyeb.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.koyeb.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.koyeb.com/docs/deploy
- group: build
  title: ''
  type: Integrations
  url: https://www.koyeb.com/partners
- group: company
  title: ''
  type: Blog
  url: https://www.koyeb.com/feed.xml
- group: build
  href: https://artifacts.apis.io/koyeb/packages/koyeb-packages.yml
  title: ''
  type: Packages
  url: packages/koyeb-packages.yml
- group: build
  href: https://artifacts.apis.io/koyeb/packages/koyeb-packages.yml
  title: ''
  type: SDKs
  url: packages/koyeb-packages.yml
- group: agent
  href: https://artifacts.apis.io/koyeb/mcp/koyeb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/koyeb-mcp.yml
- group: build
  href: https://artifacts.apis.io/koyeb/mcp/koyeb-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/koyeb-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/koyeb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/koyeb/llms/koyeb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koyeb-llms.txt
- group: design
  href: https://artifacts.apis.io/koyeb/conformance/koyeb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koyeb-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.koyeb.com/
- group: auth
  href: https://artifacts.apis.io/koyeb/security/koyeb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/koyeb-trust-center.yml
- group: design
  href: https://artifacts.apis.io/koyeb/errors/koyeb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/koyeb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/koyeb/lifecycle/koyeb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/koyeb-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.koyeb.com/
- group: design
  href: https://artifacts.apis.io/koyeb/conventions/koyeb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/koyeb-conventions.yml
- group: operate
  href: https://artifacts.apis.io/koyeb/changelog/koyeb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/koyeb-changelog.yml
- group: build
  href: https://artifacts.apis.io/koyeb/cli/koyeb-cli.yml
  title: ''
  type: CLI
  url: cli/koyeb-cli.yml
- group: design
  href: https://artifacts.apis.io/koyeb/components/koyeb-components.yml
  title: ''
  type: Components
  url: components/koyeb-components.yml
- group: design
  href: https://artifacts.apis.io/koyeb/data-model/koyeb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koyeb-data-model.yml
- group: start
  href: https://artifacts.apis.io/koyeb/sandbox/koyeb-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/koyeb-sandbox.yml
- group: start
  title: ''
  type: Console
  url: https://app.koyeb.com
- group: commercial
  href: https://artifacts.apis.io/koyeb/plans/koyeb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koyeb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/koyeb/rate-limits/koyeb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/koyeb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/koyeb/finops/koyeb-finops.yml
  title: ''
  type: FinOps
  url: finops/koyeb-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.koyeb.com/docs/reference/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.koyeb.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.koyeb.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.koyeb.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.koyeb.com/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.koyeb.com/docs/legal/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://koyeb.canny.io/
- group: operate
  title: ''
  type: Support
  url: https://slack.koyeb.com/
- group: operate
  title: ''
  type: Community
  url: https://community.koyeb.com/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/gokoyeb/koyeb/collection/y5r00xu/koyeb-rest-api
- group: operate
  title: ''
  type: SLA
  url: https://www.koyeb.com/docs/legal/sla
- group: commercial
  title: ''
  type: MasterServiceAgreement
  url: https://www.koyeb.com/docs/legal/msa
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.koyeb.com/docs/legal/data-processing-agreement
- group: other
  title: ''
  type: Customers
  url: https://www.koyeb.com/customers
- group: company
  title: ''
  type: Partners
  url: https://www.koyeb.com/partners
- group: commercial
  href: https://artifacts.apis.io/koyeb/terms/koyeb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/koyeb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/koyeb/privacy/koyeb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/koyeb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/koyeb/eligibility/koyeb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/koyeb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/koyeb/ai-preferences/koyeb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/koyeb-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/koyeb/koyeb-skills
created: '2025-01-08'
description: Koyeb is a developer-friendly serverless platform for deploying applications, Postgres databases, GPU workloads and isolated code-execution sandboxes across a global edge network. The Koyeb REST API is a Swagger 2.0 contract generated from protobuf services by grpc-gateway — 126 paths, 177 operations and 422 schemas, all under /v1 on https://app.koyeb.com — covering apps, services, deployments, regional deployments, instances, secrets, volumes, snapshots, domains, organizations, quotas, budgets and usage. Authentication is a single organization-wide bearer token with no scopes; the platform is also driven by a first-party Go CLI, JavaScript/Python/Go SDKs, Terraform and Pulumi providers, an MCP server, and sixteen published Agent Skills. Koyeb entered into a definitive agreement with Mistral AI in February 2026.
finops:
- has_sources: true
  method: derived
  name: Koyeb Finops
  primary_unit: hour
  service_category: ''
  slug: koyeb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/koyeb.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 15 tools listed.
  name: koyebApi
  slug: koyebapi
modified: '2026-08-17'
name: Koyeb
nav: Providers
network: true
overview: 'Koyeb publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Activity API, Apps API, Archives API, and 41 more. Tagged areas include Cloud Platform, Deployment, Platform-as-a-Service, Serverless, and Serverless GPU.


  The Koyeb catalog on APIs.io includes 1 Spectral governance ruleset.


  Koyeb''s developer surface includes authentication, documentation, getting-started guide, engineering blog, changelog, CLI, sandbox, and 50 more developer resources.'
plans:
- name: Koyeb Plans Pricing
  plan_count: 19
  slug: koyeb-plans-pricing
- name: Koyeb Price Estimates
  plan_count: 0
  slug: koyeb-price-estimates
random_paper: 18
rate_limits:
- limit_count: 1
  name: Koyeb Rate Limits
  slug: koyeb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Koyeb API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 10
  slug: koyeb-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.57
  coverage:
    artifact_dirs: 44
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 51.3
    developer_ergonomics: 76.7
    discoverability: 65.0
    operational_transparency: 50.0
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/koyeb/koyeb-2026-06-20T184145.png
security:
- kind: authentication
  name: Koyeb Authentication
  slug: koyeb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Koyeb Domain Security
  slug: koyeb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Koyeb Trust Center
  slug: koyeb-trust-center
  summary_line: SOC 2, ISO 27001
slug: koyeb
tags:
- Cloud Platform
- Deployment
- Platform-as-a-Service
- Serverless
- Serverless GPU
- AI Infrastructure
- Containers
- Developer Tools
- Compute
- Hosting
- PostgreSQL
- Sandbox
- Edge Network
- Infrastructure as Code
website: https://www.koyeb.com
---
