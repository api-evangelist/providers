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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 119
  human_in_the_loop: 0
  name: CloudTruth Agentic Access
  operation_count: 211
  slug: cloudtruth-agentic-access
  summary_line: 211 operations · 119 acting
api_count: 1
apis:
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The audit API from CloudTruth — 3 operation(s) for audit.
  name: CloudTruth Audit API
  phrasing_intents:
  - id: audit_list
    intent: List audit log entries
    question: Who changed a parameter in our account recently?
  - id: audit_retrieve
    intent: Get one audit log entry
    question: What exactly happened in a specific audit log entry?
  - id: audit_summary_retrieve
    intent: Summarize the audit trail
    question: How much has changed across the account overall?
  phrasing_ops: 3
  slug: cloudtruth-audit-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The backup API from CloudTruth — 1 operation(s) for backup.
  name: CloudTruth Backup API
  phrasing_intents:
  - id: backup_snapshot_create
    intent: Take a snapshot of all projects
    question: Can I back up every project and parameter in one snapshot?
  phrasing_ops: 1
  slug: cloudtruth-backup-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The environments API from CloudTruth — 6 operation(s) for environments.
  name: CloudTruth Environments API
  phrasing_intents:
  - id: environments_list
    intent: List configuration environments
    question: What configuration environments exist in CloudTruth?
  - id: environments_create
    intent: Create a configuration environment
    question: How do I create a new environment for staging?
  - id: environments_pushes_list
    intent: List push operations for an environment
    question: Which pushes have been made to a given environment?
  - id: environments_tags_list
    intent: List tags on an environment
    question: What tags mark stable points in an environment's configuration?
  - id: environments_tags_create
    intent: Tag an environment's configuration
    question: How do I mark a stable point in an environment's configuration?
  - id: environments_tags_retrieve
    intent: Get an environment tag
    question: What does a specific tag on an environment record?
  - id: environments_tags_update
    intent: Replace an environment tag
    question: Can I overwrite an environment tag's name and description?
  - id: environments_tags_partial_update
    intent: Edit an environment tag
    question: Can I change just the description of an environment tag?
  phrasing_ops: 14
  slug: cloudtruth-environments-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The features API from CloudTruth — 1 operation(s) for features.
  name: CloudTruth Features API
  phrasing_intents:
  - id: features_retrieve
    intent: Check which features are enabled
    question: Which CloudTruth features are currently enabled?
  phrasing_ops: 1
  slug: cloudtruth-features-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The grants API from CloudTruth — 3 operation(s) for grants.
  name: CloudTruth Grants API
  phrasing_intents:
  - id: grants_list
    intent: List access control grants
    question: Who has access to my CloudTruth environments and projects?
  - id: grants_create
    intent: Create an access control grant
    question: How do I give a user or group access to a project or environment?
  - id: grants_retrieve
    intent: Get an access control grant
    question: What role does a specific grant give?
  - id: grants_update
    intent: Replace an access control grant
    question: How do I overwrite an existing grant with a new principal or role?
  - id: grants_partial_update
    intent: Change a grant's role or scope
    question: Can I change just the role on a grant without resending everything?
  - id: grants_destroy
    intent: Delete an access control grant
    question: How do I revoke one user's access to a project by removing their grant?
  - id: grants_multi_destroy
    intent: Delete grants matching a query
    question: How do I remove all grants for a user at once?
  phrasing_ops: 7
  slug: cloudtruth-grants-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The groups API from CloudTruth — 4 operation(s) for groups.
  name: CloudTruth Groups API
  phrasing_intents:
  - id: groups_list
    intent: List user groups
    question: Which user groups are defined in CloudTruth?
  - id: groups_create
    intent: Create a user group
    question: How do I create a group of users for assigning grants?
  - id: groups_retrieve
    intent: Get a user group
    question: What users are in a particular group?
  - id: groups_update
    intent: Replace a user group
    question: How do I overwrite a group's users and description?
  - id: groups_partial_update
    intent: Change a user group's users
    question: Can I add or remove users from a group without resending the whole group?
  - id: groups_destroy
    intent: Delete a user group
    question: How do I delete a group?
  - id: groups_add_create
    intent: Add a user to a group
    question: How do I add a user to an existing group?
  - id: groups_remove_create
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  phrasing_ops: 8
  slug: cloudtruth-groups-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The import API from CloudTruth — 1 operation(s) for import.
  name: CloudTruth Import API
  phrasing_intents:
  - id: import_create
    intent: Import parameters from text
    question: How do I import a block of text into CloudTruth as parameters?
  phrasing_ops: 1
  slug: cloudtruth-import-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The integrations API from CloudTruth — 44 operation(s) for integrations.
  name: CloudTruth Integrations API
  phrasing_intents:
  - id: integrations_aws_list
    intent: List AWS integrations
    question: Which AWS accounts have integrations set up in CloudTruth?
  - id: integrations_aws_create
    intent: Set up an AWS integration
    question: How do I connect CloudTruth to an AWS account?
  - id: integrations_aws_pulls_list
    intent: List AWS integration pulls
    question: What external value pulls are set up on an AWS integration?
  - id: integrations_aws_pulls_create
    intent: Create an AWS integration pull
    question: How do I pull AWS Secrets Manager values into CloudTruth?
  - id: integrations_aws_pulls_tasks_list
    intent: List tasks of an AWS integration pull
    question: Did the last run of an AWS integration pull succeed?
  - id: integrations_aws_pulls_tasks_steps_list
    intent: List steps of an AWS integration pull task
    question: What did each step of an AWS integration pull task do?
  - id: integrations_aws_pulls_tasks_steps_retrieve
    intent: Get one step of an AWS integration pull task
    question: What did a specific step of an AWS integration pull task change?
  - id: integrations_aws_pulls_tasks_retrieve
    intent: Get an AWS integration pull task
    question: What is the status of a specific task in an AWS integration pull?
  phrasing_ops: 72
  slug: cloudtruth-integrations-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The _internal API from CloudTruth — 1 operation(s) for _internal.
  name: CloudTruth Internal API
  phrasing_intents:
  - id: _internal_mev_lag_retrieve
    intent: Check MEV worker event lag
    question: How far behind is the MEV worker on processing scheduled events?
  phrasing_ops: 1
  slug: cloudtruth-internal-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The invitations API from CloudTruth — 5 operation(s) for invitations.
  name: CloudTruth Invitations API
  phrasing_intents:
  - id: invitations_list
    intent: List pending organization invitations
    question: Who has been invited to my organization and what role do they have?
  - id: invitations_create
    intent: Invite someone to the organization
    question: How do I invite a colleague to join my organization?
  - id: invitations_retrieve
    intent: Get an organization invitation
    question: What are the details of a specific invitation?
  - id: invitations_update
    intent: Replace an organization invitation
    question: Can I overwrite an invitation's details in full?
  - id: invitations_partial_update
    intent: Change part of an organization invitation
    question: Can I change just the role on an invitation without resending it?
  - id: invitations_destroy
    intent: Cancel an organization invitation
    question: How do I withdraw an invitation before it is accepted?
  - id: invitations_accept_create
    intent: Accept an organization invitation
    question: How do I accept an invitation to join an organization?
  - id: invitations_public_retrieve
    intent: Get an invitation's landing page details
    question: What does the unauthenticated invitation landing page show?
  phrasing_ops: 9
  slug: cloudtruth-invitations-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The log-destinations API from CloudTruth — 3 operation(s) for log-destinations.
  name: CloudTruth Log Destinations API
  phrasing_intents:
  - id: log_destinations_list
    intent: List audit log destinations
    question: Which SIEM destinations are configured to receive audit log exports?
  - id: log_destinations_create
    intent: Create a log destination
    question: How do I send CloudTruth audit events to a SIEM like Splunk or Datadog?
  - id: log_destinations_retrieve
    intent: Get a log destination
    question: What URL and configuration does one log destination have?
  - id: log_destinations_update
    intent: Replace a log destination
    question: How do I overwrite a log destination's URL and configuration in one call?
  - id: log_destinations_partial_update
    intent: Update fields of a log destination
    question: Can I disable a log destination without resending its URL and configuration?
  - id: log_destinations_destroy
    intent: Remove a log destination
    question: Can I remove a SIEM log destination I no longer export to?
  - id: log_destinations_test_create
    intent: Send a test record to a log destination
    question: How do I test that a log destination is reachable before saving it?
  phrasing_ops: 7
  slug: cloudtruth-log-destinations-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The memberships API from CloudTruth — 2 operation(s) for memberships.
  name: CloudTruth Memberships API
  phrasing_intents:
  - id: memberships_list
    intent: List organization memberships
    question: Who are the members of my organization and what roles do they hold?
  - id: memberships_create
    intent: Add a member to an organization
    question: How do I invite a new user to my organization?
  - id: memberships_retrieve
    intent: Get an organization membership
    question: What role does a specific user hold in my organization?
  - id: memberships_update
    intent: Replace an organization membership
    question: How do I fully replace an existing membership record?
  - id: memberships_partial_update
    intent: Change a member's role
    question: Can I change just a member's role without resending the rest of their membership?
  - id: memberships_destroy
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  phrasing_ops: 6
  slug: cloudtruth-memberships-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The organizations API from CloudTruth — 2 operation(s) for organizations.
  name: CloudTruth Organizations API
  phrasing_intents:
  - id: organizations_list
    intent: List organizations
    question: Which organizations exist in my CloudTruth account?
  - id: organizations_create
    intent: Create an organization
    question: How do I create a new organization?
  - id: organizations_retrieve
    intent: Get an organization
    question: What are the settings of one organization?
  - id: organizations_update
    intent: Replace an organization's settings
    question: How do I fully replace an organization's settings?
  - id: organizations_partial_update
    intent: Update an organization's settings
    question: Can I change just the SSO domain of an organization?
  - id: organizations_destroy
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 6
  slug: cloudtruth-organizations-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The projects API from CloudTruth — 20 operation(s) for projects.
  name: CloudTruth Projects API
  phrasing_intents:
  - id: projects_list
    intent: List configuration projects
    question: Which configuration projects exist in CloudTruth?
  - id: projects_create
    intent: Create a configuration project
    question: How do I create a new project to group configuration parameters?
  - id: projects_retrieve
    intent: Get a configuration project
    question: What are the details of one configuration project?
  - id: projects_update
    intent: Replace a configuration project
    question: How do I overwrite a whole project's settings at once?
  - id: projects_partial_update
    intent: Rename or edit a configuration project
    question: Can I rename a project without resending everything?
  - id: projects_destroy
    intent: Delete a configuration project
    question: How do I delete a configuration project?
  - id: projects_copy_create
    intent: Copy a configuration project
    question: How do I duplicate a project with its parameters?
  - id: projects_parameter_export_list
    intent: Export a project's parameters
    question: How do I export all parameters in a project as dotenv or shell variables?
  phrasing_ops: 40
  slug: cloudtruth-projects-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The reports API from CloudTruth — 2 operation(s) for reports.
  name: CloudTruth Reports API
  phrasing_intents:
  - id: reports_expired_values_retrieve
    intent: Report values that have already expired
    question: Which secrets have already expired in my account?
  - id: reports_expiring_values_retrieve
    intent: Report values that expire soon
    question: Which secrets are about to expire?
  phrasing_ops: 2
  slug: cloudtruth-reports-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The Schema API from CloudTruth — 1 operation(s) for schema.
  name: CloudTruth Schema API
  phrasing_intents:
  - id: api_schema_retrieve
    intent: Get the API's OpenAPI schema
    question: Where can I download the OpenAPI schema for this API?
  phrasing_ops: 1
  slug: cloudtruth-schema-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The types API from CloudTruth — 4 operation(s) for types.
  name: CloudTruth Types API
  phrasing_intents:
  - id: types_list
    intent: List parameter types
    question: Which parameter types are defined in CloudTruth?
  - id: types_create
    intent: Create a parameter type
    question: How do I define a new parameter type with its own rules?
  - id: types_rules_list
    intent: List rules on a parameter type
    question: What validation rules apply to a parameter type?
  - id: types_rules_create
    intent: Add a rule to a parameter type
    question: How do I require a parameter value to be at least a minimum length?
  - id: types_rules_retrieve
    intent: Get a parameter type rule
    question: How do I read the rule applied to a parameter type?
  - id: types_rules_update
    intent: Replace a parameter type rule
    question: How do I overwrite a rule on a parameter type with new constraints?
  - id: types_rules_partial_update
    intent: Change some fields of a parameter type rule
    question: Can I change just the constraint on a parameter type rule without resending the rest?
  - id: types_rules_destroy
    intent: Delete a parameter type rule
    question: Can I remove a rule from a parameter type?
  phrasing_ops: 12
  slug: cloudtruth-types-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The users API from CloudTruth — 3 operation(s) for users.
  name: CloudTruth Users API
  phrasing_intents:
  - id: users_list
    intent: List users
    question: Who are the users in my CloudTruth organization?
  - id: users_retrieve
    intent: Get a user
    question: How do I look up one user by ID?
  - id: users_update
    intent: Replace a user's ChatGPT threads
    question: How do I overwrite a user's ChatGPT threads?
  - id: users_partial_update
    intent: Update a user's ChatGPT threads
    question: Can I add or remove a few ChatGPT threads for a user?
  - id: users_destroy
    intent: Delete a user
    question: How do I remove a user from an organization?
  - id: users_current_retrieve
    intent: Get the current user
    question: How do I find out which user my token belongs to?
  phrasing_ops: 6
  slug: cloudtruth-users-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The utils API from CloudTruth — 1 operation(s) for utils.
  name: CloudTruth Utils API
  phrasing_intents:
  - id: utils_generate_password_create
    intent: Generate a random password
    question: Can CloudTruth generate a random password for me?
  phrasing_ops: 1
  slug: cloudtruth-utils-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The webhooks API from CloudTruth — 2 operation(s) for webhooks.
  name: CloudTruth Webhooks API
  phrasing_intents:
  - id: webhooks_list
    intent: List webhooks
    question: Which webhooks are configured for my organization?
  - id: webhooks_create
    intent: Create a webhook
    question: How do I send a Slack notification every time a secret is rotated?
  - id: webhooks_retrieve
    intent: Get a webhook
    question: What events and URL does a specific webhook use?
  - id: webhooks_update
    intent: Replace a webhook
    question: How do I overwrite a webhook's URL and events in one call?
  - id: webhooks_partial_update
    intent: Update a webhook's fields
    question: Can I change just the URL of an existing webhook?
  - id: webhooks_destroy
    intent: Delete a webhook
    question: How do I stop a webhook from firing by deleting it?
  phrasing_ops: 6
  slug: cloudtruth-webhooks-api
