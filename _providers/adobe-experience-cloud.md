---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 1
  name: Adobe Experience Cloud Agentic Access
  operation_count: 110
  slug: adobe-experience-cloud-agentic-access
  summary_line: 110 operations · 52 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.adobe.io
  baseurl_source: declared
  description: Adobe I/O Events enables developers to receive near-real-time notifications from Adobe services via webhooks and journal polling. Events are emitted when significant changes occur across Adobe Experie
  name: Adobe I/O Events
  slug: io-events
- baseURL: https://mc.adobe.io/{tenant}
  baseurl_source: declared
  description: Operations for managing Target activities (A/B, XT, MVT, AP)
  name: Adobe Experience Cloud Activities API
  phrasing_intents:
  - id: listActivities
    intent: List Target activities
    question: Which A/B tests and personalization activities are set up in our Adobe Target tenant?
  - id: createActivity
    intent: Create a Target activity
    question: Can I set up a new A/B test in Adobe Target through the API?
  - id: getActivity
    intent: Get a Target activity's configuration
    question: How can I see the experiences, audiences and metrics behind one specific activity?
  - id: updateActivity
    intent: Update a Target activity
    question: Can I rename an existing activity or change its priority?
  - id: deleteActivity
    intent: Delete a Target activity
    question: How do I permanently remove an old A/B test from Target?
  - id: updateActivityState
    intent: Activate, deactivate or archive an activity
    question: Can I pause a running A/B test without deleting it?
  phrasing_ops: 6
  slug: adobe-experience-cloud-activities-api
- baseURL: https://mc.adobe.io/{tenant}
  baseurl_source: declared
  description: Operations for managing Target audiences
  name: Adobe Experience Cloud Audiences API
  phrasing_intents:
  - id: listAudiences
    intent: List Target audiences
    question: Which audiences have we defined in Adobe Target?
  - id: createAudience
    intent: Create a Target audience
    question: How do I define a new audience with targeting rules in Target?
  - id: getAudience
    intent: Get an audience's targeting rules
    question: What conditions make up a specific Target audience?
  - id: updateAudience
    intent: Update a Target audience
    question: Can I change the targeting rules of an audience that already exists?
  - id: deleteAudience
    intent: Delete a Target audience
    question: Why can't I delete an audience that an active activity uses?
  phrasing_ops: 5
  slug: adobe-experience-cloud-audiences-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for batch data ingestion
  name: Adobe Experience Cloud Batches API
  phrasing_intents:
  - id: createBatch
    intent: Start a data ingestion batch
    question: How do I begin ingesting files into an Experience Platform dataset?
  - id: getBatch
    intent: Check a batch's ingestion status
    question: Did my data ingestion batch succeed or fail?
  phrasing_ops: 2
  slug: adobe-experience-cloud-batches-api
- baseURL: https://analytics.adobe.io
  baseurl_source: declared
  description: Operations for managing calculated metrics
  name: Adobe Experience Cloud Calculated Metrics API
  phrasing_intents:
  - id: listCalculatedMetrics
    intent: List calculated metrics
    question: Which calculated metrics can I use in Adobe Analytics?
  - id: createCalculatedMetric
    intent: Create a calculated metric
    question: How do I build a new calculated metric from a formula?
  - id: getCalculatedMetric
    intent: Get a calculated metric's definition
    question: What formula sits behind one particular calculated metric?
  - id: updateCalculatedMetric
    intent: Update a calculated metric
    question: Can I change the formula of an existing calculated metric?
  - id: deleteCalculatedMetric
    intent: Delete a calculated metric
    question: Can a deleted calculated metric be recovered?
  phrasing_ops: 5
  slug: adobe-experience-cloud-calculated-metrics-api
- baseURL: https://mc.adobe.io/{organization}
  baseurl_source: declared
  description: The Campaign API from Adobe Experience Cloud — 3 operation(s) for campaign.
  name: Adobe Experience Cloud Campaign API
  phrasing_intents:
  - id: listServices
    intent: List subscription services
    question: Which mailing lists or subscription topics exist in Adobe Campaign?
  - id: createService
    intent: Create a subscription service
    question: How do I set up a new newsletter or mailing list in Campaign?
  - id: getService
    intent: Get a subscription service
    question: What are the settings of one specific subscription service?
  - id: subscribeProfile
    intent: Subscribe a profile to a service
    question: Can I add an existing subscriber to a newsletter through the API?
  phrasing_ops: 4
  slug: adobe-experience-cloud-campaign-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing marketing campaigns
  name: Adobe Experience Cloud Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List marketing campaigns
    question: Which marketing campaigns are set up in Journey Optimizer?
  - id: createCampaign
    intent: Create a marketing campaign
    question: How do I launch a new email or push campaign to an audience?
  - id: getCampaign
    intent: Get a marketing campaign
    question: What is the full setup of one specific campaign?
  - id: deleteCampaign
    intent: Delete a campaign
    question: Can I delete a campaign that is still running?
  phrasing_ops: 4
  slug: adobe-experience-cloud-campaigns-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing XDM classes
  name: Adobe Experience Cloud Classes API
  phrasing_intents:
  - id: listClasses
    intent: List XDM classes
    question: Which XDM classes exist in our tenant's schema registry?
  phrasing_ops: 1
  slug: adobe-experience-cloud-classes-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing offer collections
  name: Adobe Experience Cloud Collections API
  phrasing_intents:
  - id: listCollections
    intent: List offer collections
    question: Which offer collections are defined for decisioning?
  - id: createCollection
    intent: Create an offer collection
    question: Can I group related offers into a collection using a filter?
  phrasing_ops: 2
  slug: adobe-experience-cloud-collections-api
- baseURL: https://mc.adobe.io/{organization}
  baseurl_source: declared
  description: Operations for managing email and landing page content
  name: Adobe Experience Cloud Content API
  phrasing_intents:
  - id: listEmails
    intent: List email deliveries
    question: Which email deliveries exist in Adobe Campaign and what status are they in?
  - id: getEmail
    intent: Get an email delivery's content
    question: Where can I see the HTML content and sender of one email delivery?
  phrasing_ops: 2
  slug: adobe-experience-cloud-content-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing reusable content templates
  name: Adobe Experience Cloud Content Templates API
  phrasing_intents:
  - id: listContentTemplates
    intent: List reusable content templates
    question: Which reusable templates do we have for email, push, SMS and in-app?
  - id: createContentTemplate
    intent: Create a reusable content template
    question: Can I save HTML as a reusable email template?
  phrasing_ops: 2
  slug: adobe-experience-cloud-content-templates-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing datasets in the Data Lake
  name: Adobe Experience Cloud Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: List datasets in the Data Catalog
    question: Which datasets are registered in our Experience Platform sandbox?
  - id: createDataset
    intent: Create a dataset from an XDM schema
    question: How do I create a dataset based on an existing XDM schema?
  - id: getDataset
    intent: Get a dataset's metadata
    question: What schema and settings does a specific dataset use?
  - id: deleteDataset
    intent: Delete a dataset and its batches
    question: Does deleting a dataset also remove its ingested batches?
  phrasing_ops: 4
  slug: adobe-experience-cloud-datasets-api
- baseURL: https://analytics.adobe.io
  baseurl_source: declared
  description: Operations for managing saved date ranges
  name: Adobe Experience Cloud Date Ranges API
  phrasing_intents:
  - id: listDateRanges
    intent: List saved date ranges
    question: Which saved date ranges can I reuse in Adobe Analytics reports?
  phrasing_ops: 1
  slug: adobe-experience-cloud-date-ranges-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing offer eligibility rules
  name: Adobe Experience Cloud Decision Rules API
  phrasing_intents:
  - id: listDecisionRules
    intent: List offer decision rules
    question: Which eligibility rules decide who sees our offers?
  - id: createDecisionRule
    intent: Create an offer decision rule
    question: Can I write a PQL condition to control offer eligibility?
  phrasing_ops: 2
  slug: adobe-experience-cloud-decision-rules-api
- baseURL: https://delivery.adobetarget.com
  baseurl_source: declared
  description: Operations for real-time content delivery
  name: Adobe Experience Cloud Delivery API
  phrasing_intents:
  - id: deliverExperiences
    intent: Fetch personalized content for mboxes
    question: How do I fetch personalized Target content for a page from my server?
  phrasing_ops: 1
  slug: adobe-experience-cloud-delivery-api
- baseURL: https://analytics.adobe.io
  baseurl_source: declared
  description: Operations for retrieving dimension metadata
  name: Adobe Experience Cloud Dimensions API
  phrasing_intents:
  - id: listDimensions
    intent: List dimensions for a report suite
    question: Which dimensions can I report on in a given report suite?
  phrasing_ops: 1
  slug: adobe-experience-cloud-dimensions-api
