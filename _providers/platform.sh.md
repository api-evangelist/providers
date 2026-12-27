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
    agent_skills: documented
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
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 57.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Add-ons API from Platform.sh — 1 operation(s) for add-ons.
  name: Platform.sh Add Ons API
  phrasing_intents:
  - id: get-org-addons
    intent: List an organization's add-ons
    question: Which add-ons are installed on my organization?
  phrasing_ops: 1
  slug: platform.sh-add-ons-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Alerts API from Platform.sh — 1 operation(s) for alerts.
  name: Platform.sh Alerts API
  phrasing_intents:
  - id: get-usage-alerts
    intent: List a subscription's usage alerts
    question: What usage alerts are configured for a subscription?
  - id: update-usage-alerts
    intent: Update a subscription's usage alerts
    question: How do I change the usage alerts on a subscription?
  phrasing_ops: 2
  slug: platform.sh-alerts-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The API Tokens API from Platform.sh — 2 operation(s) for api tokens.
  name: Platform.sh API Tokens API
  phrasing_intents:
  - id: list-api-tokens
    intent: List a user's API tokens
    question: Which API tokens does a user have?
  - id: create-api-token
    intent: Create an API token
    question: How do I generate a new API token for a user?
  - id: get-api-token
    intent: Get an API token
    question: What are the details of a specific API token?
  - id: delete-api-token
    intent: Delete an API token
    question: How do I revoke an API token?
  phrasing_ops: 4
  slug: platform.sh-api-tokens-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: Upsun provides native support for autoscaling, allowing your applications to automatically adjust based on resource usage. This ensures that your apps remain responsive under load while helping you op
  name: Platform.sh Autoscaling API
  phrasing_intents:
  - id: get-autoscaler-settings
    intent: Get environment autoscaling settings
    question: How do I see what autoscaling is set to on my environment?
  - id: post-autoscaler-settings
    intent: Replace autoscaling settings for an environment
    question: How do I set the autoscaling limits for all services in an environment?
  - id: patch-autoscaler-settings
    intent: Modify autoscaling settings for an environment
    question: Can I change just the CPU limit on one service without touching the rest?
  phrasing_ops: 3
  slug: platform.sh-autoscaling-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Blackfire Monitoring API from Platform.sh — 4 operation(s) for blackfire monitoring.
  name: Platform.sh Blackfire Monitoring API
  phrasing_intents:
  - id: blackfire_php_server_caches
    intent: Get PHP server cache usage ratios
    question: What is the OPcache memory hit rate on my production server?
  - id: blackfire_server_global
    intent: Get server monitoring overview
    question: What is the CPU load and memory usage on my production server?
  - id: blackfire_server_transactions_breakdown
    intent: Break down server transactions by resource impact
    question: Which transactions use the most memory on my production server?
  - id: blackfire_server_top_spans
    intent: Get the top spans across traces
    question: Which spans have the highest impact across my traces?
  phrasing_ops: 4
  slug: platform.sh-blackfire-monitoring-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Blackfire Profiling API from Platform.sh — 6 operation(s) for blackfire profiling.
  name: Platform.sh Blackfire Profiling API
  phrasing_intents:
  - id: blackfire_profile_timeline
    intent: Get a profile's timeline visualization
    question: How do I see the execution flow of a Blackfire profile over time?
  - id: blackfire_profile_subprofiles
    intent: List a profile's child profiles
    question: Which child profiles belong to a given Blackfire profile?
  - id: blackfire_profile_profile
    intent: Get full profile data and recommendations
    question: What metrics, metadata and recommendations does a profile contain?
  - id: blackfire_profile_graph
    intent: Get a profile's call graph
    question: How do I see the function call hierarchy of a profile?
  - id: blackfire_profiles_recommendations
    intent: Get profiling recommendations for an environment
    question: What performance recommendations does Blackfire have for my environment?
  - id: blackfire_profiles_list
    intent: List profiling results for an environment
    question: Which profiling results exist for my environment?
  phrasing_ops: 6
  slug: platform.sh-blackfire-profiling-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: User-supplied SSL/TLS certificates can be managed using these endpoints. You can now list and modify certificate provisioners using the `/projects/{projectId}/provisioners` and `/projects/{projectId}/
  name: Platform.sh Cert Management API
  phrasing_intents:
  - id: list-projects-certificates
    intent: List a project's SSL certificates
    question: Which SSL certificates are attached to my project?
  - id: create-projects-certificates
    intent: Add an SSL certificate to a project
    question: How do I upload a new SSL certificate to a project?
  - id: get-projects-certificates
    intent: Get one SSL certificate
    question: What are the details of a specific certificate in a project?
  - id: update-projects-certificates
    intent: Update an SSL certificate
    question: Can I change the certificate chain on an existing certificate?
  - id: delete-projects-certificates
    intent: Delete an SSL certificate
    question: How do I remove a certificate from a project?
  - id: list-projects-provisioners
    intent: List certificate provisioners for a project
    question: Which certificate provisioners are configured for a project?
  - id: get-projects-provisioners
    intent: Get a certificate provisioner
    question: What are the settings of one certificate provisioner?
  - id: update-projects-provisioners
    intent: Update a certificate provisioner
    question: Can I change the ACME directory URL a provisioner uses?
  phrasing_ops: 8
  slug: platform.sh-cert-management-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Connections API from Platform.sh — 2 operation(s) for connections.
  name: Platform.sh Connections API
  phrasing_intents:
  - id: list-login-connections
    intent: List a user's federated login connections
    question: Which identity providers is a user signed in with?
  - id: get-login-connection
    intent: Get a user's federated login connection
    question: How do I see which SSO provider a user is connected to?
  - id: delete-login-connection
    intent: Disconnect a federated login connection
    question: How do I unlink a user's identity provider connection?
  phrasing_ops: 3
  slug: platform.sh-connections-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Continuous Profiling API from Platform.sh — 4 operation(s) for continuous profiling.
  name: Platform.sh Continuous Profiling API
  phrasing_intents:
  - id: list_applications
    intent: List applications with continuous profiling
    question: Which applications in my environment are sending continuous profiling data?
  - id: get_application_timeline
    intent: Get timeline data for an app
    question: How has a particular application performed over time?
  - id: get_application_merge
    intent: Get a merged profile for an app
    question: Can I get a combined flame graph of an application over a time range?
  - id: get_application_filter
    intent: List filter values for an app
    question: What runtime versions and architectures are available for filtering an app?
  phrasing_ops: 4
  slug: platform.sh-continuous-profiling-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Deployment API from Platform.sh — 2 operation(s) for deployment.
  name: Platform.sh Deployment API
  phrasing_intents:
  - id: list-projects-environments-deployments
    intent: Get a project environment's deployment configuration
    question: What does my project environment currently deploy?
  - id: get-projects-environments-deployments
    intent: Get one environment deployment
    question: Can I fetch a single deployment by its id?
  phrasing_ops: 2
  slug: platform.sh-deployment-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: 'Upsun is capable of deploying the production environments of projects in multiple topologies: both in clusters of containers, and as dedicated virtual machines. This is an internal API that can only b'
  name: Platform.sh Deployment Target API
  phrasing_intents:
  - id: list-projects-deployments
    intent: List a project's deployment targets
    question: Which deployment targets are configured for my project?
  - id: create-projects-deployments
    intent: Set a project's deployment target
    question: How do I set which environment a project deploys to?
  - id: get-projects-deployments
    intent: Get one project deployment target
    question: What does one deployment target configuration of a project contain?
  - id: update-projects-deployments
    intent: Update a project deployment target
    question: Can I change an existing deployment target configuration?
  - id: delete-projects-deployments
    intent: Delete a project deployment target
    question: How do I remove a deployment target from a project?
  phrasing_ops: 5
  slug: platform.sh-deployment-target-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Diff API from Platform.sh — 1 operation(s) for diff.
  name: Platform.sh Diff API
  phrasing_intents:
  - id: list-projects-git-diffs
    intent: Compare two Git revisions of a project
    question: How do I see what changed between two Git revisions of a project?
  phrasing_ops: 1
  slug: platform.sh-diff-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Discounts API from Platform.sh — 3 operation(s) for discounts.
  name: Platform.sh Discounts API
  phrasing_intents:
  - id: get-discount
    intent: Get an organization's discount
    question: What are the details of a specific organization discount?
  - id: get-type-allowance
    intent: Get the First Project Incentive value
    question: What is the value of the First Project Incentive discount?
  - id: list-org-discounts
    intent: List discounts granted to an organization
    question: Which discounts has a particular organization been granted?
  phrasing_ops: 3
  slug: platform.sh-discounts-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to add, modify, or remove domain claims from a project. For more information on how domains function on Upsun, see the [Domains](https://docs.upsun.com/anchors/domains/cust
  name: Platform.sh Domain Claim API
  phrasing_intents:
  - id: list-projects-domain-claims
    intent: List a project's domain claims
    question: Which domains have been claimed for a project?
  - id: create-projects-domain-claims
    intent: Claim a domain for a project
    question: How do I claim a domain for a project?
  - id: get-projects-domain-claims
    intent: Get a domain claim
    question: What are the details of one domain claim?
  - id: update-projects-domain-claims
    intent: Update a domain claim
    question: Can I edit an existing domain claim?
  - id: delete-projects-domain-claims
    intent: Delete a domain claim
    question: How do I unclaim a domain from a project?
  phrasing_ops: 5
  slug: platform.sh-domain-claim-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to add, modify, or remove domains from a project. For more information on how domains function on Upsun, see the [Domains](https://docs.upsun.com/anchors/domains/custom/) s
  name: Platform.sh Domain Management API
  phrasing_intents:
  - id: list-projects-domains
    intent: List a project's user-specified domains
    question: Which custom domains are attached to my project?
  - id: create-projects-domains
    intent: Add a custom domain to a project
    question: How do I point a custom domain at my project?
  - id: get-projects-domains
    intent: Get a project domain
    question: What are the details of one custom domain on my project?
  - id: update-projects-domains
    intent: Update a project domain
    question: Can I change the settings of a custom domain on my project?
  - id: delete-projects-domains
    intent: Remove a project domain
    question: How do I remove a custom domain from my project?
  - id: list-projects-environments-domains
    intent: List an environment's user-specified domains
    question: Which custom domains are attached to a project environment?
  - id: create-projects-environments-domains
    intent: Add a domain to an environment
    question: How do I point a custom domain at a non-production environment?
  - id: get-projects-environments-domains
    intent: Get an environment domain
    question: How do I look up a domain attached to a development environment?
  phrasing_ops: 10
  slug: platform.sh-domain-management-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Environment Activity API from Platform.sh — 3 operation(s) for environment activity.
  name: Platform.sh Environment Activity API
  phrasing_intents:
  - id: list-projects-environments-activities
    intent: List an environment's activity log
    question: What has happened on my staging environment recently?
  - id: get-projects-environments-activities
    intent: Get an environment activity log entry
    question: What does one activity entry on an environment record?
  - id: action-projects-environments-activities-cancel
    intent: Cancel an environment activity
    question: Can I stop a long-running environment action?
  phrasing_ops: 3
  slug: platform.sh-environment-activity-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: On Upsun, an environment encompasses a single instance of your entire application stack, the services used by the application, the application's data storage, and the environment's backups. In general
  name: Platform.sh Environment API
  phrasing_intents:
  - id: list-projects-environments
    intent: List a project's environments
    question: Which environments exist in my Platform.sh project?
  - id: get-environment
    intent: Get one environment's details
    question: What are the details of a specific environment in my project?
  - id: update-environment
    intent: Update an environment
    question: Can I rename an environment or change its title?
  - id: delete-environment
    intent: Delete an environment
    question: How do I permanently delete an environment?
  - id: activate-environment
    intent: Activate an environment
    question: How do I turn an inactive environment back on?
  - id: branch-environment
    intent: Create a branch environment
    question: How do I create a new development environment branched from an existing one?
  - id: deactivate-environment
    intent: Deactivate an environment
    question: How do I shut down an environment's services but keep its Git branch?
  - id: deploy-environment
    intent: Deploy staged changes to an environment
    question: How do I release the staged changes on an environment?
  phrasing_ops: 20
  slug: platform.sh-environment-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: A snapshot is a complete backup of an environment, including all the persistent data from all services running in an environment and all files present in mounted volumes. These endpoints can be used t
  name: Platform.sh Environment Backups API
  phrasing_intents:
  - id: backup-environment
    intent: Back up an environment
    question: How do I take a backup of a Platform.sh environment?
  - id: list-projects-environments-backups
    intent: List an environment's backups
    question: Which backups exist for my environment?
  - id: get-projects-environments-backups
    intent: Get an environment backup
    question: What are the details of one environment backup?
  - id: delete-projects-environments-backups
    intent: Delete an environment backup
    question: How do I delete an old backup from an environment?
  - id: restore-backup
    intent: Restore an environment from a backup
    question: How do I roll back an environment to a snapshot?
  phrasing_ops: 5
  slug: platform.sh-environment-backups-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: 'Environment Types is the way Upsun manages access. We currently have 3 environment types: * Development * Staging * Production Each environment type will contain a group of users and their accesses. W'
  name: Platform.sh Environment Type API
  phrasing_intents:
  - id: list-projects-environment-types
    intent: List environment types
    question: Which environment types can I use for my project?
  - id: get-environment-type
    intent: Get an environment type's endpoints
    question: Which endpoints return information about a given environment type?
  phrasing_ops: 2
  slug: platform.sh-environment-type-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints manipulate user-defined variables which are bound to a specific environment, as well as (optionally) the children of an environment. These variables can be made available at both build
  name: Platform.sh Environment Variables API
  phrasing_intents:
  - id: list-projects-environments-variables
    intent: List an environment's variables
    question: What user-defined variables are set on an environment?
  - id: create-projects-environments-variables
    intent: Add an environment variable
    question: How do I add a new variable to an environment?
  - id: get-projects-environments-variables
    intent: Get an environment variable
    question: How do I read one variable's value from an environment?
  - id: update-projects-environments-variables
    intent: Update an environment variable
    question: How do I change an environment variable's value or scope?
  - id: delete-projects-environments-variables
    intent: Delete an environment variable
    question: How do I remove a variable from an environment?
  phrasing_ops: 5
  slug: platform.sh-environment-variables-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Grants API from Platform.sh — 2 operation(s) for grants.
  name: Platform.sh Grants API
  phrasing_intents:
  - id: list-user-extended-access
    intent: List a user's extended access
    question: Which projects and organizations does a user have extended access to?
  - id: get-access-document
    intent: Get an access document by ID
    question: How do I look up the full access document behind an access ID?
  phrasing_ops: 2
  slug: platform.sh-grants-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Http Traffic API from Platform.sh — 3 operation(s) for http traffic.
  name: Platform.sh Http Traffic API
  phrasing_intents:
  - id: http_metrics_timeline_urls
    intent: Rank URLs by HTTP impact over time
    question: Which URLs in my environment are the slowest and most frequent?
  - id: http_metrics_timeline_ips
    intent: Rank IP addresses by HTTP impact over time
    question: Which IP addresses are sending the most traffic to my environment?
  - id: http_metrics_timeline_user_agents
    intent: Rank user agents by HTTP impact over time
    question: Which user agents are making the most requests to my environment?
  phrasing_ops: 3
  slug: platform.sh-http-traffic-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to retrieve invoices from our billing system. An invoice of type "invoice" is generated automatically every month, if the customer has active projects. Invoices of type "cr
  name: Platform.sh Invoices API
  phrasing_intents:
  - id: list-org-invoices
    intent: List an organization's invoices
    question: Which invoices has my organization been billed for?
  - id: get-org-invoice
    intent: Get an organization invoice
    question: How do I view one invoice for my organization?
  phrasing_ops: 2
  slug: platform.sh-invoices-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: Multi-Factor Authentication (MFA) requires the user to present two (or more) types of evidence (or factors) to prove their identity. For example, the evidence might be a password and a device-generate
  name: Platform.sh MFA API
  phrasing_intents:
  - id: get-totp-enrollment
    intent: Get a user's TOTP enrollment status
    question: Is a user enrolled in TOTP two-factor authentication?
  - id: confirm-totp-enrollment
    intent: Confirm a TOTP enrollment
    question: How do I confirm a TOTP enrollment with a passcode?
  - id: withdraw-totp-enrollment
    intent: Withdraw a user's TOTP enrollment
    question: Can I remove TOTP from a user's account?
  - id: recreate-recovery-codes
    intent: Re-create a user's MFA recovery codes
    question: Can I generate new MFA recovery codes for a user?
  - id: get-org-mfa-enforcement
    intent: Get an organization's MFA enforcement settings
    question: Is MFA enforced for my organization?
  - id: enable-org-mfa-enforcement
    intent: Enforce MFA for an organization
    question: How do I require MFA for everyone in an organization?
  - id: disable-org-mfa-enforcement
    intent: Stop enforcing MFA for an organization
    question: Can I stop requiring MFA for an organization?
  - id: send-org-mfa-reminders
    intent: Remind organization members to set up MFA
    question: Can I remind specific members of an organization to set up MFA?
  phrasing_ops: 8
  slug: platform.sh-mfa-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: 'These endpoints can be used to retrieve order information from our billing system. Here you can view information about your bill for our services, include the billed amount and a link to a PDF of the '
  name: Platform.sh Orders API
  phrasing_intents:
  - id: download-invoice
    intent: Download an invoice
    question: How do I download the invoice for a completed order?
  - id: list-org-orders
    intent: List an organization's orders
    question: What orders has my organization placed?
  - id: get-org-order
    intent: Get an organization order
    question: How do I look up one order for my organization?
  - id: create-authorization-credentials
    intent: Authorize a 3D-Secure payment
    question: How do I confirm a payment that needs online authorization?
  phrasing_ops: 4
  slug: platform.sh-orders-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organization Invitations API from Platform.sh — 2 operation(s) for organization invitations.
  name: Platform.sh Organization Invitations API
  phrasing_intents:
  - id: create-org-invite
    intent: Invite a user to an organization
    question: How do I invite a teammate to my Platform.sh organization by email?
  - id: list-org-invites
    intent: List pending organization invitations
    question: Who has been invited to my organization and what state are those invitations in?
  - id: cancel-org-invite
    intent: Cancel a pending organization invitation
    question: How do I withdraw an invitation I sent to someone?
  phrasing_ops: 3
  slug: platform.sh-organization-invitations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organization Management API from Platform.sh — 4 operation(s) for organization management.
  name: Platform.sh Organization Management API
  phrasing_intents:
  - id: estimate-org
    intent: Estimate an organization's total spend
    question: How much do I expect to spend across my organization this month?
  - id: get-org-billing-alert-config
    intent: Get an organization's billing alert settings
    question: What billing alert thresholds are set for my organization?
  - id: update-org-billing-alert-config
    intent: Update an organization's billing alert settings
    question: How do I turn on billing alerts for an organization?
  - id: get-org-prepayment-info
    intent: Get an organization's prepayment balance
    question: How much prepayment credit does my organization have left?
  - id: list-org-prepayment-transactions
    intent: List an organization's prepayment transactions
    question: What prepayment transactions has my organization made?
  phrasing_ops: 5
  slug: platform.sh-organization-management-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organization Members API from Platform.sh — 2 operation(s) for organization members.
  name: Platform.sh Organization Members API
  phrasing_intents:
  - id: list-org-members
    intent: List members of an organization
    question: Who are the members of my Platform.sh organization?
  - id: create-org-member
    intent: Add a member to an organization
    question: How do I invite a user to join my organization?
  - id: get-org-member
    intent: Get an organization member
    question: What permissions does a specific member have?
  - id: update-org-member
    intent: Change an organization member's permissions
    question: Can I change a member's permissions without removing them?
  - id: delete-org-member
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  phrasing_ops: 5
  slug: platform.sh-organization-members-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organization Projects API from Platform.sh — 4 operation(s) for organization projects.
  name: Platform.sh Organization Projects API
  phrasing_intents:
  - id: list-org-projects
    intent: List projects in an organization
    question: Which projects exist in my organization?
  - id: create-org-project
    intent: Create a project in an organization
    question: How do I create a new project in my organization?
  - id: get-org-project
    intent: Get an organization project
    question: What are the details of one project in my organization?
  - id: update-org-project
    intent: Update an organization project
    question: Can I change the plan or timezone of an existing project?
  - id: delete-org-project
    intent: Delete an organization project
    question: How do I delete a project from my organization?
  - id: query-project-carbon
    intent: Get a project's carbon emissions
    question: How much carbon has a project emitted?
  - id: stream-org-project-provisioning
    intent: Stream provisioning progress for projects
    question: How do I watch projects being provisioned in my organization?
  phrasing_ops: 7
  slug: platform.sh-organization-projects-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Organizations API from Platform.sh — 4 operation(s) for organizations.
  name: Platform.sh Organizations API
  phrasing_intents:
  - id: list-user-orgs
    intent: List organizations a user belongs to
    question: Which organizations is a particular user a member of?
  - id: list-orgs
    intent: List organizations
    question: What organizations do I have access to?
  - id: create-org
    intent: Create an organization
    question: How do I create a new organization?
  - id: get-org
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: update-org
    intent: Update an organization
    question: How do I change an organization's label or security contact?
  - id: delete-org
    intent: Delete an organization
    question: How do I delete an organization?
  - id: query-organiation-carbon
    intent: Get an organization's carbon emissions
    question: How much carbon have all projects in an organization emitted?
  phrasing_ops: 7
  slug: platform.sh-organizations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Profiles API from Platform.sh — 2 operation(s) for profiles.
  name: Platform.sh Profiles API
  phrasing_intents:
  - id: get-org-address
    intent: Get an organization's billing address
    question: What billing address is on file for my organization?
  - id: update-org-address
    intent: Update an organization's billing address
    question: How do I change the billing address on my organization's account?
  - id: get-org-profile
    intent: Get an organization's profile
    question: What company name and VAT number are on file for my organization?
  - id: update-org-profile
    intent: Update an organization's profile
    question: How do I change the company name or VAT number on my organization's profile?
  phrasing_ops: 4
  slug: platform.sh-profiles-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Project Activity API from Platform.sh — 3 operation(s) for project activity.
  name: Platform.sh Project Activity API
  phrasing_intents:
  - id: list-projects-activities
    intent: List a project's activity log
    question: What actions have happened across all environments of my project?
  - id: get-projects-activities
    intent: Get one project activity log entry
    question: What state is a particular project activity in?
  - id: action-projects-activities-cancel
    intent: Cancel a project activity
    question: Can I stop an environment branch or snapshot that's still running?
  phrasing_ops: 3
  slug: platform.sh-project-activity-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: '## Project Overview On Upsun, a Project is backed by a single Git repository and encompasses your entire application stack, the services used by your application, the application''s data storage, the p'
  name: Platform.sh Project API
  phrasing_intents:
  - id: get-projects
    intent: Get a project's details
    question: What are the details of a Platform.sh project?
  - id: update-projects
    intent: Update a project
    question: Can I rename a project or change its default branch?
  - id: delete-projects
    intent: Delete a project
    question: How do I delete an entire project?
  - id: get-projects-capabilities
    intent: List a project's billing capabilities
    question: What billing capabilities does a project have?
  - id: action-projects-clear-build-cache
    intent: Clear a project's build cache
    question: How do I flush a project's corrupted build cache?
  - id: maintenance-redeploy-project
    intent: Redeploy a project in maintenance mode
    question: How do I redeploy a project for maintenance?
  phrasing_ops: 6
  slug: platform.sh-project-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Project Invitations API from Platform.sh — 2 operation(s) for project invitations.
  name: Platform.sh Project Invitations API
  phrasing_intents:
  - id: create-project-invite
    intent: Invite a user to a project by email
    question: How do I invite a teammate to a Platform.sh project by email?
  - id: list-project-invites
    intent: List pending invitations to a project
    question: Who has been invited to a Platform.sh project and are they still pending?
  - id: cancel-project-invite
    intent: Cancel a pending project invitation
    question: How do I withdraw an invitation I sent to a teammate?
  phrasing_ops: 3
  slug: platform.sh-project-invitations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to retrieve and manipulate project-level settings. Only the `initialize` property can be set by end users. It is used to initialize a project from an existing Git repositor
  name: Platform.sh Project Settings API
  phrasing_intents:
  - id: get-projects-settings
    intent: Get a project's global settings
    question: What global settings are configured for my project?
  - id: update-projects-settings
    intent: Update a project's global settings
    question: How do I change the data retention settings for a project?
  phrasing_ops: 2
  slug: platform.sh-project-settings-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints manipulate user-defined variables which are bound to an entire project. These variables are accessible to all environments within a single project, and they can be made available at bo
  name: Platform.sh Project Variables API
  phrasing_intents:
  - id: list-projects-variables
    intent: List a project's variables
    question: What variables are defined in my Platform.sh project?
  - id: create-projects-variables
    intent: Add a variable to a project
    question: How do I add a new variable to a Platform.sh project?
  - id: get-projects-variables
    intent: Get one project variable
    question: How do I read a single variable from a project?
  - id: update-projects-variables
    intent: Update a project variable
    question: How do I change the value of an existing project variable?
  - id: delete-projects-variables
    intent: Delete a project variable
    question: How do I remove a variable from a project?
  phrasing_ops: 5
  slug: platform.sh-project-variables-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Projects API from Platform.sh — 1 operation(s) for projects.
  name: Platform.sh Projects API
  phrasing_intents:
  - id: list-org-project-history
    intent: List a project's history
    question: What changes have been made to a project over time?
  phrasing_ops: 1
  slug: platform.sh-projects-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints retrieve information about which plans were assigned to a particular project at which time.
  name: Platform.sh Records API
  phrasing_intents:
  - id: list-org-plan-records
    intent: List an organization's plan records
    question: What plan records exist for my organization?
  - id: list-org-usage-records
    intent: List an organization's usage records
    question: How much did my organization use across its subscriptions?
  phrasing_ops: 2
  slug: platform.sh-records-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The References API from Platform.sh — 5 operation(s) for references.
  name: Platform.sh References API
  phrasing_intents:
  - id: list-referenced-users
    intent: Look up users referenced by a trusted service
    question: Which users does a trusted service reference?
  - id: list-referenced-teams
    intent: Look up teams from a signed reference link
    question: What teams are behind the ref:teams link in an API response?
  - id: list-referenced-orgs
    intent: Look up organizations from a signed reference link
    question: What organizations are behind the ref:organizations link in an API response?
  - id: list-referenced-projects
    intent: Look up projects from a signed reference link
    question: What projects are behind the ref:projects link in an API response?
  - id: list-referenced-regions
    intent: Look up regions from a signed reference link
    question: What regions are behind the ref:regions link in an API response?
  phrasing_ops: 5
  slug: platform.sh-references-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Regions API from Platform.sh — 2 operation(s) for regions.
  name: Platform.sh Regions API
  phrasing_intents:
  - id: list-regions
    intent: List available regions
    question: Which regions can I deploy my project into?
  - id: get-region
    intent: Get a region
    question: What details are available for one region?
  phrasing_ops: 2
  slug: platform.sh-regions-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Git repository backing projects hosted on Upsun can be accessed in a **read-only** manner through the `/projects/{projectId}/git/*` family of endpoints. With these endpoints, you can retrieve obje
  name: Platform.sh Repository API
  phrasing_intents:
  - id: get-projects-git-blobs
    intent: Read a file's raw content from a repo
    question: How do I read the raw content of a file in a project's repository?
  - id: get-projects-git-commits
    intent: Get a commit's details
    question: What tree and parents does a commit point to?
  - id: list-projects-git-refs
    intent: List a project's repository refs
    question: Which branches and tags exist in a project's repository?
  - id: get-projects-git-refs
    intent: Get one ref's details
    question: What commit does a specific branch point to?
  - id: get-projects-git-trees
    intent: Get a tree's contents
    question: What files and directories does a commit's tree contain?
  phrasing_ops: 5
  slug: platform.sh-repository-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Resources API from Platform.sh — 3 operation(s) for resources.
  name: Platform.sh Resources API
  phrasing_intents:
  - id: resources_overview
    intent: Get per-service resource utilization over time
    question: How much CPU and memory did each service use over a time range?
  - id: resources_summary
    intent: Summarize per-instance resource usage
    question: What is the average and maximum memory usage per instance?
  - id: resources_by_service
    intent: Get time-series metrics for one service
    question: How did a single service's memory pressure trend over time?
  phrasing_ops: 3
  slug: platform.sh-resources-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints modify an environment's `routes:` section of the `.upsun/config.yaml` file. For routes to propagate to child environments, the child environments must be synchronized with their parent
  name: Platform.sh Routing API
  phrasing_intents:
  - id: list-projects-environments-routes
    intent: List routes in an environment
    question: What routes are defined in my environment's config?
  - id: get-projects-environments-routes
    intent: Get a route's definition
    question: How do I read the definition of one route in an environment?
  phrasing_ops: 2
  slug: platform.sh-routing-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Runtime Operations API from Platform.sh — 1 operation(s) for runtime operations.
  name: Platform.sh Runtime Operations API
  phrasing_intents:
  - id: run-operation
    intent: Run a one-off command on a deployed environment
    question: How do I rebuild static assets on a deployed environment on demand?
  phrasing_ops: 1
  slug: platform.sh-runtime-operations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints interact with source code operations as defined in the `source.operations` key in a project's `.upsun/config.yaml` configuration. More information on source code operations is [availab
  name: Platform.sh Source Operations API
  phrasing_intents:
  - id: run-source-operation
    intent: Run a source code operation
    question: How do I run a source operation defined in my project's upsun config?
  - id: list-projects-environments-source-operations
    intent: List source code operations available in an environment
    question: Which source code operations are defined in my project's upsun config?
  phrasing_ops: 2
  slug: platform.sh-source-operations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The SSH Keys API from Platform.sh — 2 operation(s) for ssh keys.
  name: Platform.sh SSH Keys API
  phrasing_intents:
  - id: get-ssh-key
    intent: Get a user's SSH key
    question: How do I view the public key I added to my Platform.sh account?
  - id: delete-ssh-key
    intent: Delete a user's SSH key
    question: How do I remove an SSH key from my Platform.sh account?
  - id: create-ssh-key
    intent: Add a public SSH key to a user
    question: How do I add a public SSH key so I can deploy to Platform.sh?
  phrasing_ops: 3
  slug: platform.sh-ssh-keys-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: Each project is represented by a subscription that holds the plan information. These endpoints can be used to go to a larger plan, add more storage, or subscribe to optional features.
  name: Platform.sh Subscriptions API
  phrasing_intents:
  - id: can-update-subscription
    intent: Check if I can update a subscription
    question: Can I upgrade a subscription to more environments or storage?
  - id: estimate-new-org-subscription
    intent: Estimate the price of a new subscription
    question: How much would a new subscription cost for my organization?
  - id: can-create-new-org-subscription
    intent: Check if I can create a new subscription
    question: Can I create a new subscription for my organization?
  - id: estimate-org-subscription
    intent: Estimate a subscription's price
    question: What will my subscription cost before I commit?
  - id: get-org-subscription-current-usage
    intent: Get current usage for a subscription
    question: How much of my subscription's resources am I using?
  - id: list-subscription-addons
    intent: List addons for a subscription
    question: What addons are attached to my subscription?
  - id: get-subscription-usage-alerts
    intent: Get usage alerts for a subscription
    question: What usage alerts are set on my subscription?
  - id: update-subscription-usage-alerts
    intent: Update usage alerts on a subscription
    question: Can I change the usage alert thresholds on a subscription?
  phrasing_ops: 14
  slug: platform.sh-subscriptions-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  conformant_ops: 1
  description: These endpoints can be used to retrieve information about support ticket priority and allow you to submit new ticket to the Upsun Support Team.
  name: Platform.sh Support API
  phrasing_intents:
  - id: create-ticket
    intent: Open a support ticket
    question: How do I open a support ticket for a problem with my subscription?
  - id: update-ticket
    intent: Change a support ticket's status
    question: How do I change the status of an existing support ticket?
  - id: list-ticket-priorities
    intent: List support ticket priorities
    question: What priority levels can I choose when opening a support ticket?
  - id: list-ticket-categories
    intent: List support ticket categories
    question: What categories can I pick when opening a support ticket?
  phrasing_ops: 4
  slug: platform.sh-support-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to retrieve low-level information and interact with the core component of Upsun infrastructure. This is an internal API that can only be used by privileged users.
  name: Platform.sh System Information API
  phrasing_intents:
  - id: get-projects-system
    intent: Get Git server information for a project
    question: What is the current state of the Git server for my project?
  - id: action-projects-system-restart
    intent: Restart the Git server
    question: How do I force a Git server restart on a project?
  phrasing_ops: 2
  slug: platform.sh-system-information-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to manage tasks, which are one-off commands that can be run in the context of an environment. Tasks are useful for running database migrations, executing maintenance script
  name: Platform.sh Task API
  phrasing_intents:
  - id: list-projects-environments-tasks
    intent: List tasks in an environment
    question: What tasks have run on my staging environment?
  - id: get-projects-environments-tasks
    intent: Get a task in an environment
    question: How do I check the status of one task?
  - id: run-task
    intent: Run a task in an environment
    question: How do I trigger a task to run on demand?
  phrasing_ops: 3
  slug: platform.sh-task-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Team Access API from Platform.sh — 4 operation(s) for team access.
  name: Platform.sh Team Access API
  phrasing_intents:
  - id: list-project-team-access
    intent: List who has access to a project
    question: Which teams have access to a particular project?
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
    question: Which projects does a team have access to?
  - id: grant-team-project-access
    intent: Add a team to projects
    question: How do I add a team to several projects at once?
  - id: get-team-project-access
    intent: Get a team's access on one project
    question: What level of access does a team have on a particular project?
  - id: remove-team-project-access
    intent: Remove a team from a project
    question: What happens if I take a team off a project I'm managing?
  phrasing_ops: 8
  slug: platform.sh-team-access-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Teams API from Platform.sh — 5 operation(s) for teams.
  name: Platform.sh Teams API
  phrasing_intents:
  - id: list-teams
    intent: List teams in an organization
    question: Which teams exist in my organization?
  - id: create-team
    intent: Create a team
    question: How do I create a new team under an organization?
  - id: get-team
    intent: Get a team
    question: What are the details of a specific team?
  - id: update-team
    intent: Update a team's label or permissions
    question: Can I rename a team?
  - id: delete-team
    intent: Delete a team
    question: How do I remove a team?
  - id: list-team-members
    intent: List the members of a team
    question: Who belongs to a particular team?
  - id: create-team-member
    intent: Add a user to a team
    question: How do I add a user to a team?
  - id: get-team-member
    intent: Get a team member
    question: What are the details of one user on a team?
  phrasing_ops: 10
  slug: platform.sh-teams-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: Upsun can easily integrate with many third-party services, including Git hosting services (GitHub, GitLab, and Bitbucket), health notification services (email, Slack, PagerDuty), performance analytics
  name: Platform.sh Third-Party Integrations API
  phrasing_intents:
  - id: list-projects-integrations
    intent: List a project's third-party integrations
    question: Which third-party services are connected to my project?
  - id: create-projects-integrations
    intent: Connect a third-party service to a project
    question: How do I connect a third-party service to my project?
  - id: get-projects-integrations
    intent: Get a project integration
    question: What is configured on one integration of my project?
  - id: update-projects-integrations
    intent: Update a project integration
    question: Can I change the configuration of an existing integration?
  - id: delete-projects-integrations
    intent: Disconnect a third-party integration
    question: How do I disconnect a third-party service from my project?
  phrasing_ops: 5
  slug: platform.sh-third-party-integrations-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Tickets API from Platform.sh — 1 operation(s) for tickets.
  name: Platform.sh Tickets API
  phrasing_intents:
  - id: list-tickets
    intent: List support tickets
    question: What support tickets have I opened?
  phrasing_ops: 1
  slug: platform.sh-tickets-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The User Access API from Platform.sh — 4 operation(s) for user access.
  name: Platform.sh User Access API
  phrasing_intents:
  - id: list-project-user-access
    intent: List who has access to a project
    question: Who has access to a particular project?
  - id: grant-project-user-access
    intent: Grant a user access to a project
    question: How do I give someone access to a project?
  - id: get-project-user-access
    intent: Get one user's access to a project
    question: What permissions does a specific user have on a project?
  - id: update-project-user-access
    intent: Change a user's access to a project
    question: Can I change the permissions a user has on a project?
  - id: remove-project-user-access
    intent: Revoke a user's access to a project
    question: How do I remove someone from a project?
  - id: list-user-project-access
    intent: List the projects a user has access to
    question: Which projects has a given user been added to?
  - id: grant-user-project-access
    intent: Add a user to projects
    question: How do I add a user to several projects at once?
  - id: get-user-project-access
    intent: Check one user's project access
    question: What access does a given user have on a project?
  phrasing_ops: 10
  slug: platform.sh-user-access-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The User Profiles API from Platform.sh — 4 operation(s) for user profiles.
  name: Platform.sh User Profiles API
  phrasing_intents:
  - id: list-profiles
    intent: List user profiles
    question: Which user profiles exist in my account?
  - id: get-profile
    intent: Get a user profile
    question: What are the details of a specific user profile?
  - id: update-profile
    intent: Update a user profile
    question: How do I change a user's display name or company details?
  - id: get-address
    intent: Get a user's billing address
    question: What address is on file for a user?
  - id: update-address
    intent: Update a user's billing address
    question: How do I change a user's address?
  - id: create-profile-picture
    intent: Upload a user profile picture
    question: How do I upload a photo for a user profile?
  - id: delete-profile-picture
    intent: Remove a user profile picture
    question: How do I remove a user's profile picture?
  phrasing_ops: 7
  slug: platform.sh-user-profiles-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Users API from Platform.sh — 9 operation(s) for users.
  name: Platform.sh Users API
  phrasing_intents:
  - id: get-current-user-deprecated
    intent: Get the user behind my token (deprecated)
    question: Which user does my access token belong to, using the older /me endpoint?
  - id: get-current-user-verification-status
    intent: Check if my phone number is verified
    question: Do I need to verify my phone number before creating projects?
  - id: get-current-user-verification-status-full
    intent: Check if I need any verification to create projects
    question: Do I need phone or staff verification before I can create projects?
  - id: get-current-user
    intent: Get the user behind my token
    question: Who am I logged in as, from my access token?
  - id: get-user-by-email-address
    intent: Find a user by email address
    question: How do I look up a Platform.sh user by their email?
  - id: get-user-by-username
    intent: Find a user by username
    question: How do I find a user when I only know their username?
  - id: get-user
    intent: Get a user by ID
    question: How do I fetch a user's profile when I have their user ID?
  - id: update-user
    intent: Update a user's profile
    question: How do I change a user's name, company or website?
  phrasing_ops: 10
  slug: platform.sh-users-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: These endpoints can be used to retrieve vouchers associated with a particular user as well as apply a voucher to a particular user.
  name: Platform.sh Vouchers API
  phrasing_intents:
  - id: list-org-vouchers
    intent: List an organization's vouchers
    question: What vouchers have been issued to my organization?
  - id: apply-org-voucher
    intent: Apply a voucher to an organization
    question: How do I redeem a discount code against my organization's account?
  phrasing_ops: 2
  slug: platform.sh-vouchers-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Entry Point API from Platform.sh — 1 operation(s) for entry point.
  name: Platform.sh Entry Point API
  phrasing_intents:
  - id: observability_entrypoint
    intent: Get observability hypermedia links
    question: Where are the logs, metrics and HTTP traffic links for my environment?
  phrasing_ops: 1
  slug: platform.sh-entry-point-api
- baseURL: https://api.upsun.com
  baseurl_source: declared
  description: The Phone Number API from Platform.sh — 2 operation(s) for phone number.
  name: Platform.sh Phone Number API
  phrasing_intents:
  - id: verify-phone-number
    intent: Start a phone number verification
    question: How do I verify a user's phone number?
  - id: confirm-phone-number
    intent: Confirm a phone number verification code
    question: How do I confirm the code a user received for phone number verification?
  phrasing_ops: 2
  slug: platform.sh-phone-number-api
artifact_total: 75
asyncapis:
- description: ''
  name: Platform.Sh Webhooks
  slug: platform.sh-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://upsun.com/blog/index.xml
- group: other
  href: https://artifacts.apis.io/platform.sh/capabilities/platform.sh-capability-edges.yml
  title: Platform.sh Business Capability Map
  type: CapabilityMap
  url: capabilities/platform.sh-capability-edges.yml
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
  url: https://docs.upsun.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.upsun.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.upsun.com/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://developer.upsun.com/docs/core-concepts/get-support
- group: company
  title: ''
  type: Blog
  url: https://upsun.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/platformsh
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upsun.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://upsun.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://console.upsun.com/
- group: start
  title: ''
  type: Console
  url: https://console.platform.sh/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upsun.com/trust-center/legal/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upsun.com/trust-center/privacy/privacy-notice/
- group: auth
  title: ''
  type: TrustCenter
  url: https://upsun.com/trust-center/
- group: auth
  href: https://artifacts.apis.io/platform.sh/authentication/platform.sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/platform.sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/platform.sh/scopes/platform.sh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/platform.sh-scopes.yml
- group: build
  href: https://artifacts.apis.io/platform.sh/packages/platform.sh-packages.yml
  title: ''
  type: Packages
  url: packages/platform.sh-packages.yml
- group: build
  href: https://artifacts.apis.io/platform.sh/packages/platform.sh-packages.yml
  title: ''
  type: SDKs
  url: packages/platform.sh-packages.yml
- group: build
  href: https://artifacts.apis.io/platform.sh/cli/platform.sh-cli.yml
  title: ''
  type: CLI
  url: cli/platform.sh-cli.yml
- group: agent
  href: https://artifacts.apis.io/platform.sh/llms/platform.sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/platform.sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/platform.sh/well-known/platform.sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/platform.sh-well-known.yml
- group: auth
  href: https://artifacts.apis.io/platform.sh/well-known/platform.sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/platform.sh-security.txt
- group: auth
  href: https://artifacts.apis.io/platform.sh/security/platform.sh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/platform.sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/platform.sh/security/platform.sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/platform.sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/platform.sh/security/platform.sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/platform.sh-domain-security.yml
- group: design
  href: https://artifacts.apis.io/platform.sh/conformance/platform.sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/platform.sh-conformance.yml
- group: auth
  href: https://artifacts.apis.io/platform.sh/conformance/platform.sh-conformance.yml
  title: ''
  type: Compliance
  url: conformance/platform.sh-conformance.yml
- group: design
  href: https://artifacts.apis.io/platform.sh/lifecycle/platform.sh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/platform.sh-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/platform.sh/lifecycle/platform.sh-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/platform.sh-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/platform.sh/changelog/platform.sh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/platform.sh-changelog.yml
- group: design
  href: https://artifacts.apis.io/platform.sh/errors/platform.sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/platform.sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/platform.sh/conventions/platform.sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/platform.sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/platform.sh/data-model/platform.sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/platform.sh-data-model.yml
- group: other
  href: https://artifacts.apis.io/platform.sh/overlays/platform.sh-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/platform.sh-rest-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/platform.sh/plans/platform.sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/platform.sh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/platform.sh/rate-limits/platform.sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/platform.sh-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/platform.sh/mcp/platform.sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/platform.sh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/platform.sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/platform.sh/asyncapi/platform.sh-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/platform.sh-webhooks.yml
- group: build
  href: https://artifacts.apis.io/platform.sh/mcp/platform.sh-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/platform.sh-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/platform.sh/terms/platform.sh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/platform.sh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/platform.sh/privacy/platform.sh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/platform.sh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/platform.sh/compliance/platform.sh-compliance.yml
  title: ''
  type: Attestations
  url: compliance/platform.sh-compliance.yml
- group: other
  href: https://artifacts.apis.io/platform.sh/eligibility/platform.sh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/platform.sh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/platform.sh/ai-preferences/platform.sh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/platform.sh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/platform.sh/data-license/platform.sh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/platform.sh-data-license.yml
created: '2026-08-26'
description: 'Platform.sh is the container-based Platform-as-a-Service (PaaS) founded in 2010 and headquartered in Paris and San Francisco, best known for Git-driven deployments in which a single push plus a few YAML files provisions an entire cluster of applications and managed services (PostgreSQL, MySQL, Redis, RabbitMQ, OpenSearch and more) together with byte-for-byte preview environments cloned from production. The company rebranded to Upsun: platform.sh now redirects to upsun.com, the original Platform.sh product is documented as ''Upsun Fixed'' at docs.upsun.com, and the public REST API - whose own OpenAPI description reads ''Upsun, formerly Platform.sh'' - is still authenticated by the OAuth 2.0 authorization server at auth.api.platform.sh with regional gateways on platform.sh hosts. That API exposes 263 operations across projects, environments, backups, domains, certificates, variables, activities, organizations, teams, subscriptions and billing, returns RFC 9457 application/problem+json
  errors, and is accompanied by a first-party CLI, PHP/JavaScript API clients and language config readers published under the platformsh namespace.'
finops:
- has_sources: true
  method: derived
  name: Platform.sh Finops
  primary_unit: gb
  service_category: ''
  slug: platform.sh-finops
  template: false
image: https://upsun.com/default_social.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.upsun.com over HTTP requiring OAuth; 35 tools listed.
  name: Upsun MCP Server
  slug: upsun-mcp-server
modified: '2026-10-06'
name: Platform.sh
nav: Providers
network: true
overview: 'Platform.sh publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 60 APIs, including Add Ons API, Alerts API, API Tokens API, and 57 more. Tagged areas include Platform-as-a-Service, Cloud Hosting, Application Hosting, Deployment, and DevOps.


  The Platform.sh catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Platform.sh''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 42 more developer resources.'
plans:
- name: Platform.sh Plans Pricing
  plan_count: 29
  slug: platform.sh-plans-pricing
- name: Platform.sh Price Estimates
  plan_count: 0
  slug: platform.sh-price-estimates
random_paper: 14
rate_limits:
- limit_count: 0
  name: Platform.sh Rate Limits
  slug: platform.sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Platform.sh API Rules
  rule_count: 64
  severity_counts:
    error: 44
    hint: 0
    info: 8
    warn: 12
  slug: platform.sh-rules
scopes:
- name: Platform.sh Scopes
  scope_count: 1
  slug: platform.sh-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 69.9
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
    base: 65.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.93
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 60.9
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 69.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 60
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
screenshot: https://apis.io/screenshots/platform.sh/platform.sh-2026-09-02T151433.png
security:
- kind: authentication
  name: Platform.sh Authentication
  slug: platform.sh-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Platform.sh Domain Security
  slug: platform.sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Platform.sh Vulnerability Disclosure
  slug: platform.sh-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: platform.sh-add-domain-and-certificate
  slug: platform.sh-add-domain-and-certificate
  url: https://artifacts.apis.io/platform.sh/skills/platform.sh-add-domain-and-certificate.md
- name: platform.sh-authenticate-with-api-token
  slug: platform.sh-authenticate-with-api-token
  url: https://artifacts.apis.io/platform.sh/skills/platform.sh-authenticate-with-api-token.md
- name: platform.sh-back-up-and-restore-environment
  slug: platform.sh-back-up-and-restore-environment
  url: https://artifacts.apis.io/platform.sh/skills/platform.sh-back-up-and-restore-environment.md
- name: platform.sh-create-preview-environment
  slug: platform.sh-create-preview-environment
  url: https://artifacts.apis.io/platform.sh/skills/platform.sh-create-preview-environment.md
slug: platform.sh
tags:
- Platform-as-a-Service
- Cloud Hosting
- Application Hosting
- Deployment
- DevOps
- Continuous Deployment
- Containers
- Managed Service
- Developer Tools
- Infrastructure
- Multi-Cloud
- Web Hosting
website: https://upsun.com/
---