- baseURL: https://api.cloudtruth.io
  baseurl_source: declared
  description: The Service Accounts API from CloudTruth — 3 operation(s) for service accounts.
  name: CloudTruth Service Accounts API
  phrasing_intents:
  - id: serviceaccounts_list
    intent: List service accounts
    question: Which service accounts exist for my build systems?
  - id: serviceaccounts_create
    intent: Create a service account
    question: How do I create a service account for a build system?
  - id: serviceaccounts_retrieve
    intent: Get a service account
    question: What role and owner does a given service account have?
  - id: serviceaccounts_update
    intent: Replace a service account's role
    question: How do I change the role of an existing service account?
  - id: serviceaccounts_partial_update
    intent: Change a service account's owner or description
    question: Can I change just the owner of a service account?
  - id: serviceaccounts_destroy
    intent: Delete a service account
    question: How do I delete a service account?
  - id: serviceaccounts_rekey_create
    intent: Rotate a service account's API key
    question: How do I rotate the API key of a service account?
  phrasing_ops: 7
  slug: cloudtruth-service-accounts-api
artifact_total: 91
asyncapis:
- description: ''
  name: Cloudtruth Webhooks
  slug: cloudtruth-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cloudtruth/capabilities/cloudtruth-capability-edges.yml
  title: CloudTruth Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudtruth-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cloudtruth/plans/cloudtruth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudtruth-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cloudtruth/agentic-access/cloudtruth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudtruth-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cloudtruth/rules/cloudtruth-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudtruth-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudtruth/json-ld/cloudtruth-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudtruth-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudtruth/vocabulary/cloudtruth-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudtruth-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudtruth/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudtruth/asyncapi/cloudtruth-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudtruth-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cloudtruth/data-model/cloudtruth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudtruth-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudtruth/errors/cloudtruth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudtruth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudtruth/conformance/cloudtruth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudtruth-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudtruth/llms/cloudtruth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudtruth-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudtruth/well-known/cloudtruth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudtruth-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudtruth/hosts/cloudtruth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudtruth-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudtruth/vendors/cloudtruth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudtruth-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudtruth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudtruth.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudtruth.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudtruth
- group: company
  title: ''
  type: Blog
  url: https://cloudtruth.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudtruth.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudtruth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.cloudtruth.io/api/schema/redoc/
- group: docs
  title: ''
  type: APIReference
  url: https://api.cloudtruth.io/api/schema/redoc/
- group: auth
  href: https://artifacts.apis.io/cloudtruth/authentication/cloudtruth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudtruth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudtruth/security/cloudtruth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudtruth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudtruth.com/
- group: commercial
  href: https://artifacts.apis.io/cloudtruth/terms/cloudtruth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudtruth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudtruth/privacy/cloudtruth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudtruth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudtruth/eligibility/cloudtruth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudtruth-eligibility.yml
created: '2026-10-09'
description: CloudTruth provides a Config Data Platform that helps enterprises eliminate misconfigurations across cloud, IaC, and application settings. The platform enables teams to centrally manage configuration data, enforce policies, and integrate with CI/CD pipelines, Kubernetes, Terraform, and other tools. CloudTruth offers secure storage, versioning, and audit trails for configuration values, supporting compliance and reducing risk of configuration drift. It serves developers, DevOps, and security engineers seeking reliable configuration management at scale.
finops:
- has_sources: true
  method: derived
  name: CloudTruth Finops
  primary_unit: ''
  service_category: ''
  slug: cloudtruth-finops
  template: true
