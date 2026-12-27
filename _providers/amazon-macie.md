---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 2
  name: Amazon Macie Agentic Access
  operation_count: 81
  slug: amazon-macie-agentic-access
  summary_line: 81 operations · 41 acting · 2 human-in-the-loop
api_count: 22
apis:
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Admin API from Amazon Macie — 2 operation(s) for admin.
  name: Amazon Macie Admin API
  phrasing_intents:
  - id: DescribeOrganizationConfiguration
    intent: Get the Macie admin settings for an organization
    question: What Macie configuration is set for my organization in Organizations?
  - id: UpdateOrganizationConfiguration
    intent: Change the Macie admin settings for an organization
    question: How do I turn on auto-enable for Macie in my organization?
  - id: DisableOrganizationAdminAccount
    intent: Remove a Macie administrator account
    question: How do I stop an account from being the Macie administrator?
  - id: EnableOrganizationAdminAccount
    intent: Designate a Macie administrator account
    question: How do I make a specific account the delegated Macie administrator?
  - id: ListOrganizationAdminAccounts
    intent: List delegated Macie administrator accounts
    question: Which accounts are delegated as Macie administrators in my organization?
  phrasing_ops: 5
  slug: amazon-macie-admin-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Administrator API from Amazon Macie — 2 operation(s) for administrator.
  name: Amazon Macie Administrator API
  phrasing_intents:
  - id: DisassociateFromAdministratorAccount
    intent: Disassociate a member account from its administrator
    question: How do I stop a member account from being managed by its Macie administrator?
  - id: GetAdministratorAccount
    intent: Get the administrator account for this account
    question: Which account is my Macie administrator?
  phrasing_ops: 2
  slug: amazon-macie-administrator-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Allow Lists API from Amazon Macie — 2 operation(s) for allow lists.
  name: Amazon Macie Allow Lists API
  phrasing_intents:
  - id: CreateAllowList
    intent: Create an allow list
    question: How do I define a new allow list that excludes certain findings from classification?
  - id: ListAllowLists
    intent: List data discovery allow lists
    question: Which allow lists are defined in my Macie account?
  - id: DeleteAllowList
    intent: Delete an allow list
    question: How do I delete an allow list?
  - id: GetAllowList
    intent: Get an allow list's settings and status
    question: What criteria and status does a specific allow list have?
  - id: UpdateAllowList
    intent: Update an allow list's criteria
    question: How do I change the criteria of an existing allow list?
  phrasing_ops: 5
  slug: amazon-macie-allow-lists-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Automated Discovery API from Amazon Macie — 1 operation(s) for automated discovery.
  name: Amazon Macie Automated Discovery API
  phrasing_intents:
  - id: BatchUpdateAutomatedDiscoveryAccounts
    intent: Change discovery status for several accounts
    question: How do I turn automated discovery on or off for many accounts at once?
  - id: ListAutomatedDiscoveryAccounts
    intent: List accounts' automated discovery status
    question: Which of my accounts have automated sensitive data discovery enabled?
  - id: GetAutomatedDiscoveryConfiguration
    intent: Get automated discovery settings
    question: What is the current configuration of automated discovery for my account?
  - id: UpdateAutomatedDiscoveryConfiguration
    intent: Enable or disable automated discovery
    question: How do I turn on automated discovery for all organization members?
  phrasing_ops: 4
  slug: amazon-macie-automated-discovery-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Classification Export Configuration API from Amazon Macie — 1 operation(s) for classification export configuration.
  name: Amazon Macie Classification Export Configuration API
  phrasing_intents:
  - id: GetClassificationExportConfiguration
    intent: Get the classification export settings
    question: Where are my data classification results being stored?
  - id: PutClassificationExportConfiguration
    intent: Set the classification export settings
    question: How do I change where classification results are exported?
  phrasing_ops: 2
  slug: amazon-macie-classification-export-configuration-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Classification Scopes API from Amazon Macie — 2 operation(s) for classification scopes.
  name: Amazon Macie Classification Scopes API
  phrasing_intents:
  - id: GetClassificationScope
    intent: Get an account's classification scope
    question: What S3 buckets and data locations does my classification scope cover?
  - id: UpdateClassificationScope
    intent: Update an account's classification scope
    question: Can I change which S3 buckets a classification scope includes?
  - id: ListClassificationScopes
    intent: List classification scopes
    question: Which classification scopes exist in my account?
  phrasing_ops: 3
  slug: amazon-macie-classification-scopes-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Custom Data Identifiers API from Amazon Macie — 5 operation(s) for custom data identifiers.
  name: Amazon Macie Custom Data Identifiers API
  phrasing_intents:
  - id: BatchGetCustomDataIdentifiers
    intent: Look up several custom data identifiers
    question: How do I fetch the settings of a batch of custom data identifiers at once?
  - id: CreateCustomDataIdentifier
    intent: Create a custom data identifier
    question: How do I define a custom data identifier that flags credit card numbers in my data?
  - id: DeleteCustomDataIdentifier
    intent: Delete a custom data identifier
    question: How do I remove a custom data identifier I no longer use?
  - id: GetCustomDataIdentifier
    intent: Get one custom data identifier
    question: What regex and severity does a specific custom data identifier use?
  - id: ListCustomDataIdentifiers
    intent: List custom data identifiers
    question: Which custom data identifiers exist in my account?
  - id: TestCustomDataIdentifier
    intent: Test a custom data identifier against sample text
    question: Does my custom identifier catch a sample text string correctly?
  phrasing_ops: 6
  slug: amazon-macie-custom-data-identifiers-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Findings API from Amazon Macie — 6 operation(s) for findings.
  name: Amazon Macie Findings API
  phrasing_intents:
  - id: CreateSampleFindings
    intent: Create sample findings for testing
    question: How do I generate sample findings to test my Macie setup?
  - id: GetFindings
    intent: Get details of specific findings
    question: How do I see the details of a specific finding?
  - id: GetFindingStatistics
    intent: Get aggregated statistics about findings
    question: What are the totals and averages for my findings?
  - id: ListFindings
    intent: List findings
    question: Which findings have been detected in my account?
  - id: GetSensitiveDataOccurrences
    intent: Get sensitive data occurrences in a finding
    question: Where in the data did a finding report sensitive data?
  - id: GetSensitiveDataOccurrencesAvailability
    intent: Check if sensitive data occurrences are available
    question: Is the sensitive data revealed for a finding yet?
  phrasing_ops: 6
  slug: amazon-macie-findings-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Findings Publication Configuration API from Amazon Macie — 1 operation(s) for findings publication configuration.
  name: Amazon Macie Findings Publication Configuration API
  phrasing_intents:
  - id: GetFindingsPublicationConfiguration
    intent: Get Security Hub findings publication settings
    question: Is Macie publishing findings to Security Hub right now?
  - id: PutFindingsPublicationConfiguration
    intent: Update Security Hub findings publication settings
    question: How do I turn on Security Hub findings publication?
  phrasing_ops: 2
  slug: amazon-macie-findings-publication-configuration-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Findingsfilters API from Amazon Macie — 2 operation(s) for findingsfilters.
  name: Amazon Macie Findingsfilters API
  phrasing_intents:
  - id: CreateFindingsFilter
    intent: Create a findings filter
    question: How do I create a filter that automatically archives findings matching certain criteria?
  - id: ListFindingsFilters
    intent: List findings filters
    question: Which findings filters are saved in my Macie account?
  - id: DeleteFindingsFilter
    intent: Delete a findings filter
    question: How do I delete a findings filter I no longer need?
  - id: GetFindingsFilter
    intent: Get a findings filter
    question: What criteria does a particular findings filter use?
  - id: UpdateFindingsFilter
    intent: Update a findings filter
    question: Can I change the criteria of an existing findings filter?
  phrasing_ops: 5
  slug: amazon-macie-findingsfilters-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Invitations API from Amazon Macie — 5 operation(s) for invitations.
  name: Amazon Macie Invitations API
  phrasing_intents:
  - id: AcceptInvitation
    intent: Accept a Macie membership invitation
    question: How do I accept a Macie membership invitation from another account?
  - id: CreateInvitations
    intent: Send Macie membership invitations
    question: How do I invite other accounts to join my Macie membership?
  - id: ListInvitations
    intent: List Macie membership invitations received
    question: Which Macie membership invitations have I received?
  - id: DeclineInvitations
    intent: Decline Macie membership invitations
    question: How do I turn down Macie membership invitations I received?
  - id: DeleteInvitations
    intent: Delete Macie membership invitations
    question: How do I delete Macie membership invitations I no longer want?
  - id: GetInvitationsCount
    intent: Count Macie membership invitations received
    question: How many Macie membership invitations have I received?
  phrasing_ops: 6
  slug: amazon-macie-invitations-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Jobs API from Amazon Macie — 3 operation(s) for jobs.
  name: Amazon Macie Jobs API
  phrasing_intents:
  - id: CreateClassificationJob
    intent: Create a classification job
    question: How do I start a one-time or recurring classification job?
  - id: DescribeClassificationJob
    intent: Get a classification job's status and settings
    question: What status is my classification job in?
  - id: UpdateClassificationJob
    intent: Cancel a classification job
    question: How do I stop a classification job that is still running?
  - id: ListClassificationJobs
    intent: List classification jobs
    question: Which classification jobs have I created?
  phrasing_ops: 4
  slug: amazon-macie-jobs-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Macie API from Amazon Macie — 2 operation(s) for macie.
  name: Amazon Macie API
  phrasing_intents:
  - id: DisableMacie
    intent: Disable Macie and delete its settings
    question: How do I turn off Macie and remove all its settings?
  - id: EnableMacie
    intent: Enable Macie and set its settings
    question: How do I turn on Macie and set its publishing frequency?
  - id: GetMacieSession
    intent: Get Macie account status and settings
    question: Is Macie enabled on my account and what are its settings?
  - id: UpdateMacieSession
    intent: Suspend or re-enable Macie
    question: Can I pause Macie without deleting it?
  - id: UpdateMemberSession
    intent: Suspend or re-enable Macie for a member account
    question: Can an administrator pause Macie for a member account?
  phrasing_ops: 5
  slug: amazon-macie-macie-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Managed Data Identifiers API from Amazon Macie — 1 operation(s) for managed data identifiers.
  name: Amazon Macie Managed Data Identifiers API
  phrasing_intents:
  - id: ListManagedDataIdentifiers
    intent: List managed data identifiers
    question: Which managed data identifiers does Macie provide?
  phrasing_ops: 1
  slug: amazon-macie-managed-data-identifiers-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Master API from Amazon Macie — 2 operation(s) for master.
  name: Amazon Macie Master API
  phrasing_intents:
  - id: DisassociateFromMasterAccount
    intent: Disassociate a member account from its administrator
    question: How do I stop a member account from being managed by its administrator account?
  - id: GetMasterAccount
    intent: Get the administrator account of an account
    question: Which administrator account manages this account?
  phrasing_ops: 2
  slug: amazon-macie-master-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Members API from Amazon Macie — 3 operation(s) for members.
  name: Amazon Macie Members API
  phrasing_intents:
  - id: CreateMember
    intent: Associate an account with a Macie admin
    question: How do I associate a new account with my Macie administrator account?
  - id: ListMembers
    intent: List accounts associated with a Macie admin
    question: Which accounts are associated with my Macie administrator account?
  - id: DeleteMember
    intent: Delete a Macie member account association
    question: How do I delete the association between my Macie admin and a member account?
  - id: GetMember
    intent: Get details of a Macie member account
    question: What details are stored for one account associated with my Macie admin?
  - id: DisassociateMember
    intent: Disassociate a Macie admin from a member account
    question: How do I disassociate my Macie administrator account from a member account?
  phrasing_ops: 5
  slug: amazon-macie-members-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Resource Profiles API from Amazon Macie — 2 operation(s) for resource profiles.
  name: Amazon Macie Resource Profiles API
  phrasing_intents:
  - id: GetResourceProfile
    intent: Get an S3 bucket's sensitivity score
    question: What is the sensitivity score for an S3 bucket?
  - id: UpdateResourceProfile
    intent: Set a sensitivity score on an S3 bucket
    question: How do I set a maximum sensitivity score on a bucket?
  - id: ListResourceProfileArtifacts
    intent: List objects discovered in a bucket
    question: Which objects did Macie select for discovery in a bucket?
  - id: ListResourceProfileDetections
    intent: List sensitive data types found in a bucket
    question: What types and amounts of sensitive data did Macie find in a bucket?
  - id: UpdateResourceProfileDetections
    intent: Exclude data identifiers from a bucket's score
    question: Can I stop certain data identifiers from affecting a bucket's sensitivity score?
  phrasing_ops: 5
  slug: amazon-macie-resource-profiles-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Reveal Configuration API from Amazon Macie — 1 operation(s) for reveal configuration.
  name: Amazon Macie Reveal Configuration API
  phrasing_intents:
  - id: GetRevealConfiguration
    intent: Get the Reveal configuration
    question: Is Reveal enabled for my Macie account?
  - id: UpdateRevealConfiguration
    intent: Update the Reveal configuration
    question: How do I turn Reveal on or off?
  phrasing_ops: 2
  slug: amazon-macie-reveal-configuration-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Macie — 2 operation(s) for tags.
  name: Amazon Macie Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Macie resource
    question: Which tags are attached to my Macie resource?
  - id: TagResource
    intent: Tag a Macie resource
    question: How do I add tags to a Macie resource?
  - id: UntagResource
    intent: Remove tags from a Macie resource
    question: Can I remove tags from a Macie resource?
  phrasing_ops: 3
  slug: amazon-macie-tags-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Templates API from Amazon Macie — 2 operation(s) for templates.
  name: Amazon Macie Templates API
  phrasing_intents:
  - id: GetSensitivityInspectionTemplate
    intent: Get a sensitivity inspection template
    question: What settings does my sensitivity inspection template use?
  - id: UpdateSensitivityInspectionTemplate
    intent: Update a sensitivity inspection template
    question: How do I change the settings of a sensitivity inspection template?
  - id: ListSensitivityInspectionTemplates
    intent: List sensitivity inspection templates
    question: Which sensitivity inspection templates exist in my account?
  phrasing_ops: 3
  slug: amazon-macie-templates-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Usage API from Amazon Macie — 2 operation(s) for usage.
  name: Amazon Macie Usage API
  phrasing_intents:
  - id: GetUsageStatistics
    intent: Query Macie usage quotas and aggregated usage
    question: How do I check my Macie usage quotas and aggregated usage across accounts?
  - id: GetUsageTotals
    intent: Get aggregated Macie usage totals
    question: What is my total Macie usage for the current month?
  phrasing_ops: 2
  slug: amazon-macie-usage-api
- baseURL: https://macie2.amazonaws.com
  baseurl_source: declared
  description: The Data Sources API from Amazon Macie — 3 operation(s) for data sources.
  name: Amazon Macie Data Sources API
  phrasing_intents:
  - id: DescribeBuckets
    intent: Get statistics for monitored S3 buckets
    question: Which S3 buckets is Macie monitoring and analyzing for my account?
  - id: GetBucketStatistics
    intent: Get aggregated statistics for all monitored buckets
    question: What are the aggregated statistics across all S3 buckets Macie monitors?
  - id: SearchResources
    intent: Search resources Macie monitors
    question: Can I search all resources Macie monitors, not just S3 buckets?
  phrasing_ops: 3
  slug: amazon-macie-data-sources-api
artifact_total: 1371
collections:
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId API
  slug: postman-amazon-macie-admin-adminaccountid-api
- collection_type: postman
  name: 'Amazon Macie 2 #adminAccountId Admin API'
  slug: postman-amazon-macie-admin-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Administrator API
  slug: postman-amazon-macie-administrator-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Allow Lists API
  slug: postman-amazon-macie-allow-lists-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Automated Discovery API
  slug: postman-amazon-macie-automated-discovery-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Classification Export Configuration API
  slug: postman-amazon-macie-classification-export-configuration-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Classification Scopes API
  slug: postman-amazon-macie-classification-scopes-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Custom Data Identifiers API
  slug: postman-amazon-macie-custom-data-identifiers-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Datasources API
  slug: postman-amazon-macie-datasources-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Findings API
  slug: postman-amazon-macie-findings-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Findings Publication Configuration API
  slug: postman-amazon-macie-findings-publication-configuration-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Findingsfilters API
  slug: postman-amazon-macie-findingsfilters-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Invitations API
  slug: postman-amazon-macie-invitations-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Jobs API
  slug: postman-amazon-macie-jobs-api
- collection_type: postman
  name: Amazon 2 Admin#adminAccountId Macie API
  slug: postman-amazon-macie-macie-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Managed Data Identifiers API
  slug: postman-amazon-macie-managed-data-identifiers-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Master API
  slug: postman-amazon-macie-master-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Members API
  slug: postman-amazon-macie-members-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Resource Profiles API
  slug: postman-amazon-macie-resource-profiles-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Resource Profiles#resourceArn API
  slug: postman-amazon-macie-resource-profiles-resourcearn-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Reveal Configuration API
  slug: postman-amazon-macie-reveal-configuration-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Tags API
  slug: postman-amazon-macie-tags-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Templates API
  slug: postman-amazon-macie-templates-api
- collection_type: postman
  name: Amazon Macie 2 Admin#adminAccountId Usage API
  slug: postman-amazon-macie-usage-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId API
  slug: open-amazon-macie-admin-adminaccountid-api
- collection_type: open
  name: 'Amazon Macie 2 #adminAccountId Admin API'
  slug: open-amazon-macie-admin-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Administrator API
  slug: open-amazon-macie-administrator-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Allow Lists API
  slug: open-amazon-macie-allow-lists-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Automated Discovery API
  slug: open-amazon-macie-automated-discovery-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Classification Export Configuration API
  slug: open-amazon-macie-classification-export-configuration-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Classification Scopes API
  slug: open-amazon-macie-classification-scopes-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Custom Data Identifiers API
  slug: open-amazon-macie-custom-data-identifiers-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Datasources API
  slug: open-amazon-macie-datasources-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Findings API
  slug: open-amazon-macie-findings-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Findings Publication Configuration API
  slug: open-amazon-macie-findings-publication-configuration-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Findingsfilters API
  slug: open-amazon-macie-findingsfilters-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Invitations API
  slug: open-amazon-macie-invitations-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Jobs API
  slug: open-amazon-macie-jobs-api
- collection_type: open
  name: Amazon 2 Admin#adminAccountId Macie API
  slug: open-amazon-macie-macie-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Managed Data Identifiers API
  slug: open-amazon-macie-managed-data-identifiers-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Master API
  slug: open-amazon-macie-master-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Members API
  slug: open-amazon-macie-members-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Resource Profiles API
  slug: open-amazon-macie-resource-profiles-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Resource Profiles#resourceArn API
  slug: open-amazon-macie-resource-profiles-resourcearn-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Reveal Configuration API
  slug: open-amazon-macie-reveal-configuration-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Tags API
  slug: open-amazon-macie-tags-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Templates API
  slug: open-amazon-macie-templates-api
- collection_type: open
  name: Amazon Macie 2 Admin#adminAccountId Usage API
  slug: open-amazon-macie-usage-api
- collection_type: open
  name: Amazon Macie API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/amazon-macie/conventions/amazon-macie-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-macie-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-macie/conventions/amazon-macie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-macie-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-macie/rules/amazon-macie-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-macie-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-macie/rules/amazon-macie-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-macie-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-macie/rules/amazon-macie-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-macie-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-macie/vocabulary/amazon-macie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-macie-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-macie/data-model/amazon-macie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-macie-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-macie/cli/amazon-macie-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-macie-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-macie/changelog/amazon-macie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-macie-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-macie/errors/amazon-macie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-macie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-macie/conformance/amazon-macie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-macie-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-macie/llms/amazon-macie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-macie-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-macie/well-known/amazon-macie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-macie-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-macie/well-known/amazon-macie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-macie-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-macie/hosts/amazon-macie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-macie-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-macie/vendors/amazon-macie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-macie-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-macie/packages/amazon-macie-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-macie-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-macie/packages/amazon-macie-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-macie-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/macie/pricing/
- group: operate
  href: https://artifacts.apis.io/amazon-macie/rate-limits/amazon-macie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-macie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-macie/finops/amazon-macie-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-macie-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-macie/plans/amazon-macie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-macie-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-macie/capabilities/amazon-macie-capability-edges.yml
  title: Amazon Macie Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-macie-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/macie/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-macie/overview
- group: agent
  href: https://artifacts.apis.io/amazon-macie/agentic-access/amazon-macie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-macie-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-macie/security/amazon-macie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-macie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-macie/security/amazon-macie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-macie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-macie/security/amazon-macie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-macie-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-macie/authentication/amazon-macie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-macie-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/macie/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/macie/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/macie/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-macie/rules/amazon-macie-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-macie-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-macie/vocabulary/amazon-macie-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-macie-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-macie/terms/amazon-macie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-macie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-macie/privacy/amazon-macie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-macie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-macie/compliance/amazon-macie-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-macie-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-macie/ai-preferences/amazon-macie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-macie-ai-preferences.yml
created: '2024-01-15'
description: Amazon Macie is a data security service that discovers sensitive data by using machine learning and pattern matching, provides visibility into data security risks, and enables automated protection against those risks. Macie automates the discovery of sensitive data, such as personally identifiable information (PII) and financial data, to provide you with a better understanding of the data that your organization stores in Amazon S3.
examples:
- key_count: 0
  name: Amazon Macie __Boolean Example
  slug: amazon-macie-__boolean-example
- key_count: 0
  name: Amazon Macie __Double Example
  slug: amazon-macie-__double-example
- key_count: 0
  name: Amazon Macie __Integer Example
  slug: amazon-macie-__integer-example
- key_count: 0
  name: Amazon Macie __List Of Admin Account Example
  slug: amazon-macie-__list-of-admin-account-example
- key_count: 0
  name: Amazon Macie __List Of Allow List Summary Example
  slug: amazon-macie-__list-of-allow-list-summary-example
- key_count: 0
  name: Amazon Macie __List Of Batch Get Custom Data Identifier Summary Example
  slug: amazon-macie-__list-of-batch-get-custom-data-identifier-summary-example
- key_count: 0
  name: Amazon Macie __List Of Bucket Metadata Example
  slug: amazon-macie-__list-of-bucket-metadata-example
- key_count: 0
  name: Amazon Macie __List Of Classification Scope Summary Example
  slug: amazon-macie-__list-of-classification-scope-summary-example
- key_count: 0
  name: Amazon Macie __List Of Criteria For Job Example
  slug: amazon-macie-__list-of-criteria-for-job-example
- key_count: 0
  name: Amazon Macie __List Of Custom Data Identifier Summary Example
  slug: amazon-macie-__list-of-custom-data-identifier-summary-example
