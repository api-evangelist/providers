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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: Amazon Clean Rooms Agentic Access
  operation_count: 103
  slug: amazon-clean-rooms-agentic-access
  summary_line: 103 operations · 55 acting
api_count: 17
apis:
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Clean Rooms collaborations
  name: Amazon Clean Rooms Collaborations API
  phrasing_intents:
  - id: CreateCollaboration
    intent: Create a clean rooms collaboration
    question: How do I create a new clean rooms collaboration with members?
  - id: ListCollaborations
    intent: List my clean rooms collaborations
    question: Which clean rooms collaborations do I own, am in or have been invited to?
  - id: GetCollaboration
    intent: Get a clean rooms collaboration
    question: What metadata is stored for a clean rooms collaboration?
  - id: UpdateCollaboration
    intent: Update a clean rooms collaboration
    question: Can I rename a clean rooms collaboration or change its description?
  - id: DeleteCollaboration
    intent: Delete a clean rooms collaboration
    question: Can I delete a clean rooms collaboration I own?
  phrasing_ops: 5
  slug: amazon-clean-rooms-collaborations-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing configured tables
  name: Amazon Clean Rooms Configured Tables API
  phrasing_intents:
  - id: CreateConfiguredTable
    intent: Create a configured table
    question: How do I create a configured table from an underlying table?
  - id: ListConfiguredTables
    intent: List configured tables
    question: Which configured tables are set up in my clean room?
  - id: GetConfiguredTable
    intent: Get a configured table
    question: What columns and analysis methods does a configured table allow?
  - id: UpdateConfiguredTable
    intent: Update a configured table
    question: Can I change the allowed columns on an existing configured table?
  - id: DeleteConfiguredTable
    intent: Delete a configured table
    question: How do I remove a configured table?
  phrasing_ops: 5
  slug: amazon-clean-rooms-configured-tables-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing collaboration memberships
  name: Amazon Clean Rooms Memberships API
  phrasing_intents:
  - id: CreateMembership
    intent: Join a collaboration as a member
    question: How do I join a collaboration as a member?
  - id: ListMemberships
    intent: List my Clean Rooms memberships
    question: Which collaborations am I a member of?
  - id: GetMembership
    intent: Get a Clean Rooms membership
    question: What is the status of one of my memberships?
  - id: UpdateMembership
    intent: Update a Clean Rooms membership
    question: Can I turn off query logging on an existing membership?
  - id: DeleteMembership
    intent: Delete a Clean Rooms membership
    question: How do I leave a collaboration by deleting my membership?
  phrasing_ops: 5
  slug: amazon-clean-rooms-memberships-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for executing and managing protected queries
  name: Amazon Clean Rooms Protected Queries API
  phrasing_intents:
  - id: GetProtectedQuery
    intent: Get a protected query's processing metadata
    question: How do I see the processing status of a protected query?
  - id: UpdateProtectedQuery
    intent: Pause or cancel a running protected query
    question: Can I pause a protected query that is still running?
  - id: ListProtectedQueries
    intent: List protected queries in a membership
    question: Which protected queries have I run in a collaboration?
  - id: StartProtectedQuery
    intent: Start a protected query
    question: How do I run a SQL query over protected data?
  phrasing_ops: 4
  slug: amazon-clean-rooms-protected-queries-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Analysislogexports API from Amazon Clean Rooms — 2 operation(s) for clean rooms analysislogexports.
  name: Amazon Clean Rooms Clean Rooms Analysislogexports API
  phrasing_intents:
  - id: GetAnalysisLogExport
    intent: Get an analysis log export
    question: Has my analysis log export finished?
  - id: ListAnalysisLogExports
    intent: List analysis log exports
    question: Which analysis log exports have I started?
  - id: StartAnalysisLogExport
    intent: Export Apache Spark logs from a protected query
    question: How do I export the Spark logs from a protected query?
  phrasing_ops: 3
  slug: amazon-clean-rooms-analysislogexports-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Analysisrule API from Amazon Clean Rooms — 7 operation(s) for clean rooms analysisrule.
  name: Amazon Clean Rooms Clean Rooms Analysisrule API
  phrasing_intents:
  - id: GetSchemaAnalysisRule
    intent: Get a collaboration schema's analysis rule
    question: What analysis rule is attached to a schema in a collaboration?
  - id: CreateConfiguredTableAssociationAnalysisRule
    intent: Create an analysis rule on a configured table association
    question: How do I attach an analysis rule to a configured table association?
  - id: DeleteConfiguredTableAssociationAnalysisRule
    intent: Delete a configured table association's analysis rule
    question: How do I remove the analysis rule from a configured table association?
  - id: GetConfiguredTableAssociationAnalysisRule
    intent: Get a configured table association's analysis rule
    question: What analysis rule is on a configured table association?
  - id: UpdateConfiguredTableAssociationAnalysisRule
    intent: Update a configured table association's analysis rule
    question: Can I change the policy on a configured table association's analysis rule?
  - id: CreateConfiguredTableAnalysisRule
    intent: Create an analysis rule on a configured table
    question: How do I add an analysis rule to a configured table?
  - id: DeleteConfiguredTableAnalysisRule
    intent: Delete a configured table's analysis rule
    question: Can I remove an analysis rule from a configured table?
  - id: GetConfiguredTableAnalysisRule
    intent: Get a configured table's analysis rule
    question: What policy does a configured table use for a given analysis rule type?
  phrasing_ops: 13
  slug: amazon-clean-rooms-analysisrule-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Analysistemplates API from Amazon Clean Rooms — 4 operation(s) for clean rooms analysistemplates.
  name: Amazon Clean Rooms Clean Rooms Analysistemplates API
  phrasing_intents:
  - id: CreateAnalysisTemplate
    intent: Create an analysis template
    question: How do I create an analysis template for a membership?
  - id: ListAnalysisTemplates
    intent: List analysis templates I own
    question: Which analysis templates have I created in a membership?
  - id: GetAnalysisTemplate
    intent: Get an analysis template I own
    question: What format and source does one of my analysis templates use?
  - id: UpdateAnalysisTemplate
    intent: Update an analysis template I own
    question: Can I change the description of an analysis template I own?
  - id: DeleteAnalysisTemplate
    intent: Delete an analysis template I own
    question: How do I delete an analysis template I created?
  - id: GetCollaborationAnalysisTemplate
    intent: Get an analysis template in a collaboration
    question: What does a specific analysis template in a collaboration contain?
  - id: ListCollaborationAnalysisTemplates
    intent: List analysis templates in a collaboration
    question: Which analysis templates are available in a collaboration?
  phrasing_ops: 7
  slug: amazon-clean-rooms-analysistemplates-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Changerequests API from Amazon Clean Rooms — 2 operation(s) for clean rooms changerequests.
  name: Amazon Clean Rooms Clean Rooms Changerequests API
  phrasing_intents:
  - id: CreateCollaborationChangeRequest
    intent: Request changes to a collaboration
    question: How do I change an existing collaboration after it is created?
  - id: ListCollaborationChangeRequests
    intent: List change requests on a collaboration
    question: What change requests have been made on a Clean Rooms collaboration?
  - id: GetCollaborationChangeRequest
    intent: Get a collaboration change request
    question: What changes does a specific collaboration change request propose?
  - id: UpdateCollaborationChangeRequest
    intent: Approve, deny or cancel a collaboration change request
    question: How do I approve or deny a change request on a collaboration?
  phrasing_ops: 4
  slug: amazon-clean-rooms-changerequests-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Configuredaudiencemodelassociations API from Amazon Clean Rooms — 4 operation(s) for clean rooms configuredaudiencemodelassociations.
  name: Amazon Clean Rooms Clean Rooms Configuredaudiencemodelassociations API
  phrasing_intents:
  - id: GetCollaborationConfiguredAudienceModelAssociation
    intent: Get a configured audience model association
    question: Which audience models are configured for a Clean Rooms collaboration?
  - id: ListCollaborationConfiguredAudienceModelAssociations
    intent: List audience model associations in a collaboration
    question: Which configured audience model associations exist in a collaboration?
  - id: CreateConfiguredAudienceModelAssociation
    intent: Associate a configured audience model with a membership
    question: How do I associate a configured audience model with my membership?
  - id: ListConfiguredAudienceModelAssociations
    intent: List audience model associations in a membership
    question: What configured audience model associations does my membership have?
  - id: GetConfiguredAudienceModelAssociation
    intent: Get a configured audience model association in a membership
    question: How do I look up a configured audience model association in my membership?
  - id: UpdateConfiguredAudienceModelAssociation
    intent: Rename or redescribe an audience model association
    question: Can I rename an existing configured audience model association?
  - id: DeleteConfiguredAudienceModelAssociation
    intent: Delete a configured audience model association
    question: How do I remove a configured audience model association from my membership?
  phrasing_ops: 7
  slug: amazon-clean-rooms-configuredaudiencemodelassociations-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Configuredtableassociations API from Amazon Clean Rooms — 2 operation(s) for clean rooms configuredtableassociations.
  name: Amazon Clean Rooms Clean Rooms Configuredtableassociations API
  phrasing_intents:
  - id: CreateConfiguredTableAssociation
    intent: Associate a configured table with a membership
    question: How do I let my membership query a configured table?
  - id: ListConfiguredTableAssociations
    intent: List configured table associations in a membership
    question: Which configured table associations are linked to my Clean Rooms membership?
  - id: GetConfiguredTableAssociation
    intent: Get a configured table association
    question: What configured table does a given association link to?
  - id: UpdateConfiguredTableAssociation
    intent: Update a configured table association
    question: Can I change the description of a configured table association?
  - id: DeleteConfiguredTableAssociation
    intent: Delete a configured table association
    question: How do I stop my membership from accessing a configured table?
  phrasing_ops: 5
  slug: amazon-clean-rooms-configuredtableassociations-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Idmappingtables API from Amazon Clean Rooms — 2 operation(s) for clean rooms idmappingtables.
  name: Amazon Clean Rooms Clean Rooms Idmappingtables API
  phrasing_intents:
  - id: CreateIdMappingTable
    intent: Create an ID mapping table
    question: How do I create a new ID mapping table to link identifiers across members?
  - id: ListIdMappingTables
    intent: List ID mapping tables in a membership
    question: Which ID mapping tables exist in my Clean Rooms membership?
  - id: GetIdMappingTable
    intent: Get an ID mapping table
    question: What input reference config does a specific ID mapping table use?
  - id: UpdateIdMappingTable
    intent: Update an ID mapping table
    question: Can I change the description of an existing ID mapping table?
  - id: DeleteIdMappingTable
    intent: Delete an ID mapping table
    question: How do I delete an ID mapping table from a membership?
  phrasing_ops: 5
  slug: amazon-clean-rooms-idmappingtables-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Idnamespaceassociations API from Amazon Clean Rooms — 4 operation(s) for clean rooms idnamespaceassociations.
  name: Amazon Clean Rooms Clean Rooms Idnamespaceassociations API
  phrasing_intents:
  - id: GetCollaborationIdNamespaceAssociation
    intent: Get an ID namespace association in a collaboration
    question: Which ID namespace association is linked to a specific collaboration?
  - id: ListCollaborationIdNamespaceAssociations
    intent: List ID namespace associations in a collaboration
    question: What ID namespace associations exist in a collaboration?
  - id: CreateIdNamespaceAssociation
    intent: Create an ID namespace association
    question: How do I associate an ID namespace with a reference table?
  - id: ListIdNamespaceAssociations
    intent: List ID namespace associations for a membership
    question: Which ID namespace associations belong to my membership?
  - id: GetIdNamespaceAssociation
    intent: Get an ID namespace association
    question: What reference table and mapping does a namespace association use?
  - id: UpdateIdNamespaceAssociation
    intent: Update an ID namespace association
    question: Can I change the description of an existing namespace association?
  - id: DeleteIdNamespaceAssociation
    intent: Delete an ID namespace association
    question: How do I remove an ID namespace association?
  phrasing_ops: 7
  slug: amazon-clean-rooms-idnamespaceassociations-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Intermediatetables API from Amazon Clean Rooms — 2 operation(s) for clean rooms intermediatetables.
  name: Amazon Clean Rooms Clean Rooms Intermediatetables API
  phrasing_intents:
  - id: CreateIntermediateTable
    intent: Create an intermediate table
    question: How do I create an intermediate table to hold joined results?
  - id: ListIntermediateTables
    intent: List intermediate tables in a membership
    question: Which intermediate tables have I created in a Clean Rooms membership?
  - id: GetIntermediateTable
    intent: Get an intermediate table
    question: What is the schema and status of an intermediate table?
  - id: UpdateIntermediateTable
    intent: Update an intermediate table
    question: Can I change the KMS key or column types of an existing intermediate table?
  - id: DeleteIntermediateTable
    intent: Delete an intermediate table
    question: How do I delete an intermediate table I no longer need?
  phrasing_ops: 5
  slug: amazon-clean-rooms-intermediatetables-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Operations API from Amazon Clean Rooms — 14 operation(s) for clean rooms operations.
  name: Amazon Clean Rooms Clean Rooms Operations API
  phrasing_intents:
  - id: BatchGetCollaborationAnalysisTemplate
    intent: Get several analysis templates by ARN
    question: Can I fetch multiple analysis templates in a collaboration by their ARNs?
  - id: BatchGetSchema
    intent: Get several schemas by name
    question: Can I fetch multiple collaboration schemas by their names?
  - id: BatchGetSchemaAnalysisRule
    intent: Get several schema analysis rules
    question: Can I fetch multiple schema analysis rules at once?
  - id: DeleteMember
    intent: Remove a member from a collaboration
    question: How do I remove a member from a collaboration?
  - id: GetSchema
    intent: Get one relation's schema
    question: What columns does a relation in a collaboration have?
  - id: ListSchemas
    intent: List relation schemas in a collaboration
    question: Which relations exist in a collaboration and what are their schemas?
  - id: ListCollaborationPrivacyBudgets
    intent: List a collaboration's privacy budgets
    question: What privacy budgets exist in a collaboration?
  - id: ListPrivacyBudgets
    intent: List privacy budgets for my membership
    question: What privacy budgets are set on the membership I belong to?
  phrasing_ops: 14
  slug: amazon-clean-rooms-operations-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Privacybudgettemplates API from Amazon Clean Rooms — 4 operation(s) for clean rooms privacybudgettemplates.
  name: Amazon Clean Rooms Clean Rooms Privacybudgettemplates API
  phrasing_intents:
  - id: GetCollaborationPrivacyBudgetTemplate
    intent: Get a collaboration's privacy budget template
    question: What privacy budget template is set on a collaboration?
  - id: ListCollaborationPrivacyBudgetTemplates
    intent: List privacy budget templates in a collaboration
    question: Which privacy budget templates exist in a collaboration?
  - id: CreatePrivacyBudgetTemplate
    intent: Create a privacy budget template for a membership
    question: How do I set a privacy budget template on a collaboration I belong to?
  - id: ListPrivacyBudgetTemplates
    intent: List privacy budget templates in a membership
    question: What privacy budget templates are available to my membership?
  - id: GetPrivacyBudgetTemplate
    intent: Get a privacy budget template for a membership
    question: What are the details of my membership's privacy budget template?
  - id: UpdatePrivacyBudgetTemplate
    intent: Update a privacy budget template
    question: Can I change the privacy budget template type on a collaboration?
  - id: DeletePrivacyBudgetTemplate
    intent: Delete a privacy budget template
    question: How do I remove the privacy budget template from a collaboration?
  phrasing_ops: 7
  slug: amazon-clean-rooms-privacybudgettemplates-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Protectedjobs API from Amazon Clean Rooms — 2 operation(s) for clean rooms protectedjobs.
  name: Amazon Clean Rooms Clean Rooms Protectedjobs API
  phrasing_intents:
  - id: GetProtectedJob
    intent: Get a protected job's processing metadata
    question: What status is a protected job in right now?
  - id: UpdateProtectedJob
    intent: Update a running protected job's status
    question: Can I pause or resume a protected job that is already running?
  - id: ListProtectedJobs
    intent: List protected jobs in a membership
    question: Which protected jobs have I started in this membership?
  - id: StartProtectedJob
    intent: Start a protected job
    question: How do I kick off a protected job that runs in a clean room?
  phrasing_ops: 4
  slug: amazon-clean-rooms-protectedjobs-api
