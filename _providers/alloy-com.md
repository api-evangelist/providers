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
  - security
  - sandbox
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 0
  name: Alloy Agentic Access
  operation_count: 120
  slug: alloy-com-agentic-access
  summary_line: 120 operations · 71 acting
api_count: 2
apis:
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Batch processing of journey applications and evaluations.
  name: Alloy Batches API
  phrasing_intents:
  - id: postJourneyBatch
    intent: Start a batch of applications for a journey
    question: How do I kick off a batch of applications for a KYC journey?
  - id: getJourneyBatch
    intent: Get a batch of a journey
    question: What is the status of a batch I started for a journey?
  - id: getJourneyBatchApplications
    intent: List applications in a journey batch
    question: Which applications are in a journey batch?
  - id: getBatch
    intent: Get a batch
    question: How do I look up a batch by its token?
  phrasing_ops: 4
  slug: alloy-com-batches-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Case management, evidences, and review work items.
  name: Alloy Cases API
  phrasing_intents:
  - id: getCases
    intent: List cases
    question: Which cases are open in my investigation queue?
  - id: getCase
    intent: Get a case
    question: What is the status of a specific case?
  - id: getCaseEvidences
    intent: List evidence for a case
    question: What evidence has been attached to a case?
  - id: postCaseEvidence
    intent: Add evidence to a case
    question: How do I attach a document to an investigation case?
  - id: getCaseEvidenceAlert
    intent: Get an alert on a case's evidence
    question: Did a particular piece of evidence in a case raise an alert?
  - id: getCaseWorks
    intent: List work items on a case
    question: What work items have been assigned to a case?
  - id: postCaseWork
    intent: Add a work item to a case
    question: How do I assign a task to an investigation case?
  - id: postCasesMultiWorks
    intent: Submit work items for several cases at once
    question: Can I assign work items to many cases in one request?
  phrasing_ops: 8
  slug: alloy-com-cases-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Tenant-defined reference lists with versioning and activation.
  name: Alloy Custom Lists API
  phrasing_intents:
  - id: getCustomLists
    intent: List custom watchlists
    question: Which custom lists have I created?
  - id: postCustomList
    intent: Create a custom watchlist
    question: How do I build a new watchlist for screening?
  - id: getCustomList
    intent: Get a custom watchlist
    question: What does one of my custom lists contain?
  - id: patchCustomList
    intent: Update a custom watchlist
    question: Can I rename or edit an existing watchlist?
  - id: postCustomListVersion
    intent: Create a new version of a watchlist
    question: How do I publish a new version of a watchlist?
  - id: getCustomListVersion
    intent: Get a specific version of a watchlist
    question: Can I see what a watchlist looked like in a past version?
  - id: postCustomListActivateMajorVersion
    intent: Activate the major version of a watchlist
    question: How do I make the latest major version of a watchlist live?
  phrasing_ops: 7
  slug: alloy-com-custom-lists-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Entity groups and group-level evaluations.
  name: Alloy Groups API
  phrasing_intents:
  - id: getGroups
    intent: Get the groups an entity belongs to
    question: Which groups is a given entity a member of?
  - id: postGroupEvaluation
    intent: Run a group evaluation
    question: How do I run a group evaluation on a group?
  - id: postGroupNote
    intent: Add a note to a group
    question: Can I annotate a group with a note?
  phrasing_ops: 3
  slug: alloy-com-groups-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Built-in watchlist-style lists and list metadata.
  name: Alloy Lists API
  phrasing_intents:
  - id: getLists
    intent: List custom lists
    question: What custom lists have I created?
  - id: postList
    intent: Create a custom list
    question: How do I create a new watchlist?
  - id: getList
    intent: Get a custom list
    question: What items are on a particular list?
  - id: postListItem
    intent: Add items to a list
    question: How do I add a name to an existing watchlist?
  - id: putList
    intent: Replace a custom list
    question: How do I overwrite a whole watchlist?
  - id: putListMeta
    intent: Update a list's metadata
    question: Can I change the description of a watchlist?
  phrasing_ops: 6
  slug: alloy-com-lists-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Tenant-level parameters for evaluations and journeys.
  name: Alloy Parameters API
  phrasing_intents:
  - id: getParameters
    intent: Get the workflow parameters
    question: What parameters does a workflow use?
  phrasing_ops: 1
  slug: alloy-com-parameters-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Bulk re-evaluations across a portfolio of entities.
  name: Alloy Portfolio Evaluations API
  phrasing_intents:
  - id: postPortfolioEvaluation
    intent: Evaluate a portfolio
    question: How do I run a portfolio evaluation?
  - id: postPortfolioEvaluationRerun
    intent: Rerun a portfolio evaluation
    question: How do I rerun a portfolio evaluation?
  phrasing_ops: 2
  slug: alloy-com-portfolio-evaluations-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Custom attributes published from external systems and used in policy.
  name: Alloy Published Attributes API
  phrasing_intents:
  - id: getPublishedAttributes
    intent: List published attributes
    question: Which attributes have been published to my app?
  - id: postPublishedAttribute
    intent: Create a published attribute
    question: How do I publish a new attribute for my app?
  - id: getPublishedAttribute
    intent: Get a published attribute
    question: What are the details of one published attribute?
  - id: patchPublishedAttribute
    intent: Update a published attribute
    question: Can I rename or change a published attribute?
  - id: getPublishedAttributeValues
    intent: List values of a published attribute
    question: Which values have been submitted for a published attribute?
  - id: postPublishedAttributeValues
    intent: Submit values for a published attribute
    question: How do I submit values for a published attribute?
  phrasing_ops: 6
  slug: alloy-com-published-attributes-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Manual review notes and decisions on entities.
  name: Alloy Reviews API
  phrasing_intents:
  - id: getEntityReviews
    intent: List an entity's reviews
    question: What reviews have been run on a person or business?
  - id: postEntityReview
    intent: Create an entity review
    question: How do I start a new review on a person or business?
  - id: getEntityReview
    intent: Get one entity review
    question: What was the outcome of a specific review on an entity?
  - id: postEntityReviewNote
    intent: Add a note to an entity review
    question: How do I annotate a review with a note?
  phrasing_ops: 4
  slug: alloy-com-reviews-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Entity groups can be used to associate multiple Person and Business Entities together at the point of onboarding and update throughout the entity lifecycle.
  name: Alloy Entity Groups API
  phrasing_intents:
  - id: getEntityGroupsByEntityTokenOrExternalId
    intent: Get an entity group by token or external ID
    question: How do I look up an entity group when I only have its external ID?
  phrasing_ops: 1
  slug: alloy-com-entity-groups-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Manage transactions. These transactions are aggregated and decisioned through Transaction Monitoring workflows and evaluations.
  name: Alloy Transactions API
  phrasing_intents:
  - id: getTransactionsByTransactionId
    intent: Look up a transaction by ID
    question: How do I find a transaction when I only have its external ID?
  - id: patchTransactionsByTransactionId
    intent: Update a transaction
    question: How do I correct the amount or date on a transaction?
  phrasing_ops: 2
  slug: alloy-com-transactions-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Get Bank Account data with historical bank account snapshots and entity data.
  name: Alloy Bank Accounts API
  phrasing_intents:
  - id: postAccount
    intent: Create a bank account
    question: How do I add a new bank account to a customer's profile?
  - id: patchAccount
    intent: Update a bank account
    question: Can I update the details of a bank account after it's created?
  - id: getBankAccount
    intent: Get a bank account
    question: How do I look up a bank account by its token or external ID?
  phrasing_ops: 3
  slug: alloy-com-bank-accounts-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: The document upload API is a two-step process. First, the metadata for the document is specified, and the API returns a file identifier so the file can be streamed directly to the next endpoint. You’l
  name: Alloy Documents API
  phrasing_intents:
  - id: postDocument
    intent: Upload a document to the document store
    question: How do I upload a document to the document store without attaching it to an entity?
  - id: putDocument
    intent: Replace a document in the document store
    question: How do I replace a document in the document store by its token?
  - id: getEntityDocuments
    intent: List an entity's documents
    question: Which documents are on file for a person or business?
  - id: postEntityDocument
    intent: Upload a document to an entity
    question: How do I upload a document that belongs to a specific person or business?
  - id: getEntityDocument
    intent: Get one document on an entity
    question: What does a specific document on an entity look like?
  - id: patchEntityDocument
    intent: Update a document on an entity
    question: How do I update the details of a document already on an entity?
  - id: putEntityDocument
    intent: Replace a document on an entity
    question: How do I replace a document that is already attached to an entity?
  - id: postEntityDocumentNote
    intent: Add a note to an entity document
    question: How do I annotate a document on an entity with a note?
  phrasing_ops: 8
  slug: alloy-com-documents-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Entities are the center of the Alloy world. All evaluations, manual reviews, and documents are related to an entity whether or not you explicitly link them together in your API requests. This endpoint
  name: Alloy Entities API
  phrasing_intents:
  - id: postEntityPerson
    intent: Create a person entity
    question: How do I add a natural person to my entity database?
  - id: getEntityPerson
    intent: Get a person entity
    question: What details are stored on a person entity?
  - id: patchEntityPerson
    intent: Update a person entity
    question: Can I correct a person's address on an existing entity?
  - id: postEntityBusiness
    intent: Create a business entity
    question: How do I add a company as an entity?
  - id: getEntityBusiness
    intent: Get a business entity
    question: What details are stored on a business entity?
  - id: patchEntityBusiness
    intent: Update a business entity
    question: Can I correct a business's address on an existing entity?
  - id: getEntity
    intent: Get an entity
    question: Can I fetch any entity by its token regardless of type?
  - id: getEntityEvaluation
    intent: Get an entity evaluation
    question: What was the outcome of an evaluation on a person or business?
  phrasing_ops: 13
  slug: alloy-com-entities-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Evaluations are a core part of the Alloy world. In order to onboard a customer you can run an evaluation under a specific workflow, and that will create both the evaluation and, in most cases, the ent
  name: Alloy Evaluations API
  phrasing_intents:
  - id: postEvaluation
    intent: Run an evaluation on a person
    question: How do I run a KYC check on a person with just an email and phone?
  - id: getEvaluation
    intent: Get an evaluation result
    question: Has my evaluation finished and what was the outcome?
  - id: patchEvaluation
    intent: Update an evaluation
    question: Can I update an evaluation after it has started?
  - id: patchEvaluationAuditAccess
    intent: Grant audit access to an evaluation
    question: How do I let an auditor view an evaluation?
  - id: getParameters
    intent: See the inputs for a workflow
    question: What do I need to send to start an evaluation for a given workflow?
  phrasing_ops: 5
  slug: alloy-com-evaluations-api