- baseURL: https://mc.adobe.io/{tenant}
  baseurl_source: declared
  description: Operations for managing environments
  name: Adobe Experience Cloud Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List Target environments
    question: Which development, staging and production environments does our Target tenant have?
  phrasing_ops: 1
  slug: adobe-experience-cloud-environments-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for identity namespace management
  name: Adobe Experience Cloud Identities API
  phrasing_intents:
  - id: listIdentityNamespaces
    intent: List identity namespaces
    question: Which identity namespaces like ECID, Email or Phone are available to us?
  - id: createIdentityNamespace
    intent: Create a custom identity namespace
    question: How do I add a custom identity type such as a loyalty ID?
  phrasing_ops: 2
  slug: adobe-experience-cloud-identities-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing customer journeys
  name: Adobe Experience Cloud Journeys API
  phrasing_intents:
  - id: listJourneys
    intent: List customer journeys
    question: Which customer journeys are configured in Journey Optimizer?
  - id: createJourney
    intent: Create a customer journey draft
    question: How do I build a new customer journey with entry conditions?
  - id: getJourney
    intent: Get a journey's full definition
    question: What activities and transitions make up a specific journey?
  - id: updateJourney
    intent: Update a draft journey
    question: Can I edit a journey after it's been published?
  - id: deleteJourney
    intent: Delete a draft or closed journey
    question: Can I delete a journey that is currently active?
  - id: publishJourney
    intent: Publish a journey to go live
    question: How do I make a draft journey live?
  - id: stopJourney
    intent: Stop an active journey
    question: What happens to profiles already in a journey when I stop it?
  phrasing_ops: 7
  slug: adobe-experience-cloud-journeys-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing channel messages
  name: Adobe Experience Cloud Messages API
  phrasing_intents:
  - id: listMessages
    intent: List channel messages
    question: Which email, push, SMS and in-app messages are configured?
  - id: createMessage
    intent: Create a channel message
    question: How do I set up a new push or SMS message configuration?
  - id: getMessage
    intent: Get a channel message
    question: What content and delivery settings does a specific message have?
  - id: deleteMessage
    intent: Delete a channel message
    question: Can I delete a message that an active journey still uses?
  phrasing_ops: 4
  slug: adobe-experience-cloud-messages-api
- baseURL: https://mc.adobe.io/{organization}
  baseurl_source: declared
  description: Operations for retrieving resource metadata
  name: Adobe Experience Cloud Metadata API
  phrasing_intents:
  - id: listMetadata
    intent: Discover custom resources and fields
    question: Which custom resources and extended profile attributes exist in our Campaign data model?
  phrasing_ops: 1
  slug: adobe-experience-cloud-metadata-api
- baseURL: https://analytics.adobe.io
  baseurl_source: declared
  description: Operations for retrieving metric metadata
  name: Adobe Experience Cloud Metrics API
  phrasing_intents:
  - id: listMetrics
    intent: List metrics for a report suite
    question: Which metrics can I use in a given report suite?
  phrasing_ops: 1
  slug: adobe-experience-cloud-metrics-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for offer decisioning
  name: Adobe Experience Cloud Offers API
  phrasing_intents:
  - id: listOffers
    intent: List decisioning offers in the offer library
    question: Which personalized and fallback offers are in our Journey Optimizer offer library?
  - id: createOffer
    intent: Create a personalized decisioning offer
    question: Can I create a personalized offer with eligibility rules for offer decisioning?
  - id: getOffer
    intent: Get a decisioning offer
    question: What eligibility rules and constraints apply to one offer in the offer library?
  - id: updateOffer
    intent: Update a decisioning offer
    question: Can I change the priority of an offer in the offer library?
  - id: deleteOffer
    intent: Delete a decisioning offer
    question: Why can't I delete an offer that an active decision uses?
  - id: getTargetOffers
    intent: List Target content offers
    question: Which HTML, JSON and redirect offers are configured in Adobe Target?
  - id: postTargetOffers
    intent: Create a Target content offer
    question: Can I create an HTML or redirect offer in Target through the API?
  - id: getTargetOffersByOfferId
    intent: Get a Target content offer
    question: Where can I see the content payload of one Target offer?
  phrasing_ops: 10
  slug: adobe-experience-cloud-offers-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing offer placements
  name: Adobe Experience Cloud Placements API
  phrasing_intents:
  - id: listPlacements
    intent: List offer placements
    question: Which channels and content formats can our offers be shown in?
  - id: createPlacement
    intent: Create an offer placement
    question: Can I define a new spot where offers display, like an email banner?
  phrasing_ops: 2
  slug: adobe-experience-cloud-placements-api
- baseURL: https://mc.adobe.io/{organization}
  baseurl_source: declared
  description: Operations for managing subscriber profiles
  name: Adobe Experience Cloud Profiles API
  phrasing_intents:
  - id: listProfiles
    intent: List Campaign subscriber profiles
    question: Can I find Campaign subscribers by email address?
  - id: createProfile
    intent: Create a Campaign subscriber profile
    question: How do I add a new subscriber to Adobe Campaign?
  - id: getProfile
    intent: Get a Campaign subscriber profile
    question: Where can I see all attributes of one subscriber by primary key?
  - id: updateProfile
    intent: Update fields on a Campaign profile
    question: Can I change just a subscriber's email without resending every field?
  - id: deleteProfile
    intent: Delete a Campaign subscriber profile
    question: Can a deleted Campaign subscriber be restored?
  - id: getProfileEntities
    intent: Look up a unified profile by identity
    question: How do I look up a person's unified Experience Platform profile from an email or ECID?
  phrasing_ops: 6
  slug: adobe-experience-cloud-profiles-api
- baseURL: https://analytics.adobe.io
  baseurl_source: declared
  description: Operations for managing Analysis Workspace projects
  name: Adobe Experience Cloud Projects API
  phrasing_intents:
  - id: listProjects
    intent: List Analysis Workspace projects
    question: Which Analysis Workspace projects can I access?
  - id: getProject
    intent: Get an Analysis Workspace project
    question: Where can I see the full definition of one Workspace project?
  phrasing_ops: 2
  slug: adobe-experience-cloud-projects-api
- baseURL: https://mc.adobe.io/{tenant}
  baseurl_source: declared
  description: Operations for managing enterprise properties
  name: Adobe Experience Cloud Properties API
  phrasing_intents:
  - id: listProperties
    intent: List Target enterprise properties
    question: Which enterprise properties control access to our Target activities and offers?
  phrasing_ops: 1
  slug: adobe-experience-cloud-properties-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for the Query Service
  name: Adobe Experience Cloud Queries API
  phrasing_intents:
  - id: listQueries
    intent: List submitted SQL queries
    question: Which SQL queries have been run against Query Service recently?
  - id: createQuery
    intent: Run a SQL query on the Data Lake
    question: How do I run SQL against my Experience Platform datasets?
  - id: getQuery
    intent: Check a submitted query's status
    question: Has my Query Service query finished yet?
  phrasing_ops: 3
  slug: adobe-experience-cloud-queries-api
- baseURL: https://analytics.adobe.io
  baseurl_source: declared
  description: Operations for managing report suites
  name: Adobe Experience Cloud Report Suites API
  phrasing_intents:
  - id: listReportSuites
    intent: List report suites
    question: Which Adobe Analytics report suites can I access?
  - id: getReportSuite
    intent: Get a report suite's configuration
    question: What currency and timezone is a report suite set to?
  phrasing_ops: 2
  slug: adobe-experience-cloud-report-suites-api
- baseURL: https://analytics.adobe.io
  baseurl_source: declared
  description: Operations for retrieving analytics report data
  name: Adobe Experience Cloud Reports API
  phrasing_intents:
  - id: getReport
    intent: Run an Analytics report
    question: How do I pull page views by day from Adobe Analytics?
  phrasing_ops: 1
  slug: adobe-experience-cloud-reports-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing platform sandboxes
  name: Adobe Experience Cloud Sandboxes API
  slug: adobe-experience-cloud-sandboxes-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Operations for managing XDM schemas via the Schema Registry
  name: Adobe Experience Cloud Schemas API
  phrasing_intents:
  - id: listSchemas
    intent: List XDM schemas
    question: Which XDM schemas are defined in our tenant?
  - id: createSchema
    intent: Create an XDM schema
    question: How do I create a schema based on an XDM class and field groups?
  - id: getSchema
    intent: Get an XDM schema's definition
    question: What fields and field groups does a specific schema contain?
  - id: updateSchema
    intent: Replace an XDM schema
    question: Can I replace an existing schema's whole definition?
  - id: deleteSchema
    intent: Delete an unused XDM schema
    question: Why can't I delete a schema that a dataset uses?
  phrasing_ops: 5
  slug: adobe-experience-cloud-schemas-api