- key_count: 0
  name: Amazon Macie __List Of Detected Data Details Example
  slug: amazon-macie-__list-of-detected-data-details-example
- key_count: 0
  name: Amazon Macie __List Of Detection Example
  slug: amazon-macie-__list-of-detection-example
- key_count: 0
  name: Amazon Macie __List Of Finding Example
  slug: amazon-macie-__list-of-finding-example
- key_count: 0
  name: Amazon Macie __List Of Finding Type Example
  slug: amazon-macie-__list-of-finding-type-example
- key_count: 0
  name: Amazon Macie __List Of Findings Filter List Item Example
  slug: amazon-macie-__list-of-findings-filter-list-item-example
- key_count: 0
  name: Amazon Macie __List Of Group Count Example
  slug: amazon-macie-__list-of-group-count-example
- key_count: 0
  name: Amazon Macie __List Of Invitation Example
  slug: amazon-macie-__list-of-invitation-example
- key_count: 0
  name: Amazon Macie __List Of Job Scope Term Example
  slug: amazon-macie-__list-of-job-scope-term-example
- key_count: 0
  name: Amazon Macie __List Of Job Summary Example
  slug: amazon-macie-__list-of-job-summary-example
- key_count: 0
  name: Amazon Macie __List Of Key Value Pair Example
  slug: amazon-macie-__list-of-key-value-pair-example
- key_count: 0
  name: Amazon Macie __List Of List Jobs Filter Term Example
  slug: amazon-macie-__list-of-list-jobs-filter-term-example
- key_count: 0
  name: Amazon Macie __List Of Managed Data Identifier Summary Example
  slug: amazon-macie-__list-of-managed-data-identifier-summary-example
- key_count: 0
  name: Amazon Macie __List Of Matching Resource Example
  slug: amazon-macie-__list-of-matching-resource-example
- key_count: 0
  name: Amazon Macie __List Of Member Example
  slug: amazon-macie-__list-of-member-example
- key_count: 0
  name: Amazon Macie __List Of Resource Profile Artifact Example
  slug: amazon-macie-__list-of-resource-profile-artifact-example
- key_count: 0
  name: Amazon Macie __List Of S3 Bucket Definition For Job Example
  slug: amazon-macie-__list-of-s3-bucket-definition-for-job-example
- key_count: 0
  name: Amazon Macie __List Of S3 Bucket Name Example
  slug: amazon-macie-__list-of-s3-bucket-name-example
- key_count: 0
  name: Amazon Macie __List Of Search Resources Criteria Example
  slug: amazon-macie-__list-of-search-resources-criteria-example
- key_count: 0
  name: Amazon Macie __List Of Search Resources Tag Criterion Pair Example
  slug: amazon-macie-__list-of-search-resources-tag-criterion-pair-example
- key_count: 0
  name: Amazon Macie __List Of Sensitivity Inspection Templates Entry Example
  slug: amazon-macie-__list-of-sensitivity-inspection-templates-entry-example
- key_count: 0
  name: Amazon Macie __List Of Suppress Data Identifier Example
  slug: amazon-macie-__list-of-suppress-data-identifier-example
- key_count: 0
  name: Amazon Macie __List Of Tag Criterion Pair For Job Example
  slug: amazon-macie-__list-of-tag-criterion-pair-for-job-example
- key_count: 0
  name: Amazon Macie __List Of Tag Value Pair Example
  slug: amazon-macie-__list-of-tag-value-pair-example
- key_count: 0
  name: Amazon Macie __List Of Unavailability Reason Code Example
  slug: amazon-macie-__list-of-unavailability-reason-code-example
- key_count: 0
  name: Amazon Macie __List Of Unprocessed Account Example
  slug: amazon-macie-__list-of-unprocessed-account-example
- key_count: 0
  name: Amazon Macie __List Of Usage By Account Example
  slug: amazon-macie-__list-of-usage-by-account-example
- key_count: 0
  name: Amazon Macie __List Of Usage Record Example
  slug: amazon-macie-__list-of-usage-record-example
- key_count: 0
  name: Amazon Macie __List Of Usage Statistics Filter Example
  slug: amazon-macie-__list-of-usage-statistics-filter-example
- key_count: 0
  name: Amazon Macie __List Of Usage Total Example
  slug: amazon-macie-__list-of-usage-total-example
- key_count: 0
  name: Amazon Macie __List Of__String Example
  slug: amazon-macie-__list-of__string-example
- key_count: 0
  name: Amazon Macie __Long Example
  slug: amazon-macie-__long-example
- key_count: 0
  name: Amazon Macie __String Example
  slug: amazon-macie-__string-example
- key_count: 0
  name: Amazon Macie __String Min1 Max1024 Pattern Ss Example
  slug: amazon-macie-__string-min1-max1024-pattern-ss-example
- key_count: 0
  name: Amazon Macie __String Min1 Max128 Example
  slug: amazon-macie-__string-min1-max128-example
- key_count: 0
  name: Amazon Macie __String Min1 Max128 Pattern Example
  slug: amazon-macie-__string-min1-max128-pattern-example
- key_count: 0
  name: Amazon Macie __String Min1 Max2048 Example
  slug: amazon-macie-__string-min1-max2048-example
- key_count: 0
  name: Amazon Macie __String Min1 Max512 Pattern Ss Example
  slug: amazon-macie-__string-min1-max512-pattern-ss-example
- key_count: 0
  name: Amazon Macie __String Min22 Max22 Pattern Az0922 Example
  slug: amazon-macie-__string-min22-max22-pattern-az0922-example
- key_count: 0
  name: Amazon Macie __String Min3 Max255 Pattern A Za Z093255 Example
  slug: amazon-macie-__string-min3-max255-pattern-a-za-z093255-example
- key_count: 0
  name: Amazon Macie __String Min71 Max89 Pattern Arn Aws Aws Cn Aws Us Gov Macie2 Az19920 D12 Allow List Az0922 Example
  slug: amazon-macie-__string-min71-max89-pattern-arn-aws-aws-cn-aws-us-gov-macie2-az19920-d12-allow-list-az0922-example
- key_count: 0
  name: Amazon Macie __Timestamp Iso8601 Example
  slug: amazon-macie-__timestamp-iso8601-example
- key_count: 3
  name: Amazon Macie Accept Invitation Request Example
  slug: amazon-macie-accept-invitation-request-example
- key_count: 0
  name: Amazon Macie Accept Invitation Response Example
  slug: amazon-macie-accept-invitation-response-example
- key_count: 2
  name: Amazon Macie Access Control List Example
  slug: amazon-macie-access-control-list-example
- key_count: 2
  name: Amazon Macie Account Detail Example
  slug: amazon-macie-account-detail-example
- key_count: 1
  name: Amazon Macie Account Level Permissions Example
  slug: amazon-macie-account-level-permissions-example
- key_count: 2
  name: Amazon Macie Admin Account Example
  slug: amazon-macie-admin-account-example
- key_count: 0
  name: Amazon Macie Admin Status Example
  slug: amazon-macie-admin-status-example
- key_count: 2
  name: Amazon Macie Allow List Criteria Example
  slug: amazon-macie-allow-list-criteria-example
- key_count: 0
  name: Amazon Macie Allow List Status Code Example
  slug: amazon-macie-allow-list-status-code-example
- key_count: 2
  name: Amazon Macie Allow List Status Example
  slug: amazon-macie-allow-list-status-example
- key_count: 6
  name: Amazon Macie Allow List Summary Example
  slug: amazon-macie-allow-list-summary-example
- key_count: 0
  name: Amazon Macie Allows Unencrypted Object Uploads Example
  slug: amazon-macie-allows-unencrypted-object-uploads-example
- key_count: 4
  name: Amazon Macie Api Call Details Example
  slug: amazon-macie-api-call-details-example
- key_count: 5
  name: Amazon Macie Assumed Role Example
  slug: amazon-macie-assumed-role-example
- key_count: 0
  name: Amazon Macie Automated Discovery Status Example
  slug: amazon-macie-automated-discovery-status-example
- key_count: 0
  name: Amazon Macie Availability Code Example
  slug: amazon-macie-availability-code-example
- key_count: 2
  name: Amazon Macie Aws Account Example
  slug: amazon-macie-aws-account-example
- key_count: 1
  name: Amazon Macie Aws Service Example
  slug: amazon-macie-aws-service-example
- key_count: 6
  name: Amazon Macie Batch Get Custom Data Identifier Summary Example
  slug: amazon-macie-batch-get-custom-data-identifier-summary-example
- key_count: 1
  name: Amazon Macie Batch Get Custom Data Identifiers Request Example
  slug: amazon-macie-batch-get-custom-data-identifiers-request-example
- key_count: 2
  name: Amazon Macie Batch Get Custom Data Identifiers Response Example
  slug: amazon-macie-batch-get-custom-data-identifiers-response-example
- key_count: 4
  name: Amazon Macie Block Public Access Example
  slug: amazon-macie-block-public-access-example
- key_count: 4
  name: Amazon Macie Bucket Count By Effective Permission Example
  slug: amazon-macie-bucket-count-by-effective-permission-example
- key_count: 4
  name: Amazon Macie Bucket Count By Encryption Type Example
  slug: amazon-macie-bucket-count-by-encryption-type-example
- key_count: 4
  name: Amazon Macie Bucket Count By Shared Access Type Example
  slug: amazon-macie-bucket-count-by-shared-access-type-example
- key_count: 3
  name: Amazon Macie Bucket Count Policy Allows Unencrypted Object Uploads Example
  slug: amazon-macie-bucket-count-policy-allows-unencrypted-object-uploads-example
- key_count: 7
  name: Amazon Macie Bucket Criteria Additional Properties Example
  slug: amazon-macie-bucket-criteria-additional-properties-example
- key_count: 0
  name: Amazon Macie Bucket Criteria Example
  slug: amazon-macie-bucket-criteria-example
- key_count: 3
  name: Amazon Macie Bucket Level Permissions Example
  slug: amazon-macie-bucket-level-permissions-example
- key_count: 0
  name: Amazon Macie Bucket Metadata Error Code Example
  slug: amazon-macie-bucket-metadata-error-code-example
- key_count: 26
  name: Amazon Macie Bucket Metadata Example
  slug: amazon-macie-bucket-metadata-example
- key_count: 2
  name: Amazon Macie Bucket Permission Configuration Example
  slug: amazon-macie-bucket-permission-configuration-example
- key_count: 2
  name: Amazon Macie Bucket Policy Example
  slug: amazon-macie-bucket-policy-example
- key_count: 2
  name: Amazon Macie Bucket Public Access Example
  slug: amazon-macie-bucket-public-access-example
- key_count: 2
  name: Amazon Macie Bucket Server Side Encryption Example
  slug: amazon-macie-bucket-server-side-encryption-example
- key_count: 2
  name: Amazon Macie Bucket Sort Criteria Example
  slug: amazon-macie-bucket-sort-criteria-example
- key_count: 4
  name: Amazon Macie Bucket Statistics By Sensitivity Example
  slug: amazon-macie-bucket-statistics-by-sensitivity-example
- key_count: 4
  name: Amazon Macie Cell Example
  slug: amazon-macie-cell-example
- key_count: 0
  name: Amazon Macie Cells Example
  slug: amazon-macie-cells-example
- key_count: 5
  name: Amazon Macie Classification Details Example
  slug: amazon-macie-classification-details-example
- key_count: 1
  name: Amazon Macie Classification Export Configuration Example
  slug: amazon-macie-classification-export-configuration-example
- key_count: 6
  name: Amazon Macie Classification Result Example
  slug: amazon-macie-classification-result-example
- key_count: 2
  name: Amazon Macie Classification Result Status Example
  slug: amazon-macie-classification-result-status-example
- key_count: 0
  name: Amazon Macie Classification Scope Id Example
  slug: amazon-macie-classification-scope-id-example
- key_count: 0
  name: Amazon Macie Classification Scope Name Example
  slug: amazon-macie-classification-scope-name-example
- key_count: 2
  name: Amazon Macie Classification Scope Summary Example
  slug: amazon-macie-classification-scope-summary-example
- key_count: 0
  name: Amazon Macie Classification Scope Update Operation Example
  slug: amazon-macie-classification-scope-update-operation-example
- key_count: 5
  name: Amazon Macie Create Allow List Request Example
  slug: amazon-macie-create-allow-list-request-example
- key_count: 2
  name: Amazon Macie Create Allow List Response Example
  slug: amazon-macie-create-allow-list-response-example
- key_count: 13
  name: Amazon Macie Create Classification Job Request Example
  slug: amazon-macie-create-classification-job-request-example
- key_count: 2
  name: Amazon Macie Create Classification Job Response Example
  slug: amazon-macie-create-classification-job-response-example
- key_count: 9
  name: Amazon Macie Create Custom Data Identifier Request Example
  slug: amazon-macie-create-custom-data-identifier-request-example
- key_count: 1
  name: Amazon Macie Create Custom Data Identifier Response Example
  slug: amazon-macie-create-custom-data-identifier-response-example
- key_count: 7
  name: Amazon Macie Create Findings Filter Request Example
  slug: amazon-macie-create-findings-filter-request-example
- key_count: 2
  name: Amazon Macie Create Findings Filter Response Example
  slug: amazon-macie-create-findings-filter-response-example
- key_count: 3
  name: Amazon Macie Create Invitations Request Example
  slug: amazon-macie-create-invitations-request-example
- key_count: 1
  name: Amazon Macie Create Invitations Response Example
  slug: amazon-macie-create-invitations-response-example
- key_count: 2
  name: Amazon Macie Create Member Request Example
  slug: amazon-macie-create-member-request-example
- key_count: 1
  name: Amazon Macie Create Member Response Example
  slug: amazon-macie-create-member-response-example
- key_count: 1
  name: Amazon Macie Create Sample Findings Request Example
  slug: amazon-macie-create-sample-findings-request-example
- key_count: 0
  name: Amazon Macie Create Sample Findings Response Example
  slug: amazon-macie-create-sample-findings-response-example
- key_count: 1
  name: Amazon Macie Criteria Block For Job Example
  slug: amazon-macie-criteria-block-for-job-example
- key_count: 2
  name: Amazon Macie Criteria For Job Example
  slug: amazon-macie-criteria-for-job-example
- key_count: 7
  name: Amazon Macie Criterion Additional Properties Example
  slug: amazon-macie-criterion-additional-properties-example
- key_count: 0
  name: Amazon Macie Criterion Example
  slug: amazon-macie-criterion-example
- key_count: 0
  name: Amazon Macie Currency Example
  slug: amazon-macie-currency-example
- key_count: 5
  name: Amazon Macie Custom Data Identifier Summary Example
  slug: amazon-macie-custom-data-identifier-summary-example
- key_count: 2
  name: Amazon Macie Custom Data Identifiers Example
  slug: amazon-macie-custom-data-identifiers-example
- key_count: 4
  name: Amazon Macie Custom Detection Example
  slug: amazon-macie-custom-detection-example
- key_count: 0
  name: Amazon Macie Custom Detections Example
  slug: amazon-macie-custom-detections-example
- key_count: 0
  name: Amazon Macie Daily Schedule Example
  slug: amazon-macie-daily-schedule-example
- key_count: 0
  name: Amazon Macie Data Identifier Severity Example
  slug: amazon-macie-data-identifier-severity-example
- key_count: 0
  name: Amazon Macie Data Identifier Type Example
  slug: amazon-macie-data-identifier-type-example
- key_count: 0
  name: Amazon Macie Day Of Week Example
  slug: amazon-macie-day-of-week-example
- key_count: 1
  name: Amazon Macie Decline Invitations Request Example
  slug: amazon-macie-decline-invitations-request-example
- key_count: 1
  name: Amazon Macie Decline Invitations Response Example
  slug: amazon-macie-decline-invitations-response-example
- key_count: 3
  name: Amazon Macie Default Detection Example
  slug: amazon-macie-default-detection-example
- key_count: 0
  name: Amazon Macie Default Detections Example
  slug: amazon-macie-default-detections-example
- key_count: 0
  name: Amazon Macie Delete Allow List Request Example
  slug: amazon-macie-delete-allow-list-request-example
- key_count: 0
  name: Amazon Macie Delete Allow List Response Example
  slug: amazon-macie-delete-allow-list-response-example
- key_count: 0
  name: Amazon Macie Delete Custom Data Identifier Request Example
  slug: amazon-macie-delete-custom-data-identifier-request-example
- key_count: 0
  name: Amazon Macie Delete Custom Data Identifier Response Example
  slug: amazon-macie-delete-custom-data-identifier-response-example
- key_count: 0
  name: Amazon Macie Delete Findings Filter Request Example
  slug: amazon-macie-delete-findings-filter-request-example
- key_count: 0
  name: Amazon Macie Delete Findings Filter Response Example
  slug: amazon-macie-delete-findings-filter-response-example
- key_count: 1
  name: Amazon Macie Delete Invitations Request Example
  slug: amazon-macie-delete-invitations-request-example
- key_count: 1
  name: Amazon Macie Delete Invitations Response Example
  slug: amazon-macie-delete-invitations-response-example
- key_count: 0
  name: Amazon Macie Delete Member Request Example
  slug: amazon-macie-delete-member-request-example
- key_count: 0
  name: Amazon Macie Delete Member Response Example
  slug: amazon-macie-delete-member-response-example
- key_count: 4
  name: Amazon Macie Describe Buckets Request Example
  slug: amazon-macie-describe-buckets-request-example
- key_count: 2
  name: Amazon Macie Describe Buckets Response Example
  slug: amazon-macie-describe-buckets-response-example
- key_count: 0
  name: Amazon Macie Describe Classification Job Request Example
  slug: amazon-macie-describe-classification-job-request-example
- key_count: 21
  name: Amazon Macie Describe Classification Job Response Example
  slug: amazon-macie-describe-classification-job-response-example
- key_count: 0
  name: Amazon Macie Describe Organization Configuration Request Example
  slug: amazon-macie-describe-organization-configuration-request-example
- key_count: 2
  name: Amazon Macie Describe Organization Configuration Response Example
  slug: amazon-macie-describe-organization-configuration-response-example
- key_count: 1
  name: Amazon Macie Detected Data Details Example
  slug: amazon-macie-detected-data-details-example
- key_count: 6
  name: Amazon Macie Detection Example
  slug: amazon-macie-detection-example
- key_count: 0
  name: Amazon Macie Disable Macie Request Example
  slug: amazon-macie-disable-macie-request-example
- key_count: 0
  name: Amazon Macie Disable Macie Response Example
  slug: amazon-macie-disable-macie-response-example
- key_count: 0
  name: Amazon Macie Disable Organization Admin Account Request Example
  slug: amazon-macie-disable-organization-admin-account-request-example
- key_count: 0
  name: Amazon Macie Disable Organization Admin Account Response Example
  slug: amazon-macie-disable-organization-admin-account-response-example
- key_count: 0
  name: Amazon Macie Disassociate From Administrator Account Request Example
  slug: amazon-macie-disassociate-from-administrator-account-request-example
- key_count: 0
  name: Amazon Macie Disassociate From Administrator Account Response Example
  slug: amazon-macie-disassociate-from-administrator-account-response-example
- key_count: 0
  name: Amazon Macie Disassociate From Master Account Request Example
  slug: amazon-macie-disassociate-from-master-account-request-example
- key_count: 0
  name: Amazon Macie Disassociate From Master Account Response Example
  slug: amazon-macie-disassociate-from-master-account-response-example
- key_count: 0
  name: Amazon Macie Disassociate Member Request Example
  slug: amazon-macie-disassociate-member-request-example
- key_count: 0
  name: Amazon Macie Disassociate Member Response Example
  slug: amazon-macie-disassociate-member-response-example
- key_count: 1
  name: Amazon Macie Domain Details Example
  slug: amazon-macie-domain-details-example
- key_count: 0
  name: Amazon Macie Effective Permission Example
  slug: amazon-macie-effective-permission-example
- key_count: 3
  name: Amazon Macie Enable Macie Request Example
  slug: amazon-macie-enable-macie-request-example
- key_count: 0
  name: Amazon Macie Enable Macie Response Example
  slug: amazon-macie-enable-macie-response-example
- key_count: 2
  name: Amazon Macie Enable Organization Admin Account Request Example
  slug: amazon-macie-enable-organization-admin-account-request-example
- key_count: 0
  name: Amazon Macie Enable Organization Admin Account Response Example
  slug: amazon-macie-enable-organization-admin-account-response-example
- key_count: 0
  name: Amazon Macie Encryption Type Example
  slug: amazon-macie-encryption-type-example
- key_count: 0
  name: Amazon Macie Error Code Example
  slug: amazon-macie-error-code-example
- key_count: 5
  name: Amazon Macie Federated User Example
  slug: amazon-macie-federated-user-example
- key_count: 2
  name: Amazon Macie Finding Action Example
  slug: amazon-macie-finding-action-example
- key_count: 0
  name: Amazon Macie Finding Action Type Example
  slug: amazon-macie-finding-action-type-example
- key_count: 3
  name: Amazon Macie Finding Actor Example
  slug: amazon-macie-finding-actor-example
- key_count: 0
  name: Amazon Macie Finding Category Example
  slug: amazon-macie-finding-category-example
- key_count: 1
  name: Amazon Macie Finding Criteria Example
  slug: amazon-macie-finding-criteria-example
- key_count: 18
  name: Amazon Macie Finding Example
  slug: amazon-macie-finding-example
- key_count: 0
  name: Amazon Macie Finding Publishing Frequency Example
  slug: amazon-macie-finding-publishing-frequency-example
- key_count: 0
  name: Amazon Macie Finding Statistics Sort Attribute Name Example
  slug: amazon-macie-finding-statistics-sort-attribute-name-example
- key_count: 2
  name: Amazon Macie Finding Statistics Sort Criteria Example
  slug: amazon-macie-finding-statistics-sort-criteria-example
- key_count: 0
  name: Amazon Macie Finding Type Example
  slug: amazon-macie-finding-type-example
- key_count: 0
  name: Amazon Macie Findings Filter Action Example
  slug: amazon-macie-findings-filter-action-example
- key_count: 5
  name: Amazon Macie Findings Filter List Item Example
  slug: amazon-macie-findings-filter-list-item-example
- key_count: 0
  name: Amazon Macie Get Administrator Account Request Example
  slug: amazon-macie-get-administrator-account-request-example
- key_count: 1
  name: Amazon Macie Get Administrator Account Response Example
  slug: amazon-macie-get-administrator-account-response-example
- key_count: 0
  name: Amazon Macie Get Allow List Request Example
  slug: amazon-macie-get-allow-list-request-example
- key_count: 9
  name: Amazon Macie Get Allow List Response Example
  slug: amazon-macie-get-allow-list-response-example
- key_count: 0
  name: Amazon Macie Get Automated Discovery Configuration Request Example
  slug: amazon-macie-get-automated-discovery-configuration-request-example