- baseURL: https://api.alloy.co/v1
  baseurl_source: declared
  description: Events are how we receive ongoing data, including entities (persons, businesses), logins, bank accounts, and transactions.
  name: Alloy Events API
  phrasing_intents:
  - id: postEvent
    intent: Submit a monitoring event
    question: How do I send a login or transaction event into the monitoring pipeline?
  - id: getEventsSchema
    intent: Get the events schema
    question: What event types and fields does the events schema define?
  - id: getEvent
    intent: Get a monitoring event
    question: What happened in a specific monitoring event?
  - id: postEvents
    intent: Create a monitoring event
    question: How do I create a monitoring event from my own system?
  phrasing_ops: 4
  slug: alloy-com-events-api
- baseURL: https://alloy.co/v1
  baseurl_source: declared
  description: Investigations are reviewable items that contain Alerts for suspicious activities for Alloy's Ongoing Monitoring solution.
  name: Alloy Investigations API
  phrasing_intents:
  - id: getInvestigationsByInvestigationToken
    intent: Get an investigation by token
    question: How do I look up the details of one investigation?
  - id: getInvestigations
    intent: List investigations
    question: Which investigations are open?
  - id: postInvestigations
    intent: Create an investigation
    question: How do I open a new investigation?
  - id: postInvestigationNote
    intent: Add a note to an investigation
    question: How do I add a note to an investigation?
  - id: patchInvestigationEvidences
    intent: Update an investigation's evidences
    question: How do I update the evidences on an investigation?
  - id: putInvestigationPromote
    intent: Promote an investigation
    question: How do I promote an investigation to the next stage?
  - id: putInvestigationReview
    intent: Review an investigation
    question: How do I review an investigation?
  - id: putInvestigationsArchive
    intent: Archive investigations
    question: How do I archive an investigation that is finished?
  phrasing_ops: 24
  slug: alloy-com-investigations-api