image: https://cloudtruth.com/wp-content/uploads/2025/06/drift-logo-1.svg
json_schemas:
- name: AuditTrail
  property_count: 12
  slug: cloudtruth-audit-trail
- name: AuditTrailSummary
  property_count: 4
  slug: cloudtruth-audit-trail-summary
- name: AwsPull
  property_count: 15
  slug: cloudtruth-aws-pull
- name: AwsPush
  property_count: 19
  slug: cloudtruth-aws-push
- name: AzureKeyVaultPush
  property_count: 17
  slug: cloudtruth-azure-key-vault-push
- name: BackupDataSnapshot
  property_count: 4
  slug: cloudtruth-backup-data-snapshot
- name: ExpiredValuesResponse
  property_count: 1
  slug: cloudtruth-expired-values-response
- name: ExpiringValuesResponse
  property_count: 1
  slug: cloudtruth-expiring-values-response
- name: FeaturesResponse
  property_count: 4
  slug: cloudtruth-features-response
- name: GeneratedPasswordResponse
  property_count: 1
  slug: cloudtruth-generated-password-response
- name: Grant
  property_count: 7
  slug: cloudtruth-grant
- name: GrantUpdate
  property_count: 7
  slug: cloudtruth-grant-update
- name: GroupAddRemove
  property_count: 7
  slug: cloudtruth-group-add-remove
