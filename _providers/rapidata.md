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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Asset API from Rapidata — 3 operation(s) for asset.
  name: Rapidata Asset API
  phrasing_intents:
  - id: postAssetCompress
    intent: Compress an uploaded image to WebP
    question: How do I turn an uploaded image into a WebP file?
  - id: postAssetFile
    intent: Upload a file and get its internal name
    question: How do I upload a file and get the name it was stored under?
  - id: postAssetUrl
    intent: Download a file from a URL and store it
    question: How do I store a file that lives at a URL?
  phrasing_ops: 3
  slug: rapidata-asset-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Audience API from Rapidata — 19 operation(s) for audience.
  name: Rapidata Audience API
  phrasing_intents:
  - id: patchAudienceByAudienceIdOwner
    intent: Transfer an audience to another owner
    question: How do I hand an audience over to a different owner?
  - id: postAudience
    intent: Create an empty audience
    question: How do I create a new empty audience for a distilling campaign?
  - id: postAudienceByBaseAudienceIdFilter
    intent: Create a filtered view on an audience
    question: How do I create a filtered view of an existing audience?
  - id: deleteAudienceByAudienceId
    intent: Delete an audience
    question: How do I delete an audience I no longer need?
  - id: getAudienceByAudienceId
    intent: Get an audience
    question: What filters and settings does a given audience have?
  - id: patchAudienceByAudienceId
    intent: Update an existing audience
    question: How do I rename an existing audience or change its filters?
  - id: getAudienceInactivitySyncBySyncId
    intent: Get an audience inactivity sync
    question: What did a past audience inactivity sync find?
  - id: getAudienceStateRecalculationByRecalculationId
    intent: Get an audience state recalculation
    question: What did a past audience state recalculation compute?
  phrasing_ops: 23
  slug: rapidata-audience-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  conformant_ops: 0
  description: The Benchmark API from Rapidata — 19 operation(s) for benchmark.
  name: Rapidata Benchmark API
  phrasing_intents:
  - id: postBenchmark
    intent: Create a benchmark
    question: How do I create a benchmark to compare AI models?
  - id: postBenchmarkByBenchmarkIdParticipants
    intent: Add a participant to a benchmark
    question: How do I add a model participant to a benchmark?
  - id: getBenchmarkByBenchmarkIdParticipants
    intent: List participants in a benchmark
    question: Who are the participants in a benchmark?
  - id: postBenchmarkByBenchmarkIdPrompt
    intent: Add a prompt to a benchmark
    question: How do I add a prompt to a benchmark?
  - id: deleteBenchmarkByBenchmarkId
    intent: Delete a benchmark
    question: How do I delete a benchmark?
  - id: getBenchmarkByBenchmarkId
    intent: Get a benchmark
    question: What are the details of a benchmark?
  - id: patchBenchmarkByBenchmarkId
    intent: Update a benchmark
    question: How do I rename a benchmark or change its description?
  - id: deleteBenchmarkByBenchmarkIdParticipantByParticipantId
    intent: Remove a participant from a benchmark
    question: How do I remove a participant from a benchmark?
  phrasing_ops: 22
  slug: rapidata-benchmark-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Billing API from Rapidata — 24 operation(s) for billing.
  name: Rapidata Billing API
  phrasing_intents:
  - id: postBillingManualCharge
    intent: Add a manual charge to a customer
    question: How do I bill a customer a one-off fee or refund manually?
  - id: postBillingExternalServicePrices
    intent: Set a rate-card price for an external service
    question: How do I set a price per image or per shortening for an external service?
  - id: getBillingPeriodActiveBillingItems
    intent: List billing items in the active billing period
    question: What billing items are in the current billing period?
  - id: getBillingPeriodActive
    intent: Get the active billing period overview
    question: What is the current billing period?
  - id: getBillingPeriodByBillingPeriodIdBillingItems
    intent: List billing items for a billing period
    question: What items made up a customer's bill in a given billing period?
  - id: getBillingPeriodByBillingPeriodId
    intent: Get a billing period by ID
    question: How do I look up one billing period by its ID?
  - id: getBillingSummary
    intent: Get usage and limit for the current period
    question: How much have I used this billing period, and what is my limit?
  - id: getBillingCostTimeSeries
    intent: Get billing cost over time
    question: How have my billing costs trended over time?
  phrasing_ops: 25
  slug: rapidata-billing-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Cache API from Rapidata — 2 operation(s) for cache.
  name: Rapidata Cache API
  phrasing_intents:
  - id: getCampaignCacheCampaigns
    intent: Get the in-memory campaign cache
    question: What campaigns are currently cached in memory?
  - id: getCampaignCacheUserScores
    intent: Get the in-memory user score cache
    question: What are the default user scores cached in memory?
  phrasing_ops: 2
  slug: rapidata-cache-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Campaign API from Rapidata — 12 operation(s) for campaign.
  name: Rapidata Campaign API
  phrasing_intents:
  - id: postCampaignProgram
    intent: Create a program campaign from a stream program
    question: How do I turn a stream program into a campaign?
  - id: getCampaignBoostInsights
    intent: Get aggregated boosting profile insights
    question: What does the aggregated boosting profile look like?
  - id: getCampaignBoostStatus
    intent: Check active and inactive boost campaigns
    question: Which campaigns are currently boosting?
  - id: getCampaignByCampaignId
    intent: Get a campaign's details
    question: What are the details of a specific campaign?
  - id: patchCampaignByCampaignId
    intent: Update a campaign's properties
    question: How do I change a campaign's name or priority?
  - id: getCampaignBoostByExternalCampaignIdFastBidMultiplier
    intent: Read a booster campaign's fast bid multiplier
    question: What fast bid multiplier is set on a booster campaign?
  - id: putCampaignBoostByExternalCampaignIdFastBidMultiplier
    intent: Set a booster campaign's fast bid multiplier
    question: How do I temporarily raise the bid multiplier on a booster campaign?
  - id: getCampaignMonitor
    intent: Exercise the rapid-bag pipeline with a synthetic user
    question: Can I test the rapid-bag pipeline with a synthetic user?
  phrasing_ops: 14
  slug: rapidata-campaign-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Client API from Rapidata — 4 operation(s) for client.
  name: Rapidata Client API
  phrasing_intents:
  - id: postClient
    intent: Create a client for automated processes
    question: How do I create a client so my automated processes can authenticate?
  - id: deleteClientByClientId
    intent: Delete a client
    question: How do I delete a client I no longer use?
  - id: Identity.GetClient
    intent: Get a client's details
    question: What are the details of a specific client?
  - id: getClients
    intent: List clients for the current customer
    question: Which clients does my customer have?
  - id: postClientRegister
    intent: Register a client with OpenID Connect
    question: How do I register a client using OpenID Connect dynamic client registration?
  phrasing_ops: 5
  slug: rapidata-client-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The ContextShortening API from Rapidata — 1 operation(s) for contextshortening.
  name: Rapidata ContextShortening API
  phrasing_intents:
  - id: postDatasetsShortenContext
    intent: Shorten context to answer a question
    question: Can I trim long context so only the relevant parts stay?
  phrasing_ops: 1
  slug: rapidata-contextshortening-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Customer API from Rapidata — 1 operation(s) for customer.
  name: Rapidata Customer API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Who are the customers in my organization?
  phrasing_ops: 1
  slug: rapidata-customer-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  conformant_ops: 1
  description: The CustomerRapid API from Rapidata — 8 operation(s) for customerrapid.
  name: Rapidata CustomerRapid API
  phrasing_intents:
  - id: postRapidDemographic
    intent: Create a demographic rapid
    question: How do I create a rapid for a demographic classification?
  - id: deleteRapidByRapidId
    intent: Delete a rapid
    question: How do I delete a rapid I no longer need?
  - id: getRapidGlobalResponses
    intent: Get the latest public rapid responses
    question: What are the most recent public responses across all customers?
  - id: getRapidByRapidIdResponses
    intent: List responses to one rapid
    question: Which responses have been given to a particular rapid?
  - id: getRapidsFlagged
    intent: List flagged rapids
    question: Which rapids have been flagged for review?
  - id: getRapidByCorrelationIdValidationPotential
    intent: Find rapids eligible for validation
    question: Which rapids for a correlation id could be turned into validation sets?
  - id: postRapidByRapidIdUnflag
    intent: Unflag a flagged rapid
    question: How do I take a flagged rapid back into the labeling pool?
  - id: patchRapidValidationByRapidId
    intent: Set the truth on a validation rapid
    question: How do I mark the correct answer on a validation rapid?
  phrasing_ops: 8
  slug: rapidata-customerrapid-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Datapoints API from Rapidata — 4 operation(s) for datapoints.
  name: Rapidata Datapoints API
  phrasing_intents:
  - id: postDatasetByDatasetIdDatapoint
    intent: Add a datapoint to a dataset
    question: How do I add a new datapoint to a dataset?
  - id: deleteDatapointByDatapointId
    intent: Delete a datapoint
    question: How do I delete a datapoint?
  - id: getDatapointByDatapointId
    intent: Get a datapoint
    question: What is the asset and context of a datapoint?
  - id: getDatasetByDatasetIdDatapointsFailed
    intent: List failed datapoints in a dataset
    question: Which datapoints failed to upload in a dataset?
  - id: getDatasetByDatasetIdDatapoints
    intent: List all datapoints in a dataset
    question: What datapoints are in a dataset?
  phrasing_ops: 5
  slug: rapidata-datapoints-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Dataset API from Rapidata — 4 operation(s) for dataset.
  name: Rapidata Dataset API
  phrasing_intents:
  - id: postDataset
    intent: Create an empty dataset
    question: How do I create a new empty dataset to upload data into?
  - id: getDatasetByDatasetId
    intent: Get a dataset
    question: What are the details of a dataset I created?
  - id: getDatasetByDatasetIdProgress
    intent: Check a dataset's upload progress
    question: How far along is the upload of my dataset?
  - id: patchDatasetByDatasetIdName
    intent: Rename a dataset
    question: Can I rename a dataset after creating it?
  phrasing_ops: 4
  slug: rapidata-dataset-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The DatasetGroup API from Rapidata — 1 operation(s) for datasetgroup.
  name: Rapidata DatasetGroup API
  phrasing_intents:
  - id: postDatasetByDatasetIdGroup
    intent: Create a dataset group
    question: How do I create a group for a dataset?
  phrasing_ops: 1
  slug: rapidata-datasetgroup-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Evaluation API from Rapidata — 1 operation(s) for evaluation.
  name: Rapidata Evaluation API
  phrasing_intents:
  - id: getWorkflowEvaluationByWorkflowIdResults
    intent: Get results of an evaluation workflow
    question: How do I see the results of an evaluation workflow?
  phrasing_ops: 1
  slug: rapidata-evaluation-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Examples API from Rapidata — 4 operation(s) for examples.
  name: Rapidata Examples API
  phrasing_intents:
  - id: postAudienceByAudienceIdExample
    intent: Add an example to an audience
    question: How do I add a new example to an audience?
  - id: deleteAudienceExampleByExampleId
    intent: Delete an audience example
    question: How do I remove an example from an audience?
  - id: getAudienceByAudienceIdExamples
    intent: List an audience's examples
    question: What examples are in an audience?
  - id: patchAudienceByAudienceIdExampleByExampleId
    intent: Update an example in an audience
    question: How do I change the truth of an example?
  phrasing_ops: 4
  slug: rapidata-examples-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The ExternalAudience API from Rapidata — 2 operation(s) for externalaudience.
  name: Rapidata ExternalAudience API
  phrasing_intents:
  - id: getCampaignExternalAudiences
    intent: List external audiences available for targeting
    question: Which external audiences can I target in a campaign?
  - id: postCampaignExternalAudiencesSync
    intent: Sync external audiences with the cache
    question: How do I refresh the cached external audiences?
  phrasing_ops: 2
  slug: rapidata-externalaudience-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The ExternalServicePrices API from Rapidata — 1 operation(s) for externalserviceprices.
  name: Rapidata ExternalServicePrices API
  phrasing_intents:
  - id: postBillingExternalServicePrices
    intent: Create a price for an external service
    question: How do I set a price for an external service like image generation?
  phrasing_ops: 1
  slug: rapidata-externalserviceprices-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Faucet API from Rapidata — 3 operation(s) for faucet.
  name: Rapidata Faucet API
  phrasing_intents:
  - id: getLeaderboardFaucetReplicateModelsByModelOwnerByModelName
    intent: Get a Replicate model's input schema
    question: What input parameters does a specific Replicate model accept?
  - id: getLeaderboardFaucetReplicateModels
    intent: Search Replicate models by keyword
    question: Which Replicate models match a keyword search?
  - id: deleteParticipantByParticipantIdFaucet
    intent: Remove a participant's faucet
    question: How do I stop a participant from getting auto-generated samples?
  - id: putParticipantByParticipantIdFaucet
    intent: Set a participant's sample faucet
    question: How do I choose which faucet generates samples for a participant?
  phrasing_ops: 4
  slug: rapidata-faucet-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Feedback API from Rapidata — 1 operation(s) for feedback.
  name: Rapidata Feedback API
  phrasing_intents:
  - id: postFeedback
    intent: Submit feedback about the service
    question: How do I send feedback about Rapidata?
  phrasing_ops: 1
  slug: rapidata-feedback-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Flow API from Rapidata — 6 operation(s) for flow.
  name: Rapidata Flow API
  phrasing_intents:
  - id: deleteFlowByFlowId
    intent: Delete a flow
    question: How do I delete a flow?
  - id: getFlowByFlowId
    intent: Get a flow by ID
    question: How do I look up a flow's details from its ID?
  - id: getFlowRankingByFlowIdCompletionTimeHistogram
    intent: Histogram of flow completion times
    question: How long do completed items in a flow take to finish?
  - id: getFlowRankingByFlowIdFlowItemCreationTimeseries
    intent: Flow item creation counts over time
    question: How many flow items are created each day?
  - id: getFlowRankingByFlowIdResponseCountHistogram
    intent: Histogram of votes per completed item
    question: How are votes distributed across completed items in a flow?
  - id: getFlowRankingByFlowIdResponseCountTimeseries
    intent: Average votes per completed item over time
    question: What is the average number of votes per completed item over time?
  - id: getFlow
    intent: List flows
    question: Which flows exist in my account?
  phrasing_ops: 7
  slug: rapidata-flow-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The FlowItem API from Rapidata — 1 operation(s) for flowitem.
  name: Rapidata FlowItem API
  phrasing_intents:
  - id: postFlowItemByFlowItemIdStop
    intent: Stop a flow item and process partial results
    question: How do I halt a running flow item and get partial results?
  phrasing_ops: 1
  slug: rapidata-flowitem-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The GlobalText API from Rapidata — 2 operation(s) for globaltext.
  name: Rapidata GlobalText API
  phrasing_intents:
  - id: postGlobalText
    intent: Create a global text entry
    question: How do I add a new global text entry for translations?
  - id: getGlobalText
    intent: List all global text entries
    question: What global text entries exist across all languages?
  - id: deleteGlobalTextByGlobalTextId
    intent: Delete a global text entry
    question: How do I remove a global text entry?
  - id: patchGlobalTextByGlobalTextId
    intent: Update a global text entry
    question: Can I change the English text of an existing global text entry?
  phrasing_ops: 4
  slug: rapidata-globaltext-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The GroupedRanking API from Rapidata — 1 operation(s) for groupedranking.
  name: Rapidata GroupedRanking API
  phrasing_intents:
  - id: getWorkflowGroupedRankingByWorkflowIdResults
    intent: Get grouped ranking results for a workflow
    question: What are the ranked results of a grouped ranking workflow?
  phrasing_ops: 1
  slug: rapidata-groupedranking-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Identity API from Rapidata — 3 operation(s) for identity.
  name: Rapidata Identity API
  phrasing_intents:
  - id: postIdentityBridgeToken
    intent: Create read and write keys for a client
    question: How do I create a read and write key pair for a client?
  - id: getIdentityBridgeToken
    intent: Read the read and write keys for a bridge token
    question: How do I get the read and write keys for a client's bridge token?
  - id: postIdentityGoogleOneTap
    intent: Sign in a user with a Google One Tap token
    question: How do I sign a user in with a Google One Tap id token?
  - id: postIdentityReferrer
    intent: Store a referrer for sign-up
    question: How do I save a referrer so it can be used later in sign-up?
  phrasing_ops: 4
  slug: rapidata-identity-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Invoice API from Rapidata — 5 operation(s) for invoice.
  name: Rapidata Invoice API
  phrasing_intents:
  - id: postBillingInvoice
    intent: Create a draft invoice for a billing period
    question: How do I create a draft invoice for a billing period?
  - id: postInvoiceByInvoiceIdFinalize
    intent: Finalize a draft invoice
    question: How do I finalize a draft invoice so it can be sent?
  - id: getInvoiceByInvoiceId
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: getInvoices
    intent: List invoices
    question: Which invoices have I issued?
  - id: postInvoiceByInvoiceIdVoid
    intent: Void an invoice
    question: How do I cancel an invoice I issued?
  phrasing_ops: 5
  slug: rapidata-invoice-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Job API from Rapidata — 21 operation(s) for job.
  name: Rapidata Job API
  phrasing_intents:
  - id: postJobByJobIdApprove
    intent: Approve a job in manual review
    question: How do I kick off a job that's waiting in manual review?
  - id: postJobDefinition
    intent: Create a job definition
    question: How do I create a reusable job definition from a workflow and referee?
  - id: postJob
    intent: Create a job from a definition and audience
    question: How do I launch a new job from a job definition and audience?
  - id: postJobDefinitionByDefinitionIdRevision
    intent: Create a new revision of a job definition
    question: How do I add a new workflow to an existing job definition?
  - id: getJobDefinitionByDefinitionIdRevision
    intent: Get the latest revision of a job definition
    question: What is the latest revision number of a job definition?
  - id: deleteJobDefinitionByDefinitionId
    intent: Delete a job definition and all its revisions
    question: How do I delete a job definition along with every revision?
  - id: getJobDefinitionByDefinitionId
    intent: Get a job definition
    question: How do I look up a job definition by its id?
  - id: patchJobDefinitionByDefinitionId
    intent: Rename a job definition
    question: Can I rename an existing job definition?
  phrasing_ops: 26
  slug: rapidata-job-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Leaderboard API from Rapidata — 14 operation(s) for leaderboard.
  name: Rapidata Leaderboard API
  phrasing_intents:
  - id: postLeaderboardByLeaderboardIdBoost
    intent: Boost a subset of participants on a leaderboard
    question: How do I boost a few participants on a leaderboard without touching the others?
  - id: postLeaderboard
    intent: Create a leaderboard for a benchmark
    question: How do I create a leaderboard to compare models on a prompt?
  - id: postLeaderboardByLeaderboardIdParticipants
    intent: Add a participant to a leaderboard
    question: How do I add a new model as a participant on a leaderboard?
  - id: getLeaderboardByLeaderboardIdParticipants
    intent: List participants on a leaderboard
    question: Which models are on a particular leaderboard?
  - id: postLeaderboardByLeaderboardIdPrompts
    intent: Add a prompt to a leaderboard
    question: How do I add a new prompt to an existing leaderboard?
  - id: deleteLeaderboardByLeaderboardId
    intent: Delete a leaderboard
    question: How do I delete a leaderboard I no longer need?
  - id: getLeaderboardByLeaderboardId
    intent: Get a leaderboard
    question: What instruction and settings does a leaderboard have?
  - id: patchLeaderboardByLeaderboardId
    intent: Update a leaderboard
    question: How do I change the response budget on an existing leaderboard?
  phrasing_ops: 17
  slug: rapidata-leaderboard-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Newsletter API from Rapidata — 2 operation(s) for newsletter.
  name: Rapidata Newsletter API
  phrasing_intents:
  - id: postNewsletterSubscribe
    intent: Subscribe an email to the newsletter
    question: How do I sign someone up for the newsletter?
  - id: postNewsletterUnsubscribe
    intent: Unsubscribe an email from the newsletter
    question: How do I remove someone from the newsletter?
  phrasing_ops: 2
  slug: rapidata-newsletter-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  conformant_ops: 1
  description: The Order API from Rapidata — 19 operation(s) for order.
  name: Rapidata Order API
  phrasing_intents:
  - id: postOrderByOrderIdApprove
    intent: Approve a submitted order to start processing
    question: How do I kick off processing for an order I just submitted?
  - id: postOrderByOrderIdClone
    intent: Clone a public order
    question: Can I copy a public order to start a new one?
  - id: postOrderComplex
    intent: Create an order with a custom pipeline
    question: How do I create an order that uses a custom pipeline configuration?
  - id: postOrder
    intent: Create an order with a workflow and referee
    question: How do I create a new order with a workflow and referee?
  - id: postOrderUnsupported
    intent: Notify that an order type is unsupported
    question: How do I report that a data type or label type isn't supported?
  - id: deleteOrderByOrderId
    intent: Delete an order and its resources
    question: How do I delete an order and everything attached to it?
  - id: getOrderByOrderId
    intent: Get an order's details
    question: What are the details of a specific order?
  - id: patchOrderByOrderId
    intent: Rename an order or change its preceding order
    question: Can I rename an order after creating it?
  phrasing_ops: 21
  slug: rapidata-order-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Organization API from Rapidata — 8 operation(s) for organization.
  name: Rapidata Organization API
  phrasing_intents:
  - id: postOrganizationsAcceptInvitation
    intent: Accept an organization invitation
    question: How do I accept an organization invitation I was sent?
  - id: postOrganizations
    intent: Create an organization
    question: How do I create a new organization and become its owner?
  - id: getOrganizations
    intent: List organizations
    question: Which organizations exist in Rapidata?
  - id: getOrganizationsMine
    intent: Find my organization
    question: Which organization does my email domain belong to?
  - id: getOrganizationsByOrganizationId
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: postOrganizationsByOrganizationIdInvitations
    intent: Invite someone to an organization
    question: How do I invite a colleague to join my organization?
  - id: getOrganizationsByOrganizationIdMembers
    intent: List an organization's members
    question: Who are the members of an organization?
  - id: deleteOrganizationsByOrganizationIdMembersByCustomerId
    intent: Remove a member from an organization
    question: How do I remove someone from an organization?
  phrasing_ops: 9
  slug: rapidata-organization-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Participant API from Rapidata — 9 operation(s) for participant.
  name: Rapidata Participant API
  phrasing_intents:
  - id: postParticipantByParticipantIdSample
    intent: Add a sample to a participant
    question: How do I add a sample to a participant in a benchmark?
  - id: postParticipantByParticipantIdSampleNew
    intent: Add and correlate a sample for a participant
    question: How do I record a new data sample from a participant and correlate it across others?
  - id: deleteParticipantByParticipantId
    intent: Delete a participant
    question: How do I remove a participant from the benchmark?
  - id: getParticipantByParticipantId
    intent: Get a participant
    question: How do I look up a participant by its id?
  - id: patchParticipantByParticipantId
    intent: Update a participant's details
    question: How do I rename a participant?
  - id: deleteParticipantSampleBySampleId
    intent: Delete a participant sample
    question: How do I remove a sample a participant submitted?
  - id: postParticipantByParticipantIdDisable
    intent: Disable a participant
    question: How do I disable a participant in a benchmark?
  - id: postParticipantByParticipantIdEnable
    intent: Re-enable a disabled participant
    question: How do I re-enable a participant that was disabled?
  phrasing_ops: 12
  slug: rapidata-participant-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Payment API from Rapidata — 4 operation(s) for payment.
  name: Rapidata Payment API
  phrasing_intents:
  - id: postPaymentCheckout
    intent: Start a checkout for a price
    question: How do I start a checkout session for a Stripe price?
  - id: postPaymentTopup
    intent: Top up a prepaid balance
    question: How do I add money to my prepaid balance?
  - id: getPaymentSessionBySessionId
    intent: Check a checkout session's status
    question: Has the customer's payment gone through yet?
  - id: postPaymentWebhook
    intent: Process a Stripe payment webhook
    question: How does the server handle Stripe payment webhooks?
  phrasing_ops: 4
  slug: rapidata-payment-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Pipeline API from Rapidata — 3 operation(s) for pipeline.
  name: Rapidata Pipeline API
  phrasing_intents:
  - id: getPipelineByPipelineId
    intent: Get a pipeline
    question: How do I look up a pipeline by its id?
  - id: getPipelinePreliminaryDownloadByPreliminaryDownloadId
    intent: Stream a pipeline preliminary download
    question: How do I download the preliminary file of a pipeline?
  - id: postPipelineByPipelineIdPreliminaryDownload
    intent: Start a pipeline preliminary download
    question: How do I kick off a preliminary download of a pipeline?
  phrasing_ops: 3
  slug: rapidata-pipeline-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Prompt API from Rapidata — 2 operation(s) for prompt.
  name: Rapidata Prompt API
  phrasing_intents:
  - id: deleteBenchmarkPromptByPromptId
    intent: Delete a benchmark prompt
    question: How do I delete a prompt and all its benchmark samples?
  - id: putBenchmarkPromptByPromptIdTags
    intent: Update a benchmark prompt's tags
    question: How do I retag a prompt in the benchmark?
  phrasing_ops: 2
  slug: rapidata-prompt-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Ranking API from Rapidata — 1 operation(s) for ranking.
  name: Rapidata Ranking API
  phrasing_intents:
  - id: getWorkflowCompareByWorkflowIdResults
    intent: Get a ranking workflow's result overview
    question: How do I see the result overview of a ranking workflow?
  phrasing_ops: 1
  slug: rapidata-ranking-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The RankingFlow API from Rapidata — 2 operation(s) for rankingflow.
  name: Rapidata RankingFlow API
  phrasing_intents:
  - id: postFlowRanking
    intent: Create a ranking flow
    question: How do I set up a new A/B ranking flow?
  - id: patchFlowRankingByFlowIdConfig
    intent: Update a ranking flow's config
    question: Can I change the audience a ranking flow serves?
  phrasing_ops: 2
  slug: rapidata-rankingflow-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The RankingFlowItem API from Rapidata — 4 operation(s) for rankingflowitem.
  name: Rapidata RankingFlowItem API
  phrasing_intents:
  - id: postFlowRankingByFlowIdItem
    intent: Add an item to a ranking flow
    question: How do I add a new item to a ranking flow?
  - id: getFlowRankingByFlowIdItem
    intent: List items in a ranking flow
    question: What items are in a ranking flow?
  - id: getFlowRankingItemByFlowItemId
    intent: Get a ranking flow item
    question: What dataset and context does a ranking item have?
  - id: getFlowRankingItemByFlowItemIdResults
    intent: Get Elo scores for a completed item
    question: What Elo scores did each option get in a completed item?
  - id: getFlowRankingItemByFlowItemIdVoteMatrix
    intent: Get the pairwise vote matrix for an item
    question: How did each option compare to every other in a completed item?
  phrasing_ops: 5
  slug: rapidata-rankingflowitem-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Rapid API from Rapidata — 3 operation(s) for rapid.
  name: Rapidata Rapid API
  phrasing_intents:
  - id: getRapidByRapidIdNavigation
    intent: Navigate the rapids around one rapid
    question: Which rapids are adjacent to a given rapid in its correlation slice?
  - id: postRapidCompareAbSummaryByCorrelationIdRecalculate
    intent: Recalculate a correlation's AB summary counters
    question: How do I fix the compare AB summary counters for a correlation?
  - id: postRapidByRapidIdReject
    intent: Reject a completed rapid
    question: How do I mark a completed rapid's results as invalid?
  phrasing_ops: 3
  slug: rapidata-rapid-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Rapidata.Identity.API API from Rapidata — 1 operation(s) for rapidata.identity.api.
  name: Rapidata.Identity.API
  phrasing_intents:
  - id: getRoot
    intent: Get the root identity API
    question: What does the root of the identity API return?
  phrasing_ops: 1
  slug: rapidata-rapidata-identity-api-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Reconciliation API from Rapidata — 4 operation(s) for reconciliation.
  name: Rapidata Reconciliation API
  phrasing_intents:
  - id: getBillingReconciliationBulkByBulkReconciliationId
    intent: Check a bulk billing reconciliation
    question: Has my bulk billing reconciliation finished?
  - id: getBillingReconciliationByJobId
    intent: Check one billing reconciliation job
    question: Did a single billing reconciliation job succeed?
  - id: postBillingReconciliationBulkByBulkReconciliationIdRedispatch
    intent: Redispatch a bulk billing reconciliation
    question: Can I retry all jobs in a bulk billing reconciliation?
  - id: postBillingReconcile
    intent: Reconcile billing items
    question: How do I reconcile one billing item?
  phrasing_ops: 4
  slug: rapidata-reconciliation-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Replicate API from Rapidata — 2 operation(s) for replicate.
  name: Rapidata Replicate API
  phrasing_intents:
  - id: getLeaderboardFaucetReplicateModelsByModelOwnerByModelName
    intent: Get a Replicate model's input schema
    question: What input parameters does a hosted Replicate model expect?
  - id: getLeaderboardFaucetReplicateModels
    intent: Search Replicate models by keyword
    question: Which Replicate models match a keyword?
  phrasing_ops: 2
  slug: rapidata-replicate-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Sample API from Rapidata — 4 operation(s) for sample.
  name: Rapidata Sample API
  phrasing_intents:
  - id: getBenchmarkSampleBySampleId
    intent: Get one benchmark sample
    question: How do I fetch a single benchmark sample by its id?
  - id: getBenchmarkSampleBySampleIdNavigation
    intent: Get navigation around a benchmark sample
    question: Which benchmark samples come before and after a given sample?
  - id: getBenchmarkByBenchmarkIdSamplesByIdentifier
    intent: List benchmark samples by identifier
    question: How do I get the samples of a benchmark that match a particular identifier?
  - id: getParticipantByParticipantIdSamples
    intent: List a participant's samples
    question: How do I get all the samples a participant has contributed?
  phrasing_ops: 4
  slug: rapidata-sample-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The SampleGeneration API from Rapidata — 5 operation(s) for samplegeneration.
  name: Rapidata SampleGeneration API
  phrasing_intents:
  - id: postBenchmarkByBenchmarkIdSampleGeneration
    intent: Start a sample generation run
    question: How do I kick off a batch of generated samples for a benchmark?
  - id: getBenchmarkSampleGenerationBySampleGenerationId
    intent: Check a sample generation's progress
    question: Has my sample generation run finished yet?
  - id: getBenchmarkSampleGenerationBySampleGenerationIdItems
    intent: List the audit trail of a sample generation
    question: Which prompts did each participant generate samples for in a sample generation?
  - id: getBenchmarkByBenchmarkIdSampleGenerations
    intent: List a benchmark's sample generation runs
    question: What sample generation runs have been run on a benchmark?
  - id: postBenchmarkSampleGenerationBySampleGenerationIdRetry
    intent: Retry failed items of a sample generation
    question: How do I re-run the prompts that failed in a sample generation?
  phrasing_ops: 5
  slug: rapidata-samplegeneration-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Settings API from Rapidata — 7 operation(s) for settings.
  name: Rapidata Settings API
  phrasing_intents:
  - id: postBillingBillingItemByBillingItemIdSettings
    intent: Set billing rates for a billing item
    question: How do I set a different cost per free text response for one billing item?
  - id: postBillingCustomerByCustomerIdSettings
    intent: Set billing rates for a customer
    question: Can I set a customer-wide cost per image response?
  - id: postBillingSettings
    intent: Set global billing rates
    question: Is there a way to set one global cost per second for media responses?
  - id: deleteBillingBillingItemByBillingItemIdSettingsBySettingId
    intent: Delete a billing item's billing setting
    question: How do I remove a billing setting from a billing item?
  - id: deleteBillingCustomerByCustomerIdSettingsBySettingId
    intent: Delete a customer's billing setting
    question: Can I delete a customer-level billing setting?
  - id: deleteBillingSettingsBySettingId
    intent: Delete a global billing setting
    question: How do I delete a global billing setting?
  - id: getBillingSettingsTimeline
    intent: See the billing settings timeline
    question: What billing settings have been applied to a customer over time?
  phrasing_ops: 7
  slug: rapidata-settings-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Signal API from Rapidata — 7 operation(s) for signal.
  name: Rapidata Signal API
  phrasing_intents:
  - id: postSignal
    intent: Create a recurring signal
    question: How do I set up a signal that fires a job on a schedule?
  - id: getSignal
    intent: List signals
    question: Which signals have I created?
  - id: deleteSignalBySignalId
    intent: Delete a signal
    question: How do I delete a signal and all of its runs?
  - id: getSignalBySignalId
    intent: Get a signal
    question: What interval and job definition does a given signal use?
  - id: patchSignalBySignalId
    intent: Update a signal's interval
    question: Can I change how often a signal fires?
  - id: getSignalRunByRunId
    intent: Get a signal run
    question: What was the status of one specific signal run?
  - id: postSignalBySignalIdPause
    intent: Pause a signal
    question: How do I stop a signal from firing automatically?
  - id: getSignalBySignalIdRun
    intent: List a signal's runs
    question: Which jobs has a signal spawned?
  phrasing_ops: 10
  slug: rapidata-signal-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The SimpleWorkflow API from Rapidata — 1 operation(s) for simpleworkflow.
  name: Rapidata SimpleWorkflow API
  phrasing_intents:
  - id: getWorkflowSimpleByWorkflowIdResults
    intent: Get the result overview of a simple workflow
    question: What results have been returned for a simple workflow?
  phrasing_ops: 1
  slug: rapidata-simpleworkflow-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Survey API from Rapidata — 1 operation(s) for survey.
  name: Rapidata Survey API
  phrasing_intents:
  - id: postIdentitySurvey
    intent: Submit an identity survey
    question: How do I submit a customer's identity survey?
  phrasing_ops: 1
  slug: rapidata-survey-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Translation API from Rapidata — 2 operation(s) for translation.
  name: Rapidata Translation API
  phrasing_intents:
  - id: postTranslationEnsureEnglish
    intent: Ensure text is in English
    question: How do I get a suggested English version of text that might not be in English?
  - id: postTranslation
    intent: Translate text to another language
    question: How do I translate text from one language into another?
  phrasing_ops: 2
  slug: rapidata-translation-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The UserRapid API from Rapidata — 5 operation(s) for userrapid.
  name: Rapidata UserRapid API
  phrasing_intents:
  - id: postRapidResponse
    intent: Submit a user response to a rapid
    question: How do I submit the result a user gave during a rapid?
  - id: getRapidReportByReportId
    intent: Inspect a rapid report's dump
    question: Can I see the raw dump of a rapid report so it can be replayed?
  - id: getRapidRapidBagIsValid
    intent: Check whether the user's rapid bag is valid
    question: Is my rapid bag still valid?
  - id: postRapidByRapidIdReport
    intent: Report an issue with a rapid
    question: How do I report a problem with a rapid?
  - id: postRapidSkip
    intent: Record skipping a rapid
    question: How do I record that I skipped a rapid?
  phrasing_ops: 5
  slug: rapidata-userrapid-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The ValidationFeedback API from Rapidata — 1 operation(s) for validationfeedback.
  name: Rapidata ValidationFeedback API
  phrasing_intents:
  - id: postRapidByRapidIdValidationFeedback
    intent: Submit feedback on a rapid's validation outcome
    question: How do I tell the validation service whether a rapid's outcome was correct?
  - id: getRapidByRapidIdValidationFeedback
    intent: List validation feedback for a rapid
    question: What feedback has been given on a rapid's validation outcome?
  phrasing_ops: 2
  slug: rapidata-validationfeedback-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The ValidationSet API from Rapidata — 13 operation(s) for validationset.
  name: Rapidata ValidationSet API
  phrasing_intents:
  - id: postValidationSetByValidationSetIdRapid
    intent: Add a rapid to a validation set
    question: How do I add a new rapid to an existing validation set?
  - id: postValidationSet
    intent: Create an empty validation set
    question: How do I create a new empty validation set?
  - id: deleteValidationSetByValidationSetId
    intent: Delete a validation set
    question: How do I delete a validation set?
  - id: getValidationSetByValidationSetId
    intent: Get a validation set
    question: What are the details of one validation set?
  - id: patchValidationSetByValidationSetId
    intent: Rename or reconfigure a validation set
    question: How do I rename a validation set?
  - id: getValidationSetByValidationSetIdExport
    intent: Export all rapids of a validation set
    question: How do I export every rapid in a validation set to a file?
  - id: getValidationSetsAvailable
    intent: List validation sets available to me
    question: Which validation sets can I use right now?
  - id: getValidationSetsCompatible
    intent: Find validation sets compatible with a rapid
    question: Which validation sets contain exactly the asset type, modality and prompt type I need?
  phrasing_ops: 15
  slug: rapidata-validationset-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The VolumeDiscount API from Rapidata — 1 operation(s) for volumediscount.
  name: Rapidata VolumeDiscount API
  phrasing_intents:
  - id: postBillingPeriodByBillingPeriodIdVolumeDiscounts
    intent: Create a volume discount bracket
    question: How do I add a new volume discount bracket to a billing period?
  - id: getBillingPeriodByBillingPeriodIdVolumeDiscounts
    intent: List volume discount brackets for a billing period
    question: What volume discount brackets apply to a given billing period?
  phrasing_ops: 2
  slug: rapidata-volumediscount-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Workflow API from Rapidata — 5 operation(s) for workflow.
  name: Rapidata Workflow API
  phrasing_intents:
  - id: deleteWorkflowByWorkflowId
    intent: Delete a workflow
    question: How do I delete a workflow?
  - id: getWorkflowByWorkflowId
    intent: Get a workflow
    question: How do I look up one workflow by its ID?
  - id: getWorkflowByWorkflowIdCompareAbSummary
    intent: Count how often each asset index won
    question: How many times did each asset index win across a workflow's rapids?
  - id: getWorkflowByWorkflowIdProgress
    intent: Get a workflow's progress
    question: How far along is a workflow?
  - id: getWorkflowByWorkflowIdResponses
    intent: Get the most recent or oldest responses to a workflow
    question: What were the most recent responses across a workflow's rapids?
  - id: getWorkflows
    intent: List workflows
    question: Which workflows exist in my account?
  phrasing_ops: 6
  slug: rapidata-workflow-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Batch Upload API from Rapidata — 4 operation(s) for batch upload.
  name: Rapidata Batch Upload API
  phrasing_intents:
  - id: postAssetBatchUploadByBatchUploadIdAbort
    intent: Abort a batch asset upload
    question: How do I stop a batch of asset URLs from being processed?
  - id: postAssetBatchUpload
    intent: Queue a batch of asset URLs for processing
    question: How do I download and process many URLs as a batch?
  - id: getAssetBatchUploadByBatchUploadId
    intent: Get the full result of a batch upload
    question: What was the outcome of each URL in a batch upload?
  - id: getAssetBatchUploadStatus
    intent: Check status of batch uploads
    question: How far along is each URL in my batch uploads?
  phrasing_ops: 4
  slug: rapidata-batch-upload-api