- key_count: 6
  name: Amazon Macie Get Automated Discovery Configuration Response Example
  slug: amazon-macie-get-automated-discovery-configuration-response-example
- key_count: 1
  name: Amazon Macie Get Bucket Statistics Request Example
  slug: amazon-macie-get-bucket-statistics-request-example
- key_count: 14
  name: Amazon Macie Get Bucket Statistics Response Example
  slug: amazon-macie-get-bucket-statistics-response-example
- key_count: 0
  name: Amazon Macie Get Classification Export Configuration Request Example
  slug: amazon-macie-get-classification-export-configuration-request-example
- key_count: 1
  name: Amazon Macie Get Classification Export Configuration Response Example
  slug: amazon-macie-get-classification-export-configuration-response-example
- key_count: 0
  name: Amazon Macie Get Classification Scope Request Example
  slug: amazon-macie-get-classification-scope-request-example
- key_count: 3
  name: Amazon Macie Get Classification Scope Response Example
  slug: amazon-macie-get-classification-scope-response-example
- key_count: 0
  name: Amazon Macie Get Custom Data Identifier Request Example
  slug: amazon-macie-get-custom-data-identifier-request-example
- key_count: 12
  name: Amazon Macie Get Custom Data Identifier Response Example
  slug: amazon-macie-get-custom-data-identifier-response-example
- key_count: 4
  name: Amazon Macie Get Finding Statistics Request Example
  slug: amazon-macie-get-finding-statistics-request-example
- key_count: 1
  name: Amazon Macie Get Finding Statistics Response Example
  slug: amazon-macie-get-finding-statistics-response-example
- key_count: 0
  name: Amazon Macie Get Findings Filter Request Example
  slug: amazon-macie-get-findings-filter-request-example
- key_count: 8
  name: Amazon Macie Get Findings Filter Response Example
  slug: amazon-macie-get-findings-filter-response-example
- key_count: 0
  name: Amazon Macie Get Findings Publication Configuration Request Example
  slug: amazon-macie-get-findings-publication-configuration-request-example
- key_count: 1
  name: Amazon Macie Get Findings Publication Configuration Response Example
  slug: amazon-macie-get-findings-publication-configuration-response-example
- key_count: 2
  name: Amazon Macie Get Findings Request Example
  slug: amazon-macie-get-findings-request-example
- key_count: 1
  name: Amazon Macie Get Findings Response Example
  slug: amazon-macie-get-findings-response-example
- key_count: 0
  name: Amazon Macie Get Invitations Count Request Example
  slug: amazon-macie-get-invitations-count-request-example
- key_count: 1
  name: Amazon Macie Get Invitations Count Response Example
  slug: amazon-macie-get-invitations-count-response-example
- key_count: 0
  name: Amazon Macie Get Macie Session Request Example
  slug: amazon-macie-get-macie-session-request-example
- key_count: 5
  name: Amazon Macie Get Macie Session Response Example
  slug: amazon-macie-get-macie-session-response-example
- key_count: 0
  name: Amazon Macie Get Master Account Request Example
  slug: amazon-macie-get-master-account-request-example
- key_count: 1
  name: Amazon Macie Get Master Account Response Example
  slug: amazon-macie-get-master-account-response-example
- key_count: 0
  name: Amazon Macie Get Member Request Example
  slug: amazon-macie-get-member-request-example
- key_count: 9
  name: Amazon Macie Get Member Response Example
  slug: amazon-macie-get-member-response-example
- key_count: 0
  name: Amazon Macie Get Resource Profile Request Example
  slug: amazon-macie-get-resource-profile-request-example
- key_count: 4
  name: Amazon Macie Get Resource Profile Response Example
  slug: amazon-macie-get-resource-profile-response-example
- key_count: 0
  name: Amazon Macie Get Reveal Configuration Request Example
  slug: amazon-macie-get-reveal-configuration-request-example
- key_count: 1
  name: Amazon Macie Get Reveal Configuration Response Example
  slug: amazon-macie-get-reveal-configuration-response-example
- key_count: 0
  name: Amazon Macie Get Sensitive Data Occurrences Availability Request Example
  slug: amazon-macie-get-sensitive-data-occurrences-availability-request-example
- key_count: 2
  name: Amazon Macie Get Sensitive Data Occurrences Availability Response Example
  slug: amazon-macie-get-sensitive-data-occurrences-availability-response-example
- key_count: 0
  name: Amazon Macie Get Sensitive Data Occurrences Request Example
  slug: amazon-macie-get-sensitive-data-occurrences-request-example
- key_count: 3
  name: Amazon Macie Get Sensitive Data Occurrences Response Example
  slug: amazon-macie-get-sensitive-data-occurrences-response-example
- key_count: 0
  name: Amazon Macie Get Sensitivity Inspection Template Request Example
  slug: amazon-macie-get-sensitivity-inspection-template-request-example
- key_count: 5
  name: Amazon Macie Get Sensitivity Inspection Template Response Example
  slug: amazon-macie-get-sensitivity-inspection-template-response-example
- key_count: 5
  name: Amazon Macie Get Usage Statistics Request Example
  slug: amazon-macie-get-usage-statistics-request-example
- key_count: 3
  name: Amazon Macie Get Usage Statistics Response Example
  slug: amazon-macie-get-usage-statistics-response-example
- key_count: 0
  name: Amazon Macie Get Usage Totals Request Example
  slug: amazon-macie-get-usage-totals-request-example
- key_count: 2
  name: Amazon Macie Get Usage Totals Response Example
  slug: amazon-macie-get-usage-totals-response-example
- key_count: 0
  name: Amazon Macie Group By Example
  slug: amazon-macie-group-by-example
- key_count: 2
  name: Amazon Macie Group Count Example
  slug: amazon-macie-group-count-example
- key_count: 4
  name: Amazon Macie Iam User Example
  slug: amazon-macie-iam-user-example
- key_count: 4
  name: Amazon Macie Invitation Example
  slug: amazon-macie-invitation-example
- key_count: 5
  name: Amazon Macie Ip Address Details Example
  slug: amazon-macie-ip-address-details-example
- key_count: 1
  name: Amazon Macie Ip City Example
  slug: amazon-macie-ip-city-example
- key_count: 2
  name: Amazon Macie Ip Country Example
  slug: amazon-macie-ip-country-example
- key_count: 2
  name: Amazon Macie Ip Geo Location Example
  slug: amazon-macie-ip-geo-location-example
- key_count: 4
  name: Amazon Macie Ip Owner Example
  slug: amazon-macie-ip-owner-example
- key_count: 0
  name: Amazon Macie Is Defined In Job Example
  slug: amazon-macie-is-defined-in-job-example
- key_count: 0
  name: Amazon Macie Is Monitored By Job Example
  slug: amazon-macie-is-monitored-by-job-example
- key_count: 0
  name: Amazon Macie Job Comparator Example
  slug: amazon-macie-job-comparator-example
- key_count: 4
  name: Amazon Macie Job Details Example
  slug: amazon-macie-job-details-example
- key_count: 3
  name: Amazon Macie Job Schedule Frequency Example
  slug: amazon-macie-job-schedule-frequency-example
- key_count: 2
  name: Amazon Macie Job Scope Term Example
  slug: amazon-macie-job-scope-term-example
- key_count: 1
  name: Amazon Macie Job Scoping Block Example
  slug: amazon-macie-job-scoping-block-example
- key_count: 0
  name: Amazon Macie Job Status Example
  slug: amazon-macie-job-status-example
- key_count: 9
  name: Amazon Macie Job Summary Example
  slug: amazon-macie-job-summary-example
- key_count: 0
  name: Amazon Macie Job Type Example
  slug: amazon-macie-job-type-example
- key_count: 2
  name: Amazon Macie Key Value Pair Example
  slug: amazon-macie-key-value-pair-example
- key_count: 0
  name: Amazon Macie Key Value Pair List Example
  slug: amazon-macie-key-value-pair-list-example
- key_count: 0
  name: Amazon Macie Last Run Error Status Code Example
  slug: amazon-macie-last-run-error-status-code-example
- key_count: 1
  name: Amazon Macie Last Run Error Status Example
  slug: amazon-macie-last-run-error-status-example
- key_count: 0
  name: Amazon Macie List Allow Lists Request Example
  slug: amazon-macie-list-allow-lists-request-example
- key_count: 2
  name: Amazon Macie List Allow Lists Response Example
  slug: amazon-macie-list-allow-lists-response-example
- key_count: 4
  name: Amazon Macie List Classification Jobs Request Example
  slug: amazon-macie-list-classification-jobs-request-example
- key_count: 2
  name: Amazon Macie List Classification Jobs Response Example
  slug: amazon-macie-list-classification-jobs-response-example
- key_count: 0
  name: Amazon Macie List Classification Scopes Request Example
  slug: amazon-macie-list-classification-scopes-request-example
- key_count: 2
  name: Amazon Macie List Classification Scopes Response Example
  slug: amazon-macie-list-classification-scopes-response-example
- key_count: 2
  name: Amazon Macie List Custom Data Identifiers Request Example
  slug: amazon-macie-list-custom-data-identifiers-request-example
- key_count: 2
  name: Amazon Macie List Custom Data Identifiers Response Example
  slug: amazon-macie-list-custom-data-identifiers-response-example
- key_count: 0
  name: Amazon Macie List Findings Filters Request Example
  slug: amazon-macie-list-findings-filters-request-example
- key_count: 2
  name: Amazon Macie List Findings Filters Response Example
  slug: amazon-macie-list-findings-filters-response-example
- key_count: 4
  name: Amazon Macie List Findings Request Example
  slug: amazon-macie-list-findings-request-example
- key_count: 2
  name: Amazon Macie List Findings Response Example
  slug: amazon-macie-list-findings-response-example
- key_count: 0
  name: Amazon Macie List Invitations Request Example
  slug: amazon-macie-list-invitations-request-example
- key_count: 2
  name: Amazon Macie List Invitations Response Example
  slug: amazon-macie-list-invitations-response-example
- key_count: 2
  name: Amazon Macie List Jobs Filter Criteria Example
  slug: amazon-macie-list-jobs-filter-criteria-example
- key_count: 0
  name: Amazon Macie List Jobs Filter Key Example
  slug: amazon-macie-list-jobs-filter-key-example
- key_count: 3
  name: Amazon Macie List Jobs Filter Term Example
  slug: amazon-macie-list-jobs-filter-term-example
- key_count: 0
  name: Amazon Macie List Jobs Sort Attribute Name Example
  slug: amazon-macie-list-jobs-sort-attribute-name-example
- key_count: 2
  name: Amazon Macie List Jobs Sort Criteria Example
  slug: amazon-macie-list-jobs-sort-criteria-example
- key_count: 1
  name: Amazon Macie List Managed Data Identifiers Request Example
  slug: amazon-macie-list-managed-data-identifiers-request-example
- key_count: 2
  name: Amazon Macie List Managed Data Identifiers Response Example
  slug: amazon-macie-list-managed-data-identifiers-response-example
- key_count: 0
  name: Amazon Macie List Members Request Example
  slug: amazon-macie-list-members-request-example
- key_count: 2
  name: Amazon Macie List Members Response Example
  slug: amazon-macie-list-members-response-example
- key_count: 0
  name: Amazon Macie List Organization Admin Accounts Request Example
  slug: amazon-macie-list-organization-admin-accounts-request-example
- key_count: 2
  name: Amazon Macie List Organization Admin Accounts Response Example
  slug: amazon-macie-list-organization-admin-accounts-response-example
- key_count: 0
  name: Amazon Macie List Resource Profile Artifacts Request Example
  slug: amazon-macie-list-resource-profile-artifacts-request-example
- key_count: 2
  name: Amazon Macie List Resource Profile Artifacts Response Example
  slug: amazon-macie-list-resource-profile-artifacts-response-example
- key_count: 0
  name: Amazon Macie List Resource Profile Detections Request Example
  slug: amazon-macie-list-resource-profile-detections-request-example
- key_count: 2
  name: Amazon Macie List Resource Profile Detections Response Example
  slug: amazon-macie-list-resource-profile-detections-response-example
- key_count: 0
  name: Amazon Macie List Sensitivity Inspection Templates Request Example
  slug: amazon-macie-list-sensitivity-inspection-templates-request-example
- key_count: 2
  name: Amazon Macie List Sensitivity Inspection Templates Response Example
  slug: amazon-macie-list-sensitivity-inspection-templates-response-example
- key_count: 0
  name: Amazon Macie List Tags For Resource Request Example
  slug: amazon-macie-list-tags-for-resource-request-example
- key_count: 1
  name: Amazon Macie List Tags For Resource Response Example
  slug: amazon-macie-list-tags-for-resource-response-example
- key_count: 0
  name: Amazon Macie Macie Status Example
  slug: amazon-macie-macie-status-example
- key_count: 0
  name: Amazon Macie Managed Data Identifier Selector Example
  slug: amazon-macie-managed-data-identifier-selector-example
- key_count: 2
  name: Amazon Macie Managed Data Identifier Summary Example
  slug: amazon-macie-managed-data-identifier-summary-example
- key_count: 15
  name: Amazon Macie Matching Bucket Example
  slug: amazon-macie-matching-bucket-example
- key_count: 1
  name: Amazon Macie Matching Resource Example
  slug: amazon-macie-matching-resource-example
- key_count: 0
  name: Amazon Macie Max Results Example
  slug: amazon-macie-max-results-example
- key_count: 9
  name: Amazon Macie Member Example
  slug: amazon-macie-member-example
- key_count: 1
  name: Amazon Macie Monthly Schedule Example
  slug: amazon-macie-monthly-schedule-example
- key_count: 0
  name: Amazon Macie Next Token Example
  slug: amazon-macie-next-token-example
- key_count: 5
  name: Amazon Macie Object Count By Encryption Type Example
  slug: amazon-macie-object-count-by-encryption-type-example
- key_count: 3
  name: Amazon Macie Object Level Statistics Example
  slug: amazon-macie-object-level-statistics-example
- key_count: 5
  name: Amazon Macie Occurrences Example
  slug: amazon-macie-occurrences-example
- key_count: 0
  name: Amazon Macie Order By Example
  slug: amazon-macie-order-by-example
- key_count: 0
  name: Amazon Macie Origin Type Example
  slug: amazon-macie-origin-type-example
- key_count: 3
  name: Amazon Macie Page Example
  slug: amazon-macie-page-example
- key_count: 0
  name: Amazon Macie Pages Example
  slug: amazon-macie-pages-example
- key_count: 2
  name: Amazon Macie Policy Details Example
  slug: amazon-macie-policy-details-example
- key_count: 1
  name: Amazon Macie Put Classification Export Configuration Request Example
  slug: amazon-macie-put-classification-export-configuration-request-example
- key_count: 1
  name: Amazon Macie Put Classification Export Configuration Response Example
  slug: amazon-macie-put-classification-export-configuration-response-example
- key_count: 2
  name: Amazon Macie Put Findings Publication Configuration Request Example
  slug: amazon-macie-put-findings-publication-configuration-request-example
- key_count: 0
  name: Amazon Macie Put Findings Publication Configuration Response Example
  slug: amazon-macie-put-findings-publication-configuration-response-example
- key_count: 3
  name: Amazon Macie Range Example
  slug: amazon-macie-range-example
- key_count: 0
  name: Amazon Macie Ranges Example
  slug: amazon-macie-ranges-example
- key_count: 2
  name: Amazon Macie Record Example
  slug: amazon-macie-record-example
- key_count: 0
  name: Amazon Macie Records Example
  slug: amazon-macie-records-example
- key_count: 0
  name: Amazon Macie Relationship Status Example
  slug: amazon-macie-relationship-status-example
- key_count: 3
  name: Amazon Macie Replication Details Example
  slug: amazon-macie-replication-details-example
- key_count: 3
  name: Amazon Macie Resource Profile Artifact Example
  slug: amazon-macie-resource-profile-artifact-example
- key_count: 9
  name: Amazon Macie Resource Statistics Example
  slug: amazon-macie-resource-statistics-example
- key_count: 2
  name: Amazon Macie Resources Affected Example
  slug: amazon-macie-resources-affected-example
- key_count: 2
  name: Amazon Macie Reveal Configuration Example
  slug: amazon-macie-reveal-configuration-example
- key_count: 0
  name: Amazon Macie Reveal Request Status Example
  slug: amazon-macie-reveal-request-status-example
- key_count: 0
  name: Amazon Macie Reveal Status Example
  slug: amazon-macie-reveal-status-example
- key_count: 2
  name: Amazon Macie S3 Bucket Criteria For Job Example
  slug: amazon-macie-s3-bucket-criteria-for-job-example
- key_count: 2
  name: Amazon Macie S3 Bucket Definition For Job Example
  slug: amazon-macie-s3-bucket-definition-for-job-example
- key_count: 8
  name: Amazon Macie S3 Bucket Example
  slug: amazon-macie-s3-bucket-example
- key_count: 0
  name: Amazon Macie S3 Bucket Name Example
  slug: amazon-macie-s3-bucket-name-example
- key_count: 2
  name: Amazon Macie S3 Bucket Owner Example
  slug: amazon-macie-s3-bucket-owner-example
- key_count: 1
  name: Amazon Macie S3 Classification Scope Example
  slug: amazon-macie-s3-classification-scope-example
- key_count: 1
  name: Amazon Macie S3 Classification Scope Exclusion Example
  slug: amazon-macie-s3-classification-scope-exclusion-example
- key_count: 2
  name: Amazon Macie S3 Classification Scope Exclusion Update Example
  slug: amazon-macie-s3-classification-scope-exclusion-update-example
- key_count: 1
  name: Amazon Macie S3 Classification Scope Update Example
  slug: amazon-macie-s3-classification-scope-update-example
- key_count: 3
  name: Amazon Macie S3 Destination Example
  slug: amazon-macie-s3-destination-example
- key_count: 3
  name: Amazon Macie S3 Job Definition Example
  slug: amazon-macie-s3-job-definition-example
- key_count: 12
  name: Amazon Macie S3 Object Example
  slug: amazon-macie-s3-object-example
- key_count: 2
  name: Amazon Macie S3 Words List Example
  slug: amazon-macie-s3-words-list-example
- key_count: 0
  name: Amazon Macie Scope Filter Key Example
  slug: amazon-macie-scope-filter-key-example
- key_count: 2
  name: Amazon Macie Scoping Example
  slug: amazon-macie-scoping-example
- key_count: 2
  name: Amazon Macie Search Resources Bucket Criteria Example
  slug: amazon-macie-search-resources-bucket-criteria-example
- key_count: 0
  name: Amazon Macie Search Resources Comparator Example
  slug: amazon-macie-search-resources-comparator-example
- key_count: 1
  name: Amazon Macie Search Resources Criteria Block Example
  slug: amazon-macie-search-resources-criteria-block-example
- key_count: 2
  name: Amazon Macie Search Resources Criteria Example
  slug: amazon-macie-search-resources-criteria-example
- key_count: 4
  name: Amazon Macie Search Resources Request Example
  slug: amazon-macie-search-resources-request-example
- key_count: 2
  name: Amazon Macie Search Resources Response Example
  slug: amazon-macie-search-resources-response-example
- key_count: 3
  name: Amazon Macie Search Resources Simple Criterion Example
  slug: amazon-macie-search-resources-simple-criterion-example
- key_count: 0
  name: Amazon Macie Search Resources Simple Criterion Key Example
  slug: amazon-macie-search-resources-simple-criterion-key-example
- key_count: 0
  name: Amazon Macie Search Resources Sort Attribute Name Example
  slug: amazon-macie-search-resources-sort-attribute-name-example
- key_count: 2
  name: Amazon Macie Search Resources Sort Criteria Example
  slug: amazon-macie-search-resources-sort-criteria-example
- key_count: 2
  name: Amazon Macie Search Resources Tag Criterion Example
  slug: amazon-macie-search-resources-tag-criterion-example
- key_count: 2
  name: Amazon Macie Search Resources Tag Criterion Pair Example
  slug: amazon-macie-search-resources-tag-criterion-pair-example
- key_count: 2
  name: Amazon Macie Security Hub Configuration Example
  slug: amazon-macie-security-hub-configuration-example
- key_count: 0
  name: Amazon Macie Sensitive Data Example
  slug: amazon-macie-sensitive-data-example
- key_count: 0
  name: Amazon Macie Sensitive Data Item Category Example
  slug: amazon-macie-sensitive-data-item-category-example
- key_count: 3
  name: Amazon Macie Sensitive Data Item Example
  slug: amazon-macie-sensitive-data-item-example
- key_count: 0
  name: Amazon Macie Sensitive Data Occurrences Example
  slug: amazon-macie-sensitive-data-occurrences-example
- key_count: 4
  name: Amazon Macie Sensitivity Aggregations Example
  slug: amazon-macie-sensitivity-aggregations-example
- key_count: 1
  name: Amazon Macie Sensitivity Inspection Template Excludes Example
  slug: amazon-macie-sensitivity-inspection-template-excludes-example
- key_count: 0
  name: Amazon Macie Sensitivity Inspection Template Id Example
  slug: amazon-macie-sensitivity-inspection-template-id-example
- key_count: 3
  name: Amazon Macie Sensitivity Inspection Template Includes Example
  slug: amazon-macie-sensitivity-inspection-template-includes-example
- key_count: 2
  name: Amazon Macie Sensitivity Inspection Templates Entry Example
  slug: amazon-macie-sensitivity-inspection-templates-entry-example
- key_count: 2
  name: Amazon Macie Server Side Encryption Example
  slug: amazon-macie-server-side-encryption-example
- key_count: 3
  name: Amazon Macie Service Limit Example
  slug: amazon-macie-service-limit-example
- key_count: 2
  name: Amazon Macie Session Context Attributes Example
  slug: amazon-macie-session-context-attributes-example
- key_count: 2
  name: Amazon Macie Session Context Example
  slug: amazon-macie-session-context-example
- key_count: 5
  name: Amazon Macie Session Issuer Example
  slug: amazon-macie-session-issuer-example
- key_count: 0
  name: Amazon Macie Severity Description Example
  slug: amazon-macie-severity-description-example
- key_count: 2
  name: Amazon Macie Severity Example
  slug: amazon-macie-severity-example
- key_count: 2
  name: Amazon Macie Severity Level Example
  slug: amazon-macie-severity-level-example
- key_count: 0
  name: Amazon Macie Severity Level List Example
  slug: amazon-macie-severity-level-list-example
- key_count: 0
  name: Amazon Macie Shared Access Example
  slug: amazon-macie-shared-access-example
- key_count: 3
  name: Amazon Macie Simple Criterion For Job Example
  slug: amazon-macie-simple-criterion-for-job-example
- key_count: 0
  name: Amazon Macie Simple Criterion Key For Job Example
  slug: amazon-macie-simple-criterion-key-for-job-example