- baseURL: https://cleanrooms.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Clean Rooms Tags API from Amazon Clean Rooms — 1 operation(s) for clean rooms tags.
  name: Amazon Clean Rooms Clean Rooms Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Clean Rooms resource
    question: Which tags are attached to a clean rooms resource?
  - id: TagResource
    intent: Tag a Clean Rooms resource
    question: How do I add a tag to a clean rooms resource?
  - id: UntagResource
    intent: Remove tags from a Clean Rooms resource
    question: How do I remove a tag from a clean rooms resource?
  phrasing_ops: 3
  slug: amazon-clean-rooms-tags-api
artifact_total: 190
asyncapis:
- description: ''
  name: Amazon Clean Rooms Events
  slug: amazon-clean-rooms-events
collections:
- collection_type: postman
  name: Amazon Clean Rooms Collaborations API
  slug: postman-amazon-clean-rooms-collaborations-api
- collection_type: postman
  name: Amazon Clean Rooms Collaborations Configured Tables API
  slug: postman-amazon-clean-rooms-configured-tables-api
- collection_type: postman
  name: Amazon Clean Rooms Collaborations Memberships API
  slug: postman-amazon-clean-rooms-memberships-api
- collection_type: postman
  name: Amazon Clean Rooms Collaborations Protected Queries API
  slug: postman-amazon-clean-rooms-protected-queries-api