- baseURL: https://api.rapidata.ai/
  baseurl_source: declared
  description: The Billing Account API from Rapidata — 6 operation(s) for billing account.
  name: Rapidata Billing Account API
  phrasing_intents:
  - id: postVouchers
    intent: Grant a voucher to a customer
    question: How do I give a customer a credit voucher?
  - id: getVouchers
    intent: List vouchers
    question: Which vouchers have I granted to a customer?
  - id: postVouchersByVoucherIdRevoke
    intent: Revoke a voucher
    question: Can I take back a voucher I granted?
  - id: putCustomerByCustomerIdCreditLine
    intent: Set a customer's spend limit
    question: How do I cap how much a customer can spend?
  - id: putCustomerByCustomerIdMinimumSpendCommitment
    intent: Set a customer's minimum spend commitment
    question: How do I make a customer commit to a minimum spend?
  - id: putCustomerByCustomerIdPlatformFee
    intent: Set a customer's platform fee
    question: How do I charge a platform fee on a customer?
  - id: postCustomerUnsubscribe
    intent: Unsubscribe the current customer
    question: How do I cancel my subscription?
  phrasing_ops: 7
  slug: rapidata-billing-account-api
artifact_total: 117
collections:
- collection_type: open
  name: Rapidata Asset API
  slug: open-rapidata-asset-api