- key_count: 3
  name: Amazon Macie Simple Scope Term Example
  slug: amazon-macie-simple-scope-term-example
- key_count: 2
  name: Amazon Macie Sort Criteria Example
  slug: amazon-macie-sort-criteria-example
- key_count: 2
  name: Amazon Macie Statistics Example
  slug: amazon-macie-statistics-example
- key_count: 0
  name: Amazon Macie Storage Class Example
  slug: amazon-macie-storage-class-example
- key_count: 2
  name: Amazon Macie Suppress Data Identifier Example
  slug: amazon-macie-suppress-data-identifier-example
- key_count: 2
  name: Amazon Macie Tag Criterion For Job Example
  slug: amazon-macie-tag-criterion-for-job-example
- key_count: 2
  name: Amazon Macie Tag Criterion Pair For Job Example
  slug: amazon-macie-tag-criterion-pair-for-job-example
- key_count: 0
  name: Amazon Macie Tag Map Example
  slug: amazon-macie-tag-map-example
- key_count: 1
  name: Amazon Macie Tag Resource Request Example
  slug: amazon-macie-tag-resource-request-example
- key_count: 0
  name: Amazon Macie Tag Resource Response Example
  slug: amazon-macie-tag-resource-response-example
- key_count: 4
  name: Amazon Macie Tag Scope Term Example
  slug: amazon-macie-tag-scope-term-example
- key_count: 0
  name: Amazon Macie Tag Target Example
  slug: amazon-macie-tag-target-example
- key_count: 2
  name: Amazon Macie Tag Value Pair Example
  slug: amazon-macie-tag-value-pair-example
- key_count: 5
  name: Amazon Macie Test Custom Data Identifier Request Example
  slug: amazon-macie-test-custom-data-identifier-request-example
- key_count: 1
  name: Amazon Macie Test Custom Data Identifier Response Example
  slug: amazon-macie-test-custom-data-identifier-response-example
- key_count: 0
  name: Amazon Macie Time Range Example
  slug: amazon-macie-time-range-example
- key_count: 0
  name: Amazon Macie Timestamp Example
  slug: amazon-macie-timestamp-example
- key_count: 0
  name: Amazon Macie Type Example
  slug: amazon-macie-type-example
- key_count: 0
  name: Amazon Macie Unavailability Reason Code Example
  slug: amazon-macie-unavailability-reason-code-example
- key_count: 0
  name: Amazon Macie Unit Example
  slug: amazon-macie-unit-example
- key_count: 0
  name: Amazon Macie Unprocessable Entity Exception Example
  slug: amazon-macie-unprocessable-entity-exception-example
- key_count: 3
  name: Amazon Macie Unprocessed Account Example
  slug: amazon-macie-unprocessed-account-example
- key_count: 0
  name: Amazon Macie Untag Resource Request Example
  slug: amazon-macie-untag-resource-request-example
- key_count: 0
  name: Amazon Macie Untag Resource Response Example
  slug: amazon-macie-untag-resource-response-example
- key_count: 3
  name: Amazon Macie Update Allow List Request Example
  slug: amazon-macie-update-allow-list-request-example
- key_count: 2
  name: Amazon Macie Update Allow List Response Example
  slug: amazon-macie-update-allow-list-response-example
- key_count: 1
  name: Amazon Macie Update Automated Discovery Configuration Request Example
  slug: amazon-macie-update-automated-discovery-configuration-request-example
- key_count: 0
  name: Amazon Macie Update Automated Discovery Configuration Response Example
  slug: amazon-macie-update-automated-discovery-configuration-response-example
- key_count: 1
  name: Amazon Macie Update Classification Job Request Example
  slug: amazon-macie-update-classification-job-request-example
- key_count: 0
  name: Amazon Macie Update Classification Job Response Example
  slug: amazon-macie-update-classification-job-response-example
- key_count: 1
  name: Amazon Macie Update Classification Scope Request Example
  slug: amazon-macie-update-classification-scope-request-example
- key_count: 0
  name: Amazon Macie Update Classification Scope Response Example
  slug: amazon-macie-update-classification-scope-response-example
- key_count: 6
  name: Amazon Macie Update Findings Filter Request Example
  slug: amazon-macie-update-findings-filter-request-example
- key_count: 2
  name: Amazon Macie Update Findings Filter Response Example
  slug: amazon-macie-update-findings-filter-response-example
- key_count: 2
  name: Amazon Macie Update Macie Session Request Example
  slug: amazon-macie-update-macie-session-request-example
- key_count: 0
  name: Amazon Macie Update Macie Session Response Example
  slug: amazon-macie-update-macie-session-response-example
- key_count: 1
  name: Amazon Macie Update Member Session Request Example
  slug: amazon-macie-update-member-session-request-example
- key_count: 0
  name: Amazon Macie Update Member Session Response Example
  slug: amazon-macie-update-member-session-response-example
- key_count: 1
  name: Amazon Macie Update Organization Configuration Request Example
  slug: amazon-macie-update-organization-configuration-request-example
- key_count: 0
  name: Amazon Macie Update Organization Configuration Response Example
  slug: amazon-macie-update-organization-configuration-response-example
- key_count: 1
  name: Amazon Macie Update Resource Profile Detections Request Example
  slug: amazon-macie-update-resource-profile-detections-request-example
- key_count: 0
  name: Amazon Macie Update Resource Profile Detections Response Example
  slug: amazon-macie-update-resource-profile-detections-response-example
- key_count: 1
  name: Amazon Macie Update Resource Profile Request Example
  slug: amazon-macie-update-resource-profile-request-example
- key_count: 0
  name: Amazon Macie Update Resource Profile Response Example
  slug: amazon-macie-update-resource-profile-response-example
- key_count: 1
  name: Amazon Macie Update Reveal Configuration Request Example
  slug: amazon-macie-update-reveal-configuration-request-example
- key_count: 1
  name: Amazon Macie Update Reveal Configuration Response Example
  slug: amazon-macie-update-reveal-configuration-response-example
- key_count: 3
  name: Amazon Macie Update Sensitivity Inspection Template Request Example
  slug: amazon-macie-update-sensitivity-inspection-template-request-example
- key_count: 0
  name: Amazon Macie Update Sensitivity Inspection Template Response Example
  slug: amazon-macie-update-sensitivity-inspection-template-response-example
- key_count: 4
  name: Amazon Macie Usage By Account Example
  slug: amazon-macie-usage-by-account-example
- key_count: 4
  name: Amazon Macie Usage Record Example
  slug: amazon-macie-usage-record-example
- key_count: 0
  name: Amazon Macie Usage Statistics Filter Comparator Example
  slug: amazon-macie-usage-statistics-filter-comparator-example
- key_count: 3
  name: Amazon Macie Usage Statistics Filter Example
  slug: amazon-macie-usage-statistics-filter-example
- key_count: 0
  name: Amazon Macie Usage Statistics Filter Key Example
  slug: amazon-macie-usage-statistics-filter-key-example
- key_count: 2
  name: Amazon Macie Usage Statistics Sort By Example
  slug: amazon-macie-usage-statistics-sort-by-example
- key_count: 0
  name: Amazon Macie Usage Statistics Sort Key Example
  slug: amazon-macie-usage-statistics-sort-key-example
- key_count: 3
  name: Amazon Macie Usage Total Example
  slug: amazon-macie-usage-total-example
- key_count: 0
  name: Amazon Macie Usage Type Example
  slug: amazon-macie-usage-type-example
- key_count: 7
  name: Amazon Macie User Identity Example
  slug: amazon-macie-user-identity-example
- key_count: 3
  name: Amazon Macie User Identity Root Example
  slug: amazon-macie-user-identity-root-example
- key_count: 0
  name: Amazon Macie User Identity Type Example
  slug: amazon-macie-user-identity-type-example
- key_count: 3
  name: Amazon Macie User Paused Details Example
  slug: amazon-macie-user-paused-details-example
- key_count: 1
  name: Amazon Macie Weekly Schedule Example
  slug: amazon-macie-weekly-schedule-example
features:
- description: Automatically discovers and classifies sensitive data in S3 using ML and pattern matching.
  name: Automated Sensitive Data Discovery
- description: Detects personally identifiable information (PII), financial data, and credentials in S3 objects.
  name: PII and Financial Data Detection
- description: Create custom regex patterns to detect organization-specific sensitive data types.
  name: Custom Data Identifiers
- description: Generates detailed findings with severity ratings for all detected sensitive data exposures.
  name: Data Security Findings
- description: Provides visibility into bucket configurations, encryption status, and public access settings.
  name: S3 Bucket Security Posture
- description: Manage Macie across multiple AWS accounts from a central administrator account.
  name: Multi-Account Support
- description: Define allow lists to suppress false positives for known acceptable sensitive data patterns.
  name: Allow Lists
finops:
- has_sources: true
  method: derived
  name: Amazon Macie Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-macie-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-macie.png
integrations:
- description: Scans S3 buckets to discover and classify sensitive data objects.
  name: Amazon S3
- description: Sends findings to Security Hub for centralized security posture management.
  name: AWS Security Hub
- description: Publishes findings events to EventBridge for automated remediation workflows.
  name: Amazon EventBridge
- description: Integrates with Organizations for multi-account sensitive data discovery.
  name: AWS Organizations
- description: Publishes metrics and logs to CloudWatch for monitoring and alerting.
  name: Amazon CloudWatch
json_schemas:
- name: __boolean
  property_count: 0
  slug: amazon-macie-__boolean
- name: __double
  property_count: 0
  slug: amazon-macie-__double
- name: __integer
  property_count: 0
  slug: amazon-macie-__integer
- name: __listOfAdminAccount
  property_count: 0
  slug: amazon-macie-__list-of-admin-account
- name: __listOfAllowListSummary
  property_count: 0
  slug: amazon-macie-__list-of-allow-list-summary
- name: __listOfBatchGetCustomDataIdentifierSummary
  property_count: 0
  slug: amazon-macie-__list-of-batch-get-custom-data-identifier-summary
- name: __listOfBucketMetadata
  property_count: 0
  slug: amazon-macie-__list-of-bucket-metadata
- name: __listOfClassificationScopeSummary
  property_count: 0
  slug: amazon-macie-__list-of-classification-scope-summary
- name: __listOfCriteriaForJob
  property_count: 0
  slug: amazon-macie-__list-of-criteria-for-job
- name: __listOfCustomDataIdentifierSummary
  property_count: 0
  slug: amazon-macie-__list-of-custom-data-identifier-summary
- name: __listOfDetectedDataDetails
  property_count: 0
  slug: amazon-macie-__list-of-detected-data-details
- name: __listOfDetection
  property_count: 0
  slug: amazon-macie-__list-of-detection
- name: __listOfFinding
  property_count: 0
  slug: amazon-macie-__list-of-finding
- name: __listOfFindingType
  property_count: 0
  slug: amazon-macie-__list-of-finding-type
- name: __listOfFindingsFilterListItem
  property_count: 0
  slug: amazon-macie-__list-of-findings-filter-list-item
- name: __listOfGroupCount
  property_count: 0
  slug: amazon-macie-__list-of-group-count
- name: __listOfInvitation
  property_count: 0
  slug: amazon-macie-__list-of-invitation
- name: __listOfJobScopeTerm
  property_count: 0
  slug: amazon-macie-__list-of-job-scope-term
- name: __listOfJobSummary
  property_count: 0
  slug: amazon-macie-__list-of-job-summary
- name: __listOfKeyValuePair
  property_count: 0
  slug: amazon-macie-__list-of-key-value-pair
- name: __listOfListJobsFilterTerm
  property_count: 0
  slug: amazon-macie-__list-of-list-jobs-filter-term
- name: __listOfManagedDataIdentifierSummary
  property_count: 0
  slug: amazon-macie-__list-of-managed-data-identifier-summary
- name: __listOfMatchingResource
  property_count: 0
  slug: amazon-macie-__list-of-matching-resource
- name: __listOfMember
  property_count: 0
  slug: amazon-macie-__list-of-member
- name: __listOfResourceProfileArtifact
  property_count: 0
  slug: amazon-macie-__list-of-resource-profile-artifact
- name: __listOfS3BucketDefinitionForJob
  property_count: 0
  slug: amazon-macie-__list-of-s3-bucket-definition-for-job
- name: __listOfS3BucketName
  property_count: 0
  slug: amazon-macie-__list-of-s3-bucket-name
- name: __listOfSearchResourcesCriteria
  property_count: 0
  slug: amazon-macie-__list-of-search-resources-criteria
- name: __listOfSearchResourcesTagCriterionPair
  property_count: 0
  slug: amazon-macie-__list-of-search-resources-tag-criterion-pair
- name: __listOfSensitivityInspectionTemplatesEntry
  property_count: 0
  slug: amazon-macie-__list-of-sensitivity-inspection-templates-entry
- name: __listOfSuppressDataIdentifier
  property_count: 0
  slug: amazon-macie-__list-of-suppress-data-identifier
- name: __listOfTagCriterionPairForJob
  property_count: 0
  slug: amazon-macie-__list-of-tag-criterion-pair-for-job
- name: __listOfTagValuePair
  property_count: 0
  slug: amazon-macie-__list-of-tag-value-pair
- name: __listOfUnavailabilityReasonCode
  property_count: 0
  slug: amazon-macie-__list-of-unavailability-reason-code
- name: __listOfUnprocessedAccount
  property_count: 0
  slug: amazon-macie-__list-of-unprocessed-account
- name: __listOfUsageByAccount
  property_count: 0
  slug: amazon-macie-__list-of-usage-by-account
- name: __listOfUsageRecord
  property_count: 0
  slug: amazon-macie-__list-of-usage-record
- name: __listOfUsageStatisticsFilter
  property_count: 0
  slug: amazon-macie-__list-of-usage-statistics-filter
- name: __listOfUsageTotal
  property_count: 0
  slug: amazon-macie-__list-of-usage-total
- name: __listOf__string
  property_count: 0
  slug: amazon-macie-__list-of__string
- name: __long
  property_count: 0
  slug: amazon-macie-__long
- name: __stringMin1Max1024PatternSS
  property_count: 0
  slug: amazon-macie-__string-min1-max1024-pattern-ss
- name: __stringMin1Max128Pattern
  property_count: 0
  slug: amazon-macie-__string-min1-max128-pattern
- name: __stringMin1Max128
  property_count: 0
  slug: amazon-macie-__string-min1-max128
- name: __stringMin1Max2048
  property_count: 0
  slug: amazon-macie-__string-min1-max2048
- name: __stringMin1Max512PatternSS
  property_count: 0
  slug: amazon-macie-__string-min1-max512-pattern-ss
- name: __stringMin22Max22PatternAZ0922
  property_count: 0
  slug: amazon-macie-__string-min22-max22-pattern-az0922
- name: __stringMin3Max255PatternAZaZ093255
  property_count: 0
  slug: amazon-macie-__string-min3-max255-pattern-a-za-z093255
- name: __stringMin71Max89PatternArnAwsAwsCnAwsUsGovMacie2AZ19920D12AllowListAZ0922
  property_count: 0
  slug: amazon-macie-__string-min71-max89-pattern-arn-aws-aws-cn-aws-us-gov-macie2-az19920-d12-allow-list-az0922
- name: __string
  property_count: 0
  slug: amazon-macie-__string
- name: __timestampIso8601
  property_count: 0
  slug: amazon-macie-__timestamp-iso8601
- name: AcceptInvitationRequest
  property_count: 3
  slug: amazon-macie-accept-invitation-request
- name: AcceptInvitationResponse
  property_count: 0
  slug: amazon-macie-accept-invitation-response
- name: AccessControlList
  property_count: 2
  slug: amazon-macie-access-control-list
- name: AccountDetail
  property_count: 2
  slug: amazon-macie-account-detail
- name: AccountLevelPermissions
  property_count: 1
  slug: amazon-macie-account-level-permissions
- name: AdminAccount
  property_count: 2
  slug: amazon-macie-admin-account
- name: AdminStatus
  property_count: 0
  slug: amazon-macie-admin-status
- name: AllowListCriteria
  property_count: 2
  slug: amazon-macie-allow-list-criteria
- name: AllowListStatusCode
  property_count: 0
  slug: amazon-macie-allow-list-status-code
- name: AllowListStatus
  property_count: 2
  slug: amazon-macie-allow-list-status
- name: AllowListSummary
  property_count: 6
  slug: amazon-macie-allow-list-summary
- name: AllowsUnencryptedObjectUploads
  property_count: 0
  slug: amazon-macie-allows-unencrypted-object-uploads
- name: ApiCallDetails
  property_count: 4
  slug: amazon-macie-api-call-details
- name: AssumedRole
  property_count: 5
  slug: amazon-macie-assumed-role
- name: AutomatedDiscoveryStatus
  property_count: 0
  slug: amazon-macie-automated-discovery-status
- name: AvailabilityCode
  property_count: 0
  slug: amazon-macie-availability-code
- name: AwsAccount
  property_count: 2
  slug: amazon-macie-aws-account
- name: AwsService
  property_count: 1
  slug: amazon-macie-aws-service
- name: BatchGetCustomDataIdentifierSummary
  property_count: 6
  slug: amazon-macie-batch-get-custom-data-identifier-summary
- name: BatchGetCustomDataIdentifiersRequest
  property_count: 1
  slug: amazon-macie-batch-get-custom-data-identifiers-request
- name: BatchGetCustomDataIdentifiersResponse
  property_count: 2
  slug: amazon-macie-batch-get-custom-data-identifiers-response
- name: BatchUpdateAutomatedDiscoveryAccountsRequest
  property_count: 1
  slug: amazon-macie-batch-update-automated-discovery-accounts-request
- name: BatchUpdateAutomatedDiscoveryAccountsResponse
  property_count: 1
  slug: amazon-macie-batch-update-automated-discovery-accounts-response
- name: BlockPublicAccess
  property_count: 4
  slug: amazon-macie-block-public-access
- name: BucketCountByEffectivePermission
  property_count: 4
  slug: amazon-macie-bucket-count-by-effective-permission
- name: BucketCountByEncryptionType
  property_count: 4
  slug: amazon-macie-bucket-count-by-encryption-type
- name: BucketCountBySharedAccessType
  property_count: 4
  slug: amazon-macie-bucket-count-by-shared-access-type
- name: BucketCountPolicyAllowsUnencryptedObjectUploads
  property_count: 3
  slug: amazon-macie-bucket-count-policy-allows-unencrypted-object-uploads
- name: BucketCriteriaAdditionalProperties
  property_count: 7
  slug: amazon-macie-bucket-criteria-additional-properties
- name: BucketCriteria
  property_count: 0
  slug: amazon-macie-bucket-criteria
- name: BucketLevelPermissions
  property_count: 3
  slug: amazon-macie-bucket-level-permissions
- name: BucketMetadataErrorCode
  property_count: 0
  slug: amazon-macie-bucket-metadata-error-code
- name: BucketMetadata
  property_count: 26
  slug: amazon-macie-bucket-metadata
- name: BucketPermissionConfiguration
  property_count: 2
  slug: amazon-macie-bucket-permission-configuration
- name: BucketPolicy
  property_count: 2
  slug: amazon-macie-bucket-policy
- name: BucketPublicAccess
  property_count: 2
  slug: amazon-macie-bucket-public-access
- name: BucketServerSideEncryption
  property_count: 2
  slug: amazon-macie-bucket-server-side-encryption
- name: BucketSortCriteria
  property_count: 2
  slug: amazon-macie-bucket-sort-criteria
- name: BucketStatisticsBySensitivity
  property_count: 4
  slug: amazon-macie-bucket-statistics-by-sensitivity
- name: Cell
  property_count: 4
  slug: amazon-macie-cell
- name: Cells
  property_count: 0
  slug: amazon-macie-cells
- name: ClassificationDetails
  property_count: 5
  slug: amazon-macie-classification-details
- name: ClassificationExportConfiguration
  property_count: 1
  slug: amazon-macie-classification-export-configuration
- name: ClassificationResult
  property_count: 6
  slug: amazon-macie-classification-result
- name: ClassificationResultStatus
  property_count: 2
  slug: amazon-macie-classification-result-status
- name: ClassificationScopeId
  property_count: 0
  slug: amazon-macie-classification-scope-id
- name: ClassificationScopeName
  property_count: 0
  slug: amazon-macie-classification-scope-name
- name: ClassificationScopeSummary
  property_count: 2
  slug: amazon-macie-classification-scope-summary
- name: ClassificationScopeUpdateOperation
  property_count: 0
  slug: amazon-macie-classification-scope-update-operation
- name: CreateAllowListRequest
  property_count: 5
  slug: amazon-macie-create-allow-list-request
- name: CreateAllowListResponse
  property_count: 2
  slug: amazon-macie-create-allow-list-response
- name: CreateClassificationJobRequest
  property_count: 13
  slug: amazon-macie-create-classification-job-request
- name: CreateClassificationJobResponse
  property_count: 2
  slug: amazon-macie-create-classification-job-response
- name: CreateCustomDataIdentifierRequest
  property_count: 9
  slug: amazon-macie-create-custom-data-identifier-request
- name: CreateCustomDataIdentifierResponse
  property_count: 1
  slug: amazon-macie-create-custom-data-identifier-response
- name: CreateFindingsFilterRequest
  property_count: 7
  slug: amazon-macie-create-findings-filter-request
- name: CreateFindingsFilterResponse
  property_count: 2
  slug: amazon-macie-create-findings-filter-response
- name: CreateInvitationsRequest
  property_count: 3
  slug: amazon-macie-create-invitations-request
- name: CreateInvitationsResponse
  property_count: 1
  slug: amazon-macie-create-invitations-response
- name: CreateMemberRequest
  property_count: 2
  slug: amazon-macie-create-member-request
- name: CreateMemberResponse
  property_count: 1
  slug: amazon-macie-create-member-response
- name: CreateSampleFindingsRequest
  property_count: 1
  slug: amazon-macie-create-sample-findings-request
- name: CreateSampleFindingsResponse
  property_count: 0
  slug: amazon-macie-create-sample-findings-response
- name: CriteriaBlockForJob
  property_count: 1
  slug: amazon-macie-criteria-block-for-job
- name: CriteriaForJob
  property_count: 2
  slug: amazon-macie-criteria-for-job
- name: CriterionAdditionalProperties
  property_count: 7
  slug: amazon-macie-criterion-additional-properties
- name: Criterion
  property_count: 0
  slug: amazon-macie-criterion
- name: Currency
  property_count: 0
  slug: amazon-macie-currency
- name: CustomDataIdentifierSummary
  property_count: 5
  slug: amazon-macie-custom-data-identifier-summary
- name: CustomDataIdentifiers
  property_count: 2
  slug: amazon-macie-custom-data-identifiers
- name: CustomDetection
  property_count: 4
  slug: amazon-macie-custom-detection