- collection_type: open
  name: Amazon Clean Rooms Collaborations API
  slug: open-amazon-clean-rooms-collaborations-api
- collection_type: open
  name: Amazon Clean Rooms Collaborations Configured Tables API
  slug: open-amazon-clean-rooms-configured-tables-api
- collection_type: open
  name: Amazon Clean Rooms Collaborations Memberships API
  slug: open-amazon-clean-rooms-memberships-api
- collection_type: open
  name: Amazon Clean Rooms Collaborations Protected Queries API
  slug: open-amazon-clean-rooms-protected-queries-api
common:
- group: other
  href: https://artifacts.apis.io/amazon-clean-rooms/capabilities/amazon-clean-rooms-capability-edges.yml
  title: Amazon Clean Rooms Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-clean-rooms-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-clean-rooms/finops/amazon-clean-rooms-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-clean-rooms-finops.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/rules/amazon-clean-rooms-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-clean-rooms-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/rules/amazon-clean-rooms-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-clean-rooms-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/rules/amazon-clean-rooms-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-clean-rooms-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/vocabulary/amazon-clean-rooms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-clean-rooms-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/amazon-clean-rooms/hosts/amazon-clean-rooms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-clean-rooms-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-clean-rooms/vendors/amazon-clean-rooms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-clean-rooms-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: agent
  href: https://artifacts.apis.io/amazon-clean-rooms/mcp/amazon-clean-rooms-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-clean-rooms-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-clean-rooms/overlays/amazon-clean-rooms-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-clean-rooms-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-clean-rooms/overview