- collection_type: open
  name: Rapidata Asset Audience API
  slug: open-rapidata-audience-api
- collection_type: open
  name: Rapidata Asset BatchUpload API
  slug: open-rapidata-batchupload-api
- collection_type: open
  name: Rapidata Asset Benchmark API
  slug: open-rapidata-benchmark-api
- collection_type: open
  name: Rapidata Asset Billing API
  slug: open-rapidata-billing-api
- collection_type: open
  name: Rapidata Asset BillingAccount API
  slug: open-rapidata-billingaccount-api
- collection_type: open
  name: Rapidata Asset Cache API
  slug: open-rapidata-cache-api
- collection_type: open
  name: Rapidata Asset Campaign API
  slug: open-rapidata-campaign-api
- collection_type: open
  name: Rapidata Asset Client API
  slug: open-rapidata-client-api
- collection_type: open
  name: Rapidata Asset ContextShortening API
  slug: open-rapidata-contextshortening-api
- collection_type: open
  name: Rapidata Asset Customer API
  slug: open-rapidata-customer-api
- collection_type: open
  name: Rapidata Asset CustomerRapid API
  slug: open-rapidata-customerrapid-api
- collection_type: open
  name: Rapidata Asset Datapoints API
  slug: open-rapidata-datapoints-api