- name: CustomDetections
  property_count: 0
  slug: amazon-macie-custom-detections
- name: DailySchedule
  property_count: 0
  slug: amazon-macie-daily-schedule
- name: DataIdentifierSeverity
  property_count: 0
  slug: amazon-macie-data-identifier-severity
- name: DataIdentifierType
  property_count: 0
  slug: amazon-macie-data-identifier-type
- name: DayOfWeek
  property_count: 0
  slug: amazon-macie-day-of-week
- name: DeclineInvitationsRequest
  property_count: 1
  slug: amazon-macie-decline-invitations-request
- name: DeclineInvitationsResponse
  property_count: 1
  slug: amazon-macie-decline-invitations-response
- name: DefaultDetection
  property_count: 3
  slug: amazon-macie-default-detection
- name: DefaultDetections
  property_count: 0
  slug: amazon-macie-default-detections
- name: DeleteAllowListRequest
  property_count: 0
  slug: amazon-macie-delete-allow-list-request
- name: DeleteAllowListResponse
  property_count: 0
  slug: amazon-macie-delete-allow-list-response
- name: DeleteCustomDataIdentifierRequest
  property_count: 0
  slug: amazon-macie-delete-custom-data-identifier-request
- name: DeleteCustomDataIdentifierResponse
  property_count: 0
  slug: amazon-macie-delete-custom-data-identifier-response
- name: DeleteFindingsFilterRequest
  property_count: 0
  slug: amazon-macie-delete-findings-filter-request
- name: DeleteFindingsFilterResponse
  property_count: 0
  slug: amazon-macie-delete-findings-filter-response
- name: DeleteInvitationsRequest
  property_count: 1
  slug: amazon-macie-delete-invitations-request
- name: DeleteInvitationsResponse
  property_count: 1
  slug: amazon-macie-delete-invitations-response
- name: DeleteMemberRequest
  property_count: 0
  slug: amazon-macie-delete-member-request
- name: DeleteMemberResponse
  property_count: 0
  slug: amazon-macie-delete-member-response
- name: DescribeBucketsRequest
  property_count: 4
  slug: amazon-macie-describe-buckets-request
- name: DescribeBucketsResponse
  property_count: 2
  slug: amazon-macie-describe-buckets-response
- name: DescribeClassificationJobRequest
  property_count: 0
  slug: amazon-macie-describe-classification-job-request
- name: DescribeClassificationJobResponse
  property_count: 21
  slug: amazon-macie-describe-classification-job-response
- name: DescribeOrganizationConfigurationRequest
  property_count: 0
  slug: amazon-macie-describe-organization-configuration-request
- name: DescribeOrganizationConfigurationResponse
  property_count: 2
  slug: amazon-macie-describe-organization-configuration-response
- name: DetectedDataDetails
  property_count: 1
  slug: amazon-macie-detected-data-details
- name: Detection
  property_count: 6
  slug: amazon-macie-detection
- name: DisableMacieRequest
  property_count: 0
  slug: amazon-macie-disable-macie-request
- name: DisableMacieResponse
  property_count: 0
  slug: amazon-macie-disable-macie-response
- name: DisableOrganizationAdminAccountRequest
  property_count: 0
  slug: amazon-macie-disable-organization-admin-account-request
- name: DisableOrganizationAdminAccountResponse
  property_count: 0
  slug: amazon-macie-disable-organization-admin-account-response
- name: DisassociateFromAdministratorAccountRequest
  property_count: 0
  slug: amazon-macie-disassociate-from-administrator-account-request
- name: DisassociateFromAdministratorAccountResponse
  property_count: 0
  slug: amazon-macie-disassociate-from-administrator-account-response
- name: DisassociateFromMasterAccountRequest
  property_count: 0
  slug: amazon-macie-disassociate-from-master-account-request
- name: DisassociateFromMasterAccountResponse
  property_count: 0
  slug: amazon-macie-disassociate-from-master-account-response
- name: DisassociateMemberRequest
  property_count: 0
  slug: amazon-macie-disassociate-member-request
- name: DisassociateMemberResponse
  property_count: 0
  slug: amazon-macie-disassociate-member-response
- name: DomainDetails
  property_count: 1
  slug: amazon-macie-domain-details
- name: EffectivePermission
  property_count: 0
  slug: amazon-macie-effective-permission
- name: EnableMacieRequest
  property_count: 3
  slug: amazon-macie-enable-macie-request
- name: EnableMacieResponse
  property_count: 0
  slug: amazon-macie-enable-macie-response
- name: EnableOrganizationAdminAccountRequest
  property_count: 2
  slug: amazon-macie-enable-organization-admin-account-request
- name: EnableOrganizationAdminAccountResponse
  property_count: 0
  slug: amazon-macie-enable-organization-admin-account-response
- name: EncryptionType
  property_count: 0
  slug: amazon-macie-encryption-type
- name: ErrorCode
  property_count: 0
  slug: amazon-macie-error-code
- name: FederatedUser
  property_count: 5
  slug: amazon-macie-federated-user
- name: FindingAction
  property_count: 2
  slug: amazon-macie-finding-action
- name: FindingActionType
  property_count: 0
  slug: amazon-macie-finding-action-type
- name: FindingActor
  property_count: 3
  slug: amazon-macie-finding-actor
- name: FindingCategory
  property_count: 0
  slug: amazon-macie-finding-category
- name: FindingCriteria
  property_count: 1
  slug: amazon-macie-finding-criteria
- name: FindingPublishingFrequency
  property_count: 0
  slug: amazon-macie-finding-publishing-frequency
- name: Finding
  property_count: 18
  slug: amazon-macie-finding
- name: FindingStatisticsSortAttributeName
  property_count: 0
  slug: amazon-macie-finding-statistics-sort-attribute-name
- name: FindingStatisticsSortCriteria
  property_count: 2
  slug: amazon-macie-finding-statistics-sort-criteria
- name: FindingType
  property_count: 0
  slug: amazon-macie-finding-type
- name: FindingsFilterAction
  property_count: 0
  slug: amazon-macie-findings-filter-action
- name: FindingsFilterListItem
  property_count: 5
  slug: amazon-macie-findings-filter-list-item
- name: GetAdministratorAccountRequest
  property_count: 0
  slug: amazon-macie-get-administrator-account-request
- name: GetAdministratorAccountResponse
  property_count: 1
  slug: amazon-macie-get-administrator-account-response
- name: GetAllowListRequest
  property_count: 0
  slug: amazon-macie-get-allow-list-request
- name: GetAllowListResponse
  property_count: 9
  slug: amazon-macie-get-allow-list-response
- name: GetAutomatedDiscoveryConfigurationRequest
  property_count: 0
  slug: amazon-macie-get-automated-discovery-configuration-request
- name: GetAutomatedDiscoveryConfigurationResponse
  property_count: 6
  slug: amazon-macie-get-automated-discovery-configuration-response
- name: GetBucketStatisticsRequest
  property_count: 1
  slug: amazon-macie-get-bucket-statistics-request
- name: GetBucketStatisticsResponse
  property_count: 14
  slug: amazon-macie-get-bucket-statistics-response
- name: GetClassificationExportConfigurationRequest
  property_count: 0
  slug: amazon-macie-get-classification-export-configuration-request
- name: GetClassificationExportConfigurationResponse
  property_count: 1
  slug: amazon-macie-get-classification-export-configuration-response
- name: GetClassificationScopeRequest
  property_count: 0
  slug: amazon-macie-get-classification-scope-request
- name: GetClassificationScopeResponse
  property_count: 3
  slug: amazon-macie-get-classification-scope-response
- name: GetCustomDataIdentifierRequest
  property_count: 0
  slug: amazon-macie-get-custom-data-identifier-request
- name: GetCustomDataIdentifierResponse
  property_count: 12
  slug: amazon-macie-get-custom-data-identifier-response
- name: GetFindingStatisticsRequest
  property_count: 4
  slug: amazon-macie-get-finding-statistics-request
- name: GetFindingStatisticsResponse
  property_count: 1
  slug: amazon-macie-get-finding-statistics-response
- name: GetFindingsFilterRequest
  property_count: 0
  slug: amazon-macie-get-findings-filter-request
- name: GetFindingsFilterResponse
  property_count: 8
  slug: amazon-macie-get-findings-filter-response
- name: GetFindingsPublicationConfigurationRequest
  property_count: 0
  slug: amazon-macie-get-findings-publication-configuration-request
- name: GetFindingsPublicationConfigurationResponse
  property_count: 1
  slug: amazon-macie-get-findings-publication-configuration-response
- name: GetFindingsRequest
  property_count: 2
  slug: amazon-macie-get-findings-request
- name: GetFindingsResponse
  property_count: 1
  slug: amazon-macie-get-findings-response
- name: GetInvitationsCountRequest
  property_count: 0
  slug: amazon-macie-get-invitations-count-request
- name: GetInvitationsCountResponse
  property_count: 1
  slug: amazon-macie-get-invitations-count-response
- name: GetMacieSessionRequest
  property_count: 0
  slug: amazon-macie-get-macie-session-request
- name: GetMacieSessionResponse
  property_count: 5
  slug: amazon-macie-get-macie-session-response
- name: GetMasterAccountRequest
  property_count: 0
  slug: amazon-macie-get-master-account-request
- name: GetMasterAccountResponse
  property_count: 1
  slug: amazon-macie-get-master-account-response
- name: GetMemberRequest
  property_count: 0
  slug: amazon-macie-get-member-request
- name: GetMemberResponse
  property_count: 9
  slug: amazon-macie-get-member-response
- name: GetResourceProfileRequest
  property_count: 0
  slug: amazon-macie-get-resource-profile-request
- name: GetResourceProfileResponse
  property_count: 4
  slug: amazon-macie-get-resource-profile-response
- name: GetRevealConfigurationRequest
  property_count: 0
  slug: amazon-macie-get-reveal-configuration-request
- name: GetRevealConfigurationResponse
  property_count: 1
  slug: amazon-macie-get-reveal-configuration-response
- name: GetSensitiveDataOccurrencesAvailabilityRequest
  property_count: 0
  slug: amazon-macie-get-sensitive-data-occurrences-availability-request
- name: GetSensitiveDataOccurrencesAvailabilityResponse
  property_count: 2
  slug: amazon-macie-get-sensitive-data-occurrences-availability-response
- name: GetSensitiveDataOccurrencesRequest
  property_count: 0
  slug: amazon-macie-get-sensitive-data-occurrences-request
- name: GetSensitiveDataOccurrencesResponse
  property_count: 3
  slug: amazon-macie-get-sensitive-data-occurrences-response
- name: GetSensitivityInspectionTemplateRequest
  property_count: 0
  slug: amazon-macie-get-sensitivity-inspection-template-request
- name: GetSensitivityInspectionTemplateResponse
  property_count: 5
  slug: amazon-macie-get-sensitivity-inspection-template-response
- name: GetUsageStatisticsRequest
  property_count: 5
  slug: amazon-macie-get-usage-statistics-request
- name: GetUsageStatisticsResponse
  property_count: 3
  slug: amazon-macie-get-usage-statistics-response
- name: GetUsageTotalsRequest
  property_count: 0
  slug: amazon-macie-get-usage-totals-request
- name: GetUsageTotalsResponse
  property_count: 2
  slug: amazon-macie-get-usage-totals-response
- name: GroupBy
  property_count: 0
  slug: amazon-macie-group-by
- name: GroupCount
  property_count: 2
  slug: amazon-macie-group-count
- name: IamUser
  property_count: 4
  slug: amazon-macie-iam-user
- name: Invitation
  property_count: 4
  slug: amazon-macie-invitation
- name: IpAddressDetails
  property_count: 5
  slug: amazon-macie-ip-address-details
- name: IpCity
  property_count: 1
  slug: amazon-macie-ip-city
- name: IpCountry
  property_count: 2
  slug: amazon-macie-ip-country
- name: IpGeoLocation
  property_count: 2
  slug: amazon-macie-ip-geo-location
- name: IpOwner
  property_count: 4
  slug: amazon-macie-ip-owner
- name: IsDefinedInJob
  property_count: 0
  slug: amazon-macie-is-defined-in-job
- name: IsMonitoredByJob
  property_count: 0
  slug: amazon-macie-is-monitored-by-job
- name: JobComparator
  property_count: 0
  slug: amazon-macie-job-comparator
- name: JobDetails
  property_count: 4
  slug: amazon-macie-job-details
- name: JobScheduleFrequency
  property_count: 3
  slug: amazon-macie-job-schedule-frequency
- name: JobScopeTerm
  property_count: 2
  slug: amazon-macie-job-scope-term
- name: JobScopingBlock
  property_count: 1
  slug: amazon-macie-job-scoping-block
- name: JobStatus
  property_count: 0
  slug: amazon-macie-job-status
- name: JobSummary
  property_count: 9
  slug: amazon-macie-job-summary
- name: JobType
  property_count: 0
  slug: amazon-macie-job-type
- name: KeyValuePairList
  property_count: 0
  slug: amazon-macie-key-value-pair-list
- name: KeyValuePair
  property_count: 2
  slug: amazon-macie-key-value-pair
- name: LastRunErrorStatusCode
  property_count: 0
  slug: amazon-macie-last-run-error-status-code
- name: LastRunErrorStatus
  property_count: 1
  slug: amazon-macie-last-run-error-status
- name: ListAllowListsRequest
  property_count: 0
  slug: amazon-macie-list-allow-lists-request
- name: ListAllowListsResponse
  property_count: 2
  slug: amazon-macie-list-allow-lists-response
- name: ListAutomatedDiscoveryAccountsRequest
  property_count: 3
  slug: amazon-macie-list-automated-discovery-accounts-request
- name: ListAutomatedDiscoveryAccountsResponse
  property_count: 2
  slug: amazon-macie-list-automated-discovery-accounts-response
- name: ListClassificationJobsRequest
  property_count: 4
  slug: amazon-macie-list-classification-jobs-request
- name: ListClassificationJobsResponse
  property_count: 2
  slug: amazon-macie-list-classification-jobs-response
- name: ListClassificationScopesRequest
  property_count: 0
  slug: amazon-macie-list-classification-scopes-request
- name: ListClassificationScopesResponse
  property_count: 2
  slug: amazon-macie-list-classification-scopes-response
- name: ListCustomDataIdentifiersRequest
  property_count: 2
  slug: amazon-macie-list-custom-data-identifiers-request
- name: ListCustomDataIdentifiersResponse
  property_count: 2
  slug: amazon-macie-list-custom-data-identifiers-response
- name: ListFindingsFiltersRequest
  property_count: 0
  slug: amazon-macie-list-findings-filters-request
- name: ListFindingsFiltersResponse
  property_count: 2
  slug: amazon-macie-list-findings-filters-response
- name: ListFindingsRequest
  property_count: 4
  slug: amazon-macie-list-findings-request
- name: ListFindingsResponse
  property_count: 2
  slug: amazon-macie-list-findings-response
- name: ListInvitationsRequest
  property_count: 0
  slug: amazon-macie-list-invitations-request
- name: ListInvitationsResponse
  property_count: 2
  slug: amazon-macie-list-invitations-response
- name: ListJobsFilterCriteria
  property_count: 2
  slug: amazon-macie-list-jobs-filter-criteria
- name: ListJobsFilterKey
  property_count: 0
  slug: amazon-macie-list-jobs-filter-key
- name: ListJobsFilterTerm
  property_count: 3
  slug: amazon-macie-list-jobs-filter-term
- name: ListJobsSortAttributeName
  property_count: 0
  slug: amazon-macie-list-jobs-sort-attribute-name
- name: ListJobsSortCriteria
  property_count: 2
  slug: amazon-macie-list-jobs-sort-criteria
- name: ListManagedDataIdentifiersRequest
  property_count: 1
  slug: amazon-macie-list-managed-data-identifiers-request
- name: ListManagedDataIdentifiersResponse
  property_count: 2
  slug: amazon-macie-list-managed-data-identifiers-response
- name: ListMembersRequest
  property_count: 0
  slug: amazon-macie-list-members-request
- name: ListMembersResponse
  property_count: 2
  slug: amazon-macie-list-members-response
- name: ListOrganizationAdminAccountsRequest
  property_count: 0
  slug: amazon-macie-list-organization-admin-accounts-request
- name: ListOrganizationAdminAccountsResponse
  property_count: 2
  slug: amazon-macie-list-organization-admin-accounts-response
- name: ListResourceProfileArtifactsRequest
  property_count: 0
  slug: amazon-macie-list-resource-profile-artifacts-request
- name: ListResourceProfileArtifactsResponse
  property_count: 2
  slug: amazon-macie-list-resource-profile-artifacts-response
- name: ListResourceProfileDetectionsRequest
  property_count: 0
  slug: amazon-macie-list-resource-profile-detections-request
- name: ListResourceProfileDetectionsResponse
  property_count: 2
  slug: amazon-macie-list-resource-profile-detections-response
- name: ListSensitivityInspectionTemplatesRequest
  property_count: 0
  slug: amazon-macie-list-sensitivity-inspection-templates-request
- name: ListSensitivityInspectionTemplatesResponse
  property_count: 2
  slug: amazon-macie-list-sensitivity-inspection-templates-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: amazon-macie-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-macie-list-tags-for-resource-response
- name: MacieStatus
  property_count: 0
  slug: amazon-macie-macie-status
- name: ManagedDataIdentifierSelector
  property_count: 0
  slug: amazon-macie-managed-data-identifier-selector
- name: ManagedDataIdentifierSummary
  property_count: 2
  slug: amazon-macie-managed-data-identifier-summary
- name: MatchingBucket
  property_count: 15
  slug: amazon-macie-matching-bucket
- name: MatchingResource
  property_count: 1
  slug: amazon-macie-matching-resource
- name: MaxResults
  property_count: 0
  slug: amazon-macie-max-results
- name: Member
  property_count: 9
  slug: amazon-macie-member
- name: MonthlySchedule
  property_count: 1
  slug: amazon-macie-monthly-schedule
- name: NextToken
  property_count: 0
  slug: amazon-macie-next-token
- name: ObjectCountByEncryptionType
  property_count: 5
  slug: amazon-macie-object-count-by-encryption-type
- name: ObjectLevelStatistics
  property_count: 3
  slug: amazon-macie-object-level-statistics
- name: Occurrences
  property_count: 5
  slug: amazon-macie-occurrences
- name: OrderBy
  property_count: 0
  slug: amazon-macie-order-by
- name: OriginType
  property_count: 0
  slug: amazon-macie-origin-type
- name: Page
  property_count: 3
  slug: amazon-macie-page
- name: Pages
  property_count: 0
  slug: amazon-macie-pages
- name: PolicyDetails
  property_count: 2
  slug: amazon-macie-policy-details
- name: PutClassificationExportConfigurationRequest
  property_count: 1
  slug: amazon-macie-put-classification-export-configuration-request
- name: PutClassificationExportConfigurationResponse
  property_count: 1
  slug: amazon-macie-put-classification-export-configuration-response
- name: PutFindingsPublicationConfigurationRequest
  property_count: 2
  slug: amazon-macie-put-findings-publication-configuration-request
- name: PutFindingsPublicationConfigurationResponse
  property_count: 0
  slug: amazon-macie-put-findings-publication-configuration-response
- name: Range
  property_count: 3
  slug: amazon-macie-range
- name: Ranges
  property_count: 0
  slug: amazon-macie-ranges
- name: Record
  property_count: 2
  slug: amazon-macie-record
- name: Records
  property_count: 0
  slug: amazon-macie-records
- name: RelationshipStatus
  property_count: 0
  slug: amazon-macie-relationship-status
- name: ReplicationDetails
  property_count: 3
  slug: amazon-macie-replication-details
- name: ResourceProfileArtifact
  property_count: 3
  slug: amazon-macie-resource-profile-artifact
- name: ResourceStatistics
  property_count: 9
  slug: amazon-macie-resource-statistics
- name: ResourcesAffected
  property_count: 2
  slug: amazon-macie-resources-affected
- name: RevealConfiguration
  property_count: 2
  slug: amazon-macie-reveal-configuration
- name: RevealRequestStatus
  property_count: 0
  slug: amazon-macie-reveal-request-status
- name: RevealStatus
  property_count: 0
  slug: amazon-macie-reveal-status
- name: S3BucketCriteriaForJob
  property_count: 2
  slug: amazon-macie-s3-bucket-criteria-for-job
- name: S3BucketDefinitionForJob
  property_count: 2
  slug: amazon-macie-s3-bucket-definition-for-job
- name: S3BucketName
  property_count: 0
  slug: amazon-macie-s3-bucket-name
- name: S3BucketOwner
  property_count: 2
  slug: amazon-macie-s3-bucket-owner
- name: S3Bucket
  property_count: 8
  slug: amazon-macie-s3-bucket
- name: S3ClassificationScopeExclusion
  property_count: 1
  slug: amazon-macie-s3-classification-scope-exclusion
- name: S3ClassificationScopeExclusionUpdate
  property_count: 2
  slug: amazon-macie-s3-classification-scope-exclusion-update
- name: S3ClassificationScope
  property_count: 1
  slug: amazon-macie-s3-classification-scope
- name: S3ClassificationScopeUpdate
  property_count: 1
  slug: amazon-macie-s3-classification-scope-update
- name: S3Destination
  property_count: 3
  slug: amazon-macie-s3-destination
- name: S3JobDefinition
  property_count: 3
  slug: amazon-macie-s3-job-definition
- name: S3Object
  property_count: 12
  slug: amazon-macie-s3-object
- name: S3WordsList
  property_count: 2
  slug: amazon-macie-s3-words-list
- name: ScopeFilterKey
  property_count: 0
  slug: amazon-macie-scope-filter-key
- name: Scoping
  property_count: 2
  slug: amazon-macie-scoping
- name: SearchResourcesBucketCriteria
  property_count: 2
  slug: amazon-macie-search-resources-bucket-criteria
- name: SearchResourcesComparator
  property_count: 0
  slug: amazon-macie-search-resources-comparator
- name: SearchResourcesCriteriaBlock
  property_count: 1
  slug: amazon-macie-search-resources-criteria-block
- name: SearchResourcesCriteria
  property_count: 2
  slug: amazon-macie-search-resources-criteria
- name: SearchResourcesRequest
  property_count: 4
  slug: amazon-macie-search-resources-request
- name: SearchResourcesResponse
  property_count: 2
  slug: amazon-macie-search-resources-response
- name: SearchResourcesSimpleCriterionKey
  property_count: 0
  slug: amazon-macie-search-resources-simple-criterion-key
- name: SearchResourcesSimpleCriterion
  property_count: 3
  slug: amazon-macie-search-resources-simple-criterion
- name: SearchResourcesSortAttributeName
  property_count: 0
  slug: amazon-macie-search-resources-sort-attribute-name