- baseURL: https://analytics.adobe.io
  baseurl_source: contract
  description: Operations for managing analytics segments
  name: Adobe Experience Cloud Segments API
  phrasing_intents:
  - id: listSegments
    intent: List Analytics segments
    question: Which Adobe Analytics segments can I use in reports?
  - id: createSegment
    intent: Create an Analytics segment
    question: How do I build a new Analytics segment with container rules?
  - id: getSegment
    intent: Get an Analytics segment
    question: What rules make up a specific Analytics segment?
  - id: updateSegment
    intent: Update an Analytics segment
    question: Can I change the rules of an existing Analytics segment?
  - id: deleteSegment
    intent: Delete an Analytics segment
    question: Can a deleted Analytics segment be recovered?
  - id: listSegmentDefinitions
    intent: List Experience Platform audience segments
    question: Which PQL audience segment definitions exist in Experience Platform?
  - id: createSegmentDefinition
    intent: Create a PQL audience segment
    question: How do I define an audience with a Profile Query Language expression?
  - id: getSegmentDefinition
    intent: Get a PQL segment definition
    question: What PQL expression and merge policy does a platform segment definition use?
  phrasing_ops: 9
  slug: adobe-experience-cloud-segments-api
- baseURL: https://mc.adobe.io/{organization}
  baseurl_source: declared
  description: Operations for sending real-time transactional messages
  name: Adobe Experience Cloud Transactional Messages API
  phrasing_intents:
  - id: sendTransactionalMessage
    intent: Send a transactional message
    question: How do I send an order confirmation email triggered by an event?
  - id: getTransactionalMessageStatus
    intent: Check a transactional message's delivery
    question: Was a transactional message I already sent delivered?
  phrasing_ops: 2
  slug: adobe-experience-cloud-transactional-messages-api
- baseURL: https://analytics.adobe.io
  baseurl_source: declared
  description: Operations for managing analytics users
  name: Adobe Experience Cloud Users API
  phrasing_intents:
  - id: listUsers
    intent: List Analytics users
    question: Who has access to our Adobe Analytics company?
  - id: getUser
    intent: Get an Analytics user
    question: Is a particular user an admin in Adobe Analytics?
  phrasing_ops: 2
  slug: adobe-experience-cloud-users-api
- baseURL: https://mc.adobe.io/{organization}
  baseurl_source: declared
  description: Operations for managing automated workflows
  name: Adobe Experience Cloud Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List Campaign workflows
    question: Which workflows are configured in Adobe Campaign and what is their status?
  - id: getWorkflow
    intent: Get a Campaign workflow
    question: What activities and execution history does a specific workflow have?
  - id: executeWorkflowCommand
    intent: Start, pause, resume or stop a workflow
    question: Can I start or pause a Campaign workflow through the API?
  phrasing_ops: 3
  slug: adobe-experience-cloud-workflows-api
arazzos:
- description: List report suites, fetch one's configuration, then run a report against it.
  name: Adobe Analytics Report Suite Discovery
  slug: adobe-experience-cloud-analytics-report-suite-discovery-workflow
- description: Create an Analytics segment, confirm it, then run a report filtered by that segment.
  name: Adobe Analytics Segment-Filtered Report
  slug: adobe-experience-cloud-analytics-segment-report-workflow
- description: Create a subscriber profile, create a subscription service, then subscribe the profile to it.
  name: Adobe Campaign Profile Subscription
  slug: adobe-experience-cloud-campaign-profile-subscription-workflow
- description: Trigger a transactional message, then poll its delivery status until it leaves the pending state.
  name: Adobe Campaign Transactional Message
  slug: adobe-experience-cloud-campaign-transactional-message-workflow
- description: List Campaign workflows, fetch one by key, then start it with a workflow command.
  name: Adobe Campaign Workflow Execution
  slug: adobe-experience-cloud-campaign-workflow-execution-workflow
- description: Create a PQL segment definition, read it back, then confirm it appears in the segment list.
  name: Adobe Experience Platform Audience Segment Definition
  slug: adobe-experience-cloud-experience-platform-audience-segment-workflow
- description: Create a dataset, open a batch against it, then poll the batch until it finishes loading.
  name: Adobe Experience Platform Batch Ingestion
  slug: adobe-experience-cloud-experience-platform-batch-ingestion-workflow
- description: List identity namespaces, create a custom namespace, then look up a profile entity by identity.
  name: Adobe Experience Platform Identity and Profile Lookup
  slug: adobe-experience-cloud-experience-platform-identity-profile-lookup-workflow
- description: Submit a SQL query to Query Service, poll until it finishes, then list recent queries.
  name: Adobe Experience Platform Query Service Execution
  slug: adobe-experience-cloud-experience-platform-query-service-workflow
- description: Create an XDM schema, confirm it, then create and verify a dataset bound to it.
  name: Adobe Experience Platform Schema and Dataset Setup
  slug: adobe-experience-cloud-experience-platform-schema-dataset-setup-workflow
- description: Create a marketing campaign, confirm its configuration, then list campaigns to verify it.
  name: Adobe Journey Optimizer Campaign Launch
  slug: adobe-experience-cloud-journey-campaign-launch-workflow
- description: Create a draft journey, confirm it, publish it live, and optionally stop it again.
  name: Adobe Journey Optimizer Journey Create and Publish
  slug: adobe-experience-cloud-journey-create-publish-workflow
- description: Create a channel message, read it back, then list messages to confirm it.
  name: Adobe Journey Optimizer Message Authoring
  slug: adobe-experience-cloud-journey-message-authoring-workflow
- description: Create a personalized offer, read it back, then update its priority and content.
  name: Adobe Journey Optimizer Offer Decisioning
  slug: adobe-experience-cloud-journey-offer-decisioning-workflow
- description: Create an A/B activity, confirm its configuration, then activate it.
  name: Adobe Target AB Activity Lifecycle
  slug: adobe-experience-cloud-target-ab-activity-lifecycle-workflow
- description: Create a Target audience, create an offer, then assemble an A/B activity from them.
  name: Adobe Target Audience, Offer, and Activity Assembly
  slug: adobe-experience-cloud-target-audience-offer-activity-workflow
- description: List available offers, then fetch personalized content for a visitor session.
  name: Adobe Target Deliver Personalization
  slug: adobe-experience-cloud-target-deliver-personalization-workflow
artifact_total: 413
asyncapis:
- description: Adobe I/O Events enables developers to receive near-real-time notifications from Adobe services via webhooks and journal polling. Events are emitted when significant changes occur across Adobe Experie
  name: Adobe I/O Events
  slug: adobe-io-events-asyncapi
collections:
- collection_type: postman
  name: Adobe Experience Cloud Adobe Analytics 2.0 API
  slug: postman-adobe-analytics-api
- collection_type: postman
  name: Adobe Experience Cloud Adobe Campaign API
  slug: postman-adobe-campaign-api
- collection_type: postman
  name: Adobe Experience Cloud Adobe Experience Platform API
  slug: postman-adobe-experience-platform-api
- collection_type: postman
  name: Adobe Experience Cloud Adobe Journey Optimizer API
  slug: postman-adobe-journey-optimizer-api
- collection_type: postman
  name: Adobe Experience Cloud Adobe Target API
  slug: postman-adobe-target-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 API
  slug: open-adobe-analytics-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Campaign API
  slug: open-adobe-campaign-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities API
  slug: open-adobe-experience-cloud-activities-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Audiences API
  slug: open-adobe-experience-cloud-audiences-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Batches API
  slug: open-adobe-experience-cloud-batches-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Calculated Metrics API
  slug: open-adobe-experience-cloud-calculated-metrics-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Campaign API
  slug: open-adobe-experience-cloud-campaign-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Campaigns API
  slug: open-adobe-experience-cloud-campaigns-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Classes API
  slug: open-adobe-experience-cloud-classes-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Collections API
  slug: open-adobe-experience-cloud-collections-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Content API
  slug: open-adobe-experience-cloud-content-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Content Templates API
  slug: open-adobe-experience-cloud-content-templates-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Datasets API
  slug: open-adobe-experience-cloud-datasets-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Date Ranges API
  slug: open-adobe-experience-cloud-date-ranges-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Decision Rules API
  slug: open-adobe-experience-cloud-decision-rules-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Delivery API
  slug: open-adobe-experience-cloud-delivery-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Dimensions API
  slug: open-adobe-experience-cloud-dimensions-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Environments API
  slug: open-adobe-experience-cloud-environments-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Identities API
  slug: open-adobe-experience-cloud-identities-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Journeys API
  slug: open-adobe-experience-cloud-journeys-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Messages API
  slug: open-adobe-experience-cloud-messages-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Metadata API
  slug: open-adobe-experience-cloud-metadata-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Metrics API
  slug: open-adobe-experience-cloud-metrics-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Offers API
  slug: open-adobe-experience-cloud-offers-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Placements API
  slug: open-adobe-experience-cloud-placements-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Profiles API
  slug: open-adobe-experience-cloud-profiles-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Projects API
  slug: open-adobe-experience-cloud-projects-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Properties API
  slug: open-adobe-experience-cloud-properties-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Queries API
  slug: open-adobe-experience-cloud-queries-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Report Suites API
  slug: open-adobe-experience-cloud-report-suites-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Reports API
  slug: open-adobe-experience-cloud-reports-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Sandboxes API
  slug: open-adobe-experience-cloud-sandboxes-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Schemas API
  slug: open-adobe-experience-cloud-schemas-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Segments API
  slug: open-adobe-experience-cloud-segments-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Transactional Messages API
  slug: open-adobe-experience-cloud-transactional-messages-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Users API
  slug: open-adobe-experience-cloud-users-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Analytics 2.0 Activities Workflows API
  slug: open-adobe-experience-cloud-workflows-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Experience Platform API
  slug: open-adobe-experience-platform-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Journey Optimizer API
  slug: open-adobe-journey-optimizer-api