- collection_type: open
  name: Rapidata Asset Dataset API
  slug: open-rapidata-dataset-api
- collection_type: open
  name: Rapidata Asset DatasetGroup API
  slug: open-rapidata-datasetgroup-api
- collection_type: open
  name: Rapidata Asset Evaluation API
  slug: open-rapidata-evaluation-api
- collection_type: open
  name: Rapidata Asset Examples API
  slug: open-rapidata-examples-api
- collection_type: open
  name: Rapidata Asset ExternalAudience API
  slug: open-rapidata-externalaudience-api
- collection_type: open
  name: Rapidata Asset ExternalServicePrices API
  slug: open-rapidata-externalserviceprices-api
- collection_type: open
  name: Rapidata Asset Faucet API
  slug: open-rapidata-faucet-api
- collection_type: open
  name: Rapidata Asset Feedback API
  slug: open-rapidata-feedback-api
- collection_type: open
  name: Rapidata Asset Flow API
  slug: open-rapidata-flow-api
- collection_type: open
  name: Rapidata Asset FlowItem API
  slug: open-rapidata-flowitem-api
- collection_type: open
  name: Rapidata Asset GlobalText API
  slug: open-rapidata-globaltext-api
- collection_type: open
  name: Rapidata Asset GroupedRanking API
  slug: open-rapidata-groupedranking-api