- name: SearchResourcesSortCriteria
  property_count: 2
  slug: amazon-macie-search-resources-sort-criteria
- name: SearchResourcesTagCriterionPair
  property_count: 2
  slug: amazon-macie-search-resources-tag-criterion-pair
- name: SearchResourcesTagCriterion
  property_count: 2
  slug: amazon-macie-search-resources-tag-criterion
- name: SecurityHubConfiguration
  property_count: 2
  slug: amazon-macie-security-hub-configuration
- name: SensitiveDataItemCategory
  property_count: 0
  slug: amazon-macie-sensitive-data-item-category
- name: SensitiveDataItem
  property_count: 3
  slug: amazon-macie-sensitive-data-item
- name: SensitiveDataOccurrences
  property_count: 0
  slug: amazon-macie-sensitive-data-occurrences
- name: SensitiveData
  property_count: 0
  slug: amazon-macie-sensitive-data
- name: SensitivityAggregations
  property_count: 4
  slug: amazon-macie-sensitivity-aggregations
- name: SensitivityInspectionTemplateExcludes
  property_count: 1
  slug: amazon-macie-sensitivity-inspection-template-excludes
- name: SensitivityInspectionTemplateId
  property_count: 0
  slug: amazon-macie-sensitivity-inspection-template-id
- name: SensitivityInspectionTemplateIncludes
  property_count: 3
  slug: amazon-macie-sensitivity-inspection-template-includes
- name: SensitivityInspectionTemplatesEntry
  property_count: 2
  slug: amazon-macie-sensitivity-inspection-templates-entry
- name: ServerSideEncryption
  property_count: 2
  slug: amazon-macie-server-side-encryption
- name: ServiceLimit
  property_count: 3
  slug: amazon-macie-service-limit
- name: SessionContextAttributes
  property_count: 2
  slug: amazon-macie-session-context-attributes
- name: SessionContext
  property_count: 2
  slug: amazon-macie-session-context
- name: SessionIssuer
  property_count: 5
  slug: amazon-macie-session-issuer
- name: SeverityDescription
  property_count: 0
  slug: amazon-macie-severity-description
- name: SeverityLevelList
  property_count: 0
  slug: amazon-macie-severity-level-list
- name: SeverityLevel
  property_count: 2
  slug: amazon-macie-severity-level
- name: Severity
  property_count: 2
  slug: amazon-macie-severity
- name: SharedAccess
  property_count: 0
  slug: amazon-macie-shared-access
- name: SimpleCriterionForJob
  property_count: 3
  slug: amazon-macie-simple-criterion-for-job
- name: SimpleCriterionKeyForJob
  property_count: 0
  slug: amazon-macie-simple-criterion-key-for-job
- name: SimpleScopeTerm
  property_count: 3
  slug: amazon-macie-simple-scope-term
- name: SortCriteria
  property_count: 2
  slug: amazon-macie-sort-criteria
- name: Statistics
  property_count: 2
  slug: amazon-macie-statistics
- name: StorageClass
  property_count: 0
  slug: amazon-macie-storage-class
- name: SuppressDataIdentifier
  property_count: 2
  slug: amazon-macie-suppress-data-identifier
- name: TagCriterionForJob
  property_count: 2
  slug: amazon-macie-tag-criterion-for-job
- name: TagCriterionPairForJob
  property_count: 2
  slug: amazon-macie-tag-criterion-pair-for-job
- name: TagMap
  property_count: 0
  slug: amazon-macie-tag-map
- name: TagResourceRequest
  property_count: 1
  slug: amazon-macie-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-macie-tag-resource-response
- name: TagScopeTerm
  property_count: 4
  slug: amazon-macie-tag-scope-term
- name: TagTarget
  property_count: 0
  slug: amazon-macie-tag-target
- name: TagValuePair
  property_count: 2
  slug: amazon-macie-tag-value-pair
- name: TestCustomDataIdentifierRequest
  property_count: 5
  slug: amazon-macie-test-custom-data-identifier-request
- name: TestCustomDataIdentifierResponse
  property_count: 1
  slug: amazon-macie-test-custom-data-identifier-response
- name: TimeRange
  property_count: 0
  slug: amazon-macie-time-range
- name: Timestamp
  property_count: 0
  slug: amazon-macie-timestamp
- name: Type
  property_count: 0
  slug: amazon-macie-type
- name: UnavailabilityReasonCode
  property_count: 0
  slug: amazon-macie-unavailability-reason-code
- name: Unit
  property_count: 0
  slug: amazon-macie-unit
- name: UnprocessableEntityException
  property_count: 0
  slug: amazon-macie-unprocessable-entity-exception
- name: UnprocessedAccount
  property_count: 3
  slug: amazon-macie-unprocessed-account
- name: UntagResourceRequest
  property_count: 0
  slug: amazon-macie-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-macie-untag-resource-response
- name: UpdateAllowListRequest
  property_count: 3
  slug: amazon-macie-update-allow-list-request
- name: UpdateAllowListResponse
  property_count: 2
  slug: amazon-macie-update-allow-list-response
- name: UpdateAutomatedDiscoveryConfigurationRequest
  property_count: 1
  slug: amazon-macie-update-automated-discovery-configuration-request
- name: UpdateAutomatedDiscoveryConfigurationResponse
  property_count: 0
  slug: amazon-macie-update-automated-discovery-configuration-response
- name: UpdateClassificationJobRequest
  property_count: 1
  slug: amazon-macie-update-classification-job-request
- name: UpdateClassificationJobResponse
  property_count: 0
  slug: amazon-macie-update-classification-job-response
- name: UpdateClassificationScopeRequest
  property_count: 1
  slug: amazon-macie-update-classification-scope-request
- name: UpdateClassificationScopeResponse
  property_count: 0
  slug: amazon-macie-update-classification-scope-response
- name: UpdateFindingsFilterRequest
  property_count: 6
  slug: amazon-macie-update-findings-filter-request
- name: UpdateFindingsFilterResponse
  property_count: 2
  slug: amazon-macie-update-findings-filter-response
- name: UpdateMacieSessionRequest
  property_count: 2
  slug: amazon-macie-update-macie-session-request
- name: UpdateMacieSessionResponse
  property_count: 0
  slug: amazon-macie-update-macie-session-response
- name: UpdateMemberSessionRequest
  property_count: 1
  slug: amazon-macie-update-member-session-request
- name: UpdateMemberSessionResponse
  property_count: 0
  slug: amazon-macie-update-member-session-response
- name: UpdateOrganizationConfigurationRequest
  property_count: 1
  slug: amazon-macie-update-organization-configuration-request
- name: UpdateOrganizationConfigurationResponse
  property_count: 0
  slug: amazon-macie-update-organization-configuration-response
- name: UpdateResourceProfileDetectionsRequest
  property_count: 1
  slug: amazon-macie-update-resource-profile-detections-request
- name: UpdateResourceProfileDetectionsResponse
  property_count: 0
  slug: amazon-macie-update-resource-profile-detections-response
- name: UpdateResourceProfileRequest
  property_count: 1
  slug: amazon-macie-update-resource-profile-request
- name: UpdateResourceProfileResponse
  property_count: 0
  slug: amazon-macie-update-resource-profile-response
- name: UpdateRevealConfigurationRequest
  property_count: 1
  slug: amazon-macie-update-reveal-configuration-request
- name: UpdateRevealConfigurationResponse
  property_count: 1
  slug: amazon-macie-update-reveal-configuration-response
- name: UpdateSensitivityInspectionTemplateRequest
  property_count: 3
  slug: amazon-macie-update-sensitivity-inspection-template-request
- name: UpdateSensitivityInspectionTemplateResponse
  property_count: 0
  slug: amazon-macie-update-sensitivity-inspection-template-response
- name: UsageByAccount
  property_count: 4
  slug: amazon-macie-usage-by-account
- name: UsageRecord
  property_count: 4
  slug: amazon-macie-usage-record
- name: UsageStatisticsFilterComparator
  property_count: 0
  slug: amazon-macie-usage-statistics-filter-comparator
- name: UsageStatisticsFilterKey
  property_count: 0
  slug: amazon-macie-usage-statistics-filter-key
- name: UsageStatisticsFilter
  property_count: 3
  slug: amazon-macie-usage-statistics-filter
- name: UsageStatisticsSortBy
  property_count: 2
  slug: amazon-macie-usage-statistics-sort-by
- name: UsageStatisticsSortKey
  property_count: 0
  slug: amazon-macie-usage-statistics-sort-key
- name: UsageTotal
  property_count: 3
  slug: amazon-macie-usage-total
- name: UsageType
  property_count: 0
  slug: amazon-macie-usage-type
- name: UserIdentityRoot
  property_count: 3
  slug: amazon-macie-user-identity-root
- name: UserIdentity
  property_count: 7
  slug: amazon-macie-user-identity
- name: UserIdentityType
  property_count: 0
  slug: amazon-macie-user-identity-type
- name: UserPausedDetails
  property_count: 3
  slug: amazon-macie-user-paused-details
- name: WeeklySchedule
  property_count: 1
  slug: amazon-macie-weekly-schedule
json_structures:
- name: Amazon Macie __Boolean Structure
  property_count: 0
  slug: amazon-macie-__boolean-structure
- name: Amazon Macie __Double Structure
  property_count: 0
  slug: amazon-macie-__double-structure
- name: Amazon Macie __Integer Structure
  property_count: 0
  slug: amazon-macie-__integer-structure
- name: Amazon Macie __List Of Admin Account Structure
  property_count: 0
  slug: amazon-macie-__list-of-admin-account-structure
- name: Amazon Macie __List Of Allow List Summary Structure
  property_count: 0
  slug: amazon-macie-__list-of-allow-list-summary-structure
- name: Amazon Macie __List Of Batch Get Custom Data Identifier Summary Structure
  property_count: 0
  slug: amazon-macie-__list-of-batch-get-custom-data-identifier-summary-structure
- name: Amazon Macie __List Of Bucket Metadata Structure
  property_count: 0
  slug: amazon-macie-__list-of-bucket-metadata-structure
- name: Amazon Macie __List Of Classification Scope Summary Structure
  property_count: 0
  slug: amazon-macie-__list-of-classification-scope-summary-structure
- name: Amazon Macie __List Of Criteria For Job Structure
  property_count: 0
  slug: amazon-macie-__list-of-criteria-for-job-structure
- name: Amazon Macie __List Of Custom Data Identifier Summary Structure
  property_count: 0
  slug: amazon-macie-__list-of-custom-data-identifier-summary-structure
- name: Amazon Macie __List Of Detected Data Details Structure
  property_count: 0
  slug: amazon-macie-__list-of-detected-data-details-structure
- name: Amazon Macie __List Of Detection Structure
  property_count: 0
  slug: amazon-macie-__list-of-detection-structure
- name: Amazon Macie __List Of Finding Structure
  property_count: 0
  slug: amazon-macie-__list-of-finding-structure
- name: Amazon Macie __List Of Finding Type Structure
  property_count: 0
  slug: amazon-macie-__list-of-finding-type-structure
- name: Amazon Macie __List Of Findings Filter List Item Structure
  property_count: 0
  slug: amazon-macie-__list-of-findings-filter-list-item-structure
- name: Amazon Macie __List Of Group Count Structure
  property_count: 0
  slug: amazon-macie-__list-of-group-count-structure
- name: Amazon Macie __List Of Invitation Structure
  property_count: 0
  slug: amazon-macie-__list-of-invitation-structure
- name: Amazon Macie __List Of Job Scope Term Structure
  property_count: 0
  slug: amazon-macie-__list-of-job-scope-term-structure
- name: Amazon Macie __List Of Job Summary Structure
  property_count: 0
  slug: amazon-macie-__list-of-job-summary-structure
- name: Amazon Macie __List Of Key Value Pair Structure
  property_count: 0
  slug: amazon-macie-__list-of-key-value-pair-structure
- name: Amazon Macie __List Of List Jobs Filter Term Structure
  property_count: 0
  slug: amazon-macie-__list-of-list-jobs-filter-term-structure
- name: Amazon Macie __List Of Managed Data Identifier Summary Structure
  property_count: 0
  slug: amazon-macie-__list-of-managed-data-identifier-summary-structure
- name: Amazon Macie __List Of Matching Resource Structure
  property_count: 0
  slug: amazon-macie-__list-of-matching-resource-structure
- name: Amazon Macie __List Of Member Structure
  property_count: 0
  slug: amazon-macie-__list-of-member-structure
- name: Amazon Macie __List Of Resource Profile Artifact Structure
  property_count: 0
  slug: amazon-macie-__list-of-resource-profile-artifact-structure
- name: Amazon Macie __List Of S3 Bucket Definition For Job Structure
  property_count: 0
  slug: amazon-macie-__list-of-s3-bucket-definition-for-job-structure
- name: Amazon Macie __List Of S3 Bucket Name Structure
  property_count: 0
  slug: amazon-macie-__list-of-s3-bucket-name-structure
- name: Amazon Macie __List Of Search Resources Criteria Structure
  property_count: 0
  slug: amazon-macie-__list-of-search-resources-criteria-structure
- name: Amazon Macie __List Of Search Resources Tag Criterion Pair Structure
  property_count: 0
  slug: amazon-macie-__list-of-search-resources-tag-criterion-pair-structure
- name: Amazon Macie __List Of Sensitivity Inspection Templates Entry Structure
  property_count: 0
  slug: amazon-macie-__list-of-sensitivity-inspection-templates-entry-structure
- name: Amazon Macie __List Of Suppress Data Identifier Structure
  property_count: 0
  slug: amazon-macie-__list-of-suppress-data-identifier-structure
- name: Amazon Macie __List Of Tag Criterion Pair For Job Structure
  property_count: 0
  slug: amazon-macie-__list-of-tag-criterion-pair-for-job-structure
- name: Amazon Macie __List Of Tag Value Pair Structure
  property_count: 0
  slug: amazon-macie-__list-of-tag-value-pair-structure
- name: Amazon Macie __List Of Unavailability Reason Code Structure
  property_count: 0
  slug: amazon-macie-__list-of-unavailability-reason-code-structure
- name: Amazon Macie __List Of Unprocessed Account Structure
  property_count: 0
  slug: amazon-macie-__list-of-unprocessed-account-structure
- name: Amazon Macie __List Of Usage By Account Structure
  property_count: 0
  slug: amazon-macie-__list-of-usage-by-account-structure
- name: Amazon Macie __List Of Usage Record Structure
  property_count: 0
  slug: amazon-macie-__list-of-usage-record-structure
- name: Amazon Macie __List Of Usage Statistics Filter Structure
  property_count: 0
  slug: amazon-macie-__list-of-usage-statistics-filter-structure
- name: Amazon Macie __List Of Usage Total Structure
  property_count: 0
  slug: amazon-macie-__list-of-usage-total-structure
- name: Amazon Macie __List Of__String Structure
  property_count: 0
  slug: amazon-macie-__list-of__string-structure
- name: Amazon Macie __Long Structure
  property_count: 0
  slug: amazon-macie-__long-structure
- name: Amazon Macie __String Min1 Max1024 Pattern Ss Structure
  property_count: 0
  slug: amazon-macie-__string-min1-max1024-pattern-ss-structure
- name: Amazon Macie __String Min1 Max128 Pattern Structure
  property_count: 0
  slug: amazon-macie-__string-min1-max128-pattern-structure
- name: Amazon Macie __String Min1 Max128 Structure
  property_count: 0
  slug: amazon-macie-__string-min1-max128-structure
- name: Amazon Macie __String Min1 Max2048 Structure
  property_count: 0
  slug: amazon-macie-__string-min1-max2048-structure
- name: Amazon Macie __String Min1 Max512 Pattern Ss Structure
  property_count: 0
  slug: amazon-macie-__string-min1-max512-pattern-ss-structure
- name: Amazon Macie __String Min22 Max22 Pattern Az0922 Structure
  property_count: 0
  slug: amazon-macie-__string-min22-max22-pattern-az0922-structure
- name: Amazon Macie __String Min3 Max255 Pattern A Za Z093255 Structure
  property_count: 0
  slug: amazon-macie-__string-min3-max255-pattern-a-za-z093255-structure
- name: Amazon Macie __String Min71 Max89 Pattern Arn Aws Aws Cn Aws Us Gov Macie2 Az19920 D12 Allow List Az0922 Structure
  property_count: 0
  slug: amazon-macie-__string-min71-max89-pattern-arn-aws-aws-cn-aws-us-gov-macie2-az19920-d12-allow-list-az0922-structure
- name: Amazon Macie __String Structure
  property_count: 0
  slug: amazon-macie-__string-structure
- name: Amazon Macie __Timestamp Iso8601 Structure
  property_count: 0
  slug: amazon-macie-__timestamp-iso8601-structure
- name: Amazon Macie Accept Invitation Request Structure
  property_count: 3
  slug: amazon-macie-accept-invitation-request-structure
- name: Amazon Macie Accept Invitation Response Structure
  property_count: 0
  slug: amazon-macie-accept-invitation-response-structure
- name: Amazon Macie Access Control List Structure
  property_count: 2
  slug: amazon-macie-access-control-list-structure
- name: Amazon Macie Account Detail Structure
  property_count: 2
  slug: amazon-macie-account-detail-structure
- name: Amazon Macie Account Level Permissions Structure
  property_count: 1
  slug: amazon-macie-account-level-permissions-structure
- name: Amazon Macie Admin Account Structure
  property_count: 2
  slug: amazon-macie-admin-account-structure
- name: Amazon Macie Admin Status Structure
  property_count: 0
  slug: amazon-macie-admin-status-structure
- name: Amazon Macie Allow List Criteria Structure
  property_count: 2
  slug: amazon-macie-allow-list-criteria-structure
- name: Amazon Macie Allow List Status Code Structure
  property_count: 0
  slug: amazon-macie-allow-list-status-code-structure
- name: Amazon Macie Allow List Status Structure
  property_count: 2
  slug: amazon-macie-allow-list-status-structure
- name: Amazon Macie Allow List Summary Structure
  property_count: 6
  slug: amazon-macie-allow-list-summary-structure
- name: Amazon Macie Allows Unencrypted Object Uploads Structure
  property_count: 0
  slug: amazon-macie-allows-unencrypted-object-uploads-structure
- name: Amazon Macie Api Call Details Structure
  property_count: 4
  slug: amazon-macie-api-call-details-structure
- name: Amazon Macie Assumed Role Structure
  property_count: 5
  slug: amazon-macie-assumed-role-structure
- name: Amazon Macie Automated Discovery Status Structure
  property_count: 0
  slug: amazon-macie-automated-discovery-status-structure
- name: Amazon Macie Availability Code Structure
  property_count: 0
  slug: amazon-macie-availability-code-structure
- name: Amazon Macie Aws Account Structure
  property_count: 2
  slug: amazon-macie-aws-account-structure
- name: Amazon Macie Aws Service Structure
  property_count: 1
  slug: amazon-macie-aws-service-structure
- name: Amazon Macie Batch Get Custom Data Identifier Summary Structure
  property_count: 6
  slug: amazon-macie-batch-get-custom-data-identifier-summary-structure
- name: Amazon Macie Batch Get Custom Data Identifiers Request Structure
  property_count: 1
  slug: amazon-macie-batch-get-custom-data-identifiers-request-structure
- name: Amazon Macie Batch Get Custom Data Identifiers Response Structure
  property_count: 2
  slug: amazon-macie-batch-get-custom-data-identifiers-response-structure
- name: Amazon Macie Block Public Access Structure
  property_count: 4
  slug: amazon-macie-block-public-access-structure
- name: Amazon Macie Bucket Count By Effective Permission Structure
  property_count: 4
  slug: amazon-macie-bucket-count-by-effective-permission-structure
- name: Amazon Macie Bucket Count By Encryption Type Structure
  property_count: 4
  slug: amazon-macie-bucket-count-by-encryption-type-structure
- name: Amazon Macie Bucket Count By Shared Access Type Structure
  property_count: 4
  slug: amazon-macie-bucket-count-by-shared-access-type-structure
- name: Amazon Macie Bucket Count Policy Allows Unencrypted Object Uploads Structure
  property_count: 3
  slug: amazon-macie-bucket-count-policy-allows-unencrypted-object-uploads-structure
- name: Amazon Macie Bucket Criteria Additional Properties Structure
  property_count: 7
  slug: amazon-macie-bucket-criteria-additional-properties-structure
- name: Amazon Macie Bucket Criteria Structure
  property_count: 0
  slug: amazon-macie-bucket-criteria-structure
- name: Amazon Macie Bucket Level Permissions Structure
  property_count: 3
  slug: amazon-macie-bucket-level-permissions-structure
- name: Amazon Macie Bucket Metadata Error Code Structure
  property_count: 0
  slug: amazon-macie-bucket-metadata-error-code-structure
- name: Amazon Macie Bucket Metadata Structure
  property_count: 26
  slug: amazon-macie-bucket-metadata-structure
- name: Amazon Macie Bucket Permission Configuration Structure
  property_count: 2
  slug: amazon-macie-bucket-permission-configuration-structure
- name: Amazon Macie Bucket Policy Structure
  property_count: 2
  slug: amazon-macie-bucket-policy-structure
- name: Amazon Macie Bucket Public Access Structure
  property_count: 2
  slug: amazon-macie-bucket-public-access-structure
- name: Amazon Macie Bucket Server Side Encryption Structure
  property_count: 2
  slug: amazon-macie-bucket-server-side-encryption-structure
- name: Amazon Macie Bucket Sort Criteria Structure
  property_count: 2
  slug: amazon-macie-bucket-sort-criteria-structure
- name: Amazon Macie Bucket Statistics By Sensitivity Structure
  property_count: 4
  slug: amazon-macie-bucket-statistics-by-sensitivity-structure
- name: Amazon Macie Cell Structure
  property_count: 4
  slug: amazon-macie-cell-structure
- name: Amazon Macie Cells Structure
  property_count: 0
  slug: amazon-macie-cells-structure
- name: Amazon Macie Classification Details Structure
  property_count: 5
  slug: amazon-macie-classification-details-structure
- name: Amazon Macie Classification Export Configuration Structure
  property_count: 1
  slug: amazon-macie-classification-export-configuration-structure
- name: Amazon Macie Classification Result Status Structure
  property_count: 2
  slug: amazon-macie-classification-result-status-structure
- name: Amazon Macie Classification Result Structure
  property_count: 6
  slug: amazon-macie-classification-result-structure
- name: Amazon Macie Classification Scope Id Structure
  property_count: 0
  slug: amazon-macie-classification-scope-id-structure
- name: Amazon Macie Classification Scope Name Structure
  property_count: 0
  slug: amazon-macie-classification-scope-name-structure
- name: Amazon Macie Classification Scope Summary Structure
  property_count: 2
  slug: amazon-macie-classification-scope-summary-structure