- group: agent
  href: https://artifacts.apis.io/amazon-clean-rooms/agentic-access/amazon-clean-rooms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-clean-rooms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-clean-rooms/security/amazon-clean-rooms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-clean-rooms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-clean-rooms/security/amazon-clean-rooms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-clean-rooms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-clean-rooms/security/amazon-clean-rooms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-clean-rooms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-clean-rooms/authentication/amazon-clean-rooms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-clean-rooms-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/clean-rooms/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/clean-rooms/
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
  url: https://aws.amazon.com/blogs/big-data/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cleanrooms/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-clean-rooms
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/rules/amazon-clean-rooms-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-clean-rooms-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/vocabulary/amazon-clean-rooms-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-clean-rooms-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/amazon-clean-rooms/packages/amazon-clean-rooms-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-clean-rooms-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-clean-rooms/well-known/amazon-clean-rooms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-clean-rooms-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-clean-rooms/well-known/amazon-clean-rooms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-clean-rooms-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-clean-rooms/llms/amazon-clean-rooms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-clean-rooms-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/lifecycle/amazon-clean-rooms-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-clean-rooms-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/amazon-clean-rooms/lifecycle/amazon-clean-rooms-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-clean-rooms-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/amazon-clean-rooms/packages/amazon-clean-rooms-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-clean-rooms-packages.yml
- group: auth
  href: https://artifacts.apis.io/amazon-clean-rooms/security/amazon-clean-rooms-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/amazon-clean-rooms-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-clean-rooms/plans/amazon-clean-rooms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-clean-rooms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-clean-rooms/rate-limits/amazon-clean-rooms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-clean-rooms-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/amazon-clean-rooms/changelog/amazon-clean-rooms-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-clean-rooms-changelog.yml
- group: build
  href: https://artifacts.apis.io/amazon-clean-rooms/cli/amazon-clean-rooms-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-clean-rooms-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/conventions/amazon-clean-rooms-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-clean-rooms-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/data-model/amazon-clean-rooms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-clean-rooms-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/errors/amazon-clean-rooms-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-clean-rooms-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/asyncapi/amazon-clean-rooms-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/amazon-clean-rooms-events.yml
- group: agent
  href: https://artifacts.apis.io/amazon-clean-rooms/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-clean-rooms/conformance/amazon-clean-rooms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-clean-rooms-conformance.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/clean-rooms/pricing/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/clean-rooms/latest/apireference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/clean-rooms/latest/userguide/getting-started.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aws.amazon.com/clean-rooms/
- group: commercial
  href: https://artifacts.apis.io/amazon-clean-rooms/terms/amazon-clean-rooms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-clean-rooms-terms-of-service.yml