- collection_type: open
  name: Rapidata Asset Identity API
  slug: open-rapidata-identity-api
- collection_type: open
  name: Rapidata Asset Invoice API
  slug: open-rapidata-invoice-api
- collection_type: open
  name: Rapidata Asset Job API
  slug: open-rapidata-job-api
- collection_type: open
  name: Rapidata Asset Leaderboard API
  slug: open-rapidata-leaderboard-api
- collection_type: open
  name: Rapidata Asset Newsletter API
  slug: open-rapidata-newsletter-api
- collection_type: open
  name: Rapidata Asset Order API
  slug: open-rapidata-order-api
- collection_type: open
  name: Rapidata Asset Organization API
  slug: open-rapidata-organization-api
- collection_type: open
  name: Rapidata Asset Participant API
  slug: open-rapidata-participant-api
- collection_type: open
  name: Rapidata Asset Payment API
  slug: open-rapidata-payment-api
- collection_type: open
  name: Rapidata Asset Pipeline API
  slug: open-rapidata-pipeline-api
- collection_type: open
  name: Rapidata Asset Prompt API
  slug: open-rapidata-prompt-api
- collection_type: open
  name: Rapidata Asset Ranking API
  slug: open-rapidata-ranking-api
- collection_type: open
  name: Rapidata Asset RankingFlow API
  slug: open-rapidata-rankingflow-api