- collection_type: open
  name: Adobe Experience Cloud Adobe Target API
  slug: open-adobe-target-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.adobe.com/
- group: other
  href: https://artifacts.apis.io/adobe-experience-cloud/capabilities/adobe-experience-cloud-capability-edges.yml
  title: Adobe Experience Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/adobe-experience-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adobe-experience-cloud/agentic-access/adobe-experience-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adobe-experience-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adobe-experience-cloud/security/adobe-experience-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adobe-experience-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adobe-experience-cloud/security/adobe-experience-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adobe-experience-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adobe-experience-cloud/authentication/adobe-experience-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adobe-experience-cloud-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/adobe-experience-cloud/overview
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-analytics-report-suite-discovery-workflow.yml
  title: Adobe Analytics Report Suite Discovery
  type: Arazzo
  url: arazzo/adobe-experience-cloud-analytics-report-suite-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-analytics-segment-report-workflow.yml
  title: Adobe Analytics Segment-Filtered Report
  type: Arazzo
  url: arazzo/adobe-experience-cloud-analytics-segment-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-campaign-profile-subscription-workflow.yml
  title: Adobe Campaign Profile Subscription
  type: Arazzo
  url: arazzo/adobe-experience-cloud-campaign-profile-subscription-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-campaign-transactional-message-workflow.yml
  title: Adobe Campaign Transactional Message
  type: Arazzo
  url: arazzo/adobe-experience-cloud-campaign-transactional-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-campaign-workflow-execution-workflow.yml
  title: Adobe Campaign Workflow Execution
  type: Arazzo
  url: arazzo/adobe-experience-cloud-campaign-workflow-execution-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-experience-platform-audience-segment-workflow.yml
  title: Adobe Experience Platform Audience Segment Definition
  type: Arazzo
  url: arazzo/adobe-experience-cloud-experience-platform-audience-segment-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-experience-platform-batch-ingestion-workflow.yml
  title: Adobe Experience Platform Batch Ingestion
  type: Arazzo
  url: arazzo/adobe-experience-cloud-experience-platform-batch-ingestion-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-experience-platform-identity-profile-lookup-workflow.yml
  title: Adobe Experience Platform Identity and Profile Lookup
  type: Arazzo
  url: arazzo/adobe-experience-cloud-experience-platform-identity-profile-lookup-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-experience-platform-query-service-workflow.yml
  title: Adobe Experience Platform Query Service Execution
  type: Arazzo
  url: arazzo/adobe-experience-cloud-experience-platform-query-service-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-experience-platform-schema-dataset-setup-workflow.yml
  title: Adobe Experience Platform Schema and Dataset Setup
  type: Arazzo
  url: arazzo/adobe-experience-cloud-experience-platform-schema-dataset-setup-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-journey-campaign-launch-workflow.yml
  title: Adobe Journey Optimizer Campaign Launch
  type: Arazzo
  url: arazzo/adobe-experience-cloud-journey-campaign-launch-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-journey-create-publish-workflow.yml
  title: Adobe Journey Optimizer Journey Create and Publish
  type: Arazzo
  url: arazzo/adobe-experience-cloud-journey-create-publish-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-journey-message-authoring-workflow.yml
  title: Adobe Journey Optimizer Message Authoring
  type: Arazzo
  url: arazzo/adobe-experience-cloud-journey-message-authoring-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-journey-offer-decisioning-workflow.yml
  title: Adobe Journey Optimizer Offer Decisioning
  type: Arazzo
  url: arazzo/adobe-experience-cloud-journey-offer-decisioning-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-target-ab-activity-lifecycle-workflow.yml
  title: Adobe Target AB Activity Lifecycle
  type: Arazzo
  url: arazzo/adobe-experience-cloud-target-ab-activity-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-target-audience-offer-activity-workflow.yml
  title: Adobe Target Audience, Offer, and Activity Assembly
  type: Arazzo
  url: arazzo/adobe-experience-cloud-target-audience-offer-activity-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/arazzo/adobe-experience-cloud-target-deliver-personalization-workflow.yml
  title: Adobe Target Deliver Personalization
  type: Arazzo
  url: arazzo/adobe-experience-cloud-target-deliver-personalization-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/adobe-experience-cloud
- group: start
  title: ''
  type: Portal
  url: https://developer.adobe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/developer-console/docs/guides/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/apis/
- group: company
  title: ''
  type: Blog
  url: https://blog.developer.adobe.com/
- group: operate
  title: ''
  type: Support
  url: https://experienceleague.adobe.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adobe.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adobe.com/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adobe.com/
- group: start
  title: ''
  type: Console
  url: https://developer.adobe.com/console/
- group: start
  title: ''
  type: Signup
  url: https://developer.adobe.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.adobe.com/developer-console/docs/guides/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adobe
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AdobeDeveloperTV
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.adobe.com/events/docs/whats_new/
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/rules/adobe-experience-cloud-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/adobe-experience-cloud-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/vocabulary/adobe-experience-cloud-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/adobe-experience-cloud-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/json-ld/adobe-experience-cloud-analytics-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-experience-cloud-analytics-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/json-ld/adobe-experience-cloud-campaign-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-experience-cloud-campaign-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/json-ld/adobe-experience-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-experience-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/json-ld/adobe-experience-cloud-experience-platform-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-experience-cloud-experience-platform-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/json-ld/adobe-experience-cloud-io-events-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-experience-cloud-io-events-context.jsonld
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/json-ld/adobe-experience-cloud-journey-optimizer-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-experience-cloud-journey-optimizer-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/json-ld/adobe-experience-cloud-target-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-experience-cloud-target-api-context.jsonld
- group: agent
  href: https://artifacts.apis.io/adobe-experience-cloud/well-known/adobe-experience-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adobe-experience-cloud-well-known.yml
- group: auth
  href: https://artifacts.apis.io/adobe-experience-cloud/well-known/adobe-experience-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adobe-experience-cloud-security.txt
- group: auth
  href: https://artifacts.apis.io/adobe-experience-cloud/security/adobe-experience-cloud-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/adobe-experience-cloud-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/adobe-experience-cloud/packages/adobe-experience-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/adobe-experience-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/adobe-experience-cloud/packages/adobe-experience-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/adobe-experience-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/adobe-experience-cloud/cli/adobe-experience-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/adobe-experience-cloud-cli.yml
- group: agent
  href: https://artifacts.apis.io/adobe-experience-cloud/mcp/adobe-experience-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adobe-experience-cloud-mcp.yml
- group: build
  href: https://artifacts.apis.io/adobe-experience-cloud/mcp/adobe-experience-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/adobe-experience-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/adobe-experience-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/adobe-experience-cloud/llms/adobe-experience-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adobe-experience-cloud-llms.txt
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/conformance/adobe-experience-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adobe-experience-cloud-conformance.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/errors/adobe-experience-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adobe-experience-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/lifecycle/adobe-experience-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adobe-experience-cloud-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/adobe-experience-cloud/changelog/adobe-experience-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adobe-experience-cloud-changelog.yml
- group: auth
  href: https://artifacts.apis.io/adobe-experience-cloud/scopes/adobe-experience-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adobe-experience-cloud-scopes.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/conventions/adobe-experience-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adobe-experience-cloud-conventions.yml
- group: start
  href: https://artifacts.apis.io/adobe-experience-cloud/sandbox/adobe-experience-cloud-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/adobe-experience-cloud-sandbox.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/components/adobe-experience-cloud-components.yml
  title: ''
  type: Components
  url: components/adobe-experience-cloud-components.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/data-model/adobe-experience-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adobe-experience-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/adobe-experience-cloud/asyncapi/adobe-io-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/adobe-io-events-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/adobe-experience-cloud/plans/adobe-experience-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adobe-experience-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adobe-experience-cloud/rate-limits/adobe-experience-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adobe-experience-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adobe-experience-cloud/finops/adobe-experience-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/adobe-experience-cloud-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.adobe.com/apis/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/kinlaneapi/adobe-experience-cloud/overview