created: '2026-03-16'
description: Amazon Clean Rooms enables organizations to collaborate and analyze shared datasets without exposing underlying raw data to partners. Create secure data clean rooms in minutes and collaborate with any company while maintaining data privacy through differential privacy, cryptographic computing, and flexible analytics.
examples:
- key_count: 9
  name: Clean Rooms Collaboration Example
  slug: clean-rooms-collaboration-example
- key_count: 7
  name: Clean Rooms Configured Table Example
  slug: clean-rooms-configured-table-example
- key_count: 6
  name: Clean Rooms Create Collaboration Request Example
  slug: clean-rooms-create-collaboration-request-example
- key_count: 1
  name: Clean Rooms Create Collaboration Response Example
  slug: clean-rooms-create-collaboration-response-example
- key_count: 5
  name: Clean Rooms Create Configured Table Request Example
  slug: clean-rooms-create-configured-table-request-example
- key_count: 1
  name: Clean Rooms Create Configured Table Response Example
  slug: clean-rooms-create-configured-table-response-example
- key_count: 2
  name: Clean Rooms Create Membership Request Example
  slug: clean-rooms-create-membership-request-example
- key_count: 1
  name: Clean Rooms Create Membership Response Example
  slug: clean-rooms-create-membership-response-example
- key_count: 1
  name: Clean Rooms Get Collaboration Response Example
  slug: clean-rooms-get-collaboration-response-example
- key_count: 2
  name: Clean Rooms List Collaborations Response Example
  slug: clean-rooms-list-collaborations-response-example
- key_count: 2
  name: Clean Rooms List Configured Tables Response Example
  slug: clean-rooms-list-configured-tables-response-example
- key_count: 2
  name: Clean Rooms List Memberships Response Example
  slug: clean-rooms-list-memberships-response-example
- key_count: 2
  name: Clean Rooms List Protected Queries Response Example
  slug: clean-rooms-list-protected-queries-response-example
- key_count: 7
  name: Clean Rooms Membership Example
  slug: clean-rooms-membership-example
- key_count: 5
  name: Clean Rooms Protected Query Example
  slug: clean-rooms-protected-query-example
- key_count: 3
  name: Clean Rooms Start Protected Query Request Example
  slug: clean-rooms-start-protected-query-request-example
- key_count: 1
  name: Clean Rooms Start Protected Query Response Example
  slug: clean-rooms-start-protected-query-response-example
features:
- description: Analyze shared datasets without exposing underlying raw data using differential privacy and cryptographic computing.
  name: Privacy-Preserving Analytics
- description: Collaborate with Snowflake and AWS datasets without data movement or ETL pipelines.
  name: Zero-ETL Integration
- description: Execute SQL, PySpark, or ML model queries on partner data with configurable privacy controls.
  name: Protected Queries
- description: Run analytics using SQL, PySpark, or custom ML models with granular access controls.
  name: Flexible Analysis Methods
- description: Audit data usage with analysis logging to track all queries run within a collaboration.
  name: Analysis Logging
- description: Match customer records across applications and channels without sharing PII.
  name: Customer Record Matching
finops:
- has_sources: true
  method: derived
  name: Amazon Clean Rooms Finops
  primary_unit: gb-month
  service_category: ''
  slug: amazon-clean-rooms-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-clean-rooms.png
integrations:
- description: Store and retrieve collaboration data and query results in S3.
  name: Amazon S3
- description: Zero-ETL integration with Snowflake datasets for cross-platform collaboration.
  name: Snowflake
- description: Configure Glue tables as the underlying data source for Clean Rooms configured tables.
  name: AWS Glue
- description: Run analytics on collaboration results stored in S3 using Athena.
  name: Amazon Athena
- description: Apply ML models within protected Clean Rooms jobs.
  name: Amazon SageMaker
- description: Control access to Clean Rooms resources with IAM policies.
  name: AWS IAM
- description: Audit all Clean Rooms API calls via CloudTrail.
  name: AWS CloudTrail
json_schemas:
- name: CreateAnalysisTemplateInput
  property_count: 10
  slug: amazon-clean-rooms-create-analysis-template-input
- name: CreateCollaborationChangeRequestInput
  property_count: 2
  slug: amazon-clean-rooms-create-collaboration-change-request-input
- name: CreateCollaborationChangeRequestOutput
  property_count: 1
  slug: amazon-clean-rooms-create-collaboration-change-request-output
- name: CreateConfiguredAudienceModelAssociationInput
  property_count: 6
  slug: amazon-clean-rooms-create-configured-audience-model-association-input
- name: CreateConfiguredTableAssociationAnalysisRuleInput
  property_count: 4
  slug: amazon-clean-rooms-create-configured-table-association-analysis-rule-input
- name: CreateConfiguredTableAssociationInput
  property_count: 6
  slug: amazon-clean-rooms-create-configured-table-association-input
- name: CreateIdMappingTableInput
  property_count: 6
  slug: amazon-clean-rooms-create-id-mapping-table-input
- name: CreateIdNamespaceAssociationInput
  property_count: 6
  slug: amazon-clean-rooms-create-id-namespace-association-input
- name: CreateIntermediateTableAnalysisRuleInput
  property_count: 4
  slug: amazon-clean-rooms-create-intermediate-table-analysis-rule-input
- name: CreateIntermediateTableInput
  property_count: 7
  slug: amazon-clean-rooms-create-intermediate-table-input
- name: CreatePrivacyBudgetTemplateInput
  property_count: 5
  slug: amazon-clean-rooms-create-privacy-budget-template-input
- name: DeleteConfiguredTableAssociationAnalysisRuleInput
  property_count: 3
  slug: amazon-clean-rooms-delete-configured-table-association-analysis-rule-input
- name: DeleteConfiguredTableAssociationInput
  property_count: 2
  slug: amazon-clean-rooms-delete-configured-table-association-input