- collection_type: open
  name: Rapidata Asset RankingFlowItem API
  slug: open-rapidata-rankingflowitem-api
- collection_type: open
  name: Rapidata Asset Rapid API
  slug: open-rapidata-rapid-api
- collection_type: open
  name: Rapidata Asset Rapidata.Identity.API API
  slug: open-rapidata-rapidata-identity-api-api
- collection_type: open
  name: Rapidata Asset Reconciliation API
  slug: open-rapidata-reconciliation-api
- collection_type: open
  name: Rapidata Asset Replicate API
  slug: open-rapidata-replicate-api
- collection_type: open
  name: Rapidata Asset Sample API
  slug: open-rapidata-sample-api
- collection_type: open
  name: Rapidata Asset SampleGeneration API
  slug: open-rapidata-samplegeneration-api
- collection_type: open
  name: Rapidata Asset Settings API
  slug: open-rapidata-settings-api
- collection_type: open
  name: Rapidata Asset Signal API
  slug: open-rapidata-signal-api
- collection_type: open
  name: Rapidata Asset SimpleWorkflow API
  slug: open-rapidata-simpleworkflow-api
- collection_type: open
  name: Rapidata Asset Survey API
  slug: open-rapidata-survey-api
- collection_type: open
  name: Rapidata Asset Translation API
  slug: open-rapidata-translation-api