- baseURL: https://alloy.co/v1
  baseurl_source: declared
  description: A Journey is a decision configuration that allows you to run multiple workflows.
  name: Alloy Journeys API
  phrasing_intents:
  - id: getJourneysByJourneyTokenApplicationsByJourneyApplicationToken
    intent: Get a journey application
    question: What data is stored on a journey application?
  - id: putJourneysByJourneyTokenApplicationsByJourneyApplicationToken
    intent: Update a journey application
    question: How do I send more documents to a journey application?
  - id: postJourneysByJourneyTokenApplications
    intent: Start a journey application
    question: How do I submit a person or business for a risk journey?
  - id: getJourneyApplicationNotes
    intent: List notes on a journey application
    question: What notes have been added to a journey application?
  - id: postJourneyApplicationNote
    intent: Add a note to a journey application
    question: How do I leave a note on a journey application?
  - id: postJourneyApplicationRerun
    intent: Rerun a journey application
    question: How do I rerun an application in a journey?
  - id: postJourneyApplicationReview
    intent: Submit a review of a journey application
    question: How do I submit a review for an application in a journey?
  - id: patchJourneyApplicationAuditAccess
    intent: Grant audit access to a journey application
    question: How do I give an auditor access to a journey application?
  phrasing_ops: 17
  slug: alloy-com-journeys-api