- name: DeleteIdMappingTableInput
  property_count: 2
  slug: amazon-clean-rooms-delete-id-mapping-table-input
- name: DeleteIntermediateTableInput
  property_count: 2
  slug: amazon-clean-rooms-delete-intermediate-table-input
- name: GetAnalysisLogExportInput
  property_count: 2
  slug: amazon-clean-rooms-get-analysis-log-export-input
- name: GetAnalysisLogExportOutput
  property_count: 1
  slug: amazon-clean-rooms-get-analysis-log-export-output
- name: GetCollaborationAnalysisTemplateInput
  property_count: 2
  slug: amazon-clean-rooms-get-collaboration-analysis-template-input
- name: GetCollaborationChangeRequestInput
  property_count: 2
  slug: amazon-clean-rooms-get-collaboration-change-request-input
- name: GetCollaborationConfiguredAudienceModelAssociationInput
  property_count: 2
  slug: amazon-clean-rooms-get-collaboration-configured-audience-model-association-input
- name: GetCollaborationIdNamespaceAssociationInput
  property_count: 2
  slug: amazon-clean-rooms-get-collaboration-id-namespace-association-input
- name: GetConfiguredTableAssociationInput
  property_count: 2
  slug: amazon-clean-rooms-get-configured-table-association-input
- name: GetIdMappingTableInput
  property_count: 2
  slug: amazon-clean-rooms-get-id-mapping-table-input
- name: GetIntermediateTableInput
  property_count: 2
  slug: amazon-clean-rooms-get-intermediate-table-input
- name: GetProtectedJobInput
  property_count: 2
  slug: amazon-clean-rooms-get-protected-job-input
- name: GetProtectedJobOutput
  property_count: 1
  slug: amazon-clean-rooms-get-protected-job-output
- name: ListAnalysisLogExportsInput
  property_count: 5
  slug: amazon-clean-rooms-list-analysis-log-exports-input
- name: ListAnalysisLogExportsOutput
  property_count: 2
  slug: amazon-clean-rooms-list-analysis-log-exports-output
- name: ListAnalysisTemplatesInput
  property_count: 3
  slug: amazon-clean-rooms-list-analysis-templates-input
- name: ListCollaborationAnalysisTemplatesInput
  property_count: 3
  slug: amazon-clean-rooms-list-collaboration-analysis-templates-input
- name: ListCollaborationAnalysisTemplatesOutput
  property_count: 2
  slug: amazon-clean-rooms-list-collaboration-analysis-templates-output
- name: ListCollaborationChangeRequestsInput
  property_count: 4
  slug: amazon-clean-rooms-list-collaboration-change-requests-input
- name: ListCollaborationChangeRequestsOutput
  property_count: 2
  slug: amazon-clean-rooms-list-collaboration-change-requests-output
- name: ListCollaborationConfiguredAudienceModelAssociationsInput
  property_count: 3
  slug: amazon-clean-rooms-list-collaboration-configured-audience-model-associations-input
- name: ListCollaborationConfiguredAudienceModelAssociationsOutput
  property_count: 2
  slug: amazon-clean-rooms-list-collaboration-configured-audience-model-associations-output
- name: ListCollaborationIdNamespaceAssociationsInput
  property_count: 3
  slug: amazon-clean-rooms-list-collaboration-id-namespace-associations-input
- name: ListCollaborationIdNamespaceAssociationsOutput
  property_count: 2
  slug: amazon-clean-rooms-list-collaboration-id-namespace-associations-output
- name: ListCollaborationPrivacyBudgetTemplatesInput
  property_count: 3
  slug: amazon-clean-rooms-list-collaboration-privacy-budget-templates-input
- name: ListCollaborationPrivacyBudgetTemplatesOutput
  property_count: 2
  slug: amazon-clean-rooms-list-collaboration-privacy-budget-templates-output
- name: ListCollaborationPrivacyBudgetsInput
  property_count: 5
  slug: amazon-clean-rooms-list-collaboration-privacy-budgets-input
- name: ListConfiguredAudienceModelAssociationsInput
  property_count: 3
  slug: amazon-clean-rooms-list-configured-audience-model-associations-input
- name: ListConfiguredTableAssociationsInput
  property_count: 3
  slug: amazon-clean-rooms-list-configured-table-associations-input
- name: ListConfiguredTableAssociationsOutput
  property_count: 2
  slug: amazon-clean-rooms-list-configured-table-associations-output
- name: ListIdMappingTablesInput
  property_count: 3
  slug: amazon-clean-rooms-list-id-mapping-tables-input
- name: ListIdMappingTablesOutput
  property_count: 2
  slug: amazon-clean-rooms-list-id-mapping-tables-output
- name: ListIdNamespaceAssociationsInput
  property_count: 3
  slug: amazon-clean-rooms-list-id-namespace-associations-input
- name: ListIntermediateTableVersionsInput
  property_count: 4
  slug: amazon-clean-rooms-list-intermediate-table-versions-input
- name: ListIntermediateTablesInput
  property_count: 3
  slug: amazon-clean-rooms-list-intermediate-tables-input
- name: ListIntermediateTablesOutput
  property_count: 2
  slug: amazon-clean-rooms-list-intermediate-tables-output
- name: ListPrivacyBudgetTemplatesInput
  property_count: 3
  slug: amazon-clean-rooms-list-privacy-budget-templates-input
- name: ListPrivacyBudgetTemplatesOutput
  property_count: 2
  slug: amazon-clean-rooms-list-privacy-budget-templates-output