- name: Amazon Macie Classification Scope Update Operation Structure
  property_count: 0
  slug: amazon-macie-classification-scope-update-operation-structure
- name: Amazon Macie Create Allow List Request Structure
  property_count: 5
  slug: amazon-macie-create-allow-list-request-structure
- name: Amazon Macie Create Allow List Response Structure
  property_count: 2
  slug: amazon-macie-create-allow-list-response-structure
- name: Amazon Macie Create Classification Job Request Structure
  property_count: 13
  slug: amazon-macie-create-classification-job-request-structure
- name: Amazon Macie Create Classification Job Response Structure
  property_count: 2
  slug: amazon-macie-create-classification-job-response-structure
- name: Amazon Macie Create Custom Data Identifier Request Structure
  property_count: 9
  slug: amazon-macie-create-custom-data-identifier-request-structure
- name: Amazon Macie Create Custom Data Identifier Response Structure
  property_count: 1
  slug: amazon-macie-create-custom-data-identifier-response-structure
- name: Amazon Macie Create Findings Filter Request Structure
  property_count: 7
  slug: amazon-macie-create-findings-filter-request-structure
- name: Amazon Macie Create Findings Filter Response Structure
  property_count: 2
  slug: amazon-macie-create-findings-filter-response-structure
- name: Amazon Macie Create Invitations Request Structure
  property_count: 3
  slug: amazon-macie-create-invitations-request-structure
- name: Amazon Macie Create Invitations Response Structure
  property_count: 1
  slug: amazon-macie-create-invitations-response-structure
- name: Amazon Macie Create Member Request Structure
  property_count: 2
  slug: amazon-macie-create-member-request-structure
- name: Amazon Macie Create Member Response Structure
  property_count: 1
  slug: amazon-macie-create-member-response-structure
- name: Amazon Macie Create Sample Findings Request Structure
  property_count: 1
  slug: amazon-macie-create-sample-findings-request-structure
- name: Amazon Macie Create Sample Findings Response Structure
  property_count: 0
  slug: amazon-macie-create-sample-findings-response-structure
- name: Amazon Macie Criteria Block For Job Structure
  property_count: 1
  slug: amazon-macie-criteria-block-for-job-structure
- name: Amazon Macie Criteria For Job Structure
  property_count: 2
  slug: amazon-macie-criteria-for-job-structure
- name: Amazon Macie Criterion Additional Properties Structure
  property_count: 7
  slug: amazon-macie-criterion-additional-properties-structure
- name: Amazon Macie Criterion Structure
  property_count: 0
  slug: amazon-macie-criterion-structure
- name: Amazon Macie Currency Structure
  property_count: 0
  slug: amazon-macie-currency-structure
- name: Amazon Macie Custom Data Identifier Summary Structure
  property_count: 5
  slug: amazon-macie-custom-data-identifier-summary-structure
- name: Amazon Macie Custom Data Identifiers Structure
  property_count: 2
  slug: amazon-macie-custom-data-identifiers-structure
- name: Amazon Macie Custom Detection Structure
  property_count: 4
  slug: amazon-macie-custom-detection-structure
- name: Amazon Macie Custom Detections Structure
  property_count: 0
  slug: amazon-macie-custom-detections-structure
- name: Amazon Macie Daily Schedule Structure
  property_count: 0
  slug: amazon-macie-daily-schedule-structure
- name: Amazon Macie Data Identifier Severity Structure
  property_count: 0
  slug: amazon-macie-data-identifier-severity-structure
- name: Amazon Macie Data Identifier Type Structure
  property_count: 0
  slug: amazon-macie-data-identifier-type-structure
- name: Amazon Macie Day Of Week Structure
  property_count: 0
  slug: amazon-macie-day-of-week-structure
- name: Amazon Macie Decline Invitations Request Structure
  property_count: 1
  slug: amazon-macie-decline-invitations-request-structure
- name: Amazon Macie Decline Invitations Response Structure
  property_count: 1
  slug: amazon-macie-decline-invitations-response-structure
- name: Amazon Macie Default Detection Structure
  property_count: 3
  slug: amazon-macie-default-detection-structure
- name: Amazon Macie Default Detections Structure
  property_count: 0
  slug: amazon-macie-default-detections-structure
- name: Amazon Macie Delete Allow List Request Structure
  property_count: 0
  slug: amazon-macie-delete-allow-list-request-structure
- name: Amazon Macie Delete Allow List Response Structure
  property_count: 0
  slug: amazon-macie-delete-allow-list-response-structure
- name: Amazon Macie Delete Custom Data Identifier Request Structure
  property_count: 0
  slug: amazon-macie-delete-custom-data-identifier-request-structure
- name: Amazon Macie Delete Custom Data Identifier Response Structure
  property_count: 0
  slug: amazon-macie-delete-custom-data-identifier-response-structure
- name: Amazon Macie Delete Findings Filter Request Structure
  property_count: 0
  slug: amazon-macie-delete-findings-filter-request-structure
- name: Amazon Macie Delete Findings Filter Response Structure
  property_count: 0
  slug: amazon-macie-delete-findings-filter-response-structure
- name: Amazon Macie Delete Invitations Request Structure
  property_count: 1
  slug: amazon-macie-delete-invitations-request-structure
- name: Amazon Macie Delete Invitations Response Structure
  property_count: 1
  slug: amazon-macie-delete-invitations-response-structure
- name: Amazon Macie Delete Member Request Structure
  property_count: 0
  slug: amazon-macie-delete-member-request-structure
- name: Amazon Macie Delete Member Response Structure
  property_count: 0
  slug: amazon-macie-delete-member-response-structure
- name: Amazon Macie Describe Buckets Request Structure
  property_count: 4
  slug: amazon-macie-describe-buckets-request-structure
- name: Amazon Macie Describe Buckets Response Structure
  property_count: 2
  slug: amazon-macie-describe-buckets-response-structure
- name: Amazon Macie Describe Classification Job Request Structure
  property_count: 0
  slug: amazon-macie-describe-classification-job-request-structure
- name: Amazon Macie Describe Classification Job Response Structure
  property_count: 21
  slug: amazon-macie-describe-classification-job-response-structure
- name: Amazon Macie Describe Organization Configuration Request Structure
  property_count: 0
  slug: amazon-macie-describe-organization-configuration-request-structure
- name: Amazon Macie Describe Organization Configuration Response Structure
  property_count: 2
  slug: amazon-macie-describe-organization-configuration-response-structure
- name: Amazon Macie Detected Data Details Structure
  property_count: 1
  slug: amazon-macie-detected-data-details-structure
- name: Amazon Macie Detection Structure
  property_count: 6
  slug: amazon-macie-detection-structure
- name: Amazon Macie Disable Macie Request Structure
  property_count: 0
  slug: amazon-macie-disable-macie-request-structure
- name: Amazon Macie Disable Macie Response Structure
  property_count: 0
  slug: amazon-macie-disable-macie-response-structure
- name: Amazon Macie Disable Organization Admin Account Request Structure
  property_count: 0
  slug: amazon-macie-disable-organization-admin-account-request-structure
- name: Amazon Macie Disable Organization Admin Account Response Structure
  property_count: 0
  slug: amazon-macie-disable-organization-admin-account-response-structure
- name: Amazon Macie Disassociate From Administrator Account Request Structure
  property_count: 0
  slug: amazon-macie-disassociate-from-administrator-account-request-structure
- name: Amazon Macie Disassociate From Administrator Account Response Structure
  property_count: 0
  slug: amazon-macie-disassociate-from-administrator-account-response-structure
- name: Amazon Macie Disassociate From Master Account Request Structure
  property_count: 0
  slug: amazon-macie-disassociate-from-master-account-request-structure
- name: Amazon Macie Disassociate From Master Account Response Structure
  property_count: 0
  slug: amazon-macie-disassociate-from-master-account-response-structure
- name: Amazon Macie Disassociate Member Request Structure
  property_count: 0
  slug: amazon-macie-disassociate-member-request-structure
- name: Amazon Macie Disassociate Member Response Structure
  property_count: 0
  slug: amazon-macie-disassociate-member-response-structure
- name: Amazon Macie Domain Details Structure
  property_count: 1
  slug: amazon-macie-domain-details-structure
- name: Amazon Macie Effective Permission Structure
  property_count: 0
  slug: amazon-macie-effective-permission-structure
- name: Amazon Macie Enable Macie Request Structure
  property_count: 3
  slug: amazon-macie-enable-macie-request-structure
- name: Amazon Macie Enable Macie Response Structure
  property_count: 0
  slug: amazon-macie-enable-macie-response-structure
- name: Amazon Macie Enable Organization Admin Account Request Structure
  property_count: 2
  slug: amazon-macie-enable-organization-admin-account-request-structure
- name: Amazon Macie Enable Organization Admin Account Response Structure
  property_count: 0
  slug: amazon-macie-enable-organization-admin-account-response-structure
- name: Amazon Macie Encryption Type Structure
  property_count: 0
  slug: amazon-macie-encryption-type-structure
- name: Amazon Macie Error Code Structure
  property_count: 0
  slug: amazon-macie-error-code-structure
- name: Amazon Macie Federated User Structure
  property_count: 5
  slug: amazon-macie-federated-user-structure
- name: Amazon Macie Finding Action Structure
  property_count: 2
  slug: amazon-macie-finding-action-structure
- name: Amazon Macie Finding Action Type Structure
  property_count: 0
  slug: amazon-macie-finding-action-type-structure
- name: Amazon Macie Finding Actor Structure
  property_count: 3
  slug: amazon-macie-finding-actor-structure
- name: Amazon Macie Finding Category Structure
  property_count: 0
  slug: amazon-macie-finding-category-structure
- name: Amazon Macie Finding Criteria Structure
  property_count: 1
  slug: amazon-macie-finding-criteria-structure
- name: Amazon Macie Finding Publishing Frequency Structure
  property_count: 0
  slug: amazon-macie-finding-publishing-frequency-structure
- name: Amazon Macie Finding Statistics Sort Attribute Name Structure
  property_count: 0
  slug: amazon-macie-finding-statistics-sort-attribute-name-structure
- name: Amazon Macie Finding Statistics Sort Criteria Structure
  property_count: 2
  slug: amazon-macie-finding-statistics-sort-criteria-structure
- name: Amazon Macie Finding Structure
  property_count: 18
  slug: amazon-macie-finding-structure
- name: Amazon Macie Finding Type Structure
  property_count: 0
  slug: amazon-macie-finding-type-structure
- name: Amazon Macie Findings Filter Action Structure
  property_count: 0
  slug: amazon-macie-findings-filter-action-structure
- name: Amazon Macie Findings Filter List Item Structure
  property_count: 5
  slug: amazon-macie-findings-filter-list-item-structure
- name: Amazon Macie Get Administrator Account Request Structure
  property_count: 0
  slug: amazon-macie-get-administrator-account-request-structure
- name: Amazon Macie Get Administrator Account Response Structure
  property_count: 1
  slug: amazon-macie-get-administrator-account-response-structure
- name: Amazon Macie Get Allow List Request Structure
  property_count: 0
  slug: amazon-macie-get-allow-list-request-structure
- name: Amazon Macie Get Allow List Response Structure
  property_count: 9
  slug: amazon-macie-get-allow-list-response-structure
- name: Amazon Macie Get Automated Discovery Configuration Request Structure
  property_count: 0
  slug: amazon-macie-get-automated-discovery-configuration-request-structure
- name: Amazon Macie Get Automated Discovery Configuration Response Structure
  property_count: 6
  slug: amazon-macie-get-automated-discovery-configuration-response-structure
- name: Amazon Macie Get Bucket Statistics Request Structure
  property_count: 1
  slug: amazon-macie-get-bucket-statistics-request-structure
- name: Amazon Macie Get Bucket Statistics Response Structure
  property_count: 14
  slug: amazon-macie-get-bucket-statistics-response-structure
- name: Amazon Macie Get Classification Export Configuration Request Structure
  property_count: 0
  slug: amazon-macie-get-classification-export-configuration-request-structure
- name: Amazon Macie Get Classification Export Configuration Response Structure
  property_count: 1
  slug: amazon-macie-get-classification-export-configuration-response-structure
- name: Amazon Macie Get Classification Scope Request Structure
  property_count: 0
  slug: amazon-macie-get-classification-scope-request-structure
- name: Amazon Macie Get Classification Scope Response Structure
  property_count: 3
  slug: amazon-macie-get-classification-scope-response-structure
- name: Amazon Macie Get Custom Data Identifier Request Structure
  property_count: 0
  slug: amazon-macie-get-custom-data-identifier-request-structure
- name: Amazon Macie Get Custom Data Identifier Response Structure
  property_count: 12
  slug: amazon-macie-get-custom-data-identifier-response-structure
- name: Amazon Macie Get Finding Statistics Request Structure
  property_count: 4
  slug: amazon-macie-get-finding-statistics-request-structure
- name: Amazon Macie Get Finding Statistics Response Structure
  property_count: 1
  slug: amazon-macie-get-finding-statistics-response-structure
- name: Amazon Macie Get Findings Filter Request Structure
  property_count: 0
  slug: amazon-macie-get-findings-filter-request-structure
- name: Amazon Macie Get Findings Filter Response Structure
  property_count: 8
  slug: amazon-macie-get-findings-filter-response-structure
- name: Amazon Macie Get Findings Publication Configuration Request Structure
  property_count: 0
  slug: amazon-macie-get-findings-publication-configuration-request-structure
- name: Amazon Macie Get Findings Publication Configuration Response Structure
  property_count: 1
  slug: amazon-macie-get-findings-publication-configuration-response-structure
- name: Amazon Macie Get Findings Request Structure
  property_count: 2
  slug: amazon-macie-get-findings-request-structure
- name: Amazon Macie Get Findings Response Structure
  property_count: 1
  slug: amazon-macie-get-findings-response-structure
- name: Amazon Macie Get Invitations Count Request Structure
  property_count: 0
  slug: amazon-macie-get-invitations-count-request-structure
- name: Amazon Macie Get Invitations Count Response Structure
  property_count: 1
  slug: amazon-macie-get-invitations-count-response-structure
- name: Amazon Macie Get Macie Session Request Structure
  property_count: 0
  slug: amazon-macie-get-macie-session-request-structure
- name: Amazon Macie Get Macie Session Response Structure
  property_count: 5
  slug: amazon-macie-get-macie-session-response-structure
- name: Amazon Macie Get Master Account Request Structure
  property_count: 0
  slug: amazon-macie-get-master-account-request-structure
- name: Amazon Macie Get Master Account Response Structure
  property_count: 1
  slug: amazon-macie-get-master-account-response-structure
- name: Amazon Macie Get Member Request Structure
  property_count: 0
  slug: amazon-macie-get-member-request-structure
- name: Amazon Macie Get Member Response Structure
  property_count: 9
  slug: amazon-macie-get-member-response-structure
- name: Amazon Macie Get Resource Profile Request Structure
  property_count: 0
  slug: amazon-macie-get-resource-profile-request-structure
- name: Amazon Macie Get Resource Profile Response Structure
  property_count: 4
  slug: amazon-macie-get-resource-profile-response-structure
- name: Amazon Macie Get Reveal Configuration Request Structure
  property_count: 0
  slug: amazon-macie-get-reveal-configuration-request-structure
- name: Amazon Macie Get Reveal Configuration Response Structure
  property_count: 1
  slug: amazon-macie-get-reveal-configuration-response-structure
- name: Amazon Macie Get Sensitive Data Occurrences Availability Request Structure
  property_count: 0
  slug: amazon-macie-get-sensitive-data-occurrences-availability-request-structure
- name: Amazon Macie Get Sensitive Data Occurrences Availability Response Structure
  property_count: 2
  slug: amazon-macie-get-sensitive-data-occurrences-availability-response-structure
- name: Amazon Macie Get Sensitive Data Occurrences Request Structure
  property_count: 0
  slug: amazon-macie-get-sensitive-data-occurrences-request-structure
- name: Amazon Macie Get Sensitive Data Occurrences Response Structure
  property_count: 3
  slug: amazon-macie-get-sensitive-data-occurrences-response-structure
- name: Amazon Macie Get Sensitivity Inspection Template Request Structure
  property_count: 0
  slug: amazon-macie-get-sensitivity-inspection-template-request-structure
- name: Amazon Macie Get Sensitivity Inspection Template Response Structure
  property_count: 5
  slug: amazon-macie-get-sensitivity-inspection-template-response-structure
- name: Amazon Macie Get Usage Statistics Request Structure
  property_count: 5
  slug: amazon-macie-get-usage-statistics-request-structure
- name: Amazon Macie Get Usage Statistics Response Structure
  property_count: 3
  slug: amazon-macie-get-usage-statistics-response-structure
- name: Amazon Macie Get Usage Totals Request Structure
  property_count: 0
  slug: amazon-macie-get-usage-totals-request-structure
- name: Amazon Macie Get Usage Totals Response Structure
  property_count: 2
  slug: amazon-macie-get-usage-totals-response-structure
- name: Amazon Macie Group By Structure
  property_count: 0
  slug: amazon-macie-group-by-structure
- name: Amazon Macie Group Count Structure
  property_count: 2
  slug: amazon-macie-group-count-structure
- name: Amazon Macie Iam User Structure
  property_count: 4
  slug: amazon-macie-iam-user-structure
- name: Amazon Macie Invitation Structure
  property_count: 4
  slug: amazon-macie-invitation-structure
- name: Amazon Macie Ip Address Details Structure
  property_count: 5
  slug: amazon-macie-ip-address-details-structure
- name: Amazon Macie Ip City Structure
  property_count: 1
  slug: amazon-macie-ip-city-structure
- name: Amazon Macie Ip Country Structure
  property_count: 2
  slug: amazon-macie-ip-country-structure
- name: Amazon Macie Ip Geo Location Structure
  property_count: 2
  slug: amazon-macie-ip-geo-location-structure
- name: Amazon Macie Ip Owner Structure
  property_count: 4
  slug: amazon-macie-ip-owner-structure
- name: Amazon Macie Is Defined In Job Structure
  property_count: 0
  slug: amazon-macie-is-defined-in-job-structure
- name: Amazon Macie Is Monitored By Job Structure
  property_count: 0
  slug: amazon-macie-is-monitored-by-job-structure
- name: Amazon Macie Job Comparator Structure
  property_count: 0
  slug: amazon-macie-job-comparator-structure
- name: Amazon Macie Job Details Structure
  property_count: 4
  slug: amazon-macie-job-details-structure
- name: Amazon Macie Job Schedule Frequency Structure
  property_count: 3
  slug: amazon-macie-job-schedule-frequency-structure
- name: Amazon Macie Job Scope Term Structure
  property_count: 2
  slug: amazon-macie-job-scope-term-structure
- name: Amazon Macie Job Scoping Block Structure
  property_count: 1
  slug: amazon-macie-job-scoping-block-structure
- name: Amazon Macie Job Status Structure
  property_count: 0
  slug: amazon-macie-job-status-structure
- name: Amazon Macie Job Summary Structure
  property_count: 9
  slug: amazon-macie-job-summary-structure
- name: Amazon Macie Job Type Structure
  property_count: 0
  slug: amazon-macie-job-type-structure
- name: Amazon Macie Key Value Pair List Structure
  property_count: 0
  slug: amazon-macie-key-value-pair-list-structure
- name: Amazon Macie Key Value Pair Structure
  property_count: 2
  slug: amazon-macie-key-value-pair-structure
- name: Amazon Macie Last Run Error Status Code Structure
  property_count: 0
  slug: amazon-macie-last-run-error-status-code-structure
- name: Amazon Macie Last Run Error Status Structure
  property_count: 1
  slug: amazon-macie-last-run-error-status-structure
- name: Amazon Macie List Allow Lists Request Structure
  property_count: 0
  slug: amazon-macie-list-allow-lists-request-structure
- name: Amazon Macie List Allow Lists Response Structure
  property_count: 2
  slug: amazon-macie-list-allow-lists-response-structure
- name: Amazon Macie List Classification Jobs Request Structure
  property_count: 4
  slug: amazon-macie-list-classification-jobs-request-structure
- name: Amazon Macie List Classification Jobs Response Structure
  property_count: 2
  slug: amazon-macie-list-classification-jobs-response-structure
- name: Amazon Macie List Classification Scopes Request Structure
  property_count: 0
  slug: amazon-macie-list-classification-scopes-request-structure
- name: Amazon Macie List Classification Scopes Response Structure
  property_count: 2
  slug: amazon-macie-list-classification-scopes-response-structure
- name: Amazon Macie List Custom Data Identifiers Request Structure
  property_count: 2
  slug: amazon-macie-list-custom-data-identifiers-request-structure
- name: Amazon Macie List Custom Data Identifiers Response Structure
  property_count: 2
  slug: amazon-macie-list-custom-data-identifiers-response-structure
- name: Amazon Macie List Findings Filters Request Structure
  property_count: 0
  slug: amazon-macie-list-findings-filters-request-structure
- name: Amazon Macie List Findings Filters Response Structure
  property_count: 2
  slug: amazon-macie-list-findings-filters-response-structure
- name: Amazon Macie List Findings Request Structure
  property_count: 4
  slug: amazon-macie-list-findings-request-structure
- name: Amazon Macie List Findings Response Structure
  property_count: 2
  slug: amazon-macie-list-findings-response-structure
- name: Amazon Macie List Invitations Request Structure
  property_count: 0
  slug: amazon-macie-list-invitations-request-structure
- name: Amazon Macie List Invitations Response Structure
  property_count: 2
  slug: amazon-macie-list-invitations-response-structure
- name: Amazon Macie List Jobs Filter Criteria Structure
  property_count: 2
  slug: amazon-macie-list-jobs-filter-criteria-structure
- name: Amazon Macie List Jobs Filter Key Structure
  property_count: 0
  slug: amazon-macie-list-jobs-filter-key-structure
- name: Amazon Macie List Jobs Filter Term Structure
  property_count: 3
  slug: amazon-macie-list-jobs-filter-term-structure
- name: Amazon Macie List Jobs Sort Attribute Name Structure
  property_count: 0
  slug: amazon-macie-list-jobs-sort-attribute-name-structure
- name: Amazon Macie List Jobs Sort Criteria Structure
  property_count: 2
  slug: amazon-macie-list-jobs-sort-criteria-structure
- name: Amazon Macie List Managed Data Identifiers Request Structure
  property_count: 1
  slug: amazon-macie-list-managed-data-identifiers-request-structure
- name: Amazon Macie List Managed Data Identifiers Response Structure
  property_count: 2
  slug: amazon-macie-list-managed-data-identifiers-response-structure
- name: Amazon Macie List Members Request Structure
  property_count: 0
  slug: amazon-macie-list-members-request-structure
- name: Amazon Macie List Members Response Structure
  property_count: 2
  slug: amazon-macie-list-members-response-structure