- baseURL: https://alloy.co/v1
  baseurl_source: declared
  description: These endpoints allow the API to be used by OAuth clients. They convert (application token) + (application secret) credentials into OAuth bearer tokens that can be used with any other API endpoint.
  name: Alloy OAuth API
  phrasing_intents:
  - id: postOauthBearer
    intent: Get a bearer token for the client credentials
    question: How do I exchange my application token and secret for a bearer token?
  - id: postOAuthValidate
    intent: Validate a bearer token
    question: How do I check that a bearer token is still valid?
  phrasing_ops: 2
  slug: alloy-com-oauth-api
artifact_total: 100
collections:
- collection_type: open
  name: Alloy Bank Accounts API
  slug: open-alloy-com-bank-accounts-api
- collection_type: open
  name: Alloy Bank Accounts Batches API
  slug: open-alloy-com-batches-api
- collection_type: open
  name: Alloy Bank Accounts Cases API
  slug: open-alloy-com-cases-api
- collection_type: open
  name: Alloy Bank Accounts Custom Lists API
  slug: open-alloy-com-custom-lists-api
- collection_type: open
  name: Alloy Bank Accounts Documents API
  slug: open-alloy-com-documents-api
- collection_type: open
  name: Alloy Bank Accounts Entities API
  slug: open-alloy-com-entities-api
- collection_type: open
  name: Alloy Identity Bank Accounts Entity Groups API
  slug: open-alloy-com-entity-groups-api
- collection_type: open
  name: Alloy Bank Accounts Evaluations API
  slug: open-alloy-com-evaluations-api
- collection_type: open
  name: Alloy Bank Accounts Events API
  slug: open-alloy-com-events-api
- collection_type: open
  name: Alloy Bank Accounts Groups API
  slug: open-alloy-com-groups-api