- name: ListPrivacyBudgetsInput
  property_count: 5
  slug: amazon-clean-rooms-list-privacy-budgets-input
- name: ListProtectedJobsInput
  property_count: 4
  slug: amazon-clean-rooms-list-protected-jobs-input
- name: ListProtectedJobsOutput
  property_count: 2
  slug: amazon-clean-rooms-list-protected-jobs-output
- name: ListSchemasInput
  property_count: 4
  slug: amazon-clean-rooms-list-schemas-input
- name: ListTagsForResourceInput
  property_count: 1
  slug: amazon-clean-rooms-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 1
  slug: amazon-clean-rooms-list-tags-for-resource-output
- name: PopulateIdMappingTableInput
  property_count: 3
  slug: amazon-clean-rooms-populate-id-mapping-table-input
- name: PopulateIntermediateTableInput
  property_count: 5
  slug: amazon-clean-rooms-populate-intermediate-table-input
- name: StartAnalysisLogExportInput
  property_count: 4
  slug: amazon-clean-rooms-start-analysis-log-export-input
- name: StartAnalysisLogExportOutput
  property_count: 1
  slug: amazon-clean-rooms-start-analysis-log-export-output
- name: StartProtectedJobInput
  property_count: 6
  slug: amazon-clean-rooms-start-protected-job-input
- name: TagResourceInput
  property_count: 2
  slug: amazon-clean-rooms-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: amazon-clean-rooms-tag-resource-output
- name: UntagResourceInput
  property_count: 2
  slug: amazon-clean-rooms-untag-resource-input
- name: UntagResourceOutput
  property_count: 0
  slug: amazon-clean-rooms-untag-resource-output
- name: UpdateAnalysisTemplateInput
  property_count: 3
  slug: amazon-clean-rooms-update-analysis-template-input
- name: UpdateCollaborationChangeRequestInput
  property_count: 3
  slug: amazon-clean-rooms-update-collaboration-change-request-input
- name: UpdateConfiguredAudienceModelAssociationInput
  property_count: 4
  slug: amazon-clean-rooms-update-configured-audience-model-association-input
- name: UpdateConfiguredTableAnalysisRuleInput
  property_count: 3
  slug: amazon-clean-rooms-update-configured-table-analysis-rule-input
- name: UpdateConfiguredTableAssociationAnalysisRuleInput
  property_count: 4
  slug: amazon-clean-rooms-update-configured-table-association-analysis-rule-input
- name: UpdateConfiguredTableAssociationInput
  property_count: 4
  slug: amazon-clean-rooms-update-configured-table-association-input
- name: UpdateIdMappingTableInput
  property_count: 4
  slug: amazon-clean-rooms-update-id-mapping-table-input
- name: UpdateIdNamespaceAssociationInput
  property_count: 5
  slug: amazon-clean-rooms-update-id-namespace-association-input
- name: UpdateIntermediateTableAnalysisRuleInput
  property_count: 4
  slug: amazon-clean-rooms-update-intermediate-table-analysis-rule-input
- name: UpdateIntermediateTableInput
  property_count: 5
  slug: amazon-clean-rooms-update-intermediate-table-input
- name: UpdatePrivacyBudgetTemplateInput
  property_count: 4
  slug: amazon-clean-rooms-update-privacy-budget-template-input
- name: UpdateProtectedJobInput
  property_count: 3
  slug: amazon-clean-rooms-update-protected-job-input
- name: Collaboration
  property_count: 9
  slug: clean-rooms-collaboration
- name: ConfiguredTable
  property_count: 7
  slug: clean-rooms-configured-table
- name: CreateCollaborationRequest
  property_count: 6
  slug: clean-rooms-create-collaboration-request
- name: CreateCollaborationResponse
  property_count: 1
  slug: clean-rooms-create-collaboration-response
- name: CreateConfiguredTableRequest
  property_count: 5
  slug: clean-rooms-create-configured-table-request
- name: CreateConfiguredTableResponse
  property_count: 1
  slug: clean-rooms-create-configured-table-response
- name: CreateMembershipRequest
  property_count: 2
  slug: clean-rooms-create-membership-request
- name: CreateMembershipResponse
  property_count: 1
  slug: clean-rooms-create-membership-response
- name: GetCollaborationResponse
  property_count: 1
  slug: clean-rooms-get-collaboration-response
- name: ListCollaborationsResponse
  property_count: 2
  slug: clean-rooms-list-collaborations-response
- name: ListConfiguredTablesResponse
  property_count: 2
  slug: clean-rooms-list-configured-tables-response
- name: ListMembershipsResponse
  property_count: 2
  slug: clean-rooms-list-memberships-response
- name: ListProtectedQueriesResponse
  property_count: 2
  slug: clean-rooms-list-protected-queries-response
- name: Membership
  property_count: 7
  slug: clean-rooms-membership
- name: ProtectedQuery
  property_count: 5
  slug: clean-rooms-protected-query
- name: StartProtectedQueryRequest
  property_count: 3
  slug: clean-rooms-start-protected-query-request
- name: StartProtectedQueryResponse
  property_count: 1
  slug: clean-rooms-start-protected-query-response
json_structures:
- name: Clean Rooms Collaboration Structure
  property_count: 9
  slug: clean-rooms-collaboration-structure
- name: Clean Rooms Configured Table Structure
  property_count: 7
  slug: clean-rooms-configured-table-structure
- name: Clean Rooms Create Collaboration Request Structure
  property_count: 6
  slug: clean-rooms-create-collaboration-request-structure
- name: Clean Rooms Create Collaboration Response Structure
  property_count: 1
  slug: clean-rooms-create-collaboration-response-structure