- collection_type: open
  name: Rapidata Asset UserRapid API
  slug: open-rapidata-userrapid-api
- collection_type: open
  name: Rapidata Asset ValidationFeedback API
  slug: open-rapidata-validationfeedback-api
- collection_type: open
  name: Rapidata Asset ValidationSet API
  slug: open-rapidata-validationset-api
- collection_type: open
  name: Rapidata Asset VolumeDiscount API
  slug: open-rapidata-volumediscount-api
- collection_type: open
  name: Rapidata Asset Workflow API
  slug: open-rapidata-workflow-api
common:
- group: commercial
  href: https://artifacts.apis.io/rapidata/plans/rapidata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rapidata-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.rapidata.ai/
- group: other
  href: https://artifacts.apis.io/rapidata/capabilities/rapidata-capability-edges.yml
  title: Rapidata Business Capability Map
  type: CapabilityMap
  url: capabilities/rapidata-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rapidata.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rapidata.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rapidata.ai/latest/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rapidata.ai/latest/quickstart/
- group: auth
  href: https://artifacts.apis.io/rapidata/authentication/rapidata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rapidata-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rapidata/scopes/rapidata-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rapidata-scopes.yml
- group: design
  href: https://artifacts.apis.io/rapidata/conventions/rapidata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rapidata-conventions.yml