- collection_type: open
  name: Alloy Bank Accounts Investigations API
  slug: open-alloy-com-investigations-api
- collection_type: open
  name: Alloy Bank Accounts Journeys API
  slug: open-alloy-com-journeys-api
- collection_type: open
  name: Alloy Bank Accounts Lists API
  slug: open-alloy-com-lists-api
- collection_type: open
  name: Alloy Bank Accounts OAuth API
  slug: open-alloy-com-oauth-api
- collection_type: open
  name: Alloy Bank Accounts Parameters API
  slug: open-alloy-com-parameters-api
- collection_type: open
  name: Alloy Bank Accounts Portfolio Evaluations API
  slug: open-alloy-com-portfolio-evaluations-api
- collection_type: open
  name: Alloy Bank Accounts Published Attributes API
  slug: open-alloy-com-published-attributes-api
- collection_type: open
  name: Alloy Identity Bank Accounts Transactions API
  slug: open-alloy-com-transactions-api
- collection_type: open
  name: Alloy API
  slug: open-alloy
common:
- group: commercial
  href: https://artifacts.apis.io/alloy-com/finops/alloy-com-finops.yml
  title: ''
  type: FinOps
  url: finops/alloy-com-finops.yml
- group: operate
  href: https://artifacts.apis.io/alloy-com/rate-limits/alloy-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alloy-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alloy-com/plans/alloy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alloy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alloy-com/rules/alloy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/alloy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/alloy-com/rules/alloy-com-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/alloy-com-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/alloy-com/json-ld/alloy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alloy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/alloy-com/vocabulary/alloy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alloy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alloy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alloy-com/data-model/alloy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alloy-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/alloy-com/changelog/alloy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alloy-com-changelog.yml
- group: start
  href: https://artifacts.apis.io/alloy-com/sandbox/alloy-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alloy-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/alloy-com/errors/alloy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alloy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alloy-com/conformance/alloy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alloy-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/alloy-com/well-known/alloy-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alloy-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/alloy-com/well-known/alloy-com-alloy-docebosaas-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alloy-com-alloy-docebosaas-com-security.txt
- group: agent
  href: https://artifacts.apis.io/alloy-com/well-known/alloy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alloy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/alloy-com/hosts/alloy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alloy-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/alloy-com/integrations/alloy-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alloy-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alloy-com/vendors/alloy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alloy-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.alloy.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.alloy.com/about/press
- group: other
  href: https://artifacts.apis.io/alloy-com/capabilities/alloy-com-capability-edges.yml
  title: Alloy Business Capability Map
  type: CapabilityMap
  url: capabilities/alloy-com-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.alloy.com/public/docs/getting-started
- group: agent
  href: https://artifacts.apis.io/alloy-com/agentic-access/alloy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alloy-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alloy-com/security/alloy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alloy-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alloy-com/authentication/alloy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alloy-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.alloy.com/
- group: start
  title: ''
  type: Portal
  url: https://www.alloy.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://developer.alloy.com/public/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.alloy.com/public/reference
- group: start
  title: ''
  type: Login
  url: https://app.alloy.co/login/
- group: start
  title: ''
  type: Signup
  url: https://www.alloy.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alloy.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alloy.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alloy.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.alloy.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alloy.com/
- group: operate
  title: ''
  type: Support
  url: https://help.alloy.com
- group: company
  title: ''
  type: Blog
  url: https://www.alloy.com/blog
- group: build
  title: ''
  type: ContentLibrary
  url: https://www.alloy.com/content-library
- group: learn
  title: ''
  type: Training
  url: https://alloy.docebosaas.com/learn/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UseAlloy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alloy/
- group: commercial
  href: https://artifacts.apis.io/alloy-com/plans/alloy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alloy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alloy-com/rate-limits/alloy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alloy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alloy-com/finops/alloy-finops.yml
  title: ''
  type: FinOps
  url: finops/alloy-finops.yml
