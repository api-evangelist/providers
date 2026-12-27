---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Add-ons API from Upsun — 1 operation(s) for add-ons.
  name: Upsun Add-ons API
  phrasing_intents:
  - id: get-org-addons
    intent: List an organization's add-ons
    question: Which add-ons are provisioned for my organization?
  phrasing_ops: 1
  slug: upsun-add-ons-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Alerts API from Upsun — 1 operation(s) for alerts.
  name: Upsun Alerts API
  phrasing_intents:
  - id: get-usage-alerts
    intent: List usage alerts for a subscription
    question: What usage alerts are configured for my subscription?
  - id: update-usage-alerts
    intent: Update usage alerts for a subscription
    question: How do I change the usage alert thresholds on a subscription?
  phrasing_ops: 2
  slug: upsun-alerts-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The API Tokens API from Upsun — 2 operation(s) for api tokens.
  name: Upsun API Tokens API
  phrasing_intents:
  - id: list-api-tokens
    intent: List a user's API tokens
    question: Which API tokens does a user have?
  - id: create-api-token
    intent: Create an API token
    question: How do I generate a new personal access token?
  - id: get-api-token
    intent: Look up one user's API token
    question: What scopes are attached to a user's API token?
  - id: delete-api-token
    intent: Delete an API token
    question: How do I revoke a personal access token?
  phrasing_ops: 4
  slug: upsun-api-tokens-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: Upsun provides native support for autoscaling, allowing your applications to automatically adjust based on resource usage. This ensures that your apps remain responsive under load while helping you op
  name: Upsun Autoscaling API
  phrasing_intents:
  - id: get-autoscaler-settings
    intent: Get autoscaling settings for an environment
    question: What autoscaling settings are configured for my environment?
  - id: post-autoscaler-settings
    intent: Replace autoscaling settings
    question: How do I set the autoscaling thresholds for all services at once?
  - id: patch-autoscaler-settings
    intent: Modify autoscaling settings
    question: Can I change just the scaling thresholds for one service?
  phrasing_ops: 3
  slug: upsun-autoscaling-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: User-supplied SSL/TLS certificates can be managed using these endpoints. You can now list and modify certificate provisioners using the `/projects/{projectId}/provisioners` and `/projects/{projectId}/
  name: Upsun Cert Management API
  phrasing_intents:
  - id: list-projects-certificates
    intent: List a project's SSL certificates
    question: Which SSL certificates are attached to my project?
  - id: create-projects-certificates
    intent: Add an SSL certificate to a project
    question: How do I upload a new SSL certificate to a project?
  - id: get-projects-certificates
    intent: Get an SSL certificate
    question: What certificate and key does a specific certificate ID hold?
  - id: update-projects-certificates
    intent: Update a certificate's chain or invalid flag
    question: Can I change the certificate chain on an existing certificate?
  - id: delete-projects-certificates
    intent: Delete an SSL certificate
    question: How do I remove an SSL certificate from a project?
  - id: list-projects-provisioners
    intent: List a project's certificate provisioners
    question: Which certificate provisioners are configured for my project?
  - id: get-projects-provisioners
    intent: Get a certificate provisioner
    question: What directory URL and email does a provisioner use?
  - id: update-projects-provisioners
    intent: Update a certificate provisioner
    question: Can I change the ACME directory URL a provisioner points to?
  phrasing_ops: 8
  slug: upsun-cert-management-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Connections API from Upsun — 2 operation(s) for connections.
  name: Upsun Connections API
  phrasing_intents:
  - id: list-login-connections
    intent: List a user's federated login connections
    question: Which SSO connections are linked to a user?
  - id: get-login-connection
    intent: Get one federated login connection
    question: How do I check a specific federated login connection?
  - id: delete-login-connection
    intent: Remove a federated login connection
    question: How do I unlink a federated login from a user?
  phrasing_ops: 3
  slug: upsun-connections-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Deployment API from Upsun — 2 operation(s) for deployment.
  name: Upsun Deployment API
  phrasing_intents:
  - id: list-projects-environments-deployments
    intent: Get a project environment's deployment configuration
    question: What does my project environment's deployment currently look like?
  - id: get-projects-environments-deployments
    intent: Get one environment deployment
    question: Can I fetch a single deployment configuration by its ID?
  phrasing_ops: 2
  slug: upsun-deployment-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: 'Upsun is capable of deploying the production environments of projects in multiple topologies: both in clusters of containers, and as dedicated virtual machines. This is an internal API that can only b'
  name: Upsun Deployment Target API
  phrasing_intents:
  - id: list-projects-deployments
    intent: List a project's deployment targets
    question: Which deployment targets are configured for my project?
  - id: create-projects-deployments
    intent: Set a project's deployment target
    question: How do I point a project at a new deployment target?
  - id: get-projects-deployments
    intent: Get one deployment target
    question: What does a specific deployment target configuration contain?
  - id: update-projects-deployments
    intent: Update a deployment target
    question: Can I change an existing deployment target's settings?
  - id: delete-projects-deployments
    intent: Delete a deployment target
    question: How do I remove a deployment target from a project?
  phrasing_ops: 5
  slug: upsun-deployment-target-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Discounts API from Upsun — 3 operation(s) for discounts.
  name: Upsun Discounts API
  phrasing_intents:
  - id: get-discount
    intent: Get an organization's discount
    question: What is the value of a specific organization discount?
  - id: get-type-allowance
    intent: Get the First Project Incentive value
    question: What is the value of the First Project Incentive discount?
  - id: list-org-discounts
    intent: List discounts granted to an organization
    question: Which discounts have been granted to my organization?
  phrasing_ops: 3
  slug: upsun-discounts-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to add, modify, or remove domains from a project. For more information on how domains function on Upsun, see the [Domains](https://docs.upsun.com/anchors/domains/custom/) s
  name: Upsun Domain Management API
  phrasing_intents:
  - id: list-projects-domains
    intent: List a project's user-specified domains
    question: Which user-added domains are attached to my project?
  - id: create-projects-domains
    intent: Add a domain to a project
    question: How do I point a custom domain at my project?
  - id: get-projects-domains
    intent: Get a project domain
    question: What are the details of one domain on my project?
  - id: update-projects-domains
    intent: Update a project domain
    question: Can I change the settings of a domain on my project?
  - id: delete-projects-domains
    intent: Remove a domain from a project
    question: How do I stop a custom domain pointing at my project?
  - id: list-projects-environments-domains
    intent: List an environment's user-specified domains
    question: Which user-added domains are attached to an environment?
  - id: create-projects-environments-domains
    intent: Add a domain to an environment
    question: How do I point a custom domain at a staging environment?
  - id: get-projects-environments-domains
    intent: Get an environment's domain
    question: How do I see which domain is attached to an environment?
  phrasing_ops: 10
  slug: upsun-domain-management-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Environment Activity API from Upsun — 3 operation(s) for environment activity.
  name: Upsun Environment Activity API
  phrasing_intents:
  - id: list-projects-environments-activities
    intent: List an environment's activity log
    question: What has happened on my staging environment recently?
  - id: get-projects-environments-activities
    intent: Get one environment activity entry
    question: What does a single environment activity record contain?
  - id: action-projects-environments-activities-cancel
    intent: Cancel an environment activity
    question: Can I stop an environment build or deploy that is still running?
  phrasing_ops: 3
  slug: upsun-environment-activity-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: On Upsun, an environment encompasses a single instance of your entire application stack, the services used by the application, the application's data storage, and the environment's backups. In general
  name: Upsun Environment API
  phrasing_intents:
  - id: list-projects-environments
    intent: List a project's environments
    question: What environments exist in my Platform.sh project?
  - id: get-environment
    intent: Get an environment's details
    question: How do I look up one environment's details by its ID?
  - id: update-environment
    intent: Update an environment
    question: Can I rename an environment or change its type?
  - id: delete-environment
    intent: Delete an environment
    question: How do I permanently delete an environment?
  - id: activate-environment
    intent: Activate an environment
    question: How do I turn an inactive environment back on?
  - id: branch-environment
    intent: Branch an environment
    question: How do I create a new environment as a branch of an existing one?
  - id: deactivate-environment
    intent: Deactivate an environment
    question: How do I stop an environment's services and data but keep the Git branch?
  - id: deploy-environment
    intent: Deploy an environment
    question: How do I manually deploy staged changes to an environment?
  phrasing_ops: 19
  slug: upsun-environment-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: A snapshot is a complete backup of an environment, including all the persistent data from all services running in an environment and all files present in mounted volumes. These endpoints can be used t
  name: Upsun Environment Backups API
  phrasing_intents:
  - id: backup-environment
    intent: Trigger a backup of an environment
    question: How do I take a backup of a project's environment?
  - id: list-projects-environments-backups
    intent: List an environment's backups
    question: What backups exist for one of my project's environments?
  - id: get-projects-environments-backups
    intent: Get an environment backup
    question: How do I see the details of one environment backup?
  - id: delete-projects-environments-backups
    intent: Delete an environment backup
    question: How do I delete an old backup of an environment?
  - id: restore-backup
    intent: Restore an environment from a backup
    question: How do I restore an environment from a backup snapshot?
  phrasing_ops: 5
  slug: upsun-environment-backups-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: 'Environment Types is the way Upsun manages access. We currently have 3 environment types: * Development * Staging * Production Each environment type will contain a group of users and their accesses. W'
  name: Upsun Environment Type API
  phrasing_intents:
  - id: list-projects-environment-types
    intent: List environment types for a project
    question: Which environment types can I create for my project?
  - id: get-environment-type
    intent: Get the endpoints of an environment type
    question: Which endpoints return information about a given environment type?
  phrasing_ops: 2
  slug: upsun-environment-type-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints manipulate user-defined variables which are bound to a specific environment, as well as (optionally) the children of an environment. These variables can be made available at both build
  name: Upsun Environment Variables API
  phrasing_intents:
  - id: list-projects-environments-variables
    intent: List an environment's variables
    question: What user-defined variables are set on my environment?
  - id: create-projects-environments-variables
    intent: Add an environment variable
    question: How do I add a new variable to an environment?
  - id: get-projects-environments-variables
    intent: Get an environment variable
    question: What is the value of one environment variable?
  - id: update-projects-environments-variables
    intent: Update an environment variable
    question: How do I change the value of an existing environment variable?
  - id: delete-projects-environments-variables
    intent: Delete an environment variable
    question: How do I remove a variable from an environment?
  phrasing_ops: 5
  slug: upsun-environment-variables-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Grants API from Upsun — 1 operation(s) for grants.
  name: Upsun Grants API
  phrasing_intents:
  - id: list-user-extended-access
    intent: List a user's extended access
    question: Which projects and organizations can a user access beyond their own?
  phrasing_ops: 1
  slug: upsun-grants-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to retrieve invoices from our billing system. An invoice of type "invoice" is generated automatically every month, if the customer has active projects. Invoices of type "cr
  name: Upsun Invoices API
  phrasing_intents:
  - id: list-org-invoices
    intent: List an organization's invoices
    question: What invoices has my organization been billed for?
  - id: get-org-invoice
    intent: Get an organization invoice
    question: How do I view the line items on one invoice?
  phrasing_ops: 2
  slug: upsun-invoices-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: Multi-factor authentication (MFA) requires the user to present two (or more) types of evidence (or factors) to prove their identity. For example, the evidence might be a password and a device-generate
  name: Upsun MFA API
  phrasing_intents:
  - id: get-totp-enrollment
    intent: Get a user's TOTP enrollment status
    question: Is a user enrolled in TOTP two-factor authentication?
  - id: confirm-totp-enrollment
    intent: Confirm a TOTP enrollment with a passcode
    question: How do I confirm a TOTP enrollment using the secret and passcode?
  - id: withdraw-totp-enrollment
    intent: Withdraw a user's TOTP enrollment
    question: How do I remove a user's TOTP enrollment?
  - id: recreate-recovery-codes
    intent: Re-create a user's MFA recovery codes
    question: How do I generate new recovery codes for a user?
  - id: get-org-mfa-enforcement
    intent: Get an organization's MFA enforcement settings
    question: Is MFA enforced for my organization?
  - id: enable-org-mfa-enforcement
    intent: Enforce MFA for an organization
    question: How do I require MFA for every member of an organization?
  - id: disable-org-mfa-enforcement
    intent: Stop enforcing MFA for an organization
    question: How do I stop requiring MFA for an organization?
  - id: send-org-mfa-reminders
    intent: Remind organization members to set up MFA
    question: How do I remind members of an organization to set up MFA?
  phrasing_ops: 8
  slug: upsun-mfa-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: 'These endpoints can be used to retrieve order information from our billing system. Here you can view information about your bill for our services, include the billed amount and a link to a PDF of the '
  name: Upsun Orders API
  phrasing_intents:
  - id: download-invoice
    intent: Download an invoice
    question: How do I download the invoice for an order?
  - id: list-org-orders
    intent: List an organization's orders
    question: What orders has my organization placed?
  - id: get-org-order
    intent: Get an organization order
    question: How do I look up one order for my organization?
  - id: create-authorization-credentials
    intent: Create 3D-Secure confirmation credentials
    question: How do I create confirmation credentials for a 3D-Secure payment?
  phrasing_ops: 4
  slug: upsun-orders-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organization Invitations API from Upsun — 2 operation(s) for organization invitations.
  name: Upsun Organization Invitations API
  phrasing_intents:
  - id: create-org-invite
    intent: Invite a user to an organization
    question: How do I invite a teammate to my organization by email?
  - id: list-org-invites
    intent: List pending organization invitations
    question: Who has been invited to my organization and what state are those invitations in?
  - id: cancel-org-invite
    intent: Cancel a pending organization invitation
    question: How do I withdraw an invitation I sent to someone?
  phrasing_ops: 3
  slug: upsun-organization-invitations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organization Management API from Upsun — 4 operation(s) for organization management.
  name: Upsun Organization Management API
  phrasing_intents:
  - id: estimate-org
    intent: Estimate an organization's total spend
    question: How much will my organization spend on Platform.sh this month?
  - id: get-org-billing-alert-config
    intent: Get an organization's billing alert settings
    question: What billing alert thresholds are set for my organization?
  - id: update-org-billing-alert-config
    intent: Update an organization's billing alert settings
    question: Can I turn off the billing alert for an organization?
  - id: get-org-prepayment-info
    intent: Get an organization's prepayment balance
    question: How much prepayment credit does my organization have?
  - id: list-org-prepayment-transactions
    intent: List an organization's prepayment transactions
    question: What prepayment transactions has my organization made?
  phrasing_ops: 5
  slug: upsun-organization-management-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organization Members API from Upsun — 2 operation(s) for organization members.
  name: Upsun Organization Members API
  phrasing_intents:
  - id: list-org-members
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: create-org-member
    intent: Add a user to an organization
    question: How do I add a new user to my organization?
  - id: get-org-member
    intent: Get an organization member
    question: What permissions does a specific member have?
  - id: update-org-member
    intent: Change a member's permissions
    question: How do I change a member's permissions in my organization?
  - id: delete-org-member
    intent: Remove a user from an organization
    question: How do I remove someone from my organization?
  phrasing_ops: 5
  slug: upsun-organization-members-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organization Projects API from Upsun — 3 operation(s) for organization projects.
  name: Upsun Organization Projects API
  phrasing_intents:
  - id: list-org-projects
    intent: List an organization's projects
    question: Which projects exist in my organization?
  - id: create-org-project
    intent: Create a project in an organization
    question: How do I create a new project in my organization?
  - id: get-org-project
    intent: Get an organization project
    question: What are the details of one project in my organization?
  - id: update-org-project
    intent: Update an organization project
    question: Can I change a project's plan or timezone?
  - id: delete-org-project
    intent: Delete an organization project
    question: How do I delete a project from my organization?
  - id: query-project-carbon
    intent: Get a project's carbon emissions
    question: How much carbon has a project emitted?
  phrasing_ops: 6
  slug: upsun-organization-projects-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organizations API from Upsun — 4 operation(s) for organizations.
  name: Upsun Organizations API
  phrasing_intents:
  - id: list-user-orgs
    intent: List organizations a user belongs to
    question: Which organizations is a given user a member of?
  - id: list-orgs
    intent: List organizations
    question: What organizations exist in the account?
  - id: create-org
    intent: Create an organization
    question: How do I create a new organization?
  - id: get-org
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: update-org
    intent: Update an organization
    question: How do I change an organization's label or country?
  - id: delete-org
    intent: Delete an organization
    question: How do I delete an organization?
  - id: query-organiation-carbon
    intent: Get an organization's carbon emissions
    question: How much carbon have all projects in an organization emitted?
  phrasing_ops: 7
  slug: upsun-organizations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Profiles API from Upsun — 2 operation(s) for profiles.
  name: Upsun Profiles API
  phrasing_intents:
  - id: get-org-address
    intent: Get an organization's address
    question: What billing address is on file for my organization?
  - id: update-org-address
    intent: Update an organization's address
    question: How do I change the billing address on my organization profile?
  - id: get-org-profile
    intent: Get an organization's profile
    question: What company name and VAT number are on file for my organization?
  - id: update-org-profile
    intent: Update an organization's profile
    question: How do I set a default catalog URL for my organization?
  phrasing_ops: 4
  slug: upsun-profiles-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Project Activity API from Upsun — 3 operation(s) for project activity.
  name: Upsun Project Activity API
  phrasing_intents:
  - id: list-projects-activities
    intent: List a project's activity log
    question: What actions have been logged in my Platform.sh project?
  - id: get-projects-activities
    intent: Get one project activity log entry
    question: What state is a specific activity in?
  - id: action-projects-activities-cancel
    intent: Cancel a project activity
    question: Can I stop an environment branch or snapshot that's still in progress?
  phrasing_ops: 3
  slug: upsun-project-activity-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: '## Project Overview On Upsun, a Project is backed by a single Git repository and encompasses your entire application stack, the services used by your application, the application''s data storage, the p'
  name: Upsun Project API
  phrasing_intents:
  - id: get-projects
    intent: Get a project
    question: How do I look up the details of one project?
  - id: update-projects
    intent: Update a project
    question: How do I rename a project or change its default branch?
  - id: delete-projects
    intent: Delete a project
    question: How do I delete a whole project?
  - id: get-projects-capabilities
    intent: List a project's capabilities
    question: Which billing capabilities does a project have?
  - id: action-projects-clear-build-cache
    intent: Clear a project's build cache
    question: How do I clear a project's corrupted build cache?
  phrasing_ops: 5
  slug: upsun-project-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Project Invitations API from Upsun — 2 operation(s) for project invitations.
  name: Upsun Project Invitations API
  phrasing_intents:
  - id: create-project-invite
    intent: Invite a user to a project by email
    question: How do I invite a teammate to a Platform.sh project by email?
  - id: list-project-invites
    intent: List pending and declined project invitations
    question: Who has been invited to my project and what state are those invitations in?
  - id: cancel-project-invite
    intent: Cancel a pending project invitation
    question: How do I withdraw an invitation I sent to a teammate?
  phrasing_ops: 3
  slug: upsun-project-invitations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to retrieve and manipulate project-level settings. Only the `initialize` property can be set by end users. It is used to initialize a project from an existing Git repositor
  name: Upsun Project Settings API
  phrasing_intents:
  - id: get-projects-settings
    intent: Get a project's global settings
    question: What global settings are configured for my project?
  - id: update-projects-settings
    intent: Update a project's global settings
    question: How do I change the data retention settings for a project?
  phrasing_ops: 2
  slug: upsun-project-settings-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints manipulate user-defined variables which are bound to an entire project. These variables are accessible to all environments within a single project, and they can be made available at bo
  name: Upsun Project Variables API
  phrasing_intents:
  - id: list-projects-variables
    intent: List a project's variables
    question: Which variables are defined in my Platform.sh project?
  - id: create-projects-variables
    intent: Add a variable to a project
    question: How do I add a new environment variable to a Platform.sh project?
  - id: get-projects-variables
    intent: Get one project variable
    question: What value is stored in a specific project variable?
  - id: update-projects-variables
    intent: Update a project variable
    question: Can I change the value of an existing project variable?
  - id: delete-projects-variables
    intent: Delete a project variable
    question: How do I remove a user-defined variable from a project?
  phrasing_ops: 5
  slug: upsun-project-variables-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints retrieve information about which plans were assigned to a particular project at which time.
  name: Upsun Records API
  phrasing_intents:
  - id: list-org-plan-records
    intent: List a customer's plan records
    question: What plans has a customer been on over time?
  - id: list-org-usage-records
    intent: List a customer's usage records
    question: How much has a customer used over time?
  phrasing_ops: 2
  slug: upsun-records-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The References API from Upsun — 5 operation(s) for references.
  name: Upsun References API
  phrasing_intents:
  - id: list-referenced-users
    intent: Look up users referenced by a trusted service
    question: Which users does a trusted service reference?
  - id: list-referenced-teams
    intent: Look up teams referenced by a trusted service
    question: Which teams does a trusted service reference?
  - id: list-referenced-orgs
    intent: Look up organizations referenced by a trusted service
    question: Which organizations does a trusted service reference?
  - id: list-referenced-projects
    intent: Look up projects referenced by a trusted service
    question: Which projects does a trusted service reference?
  - id: list-referenced-regions
    intent: Look up regions referenced by a trusted service
    question: Which regions does a trusted service reference?
  phrasing_ops: 5
  slug: upsun-references-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Regions API from Upsun — 2 operation(s) for regions.
  name: Upsun Regions API
  phrasing_intents:
  - id: list-regions
    intent: List available regions
    question: Which regions are available to deploy into?
  - id: get-region
    intent: Get a region
    question: What are the details of one region?
  phrasing_ops: 2
  slug: upsun-regions-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Git repository backing projects hosted on Upsun can be accessed in a **read-only** manner through the `/projects/{projectId}/git/*` family of endpoints. With these endpoints, you can retrieve obje
  name: Upsun Repository API
  phrasing_intents:
  - id: get-projects-git-blobs
    intent: Read a file blob from a project's repo
    question: How do I read the raw content of a file in a project's repository?
  - id: get-projects-git-commits
    intent: Get a commit object
    question: How do I read the details of a commit in a project's repo?
  - id: list-projects-git-refs
    intent: List refs in a project's repository
    question: What branches and tags exist in a project's repository?
  - id: get-projects-git-refs
    intent: Get one ref object
    question: How do I look up a single ref in a project's repository?
  - id: get-projects-git-trees
    intent: Get a tree object
    question: How do I read the file and directory tree a commit points to?
  phrasing_ops: 5
  slug: upsun-repository-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints modify an environment's `routes:` section of the `.upsun/config.yaml` file. For routes to propagate to child environments, the child environments must be synchronized with their parent
  name: Upsun Routing API
  phrasing_intents:
  - id: list-projects-environments-routes
    intent: List an environment's routes
    question: Which routes are defined in my environment's config?
  - id: get-projects-environments-routes
    intent: Get an environment route
    question: What are the details of one route in an environment?
  phrasing_ops: 2
  slug: upsun-routing-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Runtime Operations API from Upsun — 1 operation(s) for runtime operations.
  name: Upsun Runtime Operations API
  phrasing_intents:
  - id: run-operation
    intent: Run a runtime operation on an environment
    question: How do I rebuild static assets on a deployed environment?
  phrasing_ops: 1
  slug: upsun-runtime-operations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints interact with source code operations as defined in the `source.operations` key in a project's `.upsun/config.yaml` configuration. More information on source code operations is [availab
  name: Upsun Source Operations API
  phrasing_intents:
  - id: run-source-operation
    intent: Run a source code operation
    question: How do I trigger a source operation defined in my config.yaml?
  - id: list-projects-environments-source-operations
    intent: List source operations available in an environment
    question: Which source code operations are defined in my environment?
  phrasing_ops: 2
  slug: upsun-source-operations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The SSH Keys API from Upsun — 2 operation(s) for ssh keys.
  name: Upsun SSH Keys API
  phrasing_intents:
  - id: get-ssh-key
    intent: Get an SSH key
    question: How do I view one of my SSH keys?
  - id: delete-ssh-key
    intent: Delete an SSH key
    question: How do I remove an SSH key I no longer use?
  - id: create-ssh-key
    intent: Add an SSH key to a user
    question: How do I add a new public SSH key to my account?
  phrasing_ops: 3
  slug: upsun-ssh-keys-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: Each project is represented by a subscription that holds the plan information. These endpoints can be used to go to a larger plan, add more storage, or subscribe to optional features.
  name: Upsun Subscriptions API
  phrasing_intents:
  - id: can-update-subscription
    intent: Check whether a subscription can be updated
    question: Can I upgrade a subscription to a higher plan?
  - id: estimate-new-org-subscription
    intent: Estimate the price of a new subscription
    question: How much would a new subscription cost for my organization?
  - id: can-create-new-org-subscription
    intent: Check whether a new subscription can be created
    question: Can I create a new subscription for my organization?
  - id: estimate-org-subscription
    intent: Estimate the price of an existing subscription
    question: What would it cost to change my existing subscription?
  - id: get-org-subscription-current-usage
    intent: Get current usage for a subscription
    question: How much of my subscription's storage is being used?
  - id: list-subscription-addons
    intent: List addons for a subscription
    question: What addons are attached to my subscription?
  - id: get-subscription-usage-alerts
    intent: Get usage alerts for a subscription
    question: What usage alerts are set on my subscription?
  - id: update-subscription-usage-alerts
    intent: Update usage alerts for a subscription
    question: How do I change the usage alerts on a subscription?
  phrasing_ops: 13
  slug: upsun-subscriptions-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  conformant_ops: 1
  description: These endpoints can be used to retrieve information about support ticket priority and allow you to submit new ticket to the Upsun Support Team.
  name: Upsun Support API
  phrasing_intents:
  - id: create-ticket
    intent: Open a support ticket
    question: How do I open a support ticket with a description?
  - id: update-ticket
    intent: Change a support ticket's status
    question: How do I close a support ticket?
  - id: list-ticket-priorities
    intent: List ticket priorities for a category
    question: What priority levels exist for a given category?
  - id: list-ticket-categories
    intent: List support ticket categories
    question: What categories can I file a support ticket under?
  phrasing_ops: 4
  slug: upsun-support-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to retrieve low-level information and interact with the core component of Upsun infrastructure. This is an internal API that can only be used by privileged users.
  name: Upsun System Information API
  phrasing_intents:
  - id: get-projects-system
    intent: Get Git server information for a project
    question: What is the current state of the Git server for my project?
  - id: action-projects-system-restart
    intent: Restart the Git server
    question: How do I restart the Git server for a project?
  phrasing_ops: 2
  slug: upsun-system-information-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Team Access API from Upsun — 4 operation(s) for team access.
  name: Upsun Team Access API
  phrasing_intents:
  - id: list-project-team-access
    intent: List who has access to a project
    question: Which teams have access to a given project?
  - id: grant-project-team-access
    intent: Grant a team access to a project
    question: How do I give a team access to a project?
  - id: get-project-team-access
    intent: Get a team's access to a project
    question: What permissions does a specific team have on a project?
  - id: remove-project-team-access
    intent: Revoke a team's access to a project
    question: How do I remove a team from a project?
  - id: list-team-project-access
    intent: List a team's project access
    question: Which projects does a given team have access to?
  - id: grant-team-project-access
    intent: Add a team to projects
    question: How do I add a team to several projects at once?
  - id: get-team-project-access
    intent: Check a team's access to a project
    question: What permissions does a single team hold on one particular project?
  - id: remove-team-project-access
    intent: Remove a team from a project
    question: How do I cut off a team's access to one of my Upsun projects?
  phrasing_ops: 8
  slug: upsun-team-access-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Teams API from Upsun — 5 operation(s) for teams.
  name: Upsun Teams API
  phrasing_intents:
  - id: list-teams
    intent: List teams
    question: Which teams exist in my organization?
  - id: create-team
    intent: Create a team
    question: How do I create a new team under an organization?
  - id: get-team
    intent: Get a team
    question: What are the details of one team?
  - id: update-team
    intent: Update a team
    question: Can I rename an existing team?
  - id: delete-team
    intent: Delete a team
    question: How do I delete a team?
  - id: list-team-members
    intent: List members of a team
    question: Who are the members of a team?
  - id: create-team-member
    intent: Add a user to a team
    question: How do I add a user to a team?
  - id: get-team-member
    intent: Get a team member
    question: What role does a specific user have in a team?
  phrasing_ops: 10
  slug: upsun-teams-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: Upsun can easily integrate with many third-party services, including Git hosting services (GitHub, GitLab, and Bitbucket), health notification services (email, Slack, PagerDuty), performance analytics
  name: Upsun Third-Party Integrations API
  phrasing_intents:
  - id: list-projects-integrations
    intent: List third-party integrations on a project
    question: Which third-party services is my project integrated with?
  - id: create-projects-integrations
    intent: Integrate a project with a third-party service
    question: How do I connect my project to a third-party service like Slack or GitHub?
  - id: get-projects-integrations
    intent: Get a third-party integration
    question: What service and settings does a specific project integration use?
  - id: update-projects-integrations
    intent: Update a third-party integration
    question: Can I change the settings of an existing project integration?
  - id: delete-projects-integrations
    intent: Remove a third-party integration
    question: How do I disconnect a third-party service from my project?
  phrasing_ops: 5
  slug: upsun-third-party-integrations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Tickets API from Upsun — 1 operation(s) for tickets.
  name: Upsun Tickets API
  phrasing_intents:
  - id: list-tickets
    intent: List support tickets
    question: Which support tickets have been opened this week?
  phrasing_ops: 1
  slug: upsun-tickets-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The User Access API from Upsun — 4 operation(s) for user access.
  name: Upsun User Access API
  phrasing_intents:
  - id: list-project-user-access
    intent: List who has access to a project
    question: Who has been granted access to a particular project?
  - id: grant-project-user-access
    intent: Grant a user access to a project
    question: How do I give someone access to a project?
  - id: get-project-user-access
    intent: Get one user's access to a project
    question: What permissions does a specific user have on a project?
  - id: update-project-user-access
    intent: Change a user's access to a project
    question: How do I change the permissions a user has on a project?
  - id: remove-project-user-access
    intent: Revoke a user's access to a project
    question: How do I remove someone from a project?
  - id: list-user-project-access
    intent: List the projects a user has access to
    question: Which projects does a given user have access to?
  - id: grant-user-project-access
    intent: Add a user to a project
    question: How do I add a user to a project?
  - id: get-user-project-access
    intent: Get a user's project permissions
    question: What permissions does a specific user have in a project?
  phrasing_ops: 10
  slug: upsun-user-access-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The User Profiles API from Upsun — 4 operation(s) for user profiles.
  name: Upsun User Profiles API
  phrasing_intents:
  - id: list-profiles
    intent: List user profiles
    question: Who are the users registered on the platform?
  - id: get-profile
    intent: Get a user profile
    question: What display name and company does a user have?
  - id: update-profile
    intent: Update a user profile
    question: How do I change a user's display name or company?
  - id: get-address
    intent: Get a user's billing address
    question: What address is on file for a user?
  - id: update-address
    intent: Update a user's billing address
    question: How do I change a user's address line or postal code?
  - id: create-profile-picture
    intent: Upload a user profile picture
    question: How do I upload a profile photo for a user?
  - id: delete-profile-picture
    intent: Remove a user's profile picture
    question: How do I remove a user's profile photo?
  phrasing_ops: 7
  slug: upsun-user-profiles-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Users API from Upsun — 9 operation(s) for users.
  name: Upsun Users API
  phrasing_intents:
  - id: get-current-user-deprecated
    intent: Get the logged-in user (deprecated)
    question: Which user is my access token logged in as, using the older me endpoint?
  - id: get-current-user-verification-status
    intent: Check if phone verification is needed
    question: Does my account need phone verification before I can create projects?
  - id: get-current-user-verification-status-full
    intent: Check full verification status
    question: Is my account verified with a phone number or staff check?
  - id: get-current-user
    intent: Get the current user
    question: Who am I logged in as right now?
  - id: get-user-by-email-address
    intent: Look up a user by email
    question: How do I find a user's profile from their email address?
  - id: get-user-by-username
    intent: Look up a user by username
    question: Can I get a user's details from their username?
  - id: get-user
    intent: Get a user profile
    question: How do I view another user's profile by ID?
  - id: update-user
    intent: Update a user's profile
    question: How do I change a user's name or company?
  phrasing_ops: 10
  slug: upsun-users-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to retrieve vouchers associated with a particular user as well as apply a voucher to a particular user.
  name: Upsun Vouchers API
  phrasing_intents:
  - id: list-org-vouchers
    intent: List an organization's vouchers
    question: What vouchers are available to my organization?
  - id: apply-org-voucher
    intent: Apply a voucher to an organization
    question: How do I redeem a discount code against my organization's open order?
  phrasing_ops: 2
  slug: upsun-vouchers-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Phone Number API from Upsun — 2 operation(s) for phone number.
  name: Upsun Phone Number API
  phrasing_intents:
  - id: verify-phone-number
    intent: Start a phone number verification
    question: How do I verify a user's phone number with a code?
  - id: confirm-phone-number
    intent: Confirm a phone number with its verification code
    question: How do I confirm my phone number after receiving the SMS code?
  phrasing_ops: 2
  slug: upsun-phone-number-api
artifact_total: 166
asyncapis:
- description: ''
  name: Upsun Activity Webhooks
  slug: upsun-activity-webhooks
collections:
- collection_type: postman
  name: Upsun.com Rest Add-ons API
  slug: postman-upsun-add-ons-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Alerts API
  slug: postman-upsun-alerts-api
- collection_type: postman
  name: Upsun.com Rest Add-ons API Tokens API
  slug: postman-upsun-api-tokens-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Autoscaling API
  slug: postman-upsun-autoscaling-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Cert Management API
  slug: postman-upsun-cert-management-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Connections API
  slug: postman-upsun-connections-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Deployment API
  slug: postman-upsun-deployment-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Deployment Target API
  slug: postman-upsun-deployment-target-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Discounts API
  slug: postman-upsun-discounts-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Domain Management API
  slug: postman-upsun-domain-management-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Environment Activity API
  slug: postman-upsun-environment-activity-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Environment API
  slug: postman-upsun-environment-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Environment Backups API
  slug: postman-upsun-environment-backups-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Environment Type API
  slug: postman-upsun-environment-type-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Environment Variables API
  slug: postman-upsun-environment-variables-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Grants API
  slug: postman-upsun-grants-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Invoices API
  slug: postman-upsun-invoices-api
- collection_type: postman
  name: Upsun.com Rest Add-ons MFA API
  slug: postman-upsun-mfa-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Orders API
  slug: postman-upsun-orders-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Organization Invitations API
  slug: postman-upsun-organization-invitations-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Organization Management API
  slug: postman-upsun-organization-management-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Organization Members API
  slug: postman-upsun-organization-members-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Organization Projects API
  slug: postman-upsun-organization-projects-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Organizations API
  slug: postman-upsun-organizations-api
- collection_type: postman
  name: Upsun.com Rest Add-ons PhoneNumber API
  slug: postman-upsun-phonenumber-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Profiles API
  slug: postman-upsun-profiles-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Project Activity API
  slug: postman-upsun-project-activity-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Project API
  slug: postman-upsun-project-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Project Invitations API
  slug: postman-upsun-project-invitations-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Project Settings API
  slug: postman-upsun-project-settings-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Project Variables API
  slug: postman-upsun-project-variables-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Records API
  slug: postman-upsun-records-api
- collection_type: postman
  name: Upsun.com Rest Add-ons References API
  slug: postman-upsun-references-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Regions API
  slug: postman-upsun-regions-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Repository API
  slug: postman-upsun-repository-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Routing API
  slug: postman-upsun-routing-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Runtime Operations API
  slug: postman-upsun-runtime-operations-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Source Operations API
  slug: postman-upsun-source-operations-api
- collection_type: postman
  name: Upsun.com Rest Add-ons SSH Keys API
  slug: postman-upsun-ssh-keys-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Subscriptions API
  slug: postman-upsun-subscriptions-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Support API
  slug: postman-upsun-support-api
- collection_type: postman
  name: Upsun.com Rest Add-ons System Information API
  slug: postman-upsun-system-information-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Team Access API
  slug: postman-upsun-team-access-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Teams API
  slug: postman-upsun-teams-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Third-Party Integrations API
  slug: postman-upsun-third-party-integrations-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Tickets API
  slug: postman-upsun-tickets-api
- collection_type: postman
  name: Upsun.com Rest Add-ons User Access API
  slug: postman-upsun-user-access-api
- collection_type: postman
  name: Upsun.com Rest Add-ons User Profiles API
  slug: postman-upsun-user-profiles-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Users API
  slug: postman-upsun-users-api
- collection_type: postman
  name: Upsun.com Rest Add-ons Vouchers API
  slug: postman-upsun-vouchers-api
- collection_type: open
  name: Upsun.com Rest Add-ons API
  slug: open-upsun-add-ons-api
- collection_type: open
  name: Upsun.com Rest Add-ons Alerts API
  slug: open-upsun-alerts-api
- collection_type: open
  name: Upsun.com Rest Add-ons API Tokens API
  slug: open-upsun-api-tokens-api
- collection_type: open
  name: Upsun.com Rest Add-ons Autoscaling API
  slug: open-upsun-autoscaling-api
- collection_type: open
  name: Upsun.com Rest Add-ons Cert Management API
  slug: open-upsun-cert-management-api
- collection_type: open
  name: Upsun.com Rest Add-ons Connections API
  slug: open-upsun-connections-api
- collection_type: open
  name: Upsun.com Rest Add-ons Deployment API
  slug: open-upsun-deployment-api
- collection_type: open
  name: Upsun.com Rest Add-ons Deployment Target API
  slug: open-upsun-deployment-target-api
- collection_type: open
  name: Upsun.com Rest Add-ons Discounts API
  slug: open-upsun-discounts-api
- collection_type: open
  name: Upsun.com Rest Add-ons Domain Management API
  slug: open-upsun-domain-management-api
- collection_type: open
  name: Upsun.com Rest Add-ons Environment Activity API
  slug: open-upsun-environment-activity-api
- collection_type: open
  name: Upsun.com Rest Add-ons Environment API
  slug: open-upsun-environment-api
- collection_type: open
  name: Upsun.com Rest Add-ons Environment Backups API
  slug: open-upsun-environment-backups-api
- collection_type: open
  name: Upsun.com Rest Add-ons Environment Type API
  slug: open-upsun-environment-type-api
- collection_type: open
  name: Upsun.com Rest Add-ons Environment Variables API
  slug: open-upsun-environment-variables-api
- collection_type: open
  name: Upsun.com Rest Add-ons Grants API
  slug: open-upsun-grants-api
- collection_type: open
  name: Upsun.com Rest Add-ons Invoices API
  slug: open-upsun-invoices-api
- collection_type: open
  name: Upsun.com Rest Add-ons MFA API
  slug: open-upsun-mfa-api
- collection_type: open
  name: Upsun.com Rest Add-ons Orders API
  slug: open-upsun-orders-api
- collection_type: open
  name: Upsun.com Rest Add-ons Organization Invitations API
  slug: open-upsun-organization-invitations-api
- collection_type: open
  name: Upsun.com Rest Add-ons Organization Management API
  slug: open-upsun-organization-management-api
- collection_type: open
  name: Upsun.com Rest Add-ons Organization Members API
  slug: open-upsun-organization-members-api
- collection_type: open
  name: Upsun.com Rest Add-ons Organization Projects API
  slug: open-upsun-organization-projects-api
- collection_type: open
  name: Upsun.com Rest Add-ons Organizations API
  slug: open-upsun-organizations-api
- collection_type: open
  name: Upsun.com Rest Add-ons PhoneNumber API
  slug: open-upsun-phonenumber-api
- collection_type: open
  name: Upsun.com Rest Add-ons Profiles API
  slug: open-upsun-profiles-api
- collection_type: open
  name: Upsun.com Rest Add-ons Project Activity API
  slug: open-upsun-project-activity-api
- collection_type: open
  name: Upsun.com Rest Add-ons Project API
  slug: open-upsun-project-api
- collection_type: open
  name: Upsun.com Rest Add-ons Project Invitations API
  slug: open-upsun-project-invitations-api
- collection_type: open
  name: Upsun.com Rest Add-ons Project Settings API
  slug: open-upsun-project-settings-api
- collection_type: open
  name: Upsun.com Rest Add-ons Project Variables API
  slug: open-upsun-project-variables-api
- collection_type: open
  name: Upsun.com Rest Add-ons Records API
  slug: open-upsun-records-api
- collection_type: open
  name: Upsun.com Rest Add-ons References API
  slug: open-upsun-references-api
- collection_type: open
  name: Upsun.com Rest Add-ons Regions API
  slug: open-upsun-regions-api
- collection_type: open
  name: Upsun.com Rest Add-ons Repository API
  slug: open-upsun-repository-api
- collection_type: open
  name: Upsun.com Rest Add-ons Routing API
  slug: open-upsun-routing-api
- collection_type: open
  name: Upsun.com Rest Add-ons Runtime Operations API
  slug: open-upsun-runtime-operations-api
- collection_type: open
  name: Upsun.com Rest Add-ons Source Operations API
  slug: open-upsun-source-operations-api
- collection_type: open
  name: Upsun.com Rest Add-ons SSH Keys API
  slug: open-upsun-ssh-keys-api
- collection_type: open
  name: Upsun.com Rest Add-ons Subscriptions API
  slug: open-upsun-subscriptions-api
- collection_type: open
  name: Upsun.com Rest Add-ons Support API
  slug: open-upsun-support-api
- collection_type: open
  name: Upsun.com Rest Add-ons System Information API
  slug: open-upsun-system-information-api
- collection_type: open
  name: Upsun.com Rest Add-ons Team Access API
  slug: open-upsun-team-access-api
- collection_type: open
  name: Upsun.com Rest Add-ons Teams API
  slug: open-upsun-teams-api
- collection_type: open
  name: Upsun.com Rest Add-ons Third-Party Integrations API
  slug: open-upsun-third-party-integrations-api
- collection_type: open
  name: Upsun.com Rest Add-ons Tickets API
  slug: open-upsun-tickets-api
- collection_type: open
  name: Upsun.com Rest Add-ons User Access API
  slug: open-upsun-user-access-api
- collection_type: open
  name: Upsun.com Rest Add-ons User Profiles API
  slug: open-upsun-user-profiles-api
- collection_type: open
  name: Upsun.com Rest Add-ons Users API
  slug: open-upsun-users-api
- collection_type: open
  name: Upsun.com Rest Add-ons Vouchers API
  slug: open-upsun-vouchers-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://upsun.com/blog/index.xml
- group: operate
  href: https://artifacts.apis.io/upsun/rate-limits/upsun-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upsun-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/upsun/plans/upsun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upsun-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/upsun/capabilities/upsun-capability-edges.yml
  title: Upsun Business Capability Map
  type: CapabilityMap
  url: capabilities/upsun-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/upsun/overview
- group: company
  title: ''
  type: Website
  url: https://upsun.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.upsun.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.upsun.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.upsun.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.upsun.com/docs/get-started
- group: auth
  href: https://artifacts.apis.io/upsun/authentication/upsun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upsun-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upsun/scopes/upsun-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/upsun-scopes.yml
- group: build
  href: https://artifacts.apis.io/upsun/packages/upsun-packages.yml
  title: ''
  type: SDKs
  url: packages/upsun-packages.yml
- group: build
  href: https://artifacts.apis.io/upsun/packages/upsun-packages.yml
  title: ''
  type: Packages
  url: packages/upsun-packages.yml
- group: build
  href: https://artifacts.apis.io/upsun/cli/upsun-cli.yml
  title: ''
  type: CLI
  url: cli/upsun-cli.yml
- group: agent
  href: https://artifacts.apis.io/upsun/mcp/upsun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/upsun-mcp.yml
- group: agent
  href: https://artifacts.apis.io/upsun/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/upsun/llms/upsun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upsun-llms.txt
- group: agent
  href: https://artifacts.apis.io/upsun/well-known/upsun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upsun-well-known.yml
- group: auth
  href: https://artifacts.apis.io/upsun/well-known/upsun-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upsun-security.txt
- group: other
  href: https://artifacts.apis.io/upsun/overlays/upsun-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/upsun-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/upsun/conformance/upsun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upsun-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://upsun.com/trust-center/
- group: design
  href: https://artifacts.apis.io/upsun/errors/upsun-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upsun-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upsun/lifecycle/upsun-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upsun-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upsun.com/
- group: operate
  href: https://artifacts.apis.io/upsun/changelog/upsun-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/upsun-changelog.yml
- group: design
  href: https://artifacts.apis.io/upsun/conventions/upsun-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upsun-conventions.yml
- group: design
  href: https://artifacts.apis.io/upsun/data-model/upsun-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upsun-data-model.yml
- group: design
  href: https://artifacts.apis.io/upsun/asyncapi/upsun-activity-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/upsun-activity-webhooks.yml
- group: auth
  title: ''
  type: Security
  url: https://upsun.com/trust-center/security/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/upsun/security/upsun-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upsun-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upsun/security/upsun-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/upsun-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/upsun/security/upsun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upsun-domain-security.yml
- group: start
  title: ''
  type: Console
  url: https://console.upsun.com/
- group: operate
  title: ''
  type: Support
  url: https://community.upsun.com/
- group: company
  title: ''
  type: Blog
  url: https://upsun.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upsun
- group: commercial
  title: ''
  type: Pricing
  url: https://upsun.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://auth.upsun.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upsun.com/trust-center/legal/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upsun.com/trust-center/privacy/privacy-notice/
- group: commercial
  href: https://artifacts.apis.io/upsun/terms/upsun-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upsun-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upsun/privacy/upsun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upsun-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upsun/compliance/upsun-compliance.yml
  title: ''
  type: Attestations
  url: compliance/upsun-compliance.yml
- group: other
  href: https://artifacts.apis.io/upsun/eligibility/upsun-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upsun-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/upsun/ai-preferences/upsun-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/upsun-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/upsun/data-license/upsun-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upsun-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upsun/opencode-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upsun/ai
created: '2026-07-17'
description: Upsun is the cloud application platform from Platform.sh that automatically builds, deploys, and scales applications with git-driven workflows, preview environments per branch, managed services, and usage-based pricing. Its REST API at api.upsun.com covers projects, environments, deployments, backups, domains, certificates, variables, teams, organizations, subscriptions, and observability, secured with OAuth2 API-token exchange, and is complemented by a full-featured CLI, Node.js and PHP SDKs, activity webhooks, and an official hosted MCP server at mcp.upsun.com.
finops:
- has_sources: true
  method: derived
  name: Upsun Finops
  primary_unit: gb-hour
  service_category: ''
  slug: upsun-finops
  template: false
image: https://avatars.githubusercontent.com/u/151578842?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.upsun.com over HTTP.
  name: Upsun MCP Server
  slug: upsun
modified: '2026-10-06'
name: Upsun
nav: Providers
network: true
overview: 'Upsun publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Add-ons API, Alerts API, API Tokens API, and 47 more. Tagged areas include Company, Infrastructure Saas, Cloud, Platform-as-a-Service, and Hosting.


  The Upsun catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Upsun''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, changelog, developer console, and 43 more developer resources.'
plans:
- name: Upsun Plans Pricing
  plan_count: 26
  slug: upsun-plans-pricing
- name: Upsun Price Estimates
  plan_count: 0
  slug: upsun-price-estimates
random_paper: 11
rate_limits:
- limit_count: 0
  name: Upsun Rate Limits
  slug: upsun-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Upsun API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 11
  slug: upsun-rules
scopes:
- name: Upsun Scopes
  scope_count: 1
  slug: upsun-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.77
  coverage:
    artifact_dirs: 45
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 61.3
    developer_ergonomics: 70.3
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 50
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upsun/upsun-2026-08-17T082640.png
security:
- kind: authentication
  name: Upsun Authentication
  slug: upsun-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Upsun Domain Security
  slug: upsun-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Upsun Vulnerability Disclosure
  slug: upsun-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Upsun Trust Center
  slug: upsun-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, PCI DSS Level 1, HIPAA, IBM Cloud for Financial Services validation, B Corp, EcoVadis, United Nations Global Compact
skill_count: 4
skills:
- name: Onboard with an Upsun API token
  slug: upsun-api-token-onboarding
  url: https://artifacts.apis.io/upsun/skills/upsun-api-token-onboarding.md
- name: Back up and restore an Upsun environment
  slug: upsun-backup-and-restore
  url: https://artifacts.apis.io/upsun/skills/upsun-backup-and-restore.md
- name: Add a custom domain to an Upsun project
  slug: upsun-custom-domain
  url: https://artifacts.apis.io/upsun/skills/upsun-custom-domain.md
- name: Manage Upsun preview environments
  slug: upsun-manage-environments
  url: https://artifacts.apis.io/upsun/skills/upsun-manage-environments.md
slug: upsun
tags:
- Company
- Infrastructure Saas
- Cloud
- Platform-as-a-Service
- Hosting
- Deployment
- DevOps
- Containers
- Observability
website: https://upsun.com/
---