- name: Group
  property_count: 7
  slug: cloudtruth-group
- name: ImportCreateRequest
  property_count: 10
  slug: cloudtruth-import-create-request
- name: ImportCreateResponse
  property_count: 1
  slug: cloudtruth-import-create-response
- name: InvitationCreate
  property_count: 2
  slug: cloudtruth-invitation-create
- name: InvitationPublic
  property_count: 9
  slug: cloudtruth-invitation-public
- name: Invitation
  property_count: 10
  slug: cloudtruth-invitation
- name: LogDestinations
  property_count: 13
  slug: cloudtruth-log-destinations
- name: MembershipCreate
  property_count: 2
  slug: cloudtruth-membership-create
- name: Membership
  property_count: 7
  slug: cloudtruth-membership
- name: MevLagResponse
  property_count: 5
  slug: cloudtruth-mev-lag-response
- name: OrganizationCreate
  property_count: 2
  slug: cloudtruth-organization-create
- name: Organization
  property_count: 22
  slug: cloudtruth-organization
- name: PaginatedAuditTrailList
  property_count: 4
  slug: cloudtruth-paginated-audit-trail-list
- name: PaginatedGrantList
  property_count: 4
  slug: cloudtruth-paginated-grant-list
- name: PaginatedGroupList
  property_count: 4
  slug: cloudtruth-paginated-group-list
- name: PaginatedInvitationList
  property_count: 4
  slug: cloudtruth-paginated-invitation-list
- name: PaginatedLogDestinationsList
  property_count: 4
  slug: cloudtruth-paginated-log-destinations-list
- name: PaginatedMembershipList
  property_count: 4
  slug: cloudtruth-paginated-membership-list
- name: PaginatedOrganizationList
  property_count: 4
  slug: cloudtruth-paginated-organization-list