- group: auth
  title: ''
  type: Certifications
  url: ''
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.alloy.com/developer
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/useAlloy
- group: operate
  title: ''
  type: StatusPageAlt
  url: https://alloy.statuspage.io
- group: other
  title: ''
  type: X
  url: https://x.com/usealloy
- group: commercial
  href: https://artifacts.apis.io/alloy-com/terms/alloy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alloy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alloy-com/privacy/alloy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alloy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alloy-com/eligibility/alloy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alloy-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alloy-com/ai-preferences/alloy-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alloy-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alloy-com/data-license/alloy-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alloy-com-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: GET https://api.alloy.co/openapi.json returned 400 requiring OAuth bearer token
  evidence:
  - status: 400
    url: https://api.alloy.co/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-25'
description: Alloy is a New York-based identity decisioning platform that helps banks, credit unions, and fintechs onboard, monitor, and protect customers across KYC, KYB, AML, fraud, credit, and ongoing-monitoring use cases. The Alloy API exposes the platform's evaluations, journey applications, entities, events, documents, cases, investigations, lists, and webhooks for programmatic identity decisioning and ongoing risk monitoring.
examples:
- key_count: 8
  name: Alloy Evaluation Response
  slug: alloy-com-evaluation-response
- key_count: 2
  name: Alloy Event Request
  slug: alloy-com-event-request
- key_count: 7
  name: Alloy Journey Application Request
  slug: alloy-com-journey-application-request
- key_count: 7
  name: Alloy Person Evaluation Request
  slug: alloy-com-person-evaluation-request
features:
- description: Verify person and business identities against 270+ data sources across 195 markets.
  name: Identity
- description: Configurable Journeys orchestrate KYC, KYB, document verification, and step-up review for new customer acquisition.
  name: Onboarding
- description: Perpetual KYC and event-driven monitoring across logins, credential updates, transactions, and account changes.
  name: Ongoing Monitoring
- description: Machine-learning Fraud Signal and integrated device-risk providers detect fraud across onboarding and post-onboarding events.
  name: Fraud
- description: Credit underwriting and policy management with Journey- based decisioning.
  name: Credit
- description: Cases, evidences, and works support compliance review and dispute workflows.
  name: Case Management
- description: Investigation lifecycle with alerts tied to journey applications and assignable agents.
  name: Investigations
- description: Bring custom ML models and published attributes into Alloy workflows for tenant-specific decisioning logic.
  name: Custom Models and Attributes
- description: Real-time notifications for journey, case, and investigation events with Basic, HMAC, and OAuth 2.0 auth.
  name: Webhooks
- description: Web, iOS Webview, and Android Webview SDKs for embedding Alloy's document verification and step-up flows.
  name: SDKs
finops:
- has_sources: false
  method: generated
  name: Alloy Finops
  primary_unit: ''
  service_category: ''
  slug: alloy-com-finops
  template: true
- has_sources: false
  method: generated
  name: Alloy Finops
  primary_unit: ''
  service_category: API
  slug: alloy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alloy-com.png
integrations:
- description: Digital identity and device intelligence integration.
  name: Socure
- description: Device risk and fraud signals integration.
  name: Experian FraudNet
- description: Device risk integration.
  name: TruValidate (Iovation)
- description: Behavioral risk integration.
  name: NeuroID
- description: Behavioral biometrics integration.
  name: BioCatch
- description: Device risk and fraud signals integration.
  name: ThreatMetrix
- description: Identity provider integrations for Okta, Azure AD, ADFS, JumpCloud, and generic SAML 2.0.
  name: SAML SSO
- description: User provisioning integrations for Okta and Azure.
  name: SCIM
json_schemas:
- name: BankAccount
  property_count: 5
  slug: alloy-com-bank-account
- name: Batch
  property_count: 3
  slug: alloy-com-batch
- name: Alloy Business Entity
  property_count: 11
  slug: alloy-com-business-entity
- name: Case
  property_count: 4
  slug: alloy-com-case
- name: CustomList
  property_count: 4
  slug: alloy-com-custom-list