- name: Amazon Macie List Organization Admin Accounts Request Structure
  property_count: 0
  slug: amazon-macie-list-organization-admin-accounts-request-structure
- name: Amazon Macie List Organization Admin Accounts Response Structure
  property_count: 2
  slug: amazon-macie-list-organization-admin-accounts-response-structure
- name: Amazon Macie List Resource Profile Artifacts Request Structure
  property_count: 0
  slug: amazon-macie-list-resource-profile-artifacts-request-structure
- name: Amazon Macie List Resource Profile Artifacts Response Structure
  property_count: 2
  slug: amazon-macie-list-resource-profile-artifacts-response-structure
- name: Amazon Macie List Resource Profile Detections Request Structure
  property_count: 0
  slug: amazon-macie-list-resource-profile-detections-request-structure
- name: Amazon Macie List Resource Profile Detections Response Structure
  property_count: 2
  slug: amazon-macie-list-resource-profile-detections-response-structure
- name: Amazon Macie List Sensitivity Inspection Templates Request Structure
  property_count: 0
  slug: amazon-macie-list-sensitivity-inspection-templates-request-structure
- name: Amazon Macie List Sensitivity Inspection Templates Response Structure
  property_count: 2
  slug: amazon-macie-list-sensitivity-inspection-templates-response-structure
- name: Amazon Macie List Tags For Resource Request Structure
  property_count: 0
  slug: amazon-macie-list-tags-for-resource-request-structure
- name: Amazon Macie List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-macie-list-tags-for-resource-response-structure
- name: Amazon Macie Macie Status Structure
  property_count: 0
  slug: amazon-macie-macie-status-structure
- name: Amazon Macie Managed Data Identifier Selector Structure
  property_count: 0
  slug: amazon-macie-managed-data-identifier-selector-structure
- name: Amazon Macie Managed Data Identifier Summary Structure
  property_count: 2
  slug: amazon-macie-managed-data-identifier-summary-structure
- name: Amazon Macie Matching Bucket Structure
  property_count: 15
  slug: amazon-macie-matching-bucket-structure
- name: Amazon Macie Matching Resource Structure
  property_count: 1
  slug: amazon-macie-matching-resource-structure
- name: Amazon Macie Max Results Structure
  property_count: 0
  slug: amazon-macie-max-results-structure
- name: Amazon Macie Member Structure
  property_count: 9
  slug: amazon-macie-member-structure
- name: Amazon Macie Monthly Schedule Structure
  property_count: 1
  slug: amazon-macie-monthly-schedule-structure
- name: Amazon Macie Next Token Structure
  property_count: 0
  slug: amazon-macie-next-token-structure
- name: Amazon Macie Object Count By Encryption Type Structure
  property_count: 5
  slug: amazon-macie-object-count-by-encryption-type-structure
- name: Amazon Macie Object Level Statistics Structure
  property_count: 3
  slug: amazon-macie-object-level-statistics-structure
- name: Amazon Macie Occurrences Structure
  property_count: 5
  slug: amazon-macie-occurrences-structure
- name: Amazon Macie Order By Structure
  property_count: 0
  slug: amazon-macie-order-by-structure
- name: Amazon Macie Origin Type Structure
  property_count: 0
  slug: amazon-macie-origin-type-structure
- name: Amazon Macie Page Structure
  property_count: 3
  slug: amazon-macie-page-structure
- name: Amazon Macie Pages Structure
  property_count: 0
  slug: amazon-macie-pages-structure
- name: Amazon Macie Policy Details Structure
  property_count: 2
  slug: amazon-macie-policy-details-structure
- name: Amazon Macie Put Classification Export Configuration Request Structure
  property_count: 1
  slug: amazon-macie-put-classification-export-configuration-request-structure
- name: Amazon Macie Put Classification Export Configuration Response Structure
  property_count: 1
  slug: amazon-macie-put-classification-export-configuration-response-structure
- name: Amazon Macie Put Findings Publication Configuration Request Structure
  property_count: 2
  slug: amazon-macie-put-findings-publication-configuration-request-structure
- name: Amazon Macie Put Findings Publication Configuration Response Structure
  property_count: 0
  slug: amazon-macie-put-findings-publication-configuration-response-structure
- name: Amazon Macie Range Structure
  property_count: 3
  slug: amazon-macie-range-structure
- name: Amazon Macie Ranges Structure
  property_count: 0
  slug: amazon-macie-ranges-structure
- name: Amazon Macie Record Structure
  property_count: 2
  slug: amazon-macie-record-structure
- name: Amazon Macie Records Structure
  property_count: 0
  slug: amazon-macie-records-structure
- name: Amazon Macie Relationship Status Structure
  property_count: 0
  slug: amazon-macie-relationship-status-structure
- name: Amazon Macie Replication Details Structure
  property_count: 3
  slug: amazon-macie-replication-details-structure
- name: Amazon Macie Resource Profile Artifact Structure
  property_count: 3
  slug: amazon-macie-resource-profile-artifact-structure
- name: Amazon Macie Resource Statistics Structure
  property_count: 9
  slug: amazon-macie-resource-statistics-structure
- name: Amazon Macie Resources Affected Structure
  property_count: 2
  slug: amazon-macie-resources-affected-structure
- name: Amazon Macie Reveal Configuration Structure
  property_count: 2
  slug: amazon-macie-reveal-configuration-structure
- name: Amazon Macie Reveal Request Status Structure
  property_count: 0
  slug: amazon-macie-reveal-request-status-structure
- name: Amazon Macie Reveal Status Structure
  property_count: 0
  slug: amazon-macie-reveal-status-structure
- name: Amazon Macie S3 Bucket Criteria For Job Structure
  property_count: 2
  slug: amazon-macie-s3-bucket-criteria-for-job-structure
- name: Amazon Macie S3 Bucket Definition For Job Structure
  property_count: 2
  slug: amazon-macie-s3-bucket-definition-for-job-structure
- name: Amazon Macie S3 Bucket Name Structure
  property_count: 0
  slug: amazon-macie-s3-bucket-name-structure
- name: Amazon Macie S3 Bucket Owner Structure
  property_count: 2
  slug: amazon-macie-s3-bucket-owner-structure
- name: Amazon Macie S3 Bucket Structure
  property_count: 8
  slug: amazon-macie-s3-bucket-structure
- name: Amazon Macie S3 Classification Scope Exclusion Structure
  property_count: 1
  slug: amazon-macie-s3-classification-scope-exclusion-structure
- name: Amazon Macie S3 Classification Scope Exclusion Update Structure
  property_count: 2
  slug: amazon-macie-s3-classification-scope-exclusion-update-structure
- name: Amazon Macie S3 Classification Scope Structure
  property_count: 1
  slug: amazon-macie-s3-classification-scope-structure
- name: Amazon Macie S3 Classification Scope Update Structure
  property_count: 1
  slug: amazon-macie-s3-classification-scope-update-structure
- name: Amazon Macie S3 Destination Structure
  property_count: 3
  slug: amazon-macie-s3-destination-structure
- name: Amazon Macie S3 Job Definition Structure
  property_count: 3
  slug: amazon-macie-s3-job-definition-structure
- name: Amazon Macie S3 Object Structure
  property_count: 12
  slug: amazon-macie-s3-object-structure
- name: Amazon Macie S3 Words List Structure
  property_count: 2
  slug: amazon-macie-s3-words-list-structure
- name: Amazon Macie Scope Filter Key Structure
  property_count: 0
  slug: amazon-macie-scope-filter-key-structure
- name: Amazon Macie Scoping Structure
  property_count: 2
  slug: amazon-macie-scoping-structure
- name: Amazon Macie Search Resources Bucket Criteria Structure
  property_count: 2
  slug: amazon-macie-search-resources-bucket-criteria-structure
- name: Amazon Macie Search Resources Comparator Structure
  property_count: 0
  slug: amazon-macie-search-resources-comparator-structure
- name: Amazon Macie Search Resources Criteria Block Structure
  property_count: 1
  slug: amazon-macie-search-resources-criteria-block-structure
- name: Amazon Macie Search Resources Criteria Structure
  property_count: 2
  slug: amazon-macie-search-resources-criteria-structure
- name: Amazon Macie Search Resources Request Structure
  property_count: 4
  slug: amazon-macie-search-resources-request-structure
- name: Amazon Macie Search Resources Response Structure
  property_count: 2
  slug: amazon-macie-search-resources-response-structure
- name: Amazon Macie Search Resources Simple Criterion Key Structure
  property_count: 0
  slug: amazon-macie-search-resources-simple-criterion-key-structure
- name: Amazon Macie Search Resources Simple Criterion Structure
  property_count: 3
  slug: amazon-macie-search-resources-simple-criterion-structure
- name: Amazon Macie Search Resources Sort Attribute Name Structure
  property_count: 0
  slug: amazon-macie-search-resources-sort-attribute-name-structure
- name: Amazon Macie Search Resources Sort Criteria Structure
  property_count: 2
  slug: amazon-macie-search-resources-sort-criteria-structure
- name: Amazon Macie Search Resources Tag Criterion Pair Structure
  property_count: 2
  slug: amazon-macie-search-resources-tag-criterion-pair-structure
- name: Amazon Macie Search Resources Tag Criterion Structure
  property_count: 2
  slug: amazon-macie-search-resources-tag-criterion-structure
- name: Amazon Macie Security Hub Configuration Structure
  property_count: 2
  slug: amazon-macie-security-hub-configuration-structure
- name: Amazon Macie Sensitive Data Item Category Structure
  property_count: 0
  slug: amazon-macie-sensitive-data-item-category-structure
- name: Amazon Macie Sensitive Data Item Structure
  property_count: 3
  slug: amazon-macie-sensitive-data-item-structure
- name: Amazon Macie Sensitive Data Occurrences Structure
  property_count: 0
  slug: amazon-macie-sensitive-data-occurrences-structure
- name: Amazon Macie Sensitive Data Structure
  property_count: 0
  slug: amazon-macie-sensitive-data-structure
- name: Amazon Macie Sensitivity Aggregations Structure
  property_count: 4
  slug: amazon-macie-sensitivity-aggregations-structure
- name: Amazon Macie Sensitivity Inspection Template Excludes Structure
  property_count: 1
  slug: amazon-macie-sensitivity-inspection-template-excludes-structure
- name: Amazon Macie Sensitivity Inspection Template Id Structure
  property_count: 0
  slug: amazon-macie-sensitivity-inspection-template-id-structure
- name: Amazon Macie Sensitivity Inspection Template Includes Structure
  property_count: 3
  slug: amazon-macie-sensitivity-inspection-template-includes-structure
- name: Amazon Macie Sensitivity Inspection Templates Entry Structure
  property_count: 2
  slug: amazon-macie-sensitivity-inspection-templates-entry-structure
- name: Amazon Macie Server Side Encryption Structure
  property_count: 2
  slug: amazon-macie-server-side-encryption-structure
- name: Amazon Macie Service Limit Structure
  property_count: 3
  slug: amazon-macie-service-limit-structure
- name: Amazon Macie Session Context Attributes Structure
  property_count: 2
  slug: amazon-macie-session-context-attributes-structure
- name: Amazon Macie Session Context Structure
  property_count: 2
  slug: amazon-macie-session-context-structure
- name: Amazon Macie Session Issuer Structure
  property_count: 5
  slug: amazon-macie-session-issuer-structure
- name: Amazon Macie Severity Description Structure
  property_count: 0
  slug: amazon-macie-severity-description-structure
- name: Amazon Macie Severity Level List Structure
  property_count: 0
  slug: amazon-macie-severity-level-list-structure
- name: Amazon Macie Severity Level Structure
  property_count: 2
  slug: amazon-macie-severity-level-structure
- name: Amazon Macie Severity Structure
  property_count: 2
  slug: amazon-macie-severity-structure
- name: Amazon Macie Shared Access Structure
  property_count: 0
  slug: amazon-macie-shared-access-structure
- name: Amazon Macie Simple Criterion For Job Structure
  property_count: 3
  slug: amazon-macie-simple-criterion-for-job-structure
- name: Amazon Macie Simple Criterion Key For Job Structure
  property_count: 0
  slug: amazon-macie-simple-criterion-key-for-job-structure
- name: Amazon Macie Simple Scope Term Structure
  property_count: 3
  slug: amazon-macie-simple-scope-term-structure
- name: Amazon Macie Sort Criteria Structure
  property_count: 2
  slug: amazon-macie-sort-criteria-structure
- name: Amazon Macie Statistics Structure
  property_count: 2
  slug: amazon-macie-statistics-structure
- name: Amazon Macie Storage Class Structure
  property_count: 0
  slug: amazon-macie-storage-class-structure
- name: Amazon Macie Suppress Data Identifier Structure
  property_count: 2
  slug: amazon-macie-suppress-data-identifier-structure
- name: Amazon Macie Tag Criterion For Job Structure
  property_count: 2
  slug: amazon-macie-tag-criterion-for-job-structure
- name: Amazon Macie Tag Criterion Pair For Job Structure
  property_count: 2
  slug: amazon-macie-tag-criterion-pair-for-job-structure
- name: Amazon Macie Tag Map Structure
  property_count: 0
  slug: amazon-macie-tag-map-structure
- name: Amazon Macie Tag Resource Request Structure
  property_count: 1
  slug: amazon-macie-tag-resource-request-structure
- name: Amazon Macie Tag Resource Response Structure
  property_count: 0
  slug: amazon-macie-tag-resource-response-structure
- name: Amazon Macie Tag Scope Term Structure
  property_count: 4
  slug: amazon-macie-tag-scope-term-structure
- name: Amazon Macie Tag Target Structure
  property_count: 0
  slug: amazon-macie-tag-target-structure
- name: Amazon Macie Tag Value Pair Structure
  property_count: 2
  slug: amazon-macie-tag-value-pair-structure
- name: Amazon Macie Test Custom Data Identifier Request Structure
  property_count: 5
  slug: amazon-macie-test-custom-data-identifier-request-structure
- name: Amazon Macie Test Custom Data Identifier Response Structure
  property_count: 1
  slug: amazon-macie-test-custom-data-identifier-response-structure
- name: Amazon Macie Time Range Structure
  property_count: 0
  slug: amazon-macie-time-range-structure
- name: Amazon Macie Timestamp Structure
  property_count: 0
  slug: amazon-macie-timestamp-structure
- name: Amazon Macie Type Structure
  property_count: 0
  slug: amazon-macie-type-structure
- name: Amazon Macie Unavailability Reason Code Structure
  property_count: 0
  slug: amazon-macie-unavailability-reason-code-structure
- name: Amazon Macie Unit Structure
  property_count: 0
  slug: amazon-macie-unit-structure
- name: Amazon Macie Unprocessable Entity Exception Structure
  property_count: 0
  slug: amazon-macie-unprocessable-entity-exception-structure
- name: Amazon Macie Unprocessed Account Structure
  property_count: 3
  slug: amazon-macie-unprocessed-account-structure
- name: Amazon Macie Untag Resource Request Structure
  property_count: 0
  slug: amazon-macie-untag-resource-request-structure
- name: Amazon Macie Untag Resource Response Structure
  property_count: 0
  slug: amazon-macie-untag-resource-response-structure
- name: Amazon Macie Update Allow List Request Structure
  property_count: 3
  slug: amazon-macie-update-allow-list-request-structure
- name: Amazon Macie Update Allow List Response Structure
  property_count: 2
  slug: amazon-macie-update-allow-list-response-structure
- name: Amazon Macie Update Automated Discovery Configuration Request Structure
  property_count: 1
  slug: amazon-macie-update-automated-discovery-configuration-request-structure
- name: Amazon Macie Update Automated Discovery Configuration Response Structure
  property_count: 0
  slug: amazon-macie-update-automated-discovery-configuration-response-structure
- name: Amazon Macie Update Classification Job Request Structure
  property_count: 1
  slug: amazon-macie-update-classification-job-request-structure
- name: Amazon Macie Update Classification Job Response Structure
  property_count: 0
  slug: amazon-macie-update-classification-job-response-structure
- name: Amazon Macie Update Classification Scope Request Structure
  property_count: 1
  slug: amazon-macie-update-classification-scope-request-structure
- name: Amazon Macie Update Classification Scope Response Structure
  property_count: 0
  slug: amazon-macie-update-classification-scope-response-structure
- name: Amazon Macie Update Findings Filter Request Structure
  property_count: 6
  slug: amazon-macie-update-findings-filter-request-structure
- name: Amazon Macie Update Findings Filter Response Structure
  property_count: 2
  slug: amazon-macie-update-findings-filter-response-structure
- name: Amazon Macie Update Macie Session Request Structure
  property_count: 2
  slug: amazon-macie-update-macie-session-request-structure
- name: Amazon Macie Update Macie Session Response Structure
  property_count: 0
  slug: amazon-macie-update-macie-session-response-structure
- name: Amazon Macie Update Member Session Request Structure
  property_count: 1
  slug: amazon-macie-update-member-session-request-structure
- name: Amazon Macie Update Member Session Response Structure
  property_count: 0
  slug: amazon-macie-update-member-session-response-structure
- name: Amazon Macie Update Organization Configuration Request Structure
  property_count: 1
  slug: amazon-macie-update-organization-configuration-request-structure
- name: Amazon Macie Update Organization Configuration Response Structure
  property_count: 0
  slug: amazon-macie-update-organization-configuration-response-structure
- name: Amazon Macie Update Resource Profile Detections Request Structure
  property_count: 1
  slug: amazon-macie-update-resource-profile-detections-request-structure
- name: Amazon Macie Update Resource Profile Detections Response Structure
  property_count: 0
  slug: amazon-macie-update-resource-profile-detections-response-structure
- name: Amazon Macie Update Resource Profile Request Structure
  property_count: 1
  slug: amazon-macie-update-resource-profile-request-structure
- name: Amazon Macie Update Resource Profile Response Structure
  property_count: 0
  slug: amazon-macie-update-resource-profile-response-structure
- name: Amazon Macie Update Reveal Configuration Request Structure
  property_count: 1
  slug: amazon-macie-update-reveal-configuration-request-structure
- name: Amazon Macie Update Reveal Configuration Response Structure
  property_count: 1
  slug: amazon-macie-update-reveal-configuration-response-structure
- name: Amazon Macie Update Sensitivity Inspection Template Request Structure
  property_count: 3
  slug: amazon-macie-update-sensitivity-inspection-template-request-structure
- name: Amazon Macie Update Sensitivity Inspection Template Response Structure
  property_count: 0
  slug: amazon-macie-update-sensitivity-inspection-template-response-structure
- name: Amazon Macie Usage By Account Structure
  property_count: 4
  slug: amazon-macie-usage-by-account-structure
- name: Amazon Macie Usage Record Structure
  property_count: 4
  slug: amazon-macie-usage-record-structure
- name: Amazon Macie Usage Statistics Filter Comparator Structure
  property_count: 0
  slug: amazon-macie-usage-statistics-filter-comparator-structure
- name: Amazon Macie Usage Statistics Filter Key Structure
  property_count: 0
  slug: amazon-macie-usage-statistics-filter-key-structure
- name: Amazon Macie Usage Statistics Filter Structure
  property_count: 3
  slug: amazon-macie-usage-statistics-filter-structure
- name: Amazon Macie Usage Statistics Sort By Structure
  property_count: 2
  slug: amazon-macie-usage-statistics-sort-by-structure
- name: Amazon Macie Usage Statistics Sort Key Structure
  property_count: 0
  slug: amazon-macie-usage-statistics-sort-key-structure
- name: Amazon Macie Usage Total Structure
  property_count: 3
  slug: amazon-macie-usage-total-structure
- name: Amazon Macie Usage Type Structure
  property_count: 0
  slug: amazon-macie-usage-type-structure
- name: Amazon Macie User Identity Root Structure
  property_count: 3
  slug: amazon-macie-user-identity-root-structure
- name: Amazon Macie User Identity Structure
  property_count: 7
  slug: amazon-macie-user-identity-structure
- name: Amazon Macie User Identity Type Structure
  property_count: 0
  slug: amazon-macie-user-identity-type-structure
- name: Amazon Macie User Paused Details Structure
  property_count: 3
  slug: amazon-macie-user-paused-details-structure
- name: Amazon Macie Weekly Schedule Structure
  property_count: 1
  slug: amazon-macie-weekly-schedule-structure
jsonld:
- class_count: 301
  name: Amazon Macie Context
  property_count: 331
  slug: amazon-macie-context
layout: provider
modified: '2026-09-16'
name: Amazon Macie
nav: Providers
network: true
overview: 'Amazon Macie is listed with 22 APIs on the [APIs.io](https://apis.io/) network, including Admin API, Administrator API, Allow Lists API, and 19 more. Tagged areas include Amazon Web Services, Data Security, Sensitive Data, Privacy, and Compliance.


  The Amazon Macie catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Macie''s developer surface includes CLI, changelog, getting-started guide, pricing, authentication, developer portal, documentation, and 46 more developer resources.'
plans:
- name: Amazon Macie Plans Pricing
  plan_count: 4
  slug: amazon-macie-plans-pricing
- name: Amazon Macie Price Estimates
  plan_count: 0
  slug: amazon-macie-price-estimates
random_paper: 2
rate_limits:
- limit_count: 6
  name: Amazon Macie Rate Limits
  slug: amazon-macie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Macie — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-macie-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Macie API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: amazon-macie-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Macie API Rules
  rule_count: 23
  severity_counts:
    error: 7
    hint: 0
    info: 5
    warn: 11
  slug: amazon-macie-spectral-rules
score:
  band: exemplar
  composite: 78.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 76.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.73
  coverage:
    artifact_dirs: 45
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 82.3
    developer_ergonomics: 73.3
    discoverability: 91.1
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-macie/amazon-macie-2026-06-20T171730.png
security:
- kind: authentication
  name: Amazon Macie Authentication
  slug: amazon-macie-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Macie Domain Security
  slug: amazon-macie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Macie Vulnerability Disclosure
  slug: amazon-macie-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Macie Trust Center
  slug: amazon-macie-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-macie
tags:
- Amazon Web Services
- Data Security
- Sensitive Data
- Privacy
- Compliance
- Machine Learning
- S3
use_cases:
- description: Discover and inventory personal data across S3 to support GDPR data mapping and compliance reporting.
  name: GDPR and Privacy Compliance
- description: Detect credit card numbers and financial data stored in S3 to maintain PCI-DSS compliance.
  name: PCI-DSS Compliance
- description: Identify sensitive data stored in public or insufficiently protected S3 buckets.
  name: Data Loss Prevention
- description: Quickly determine if sensitive data was exposed in an S3 bucket involved in a security incident.
  name: Security Incident Response
- description: Build a data inventory and understand where sensitive data lives across the organization.
  name: Data Governance
website: https://aws.amazon.com/macie/
---