created: '2025-01-01'
description: Adobe Experience Cloud is an integrated suite of applications and services for digital marketing, analytics, advertising, and commerce. It provides tools for content management, personalization, customer journey orchestration, audience segmentation, real-time customer data platforms, offer decisioning, and cross-channel campaign execution, enabling organizations to deliver personalized customer experiences at scale.
examples:
- key_count: 8
  name: Adobe Experience Cloud Campaign
  slug: adobe-experience-cloud-campaign
- key_count: 8
  name: Adobe Experience Cloud Event
  slug: adobe-experience-cloud-event
- key_count: 8
  name: Adobe Experience Cloud Journey
  slug: adobe-experience-cloud-journey
- key_count: 8
  name: Adobe Experience Cloud Offer
  slug: adobe-experience-cloud-offer
- key_count: 8
  name: Adobe Experience Cloud Profile
  slug: adobe-experience-cloud-profile
- key_count: 8
  name: Adobe Experience Cloud Segment
  slug: adobe-experience-cloud-segment
- key_count: 7
  name: Analytics Api Calculated Metric Example
  slug: analytics-api-calculated-metric-example
- key_count: 3
  name: Analytics Api Calculated Metric List Example
  slug: analytics-api-calculated-metric-list-example
- key_count: 2
  name: Analytics Api Date Range List Example
  slug: analytics-api-date-range-list-example
- key_count: 5
  name: Analytics Api Dimension Example
  slug: analytics-api-dimension-example
- key_count: 5
  name: Analytics Api Metric Example
  slug: analytics-api-metric-example
- key_count: 5
  name: Analytics Api Project Example
  slug: analytics-api-project-example
- key_count: 2
  name: Analytics Api Project List Example
  slug: analytics-api-project-list-example
- key_count: 5
  name: Analytics Api Report Request Example
  slug: analytics-api-report-request-example
- key_count: 6
  name: Analytics Api Report Response Example
  slug: analytics-api-report-response-example
- key_count: 5
  name: Analytics Api Report Suite Example
  slug: analytics-api-report-suite-example
- key_count: 3
  name: Analytics Api Report Suite List Example
  slug: analytics-api-report-suite-list-example
- key_count: 7
  name: Analytics Api Segment Example
  slug: analytics-api-segment-example
- key_count: 3
  name: Analytics Api Segment List Example
  slug: analytics-api-segment-list-example
- key_count: 6
  name: Analytics Api User Example
  slug: analytics-api-user-example
- key_count: 3
  name: Analytics Api User List Example
  slug: analytics-api-user-list-example
- key_count: 6
  name: Campaign Api Email Example
  slug: campaign-api-email-example
- key_count: 1
  name: Campaign Api Email List Example
  slug: campaign-api-email-list-example
- key_count: 8
  name: Campaign Api Profile Example
  slug: campaign-api-profile-example
- key_count: 5
  name: Campaign Api Profile Input Example
  slug: campaign-api-profile-input-example
- key_count: 2
  name: Campaign Api Profile List Example
  slug: campaign-api-profile-list-example
- key_count: 5
  name: Campaign Api Service Example
  slug: campaign-api-service-example
- key_count: 3
  name: Campaign Api Service Input Example
  slug: campaign-api-service-input-example
- key_count: 1
  name: Campaign Api Service List Example
  slug: campaign-api-service-list-example
- key_count: 2
  name: Campaign Api Transactional Message Request Example
  slug: campaign-api-transactional-message-request-example
- key_count: 4
  name: Campaign Api Transactional Message Response Example
  slug: campaign-api-transactional-message-response-example
- key_count: 5
  name: Campaign Api Workflow Example
  slug: campaign-api-workflow-example
- key_count: 1
  name: Campaign Api Workflow List Example
  slug: campaign-api-workflow-list-example
- key_count: 4
  name: Experience Platform Api Batch Example
  slug: experience-platform-api-batch-example
- key_count: 1
  name: Experience Platform Api Class List Example
  slug: experience-platform-api-class-list-example
- key_count: 6
  name: Experience Platform Api Dataset Example
  slug: experience-platform-api-dataset-example
- key_count: 3
  name: Experience Platform Api Dataset Input Example
  slug: experience-platform-api-dataset-input-example
- key_count: 6
  name: Experience Platform Api Identity Namespace Example
  slug: experience-platform-api-identity-namespace-example
- key_count: 4
  name: Experience Platform Api Identity Namespace Input Example
  slug: experience-platform-api-identity-namespace-input-example
- key_count: 2
  name: Experience Platform Api Profile Entity Example
  slug: experience-platform-api-profile-entity-example
- key_count: 8
  name: Experience Platform Api Query Example
  slug: experience-platform-api-query-example
- key_count: 2
  name: Experience Platform Api Query List Example
  slug: experience-platform-api-query-list-example
- key_count: 5
  name: Experience Platform Api Sandbox Example
  slug: experience-platform-api-sandbox-example
- key_count: 1
  name: Experience Platform Api Sandbox List Example
  slug: experience-platform-api-sandbox-list-example
- key_count: 5
  name: Experience Platform Api Schema Example
  slug: experience-platform-api-schema-example
- key_count: 4
  name: Experience Platform Api Schema Input Example
  slug: experience-platform-api-schema-input-example
- key_count: 2
  name: Experience Platform Api Schema List Example
  slug: experience-platform-api-schema-list-example
- key_count: 6
  name: Experience Platform Api Segment Definition Example
  slug: experience-platform-api-segment-definition-example
- key_count: 5
  name: Experience Platform Api Segment Definition Input Example
  slug: experience-platform-api-segment-definition-input-example
- key_count: 2
  name: Experience Platform Api Segment Definition List Example
  slug: experience-platform-api-segment-definition-list-example
- key_count: 6
  name: Journey Optimizer Api Campaign Example
  slug: journey-optimizer-api-campaign-example
- key_count: 5
  name: Journey Optimizer Api Campaign Input Example
  slug: journey-optimizer-api-campaign-input-example
- key_count: 2
  name: Journey Optimizer Api Campaign List Example
  slug: journey-optimizer-api-campaign-list-example
- key_count: 3
  name: Journey Optimizer Api Collection Example
  slug: journey-optimizer-api-collection-example
- key_count: 2
  name: Journey Optimizer Api Collection Input Example
  slug: journey-optimizer-api-collection-input-example
- key_count: 1
  name: Journey Optimizer Api Collection List Example
  slug: journey-optimizer-api-collection-list-example
- key_count: 5
  name: Journey Optimizer Api Content Template Example
  slug: journey-optimizer-api-content-template-example
- key_count: 3
  name: Journey Optimizer Api Content Template Input Example
  slug: journey-optimizer-api-content-template-input-example
- key_count: 2
  name: Journey Optimizer Api Content Template List Example
  slug: journey-optimizer-api-content-template-list-example
- key_count: 4
  name: Journey Optimizer Api Decision Rule Example
  slug: journey-optimizer-api-decision-rule-example
- key_count: 3
  name: Journey Optimizer Api Decision Rule Input Example
  slug: journey-optimizer-api-decision-rule-input-example
- key_count: 1
  name: Journey Optimizer Api Decision Rule List Example
  slug: journey-optimizer-api-decision-rule-list-example
- key_count: 7
  name: Journey Optimizer Api Journey Example
  slug: journey-optimizer-api-journey-example
- key_count: 4
  name: Journey Optimizer Api Journey Input Example
  slug: journey-optimizer-api-journey-input-example
- key_count: 2
  name: Journey Optimizer Api Journey List Example
  slug: journey-optimizer-api-journey-list-example
- key_count: 5
  name: Journey Optimizer Api Message Example
  slug: journey-optimizer-api-message-example
- key_count: 3
  name: Journey Optimizer Api Message Input Example
  slug: journey-optimizer-api-message-input-example
- key_count: 2
  name: Journey Optimizer Api Message List Example
  slug: journey-optimizer-api-message-list-example
- key_count: 7
  name: Journey Optimizer Api Offer Example
  slug: journey-optimizer-api-offer-example
- key_count: 6
  name: Journey Optimizer Api Offer Input Example
  slug: journey-optimizer-api-offer-input-example
- key_count: 2
  name: Journey Optimizer Api Offer List Example
  slug: journey-optimizer-api-offer-list-example
- key_count: 4
  name: Journey Optimizer Api Placement Example
  slug: journey-optimizer-api-placement-example
- key_count: 3
  name: Journey Optimizer Api Placement Input Example
  slug: journey-optimizer-api-placement-input-example
- key_count: 1
  name: Journey Optimizer Api Placement List Example
  slug: journey-optimizer-api-placement-list-example
- key_count: 8
  name: Target Api Activity Example
  slug: target-api-activity-example
- key_count: 5
  name: Target Api Activity Input Example
  slug: target-api-activity-input-example
- key_count: 4
  name: Target Api Activity List Example
  slug: target-api-activity-list-example
- key_count: 4
  name: Target Api Audience Example
  slug: target-api-audience-example