- name: Document
  property_count: 5
  slug: alloy-com-document
- name: Alloy Entity
  property_count: 13
  slug: alloy-com-entity
- name: EvaluationRequest
  property_count: 13
  slug: alloy-com-evaluation-request
- name: Evaluation
  property_count: 5
  slug: alloy-com-evaluation
- name: Alloy Evaluation
  property_count: 8
  slug: alloy-com-evaluation
- name: Event
  property_count: 5
  slug: alloy-com-event
- name: List
  property_count: 3
  slug: alloy-com-list
- name: Note
  property_count: 3
  slug: alloy-com-note
- name: PortfolioEvaluation
  property_count: 2
  slug: alloy-com-portfolio-evaluation
- name: Review
  property_count: 3
  slug: alloy-com-review
jsonld:
- class_count: 24
  name: Alloy Com Context
  property_count: 46
  slug: alloy-com-context
layout: provider
modified: '2026-08-08'
name: Alloy
nav: Providers
network: true
overview: 'Alloy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Batches API, Cases API, Custom Lists API, and 16 more. Tagged areas include Identity Decisioning, Identity Verification, KYC, KYB, and AML.


  The Alloy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Alloy''s developer surface includes changelog, sandbox, getting-started guide, authentication, developer portal, documentation, API reference, and 48 more developer resources.'
plans:
- name: Alloy Plans Pricing
  plan_count: 1
  slug: alloy-com-plans-pricing
- name: Alloy Plans Pricing
  plan_count: 2
  slug: alloy-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: Alloy Rate Limits
  slug: alloy-com-rate-limits
- limit_count: 3
  name: Alloy Rate Limits
  slug: alloy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Alloy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: alloy-com-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Alloy API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 3
  slug: alloy-com-rules
scopes:
- name: Alloy Scopes
  scope_count: 0
  slug: alloy-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.4
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.78
  coverage:
    artifact_dirs: 44
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 56.6
    developer_ergonomics: 80.8
    discoverability: 85.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alloy-com/alloy-com-2026-06-20T171540.png
security:
- kind: authentication
  name: Alloy Authentication
  slug: alloy-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Alloy Domain Security
  slug: alloy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: alloy-com-apply-and-review-journey
  slug: alloy-com-apply-and-review-journey
  url: https://artifacts.apis.io/alloy-com/skills/alloy-com-apply-and-review-journey.md
- name: alloy-com-bank-accounts-manage
  slug: alloy-com-bank-accounts-manage
  url: https://artifacts.apis.io/alloy-com/skills/alloy-com-bank-accounts-manage.md
slug: alloy-com
solutions:
- description: Identity and fraud platform for traditional financial institutions.
  name: Banks and Credit Unions
- description: Onboarding and risk platform for consumer and business fintechs.
  name: Fintechs
- description: Embedded finance program risk management for sponsor banks supporting fintech programs.
  name: Sponsor Banks
tags:
- Identity Decisioning
- Identity Verification
- KYC
- KYB
- AML
- Fraud Prevention
- Credit Underwriting
- Ongoing Monitoring
- Case Management
- Fintech
- Banking
use_cases:
- description: Verify individual consumers during account opening for banks, neobanks, and consumer fintechs.
  name: Consumer Onboarding (KYC)
- description: Verify businesses and beneficial owners for SMB banking, payments, and lending products.
  name: Business Onboarding (KYB)
- description: Screen against sanctions, PEP, and adverse-media lists and monitor ongoing activity for AML risk.
  name: AML Compliance
- description: Detect synthetic identity, account takeover, and transaction fraud across onboarding and post-onboarding.
  name: Fraud Prevention
- description: Run credit decisioning Journeys for lending and BNPL products.
  name: Credit Underwriting
- description: Sponsor banks orchestrate fintech program risk through configurable Journeys and ongoing monitoring.
  name: Embedded Finance Risk
- description: Continuously re-evaluate customers against fresh data using ongoing monitoring events.
  name: Perpetual KYC
website: https://www.alloy.com/
---