- name: PaginatedServiceAccountList
  property_count: 4
  slug: cloudtruth-paginated-service-account-list
- name: PaginatedUserList
  property_count: 4
  slug: cloudtruth-paginated-user-list
- name: PaginatedWebHooksList
  property_count: 4
  slug: cloudtruth-paginated-web-hooks-list
- name: Parameter
  property_count: 20
  slug: cloudtruth-parameter
- name: ParameterTypeRule
  property_count: 9
  slug: cloudtruth-parameter-type-rule
- name: ParameterTypeRuleUpdate
  property_count: 7
  slug: cloudtruth-parameter-type-rule-update
- name: ParameterType
  property_count: 10
  slug: cloudtruth-parameter-type
- name: ParameterTypeUpdate
  property_count: 7
  slug: cloudtruth-parameter-type-update
- name: PatchedAwsPull
  property_count: 15
  slug: cloudtruth-patched-aws-pull
- name: PatchedGrantUpdate
  property_count: 7
  slug: cloudtruth-patched-grant-update
- name: PatchedGroup
  property_count: 7
  slug: cloudtruth-patched-group
- name: PatchedInvitation
  property_count: 10
  slug: cloudtruth-patched-invitation
- name: PatchedLogDestinations
  property_count: 13
  slug: cloudtruth-patched-log-destinations
- name: PatchedMembership
  property_count: 7
  slug: cloudtruth-patched-membership
- name: PatchedOrganization
  property_count: 22
  slug: cloudtruth-patched-organization
- name: PatchedParameterTypeRuleUpdate
  property_count: 7
  slug: cloudtruth-patched-parameter-type-rule-update
- name: PatchedParameterTypeUpdate
  property_count: 7
  slug: cloudtruth-patched-parameter-type-update
- name: PatchedServiceAccount
  property_count: 9
  slug: cloudtruth-patched-service-account
- name: PatchedUpdateUser
  property_count: 1
  slug: cloudtruth-patched-update-user
- name: PatchedWebHooks
  property_count: 8
  slug: cloudtruth-patched-web-hooks
- name: ServiceAccountCreateRequest
  property_count: 4
  slug: cloudtruth-service-account-create-request
- name: ServiceAccountCreateResponse
  property_count: 10
  slug: cloudtruth-service-account-create-response
- name: ServiceAccount
  property_count: 9
  slug: cloudtruth-service-account
- name: ServiceAccountUpdateRequest
  property_count: 3
  slug: cloudtruth-service-account-update-request
- name: UpdateUser
  property_count: 1
  slug: cloudtruth-update-user
- name: User
  property_count: 12
  slug: cloudtruth-user
- name: Value
  property_count: 27
  slug: cloudtruth-value
- name: WebHooks
  property_count: 8
  slug: cloudtruth-web-hooks
jsonld:
- class_count: 120
  name: Cloudtruth Context
  property_count: 174
  slug: cloudtruth-context
layout: provider
modified: '2026-10-09'
name: CloudTruth
nav: Providers
network: true
overview: 'CloudTruth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Audit API, Backup API, Environments API, and 18 more. Tagged areas include Company, Config Management, DevOps, Cloud, and Security.


  The CloudTruth catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CloudTruth''s developer surface includes pricing, engineering blog, getting-started guide, documentation, API reference, authentication, and 24 more developer resources.'
plans:
- name: CloudTruth Plans Pricing
  plan_count: 1
  slug: cloudtruth-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: CloudTruth API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 5
  slug: cloudtruth-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.96
  coverage:
    artifact_dirs: 33
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudtruth/cloudtruth-2026-11-03T124604.png
security:
- kind: authentication
  name: CloudTruth Authentication
  slug: cloudtruth-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: CloudTruth Domain Security
  slug: cloudtruth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: cloudtruth-create-aws-integration
  slug: cloudtruth-create-aws-integration
  url: https://artifacts.apis.io/cloudtruth/skills/cloudtruth-create-aws-integration.md
- name: cloudtruth-create-project-with-parameter
  slug: cloudtruth-create-project-with-parameter
  url: https://artifacts.apis.io/cloudtruth/skills/cloudtruth-create-project-with-parameter.md
slug: cloudtruth
tags:
- Company
- Config Management
- DevOps
- Cloud
- Security
website: https://cloudtruth.com/
---