- key_count: 3
  name: Target Api Audience Input Example
  slug: target-api-audience-input-example
- key_count: 4
  name: Target Api Audience List Example
  slug: target-api-audience-list-example
- key_count: 3
  name: Target Api Delivery Request Example
  slug: target-api-delivery-request-example
- key_count: 3
  name: Target Api Delivery Response Example
  slug: target-api-delivery-response-example
- key_count: 1
  name: Target Api Environment List Example
  slug: target-api-environment-list-example
- key_count: 5
  name: Target Api Offer Example
  slug: target-api-offer-example
- key_count: 3
  name: Target Api Offer Input Example
  slug: target-api-offer-input-example
- key_count: 4
  name: Target Api Offer List Example
  slug: target-api-offer-list-example
- key_count: 2
  name: Target Api Property List Example
  slug: target-api-property-list-example
features:
- description: Build and query unified customer profiles from multiple data sources using the Experience Platform APIs.
  name: Real-Time Customer Profiles
- description: Retrieve dimensional reports, calculated metrics, and segment data from Adobe Analytics via REST API.
  name: Analytics Reporting
- description: Create, manage, and retrieve results for A/B tests and automated personalization activities via Adobe Target API.
  name: A/B and Multivariate Testing
- description: Orchestrate email, SMS, push, and in-app campaigns programmatically using Adobe Campaign and Journey Optimizer APIs.
  name: Multi-Channel Campaign Execution
- description: Subscribe to near-real-time events from all Adobe Experience Cloud products via Adobe I/O Events.
  name: Webhook Event Streaming
- description: Manage offers, placements, and decisioning rules for personalized content delivery using Journey Optimizer APIs.
  name: Offer Decisioning
- description: Ingest batch and streaming data and register schemas using Experience Platform APIs.
  name: Data Ingestion and Schema Registry
- description: Resolve customer identities across devices and channels using Experience Platform Identity Service API.
  name: Identity Resolution
- description: Create and evaluate audience segments using Experience Platform Segmentation Service API.
  name: Audience Segmentation
- description: Secure all APIs using OAuth 2.0 server-to-server credentials via Adobe Developer Console.
  name: OAuth 2.0 and JWT Authentication
finops:
- has_sources: true
  method: generated
  name: Adobe Experience Cloud Finops
  primary_unit: ''
  service_category: Marketing + Analytics + DXP SaaS
  slug: adobe-experience-cloud-finops
  template: false
image: /assets/icons/adobe-experience-cloud.png
integrations:
- description: Sync customer data and campaign results between Adobe Experience Cloud and Salesforce CRM.
  name: Salesforce
- description: Ingest data from Azure Data Lake and Blob Storage into Adobe Experience Platform.
  name: Microsoft Azure
- description: Connect Google BigQuery datasets to Adobe Experience Platform for data ingestion and activation.
  name: Google BigQuery
- description: Integrate Workfront project management with Adobe Experience Cloud for content workflow automation.
  name: Workfront
- description: Sync lead data and campaign activities between Marketo Engage and Adobe Experience Cloud.
  name: Marketo Engage
- description: Connect ServiceNow customer data with Adobe Experience Cloud for unified customer service experiences.
  name: ServiceNow
- description: Connect Snowflake data warehouse to Experience Platform for federated audience composition.
  name: Snowflake
json_schemas:
- name: Adobe Experience Cloud Campaign
  property_count: 11
  slug: adobe-experience-cloud-campaign
- name: Adobe Experience Cloud Event
  property_count: 9
  slug: adobe-experience-cloud-event
- name: Adobe Experience Cloud Journey
  property_count: 11
  slug: adobe-experience-cloud-journey
- name: Adobe Experience Cloud Offer
  property_count: 14
  slug: adobe-experience-cloud-offer
- name: Adobe Experience Cloud Profile
  property_count: 10
  slug: adobe-experience-cloud-profile
- name: Adobe Experience Cloud Segment
  property_count: 14
  slug: adobe-experience-cloud-segment
- name: CalculatedMetricList
  property_count: 3
  slug: analytics-api-calculated-metric-list
- name: CalculatedMetric
  property_count: 7
  slug: analytics-api-calculated-metric
- name: DateRangeList
  property_count: 2
  slug: analytics-api-date-range-list
- name: Dimension
  property_count: 5
  slug: analytics-api-dimension
- name: Metric
  property_count: 5
  slug: analytics-api-metric
- name: ProjectList
  property_count: 2
  slug: analytics-api-project-list
- name: Project
  property_count: 5
  slug: analytics-api-project
- name: ReportRequest
  property_count: 5
  slug: analytics-api-report-request
- name: ReportResponse
  property_count: 6
  slug: analytics-api-report-response
- name: ReportSuiteList
  property_count: 3
  slug: analytics-api-report-suite-list
- name: ReportSuite
  property_count: 5
  slug: analytics-api-report-suite
- name: SegmentList
  property_count: 3
  slug: analytics-api-segment-list
- name: Segment
  property_count: 7
  slug: analytics-api-segment
- name: UserList
  property_count: 3
  slug: analytics-api-user-list
- name: User
  property_count: 6
  slug: analytics-api-user
- name: EmailList
  property_count: 1
  slug: campaign-api-email-list
- name: Email
  property_count: 6
  slug: campaign-api-email
- name: ProfileInput
  property_count: 5
  slug: campaign-api-profile-input
- name: ProfileList
  property_count: 2
  slug: campaign-api-profile-list
- name: Profile
  property_count: 8
  slug: campaign-api-profile
- name: ServiceInput
  property_count: 3
  slug: campaign-api-service-input
- name: ServiceList
  property_count: 1
  slug: campaign-api-service-list
- name: Service
  property_count: 5
  slug: campaign-api-service
- name: TransactionalMessageRequest
  property_count: 2
  slug: campaign-api-transactional-message-request
- name: TransactionalMessageResponse
  property_count: 4
  slug: campaign-api-transactional-message-response
- name: WorkflowList
  property_count: 1
  slug: campaign-api-workflow-list
- name: Workflow
  property_count: 5
  slug: campaign-api-workflow
- name: Batch
  property_count: 4
  slug: experience-platform-api-batch
- name: ClassList
  property_count: 1
  slug: experience-platform-api-class-list
- name: DatasetInput
  property_count: 3
  slug: experience-platform-api-dataset-input
- name: Dataset
  property_count: 6
  slug: experience-platform-api-dataset
- name: IdentityNamespaceInput
  property_count: 4
  slug: experience-platform-api-identity-namespace-input
- name: IdentityNamespace
  property_count: 6
  slug: experience-platform-api-identity-namespace
- name: ProfileEntity
  property_count: 2
  slug: experience-platform-api-profile-entity
- name: QueryList
  property_count: 2
  slug: experience-platform-api-query-list
- name: Query
  property_count: 8
  slug: experience-platform-api-query
- name: SandboxList
  property_count: 1
  slug: experience-platform-api-sandbox-list
- name: Sandbox
  property_count: 5
  slug: experience-platform-api-sandbox
- name: SchemaInput
  property_count: 4
  slug: experience-platform-api-schema-input
- name: SchemaList
  property_count: 2
  slug: experience-platform-api-schema-list
- name: Schema
  property_count: 5
  slug: experience-platform-api-schema
- name: SegmentDefinitionInput
  property_count: 5
  slug: experience-platform-api-segment-definition-input
- name: SegmentDefinitionList
  property_count: 2
  slug: experience-platform-api-segment-definition-list
- name: SegmentDefinition
  property_count: 6
  slug: experience-platform-api-segment-definition
- name: CampaignInput
  property_count: 5
  slug: journey-optimizer-api-campaign-input
- name: CampaignList
  property_count: 2
  slug: journey-optimizer-api-campaign-list
- name: Campaign
  property_count: 6
  slug: journey-optimizer-api-campaign
- name: CollectionInput
  property_count: 2
  slug: journey-optimizer-api-collection-input
- name: CollectionList
  property_count: 1
  slug: journey-optimizer-api-collection-list
- name: Collection
  property_count: 3
  slug: journey-optimizer-api-collection
- name: ContentTemplateInput
  property_count: 3
  slug: journey-optimizer-api-content-template-input
- name: ContentTemplateList
  property_count: 2
  slug: journey-optimizer-api-content-template-list
- name: ContentTemplate
  property_count: 5
  slug: journey-optimizer-api-content-template
- name: DecisionRuleInput
  property_count: 3
  slug: journey-optimizer-api-decision-rule-input
- name: DecisionRuleList
  property_count: 1
  slug: journey-optimizer-api-decision-rule-list
- name: DecisionRule
  property_count: 4
  slug: journey-optimizer-api-decision-rule
- name: JourneyInput
  property_count: 4
  slug: journey-optimizer-api-journey-input
- name: JourneyList
  property_count: 2
  slug: journey-optimizer-api-journey-list