- group: design
  href: https://artifacts.apis.io/rapidata/errors/rapidata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rapidata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rapidata/lifecycle/rapidata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rapidata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rapidata/conformance/rapidata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rapidata-conformance.yml
- group: design
  href: https://artifacts.apis.io/rapidata/data-model/rapidata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rapidata-data-model.yml
- group: other
  href: https://artifacts.apis.io/rapidata/overlays/rapidata-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rapidata-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/rapidata/packages/rapidata-packages.yml
  title: ''
  type: Packages
  url: packages/rapidata-packages.yml
- group: build
  href: https://artifacts.apis.io/rapidata/packages/rapidata-packages.yml
  title: ''
  type: SDKs
  url: packages/rapidata-packages.yml
- group: agent
  href: https://artifacts.apis.io/rapidata/well-known/rapidata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rapidata-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rapidata/mcp/rapidata-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rapidata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rapidata/llms/rapidata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rapidata-llms.txt
- group: auth
  href: https://artifacts.apis.io/rapidata/security/rapidata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapidata-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/rapidata/changelog/rapidata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rapidata-changelog.yml
- group: agent
  href: https://artifacts.apis.io/rapidata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RapidataAI
- group: company
  title: ''
  type: Blog
  url: https://rapidata.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rapidata.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.rapidata.ai
- group: start
  title: ''
  type: Login
  url: https://app.rapidata.ai
- group: operate
  title: ''
  type: Support
  url: https://rapidata.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rapidata.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rapidata.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/rapidata/terms/rapidata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rapidata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rapidata/eligibility/rapidata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rapidata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rapidata/ai-preferences/rapidata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rapidata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rapidata/data-license/rapidata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rapidata-data-license.yml
- group: other
  href: https://artifacts.apis.io/rapidata/privacy/rapidata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rapidata-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rapidataai/skills
created: '2026-07-17'
description: Rapidata provides human feedback at scale — crowd-sourced labeling, model evaluation, ranking, and preference data (RLHF-style) collected from real people worldwide. Teams use the Rapidata API and Python SDK to run online RLHF, refine model behavior, and evaluate model outputs (image, video, audio, and text) with pairwise A/B comparisons, ranking, and leaderboards, as well as to collect targeted human annotations (classification, locating, bounding, transcription, free text, select-words) by country, language, or demographic, with built-in quality control and confidence-based early stopping. The REST API is OAuth 2.0 / OpenID Connect secured and reaches thousands of high-quality annotations per minute. Rapidata AG is a portfolio company of Canaan Partners.
finops:
- has_sources: true
  method: derived
  name: Rapidata Finops
  primary_unit: 1k responses
  service_category: ''
  slug: rapidata-finops
  template: false
image: https://rapidata.ai/media/rapidata.svg
layout: provider
modified: '2026-09-16'
name: Rapidata
nav: Providers
network: true
overview: 'Rapidata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 55 APIs, including Asset API, Audience API, Benchmark API, and 52 more. Tagged areas include Company, Human Feedback, Data Labeling, Annotation, and RLHF.


  The Rapidata catalog on APIs.io includes 1 Spectral governance ruleset.


  Rapidata''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Rapidata Plans Pricing
  plan_count: 3
  slug: rapidata-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Rapidata API Rules
  rule_count: 57
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 16
  slug: rapidata-rules
scopes:
- name: Rapidata Scopes
  scope_count: 9
  slug: rapidata-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.75
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 51.9
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 56.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 55
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rapidata/rapidata-2026-08-17T083202.png
security:
- kind: authentication
  name: Rapidata Authentication
  slug: rapidata-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Rapidata Domain Security
  slug: rapidata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: rapidata
  slug: rapidata-official-skill
  url: https://artifacts.apis.io/rapidata/skills/rapidata-official-skill.md
slug: rapidata
tags:
- Company
- Human Feedback
- Data Labeling
- Annotation
- RLHF
- Model Evaluation
- Machine Learning
- Artificial Intelligence
- Crowdsourcing
- Preference Data
website: https://www.rapidata.ai/
---