- name: Clean Rooms Create Configured Table Request Structure
  property_count: 5
  slug: clean-rooms-create-configured-table-request-structure
- name: Clean Rooms Create Configured Table Response Structure
  property_count: 1
  slug: clean-rooms-create-configured-table-response-structure
- name: Clean Rooms Create Membership Request Structure
  property_count: 2
  slug: clean-rooms-create-membership-request-structure
- name: Clean Rooms Create Membership Response Structure
  property_count: 1
  slug: clean-rooms-create-membership-response-structure
- name: Clean Rooms Get Collaboration Response Structure
  property_count: 1
  slug: clean-rooms-get-collaboration-response-structure
- name: Clean Rooms List Collaborations Response Structure
  property_count: 2
  slug: clean-rooms-list-collaborations-response-structure
- name: Clean Rooms List Configured Tables Response Structure
  property_count: 2
  slug: clean-rooms-list-configured-tables-response-structure
- name: Clean Rooms List Memberships Response Structure
  property_count: 2
  slug: clean-rooms-list-memberships-response-structure
- name: Clean Rooms List Protected Queries Response Structure
  property_count: 2
  slug: clean-rooms-list-protected-queries-response-structure
- name: Clean Rooms Membership Structure
  property_count: 7
  slug: clean-rooms-membership-structure
- name: Clean Rooms Protected Query Structure
  property_count: 5
  slug: clean-rooms-protected-query-structure
- name: Clean Rooms Start Protected Query Request Structure
  property_count: 3
  slug: clean-rooms-start-protected-query-request-structure
- name: Clean Rooms Start Protected Query Response Structure
  property_count: 1
  slug: clean-rooms-start-protected-query-response-structure
jsonld:
- class_count: 19
  name: Amazon Clean Rooms Context
  property_count: 32
  slug: amazon-clean-rooms-context
layout: provider
modified: '2026-08-13'
name: Amazon Clean Rooms
nav: Providers
network: true
overview: 'Amazon Clean Rooms is listed with 17 APIs on the [APIs.io](https://apis.io/) network, including Collaborations API, Configured Tables API, Memberships API, and 14 more. Tagged areas include Amazon Web Services, Cleanroom, Data Collaboration, Privacy, and Analytics.


  The Amazon Clean Rooms catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Amazon Clean Rooms'' developer surface includes authentication, developer portal, documentation, support, engineering blog, developer console, signup flow, and 50 more developer resources.'
plans:
- name: Amazon Clean Rooms Plans Pricing
  plan_count: 11
  slug: amazon-clean-rooms-plans-pricing
- name: Amazon Clean Rooms Price Estimates
  plan_count: 0
  slug: amazon-clean-rooms-price-estimates
random_paper: 11
rate_limits:
- limit_count: 6
  name: Amazon Clean Rooms Rate Limits
  slug: amazon-clean-rooms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Clean Rooms — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-clean-rooms-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon Clean Rooms API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 4
  slug: amazon-clean-rooms-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Amazon Clean Rooms API Rules
  rule_count: 34
  severity_counts:
    error: 14
    hint: 0
    info: 3
    warn: 17
  slug: amazon-clean-rooms-spectral-rules
score:
  band: exemplar
  composite: 82.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 79.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.98
  coverage:
    artifact_dirs: 46
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 88.6
    developer_ergonomics: 87.2
    discoverability: 80.4
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 82.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-clean-rooms/amazon-clean-rooms-2026-07-25T195939.png
security:
- kind: authentication
  name: Amazon Clean Rooms Authentication
  slug: amazon-clean-rooms-authentication
  summary_line: aws-sigv4 · 1 scheme
- kind: domain-security
  name: Amazon Clean Rooms Domain Security
  slug: amazon-clean-rooms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Clean Rooms Vulnerability Disclosure
  slug: amazon-clean-rooms-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Clean Rooms Trust Center
  slug: amazon-clean-rooms-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 4
skills:
- name: aws-cleanrooms
  slug: amazon-clean-rooms-aws-official-SKILL
  url: https://artifacts.apis.io/amazon-clean-rooms/skills/amazon-clean-rooms-aws-official-SKILL.md
- name: configure-a-table-for-a-clean-rooms-collaboration
  slug: amazon-clean-rooms-configure-table-for-collaboration
  url: https://artifacts.apis.io/amazon-clean-rooms/skills/amazon-clean-rooms-configure-table-for-collaboration.md
- name: create-a-clean-rooms-collaboration-and-join-it
  slug: amazon-clean-rooms-create-collaboration-and-join
  url: https://artifacts.apis.io/amazon-clean-rooms/skills/amazon-clean-rooms-create-collaboration-and-join.md
- name: run-a-protected-query-and-collect-the-results
  slug: amazon-clean-rooms-run-protected-query
  url: https://artifacts.apis.io/amazon-clean-rooms/skills/amazon-clean-rooms-run-protected-query.md
slug: amazon-clean-rooms
tags:
- Amazon Web Services
- Cleanroom
- Data Collaboration
- Privacy
- Analytics
- Marketing
use_cases:
- description: Measure campaign effectiveness by combining advertiser and publisher data in a privacy-safe environment.
  name: Marketing Measurement
- description: Build comprehensive customer views by combining data from multiple channels and partners.
  name: Customer Insights
- description: Enable multi-company research and product development with secure data sharing.
  name: Collaborative Research
- description: Analyze sensitive financial or health data across organizations for risk prediction without data exposure.
  name: Risk Assessment
- description: Create and activate privacy-safe audience segments across advertising platforms.
  name: Audience Activation
website: https://aws.amazon.com/clean-rooms/
---