- name: Journey
  property_count: 7
  slug: journey-optimizer-api-journey
- name: MessageInput
  property_count: 3
  slug: journey-optimizer-api-message-input
- name: MessageList
  property_count: 2
  slug: journey-optimizer-api-message-list
- name: Message
  property_count: 5
  slug: journey-optimizer-api-message
- name: OfferInput
  property_count: 6
  slug: journey-optimizer-api-offer-input
- name: OfferList
  property_count: 2
  slug: journey-optimizer-api-offer-list
- name: Offer
  property_count: 7
  slug: journey-optimizer-api-offer
- name: PlacementInput
  property_count: 3
  slug: journey-optimizer-api-placement-input
- name: PlacementList
  property_count: 1
  slug: journey-optimizer-api-placement-list
- name: Placement
  property_count: 4
  slug: journey-optimizer-api-placement
- name: ActivityInput
  property_count: 5
  slug: target-api-activity-input
- name: ActivityList
  property_count: 4
  slug: target-api-activity-list
- name: Activity
  property_count: 8
  slug: target-api-activity
- name: AudienceInput
  property_count: 3
  slug: target-api-audience-input
- name: AudienceList
  property_count: 4
  slug: target-api-audience-list
- name: Audience
  property_count: 4
  slug: target-api-audience
- name: DeliveryRequest
  property_count: 3
  slug: target-api-delivery-request
- name: DeliveryResponse
  property_count: 3
  slug: target-api-delivery-response
- name: EnvironmentList
  property_count: 1
  slug: target-api-environment-list
- name: OfferInput
  property_count: 3
  slug: target-api-offer-input
- name: OfferList
  property_count: 4
  slug: target-api-offer-list
- name: Offer
  property_count: 5
  slug: target-api-offer
- name: PropertyList
  property_count: 2
  slug: target-api-property-list
json_structures:
- name: Adobe Experience Cloud Campaign
  property_count: 11
  slug: adobe-experience-cloud-campaign
- name: Adobe Experience Cloud Event
  property_count: 9
  slug: adobe-experience-cloud-event
- name: Adobe Experience Cloud Journey
  property_count: 11
  slug: adobe-experience-cloud-journey
- name: Adobe Experience Cloud Offer
  property_count: 14
  slug: adobe-experience-cloud-offer
- name: Adobe Experience Cloud Profile
  property_count: 10
  slug: adobe-experience-cloud-profile
- name: Adobe Experience Cloud Segment
  property_count: 14
  slug: adobe-experience-cloud-segment
- name: Analytics Api Calculated Metric List Structure
  property_count: 3
  slug: analytics-api-calculated-metric-list-structure
- name: Analytics Api Calculated Metric Structure
  property_count: 7
  slug: analytics-api-calculated-metric-structure
- name: Analytics Api Date Range List Structure
  property_count: 2
  slug: analytics-api-date-range-list-structure
- name: Analytics Api Dimension Structure
  property_count: 5
  slug: analytics-api-dimension-structure
- name: Analytics Api Metric Structure
  property_count: 5
  slug: analytics-api-metric-structure
- name: Analytics Api Project List Structure
  property_count: 2
  slug: analytics-api-project-list-structure
- name: Analytics Api Project Structure
  property_count: 5
  slug: analytics-api-project-structure
- name: Analytics Api Report Request Structure
  property_count: 5
  slug: analytics-api-report-request-structure
- name: Analytics Api Report Response Structure
  property_count: 6
  slug: analytics-api-report-response-structure
- name: Analytics Api Report Suite List Structure
  property_count: 3
  slug: analytics-api-report-suite-list-structure
- name: Analytics Api Report Suite Structure
  property_count: 5
  slug: analytics-api-report-suite-structure
- name: Analytics Api Segment List Structure
  property_count: 3
  slug: analytics-api-segment-list-structure
- name: Analytics Api Segment Structure
  property_count: 7
  slug: analytics-api-segment-structure
- name: Analytics Api User List Structure
  property_count: 3
  slug: analytics-api-user-list-structure
- name: Analytics Api User Structure
  property_count: 6
  slug: analytics-api-user-structure
- name: Campaign Api Email List Structure
  property_count: 1
  slug: campaign-api-email-list-structure
- name: Campaign Api Email Structure
  property_count: 6
  slug: campaign-api-email-structure
- name: Campaign Api Profile Input Structure
  property_count: 5
  slug: campaign-api-profile-input-structure
- name: Campaign Api Profile List Structure
  property_count: 2
  slug: campaign-api-profile-list-structure
- name: Campaign Api Profile Structure
  property_count: 8
  slug: campaign-api-profile-structure
- name: Campaign Api Service Input Structure
  property_count: 3
  slug: campaign-api-service-input-structure
- name: Campaign Api Service List Structure
  property_count: 1
  slug: campaign-api-service-list-structure
- name: Campaign Api Service Structure
  property_count: 5
  slug: campaign-api-service-structure
- name: Campaign Api Transactional Message Request Structure
  property_count: 2
  slug: campaign-api-transactional-message-request-structure
- name: Campaign Api Transactional Message Response Structure
  property_count: 4
  slug: campaign-api-transactional-message-response-structure
- name: Campaign Api Workflow List Structure
  property_count: 1
  slug: campaign-api-workflow-list-structure
- name: Campaign Api Workflow Structure
  property_count: 5
  slug: campaign-api-workflow-structure
- name: Experience Platform Api Batch Structure
  property_count: 4
  slug: experience-platform-api-batch-structure
- name: Experience Platform Api Class List Structure
  property_count: 1
  slug: experience-platform-api-class-list-structure
- name: Experience Platform Api Dataset Input Structure
  property_count: 3
  slug: experience-platform-api-dataset-input-structure
- name: Experience Platform Api Dataset Structure
  property_count: 6
  slug: experience-platform-api-dataset-structure
- name: Experience Platform Api Identity Namespace Input Structure
  property_count: 4
  slug: experience-platform-api-identity-namespace-input-structure
- name: Experience Platform Api Identity Namespace Structure
  property_count: 6
  slug: experience-platform-api-identity-namespace-structure
- name: Experience Platform Api Profile Entity Structure
  property_count: 2
  slug: experience-platform-api-profile-entity-structure
- name: Experience Platform Api Query List Structure
  property_count: 2
  slug: experience-platform-api-query-list-structure
- name: Experience Platform Api Query Structure
  property_count: 8
  slug: experience-platform-api-query-structure
- name: Experience Platform Api Sandbox List Structure
  property_count: 1
  slug: experience-platform-api-sandbox-list-structure
- name: Experience Platform Api Sandbox Structure
  property_count: 4
  slug: experience-platform-api-sandbox-structure
- name: Experience Platform Api Schema Input Structure
  property_count: 4
  slug: experience-platform-api-schema-input-structure
- name: Experience Platform Api Schema List Structure
  property_count: 2
  slug: experience-platform-api-schema-list-structure
- name: Experience Platform Api Schema Structure
  property_count: 5
  slug: experience-platform-api-schema-structure
- name: Experience Platform Api Segment Definition Input Structure
  property_count: 5
  slug: experience-platform-api-segment-definition-input-structure
- name: Experience Platform Api Segment Definition List Structure
  property_count: 2
  slug: experience-platform-api-segment-definition-list-structure
- name: Experience Platform Api Segment Definition Structure
  property_count: 6
  slug: experience-platform-api-segment-definition-structure
- name: Journey Optimizer Api Campaign Input Structure
  property_count: 5
  slug: journey-optimizer-api-campaign-input-structure
- name: Journey Optimizer Api Campaign List Structure
  property_count: 2
  slug: journey-optimizer-api-campaign-list-structure
- name: Journey Optimizer Api Campaign Structure
  property_count: 6
  slug: journey-optimizer-api-campaign-structure
- name: Journey Optimizer Api Collection Input Structure
  property_count: 2
  slug: journey-optimizer-api-collection-input-structure
- name: Journey Optimizer Api Collection List Structure
  property_count: 1
  slug: journey-optimizer-api-collection-list-structure
- name: Journey Optimizer Api Collection Structure
  property_count: 3
  slug: journey-optimizer-api-collection-structure
- name: Journey Optimizer Api Content Template Input Structure
  property_count: 3
  slug: journey-optimizer-api-content-template-input-structure
- name: Journey Optimizer Api Content Template List Structure
  property_count: 2
  slug: journey-optimizer-api-content-template-list-structure
- name: Journey Optimizer Api Content Template Structure
  property_count: 5
  slug: journey-optimizer-api-content-template-structure
- name: Journey Optimizer Api Decision Rule Input Structure
  property_count: 3
  slug: journey-optimizer-api-decision-rule-input-structure
- name: Journey Optimizer Api Decision Rule List Structure
  property_count: 1
  slug: journey-optimizer-api-decision-rule-list-structure
- name: Journey Optimizer Api Decision Rule Structure
  property_count: 4
  slug: journey-optimizer-api-decision-rule-structure
- name: Journey Optimizer Api Journey Input Structure
  property_count: 4
  slug: journey-optimizer-api-journey-input-structure
- name: Journey Optimizer Api Journey List Structure
  property_count: 2
  slug: journey-optimizer-api-journey-list-structure
- name: Journey Optimizer Api Journey Structure
  property_count: 7
  slug: journey-optimizer-api-journey-structure
- name: Journey Optimizer Api Message Input Structure
  property_count: 3
  slug: journey-optimizer-api-message-input-structure
- name: Journey Optimizer Api Message List Structure
  property_count: 2
  slug: journey-optimizer-api-message-list-structure
- name: Journey Optimizer Api Message Structure
  property_count: 5
  slug: journey-optimizer-api-message-structure
- name: Journey Optimizer Api Offer Input Structure
  property_count: 6
  slug: journey-optimizer-api-offer-input-structure
- name: Journey Optimizer Api Offer List Structure
  property_count: 2
  slug: journey-optimizer-api-offer-list-structure
- name: Journey Optimizer Api Offer Structure
  property_count: 7
  slug: journey-optimizer-api-offer-structure
- name: Journey Optimizer Api Placement Input Structure
  property_count: 3
  slug: journey-optimizer-api-placement-input-structure
- name: Journey Optimizer Api Placement List Structure
  property_count: 1
  slug: journey-optimizer-api-placement-list-structure
- name: Journey Optimizer Api Placement Structure
  property_count: 4
  slug: journey-optimizer-api-placement-structure
- name: Target Api Activity Input Structure
  property_count: 5
  slug: target-api-activity-input-structure
- name: Target Api Activity List Structure
  property_count: 4
  slug: target-api-activity-list-structure
- name: Target Api Activity Structure
  property_count: 8
  slug: target-api-activity-structure
- name: Target Api Audience Input Structure
  property_count: 3
  slug: target-api-audience-input-structure
- name: Target Api Audience List Structure
  property_count: 4
  slug: target-api-audience-list-structure
- name: Target Api Audience Structure
  property_count: 4
  slug: target-api-audience-structure
- name: Target Api Delivery Request Structure
  property_count: 3
  slug: target-api-delivery-request-structure
- name: Target Api Delivery Response Structure
  property_count: 3
  slug: target-api-delivery-response-structure
- name: Target Api Environment List Structure
  property_count: 1
  slug: target-api-environment-list-structure
- name: Target Api Offer Input Structure
  property_count: 3
  slug: target-api-offer-input-structure
- name: Target Api Offer List Structure
  property_count: 4
  slug: target-api-offer-list-structure
- name: Target Api Offer Structure
  property_count: 5
  slug: target-api-offer-structure
- name: Target Api Property List Structure
  property_count: 2
  slug: target-api-property-list-structure
jsonld:
- class_count: 18
  name: Adobe Experience Cloud Analytics Api Context
  property_count: 34
  slug: adobe-experience-cloud-analytics-api-context
- class_count: 14
  name: Adobe Experience Cloud Campaign Api Context
  property_count: 20
  slug: adobe-experience-cloud-campaign-api-context
- class_count: 7
  name: Adobe Experience Cloud Context
  property_count: 11
  slug: adobe-experience-cloud-context
- class_count: 20
  name: Adobe Experience Cloud Experience Platform Api Context
  property_count: 37
  slug: adobe-experience-cloud-experience-platform-api-context
- class_count: 10
  name: Adobe Experience Cloud Io Events Context
  property_count: 122
  slug: adobe-experience-cloud-io-events-context
- class_count: 27
  name: Adobe Experience Cloud Journey Optimizer Api Context
  property_count: 28
  slug: adobe-experience-cloud-journey-optimizer-api-context
- class_count: 15
  name: Adobe Experience Cloud Target Api Context
  property_count: 28
  slug: adobe-experience-cloud-target-api-context
layout: provider
mcp_servers:
- description: 'Adobe ships REMOTE, Adobe-hosted MCP servers for Experience Cloud. There are three distinct hosts: aa-mcp.adobe.io (Adobe Analytics), cja-mcp.adobe.io (Customer Journey Analytics), and mcp.adobeaemclo'
  name: Adobe Experience Cloud MCP Server
  slug: adobe-experience-cloud-mcp-yml
modified: '2026-08-13'
name: Adobe Experience Cloud
nav: Providers
network: true
overview: 'Adobe Experience Cloud publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Adobe I/O Events, Activities API, Audiences API, and 33 more. Tagged areas include Analytics, Customer Experience, Digital Marketing, Personalization, and Campaign Management.


  The Adobe Experience Cloud catalog on APIs.io includes 1 event-driven AsyncAPI specification, 7 JSON-LD contexts, and 3 Spectral governance rulesets.


  Adobe Experience Cloud''s developer surface includes authentication, developer portal, documentation, engineering blog, support, developer console, signup flow, and 66 more developer resources.'
plans:
- name: Adobe Experience Cloud Plans Pricing
  plan_count: 5
  slug: adobe-experience-cloud-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 8
  name: Adobe Experience Cloud Rate Limits
  slug: adobe-experience-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Adobe Experience Cloud — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: adobe-experience-cloud-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Adobe Experience Cloud — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: adobe-experience-cloud-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Adobe Experience Cloud API Rules
  rule_count: 37
  severity_counts:
    error: 16
    hint: 0
    info: 3
    warn: 18
  slug: adobe-experience-cloud-spectral-rules
scopes:
- name: Adobe Experience Cloud Scopes
  scope_count: 16
  slug: adobe-experience-cloud-scopes
  summary_line: 16 scopes
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 58.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.61
  coverage:
    artifact_dirs: 42
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 70.5
    developer_ergonomics: 75.0
    discoverability: 80.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/adobe-experience-cloud/adobe-experience-cloud-2026-06-20T164907.png
security:
- kind: authentication
  name: Adobe Experience Cloud Authentication
  slug: adobe-experience-cloud-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Adobe Experience Cloud Domain Security
  slug: adobe-experience-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adobe Experience Cloud Vulnerability Disclosure
  slug: adobe-experience-cloud-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 11
skills:
- name: aa-conversion-funnel-analysis
  slug: adobe-experience-cloud-aa-conversion-funnel-analysis
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-aa-conversion-funnel-analysis.md
- name: aa-executive-briefing
  slug: adobe-experience-cloud-aa-executive-briefing
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-aa-executive-briefing.md
- name: aa-kpi-pulse
  slug: adobe-experience-cloud-aa-kpi-pulse
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-aa-kpi-pulse.md
- name: aa-segment-performance-comparator
  slug: adobe-experience-cloud-aa-segment-performance-comparator
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-aa-segment-performance-comparator.md
- name: aa-top-movers-watchlist
  slug: adobe-experience-cloud-aa-top-movers-watchlist
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-aa-top-movers-watchlist.md
- name: cja-dimension-analysis
  slug: adobe-experience-cloud-cja-dimension-analysis
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-cja-dimension-analysis.md
- name: cja-executive-briefing
  slug: adobe-experience-cloud-cja-executive-briefing
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-cja-executive-briefing.md
- name: cja-funnel-health-check
  slug: adobe-experience-cloud-cja-funnel-health-check
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-cja-funnel-health-check.md
- name: cja-kpi-pulse
  slug: adobe-experience-cloud-cja-kpi-pulse
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-cja-kpi-pulse.md
- name: cja-segment-performance-comparator
  slug: adobe-experience-cloud-cja-segment-performance-comparator
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-cja-segment-performance-comparator.md
- name: cja-top-movers-watchlist
  slug: adobe-experience-cloud-cja-top-movers-watchlist
  url: https://artifacts.apis.io/adobe-experience-cloud/skills/adobe-experience-cloud-cja-top-movers-watchlist.md
slug: adobe-experience-cloud
tags:
- Analytics
- Customer Experience
- Digital Marketing
- Personalization
- Campaign Management
- Journey Orchestration
use_cases:
- description: Ingest data from multiple sources, resolve identities, and activate unified customer profiles for personalization.
  name: Customer Data Platform
- description: Automate campaign creation, scheduling, and execution across email, SMS, and push channels using Campaign and Journey Optimizer APIs.
  name: Marketing Automation
- description: Extract Adobe Analytics data into custom dashboards, BI tools, and data warehouses via the Analytics 2.0 API.
  name: Digital Analytics Reporting
- description: Deliver personalized content and offers in real time using Adobe Target and Journey Optimizer APIs.
  name: Real-Time Personalization
- description: Build reactive integrations that respond to Experience Cloud events such as profile updates, campaign completions, and audience changes.
  name: Event-Driven Workflows
- description: Create and activate audiences across paid media, email, and on-site channels using Experience Platform Segmentation API.
  name: Audience Activation
website: https://www.adobe.com/
---
