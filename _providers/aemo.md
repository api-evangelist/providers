---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 134
  human_in_the_loop: 9
  name: AEMO Agentic Access
  operation_count: 478
  slug: aemo-agentic-access
  summary_line: 478 operations · 134 acting · 9 human-in-the-loop
api_count: 76
apis:
- description: 'The JSON API behind AEMO''s public National Electricity Market data dashboard, and the closest thing AEMO operates to an open real-time market API. Confirmed live and fully anonymous on 2026-07-27: GET'
  name: AEMO NEM Data Dashboard API
  slug: aemo-nem-data-dashboard-api
- description: NEMWeb is AEMO's open bulk-data channel for the National Electricity Market and the single largest genuinely open energy dataset in Australia. It is not a REST API — it is an anonymously browsable HTT
  name: AEMO NEMWeb Public Data Feed
  slug: aemo-nemweb-public-data-feed
- description: 'The Western Australian equivalent of NEMWeb, covering the Wholesale Electricity Market that AEMO operates separately from the NEM. Confirmed anonymous and live on 2026-07-27: GET https://data.wa.aemo.'
  name: AEMO WA Market Data Public Feed
  slug: aemo-wa-market-data-public-feed
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: The B2BMessagingPull API is a B2B SMP API used to send and receive B2B messages between the participants in a Pull messaging pattern. The messages will be queued in the e-Hub and the receiving partici
  name: AEMO B2 B Messaging Pull API
  phrasing_intents:
  - id: deleteMessageAcknowledgement
    intent: Delete a message acknowledgement from the queue
    question: How do I tell the e-Hub the message acknowledgement was processed so it is removed?
  - id: submitMessageAcknowledgement
    intent: Acknowledge a received message
    question: How do I acknowledge that I received a message from the e-Hub?
  - id: returnsTheMetaDataOfMessagesInTheEHubQueueOrTheAseXMLMessagesQueuedAwaitingDeliveryToTheRecipientInitiatorOfThisAPI
    intent: List messages in the e-Hub queue
    question: What messages are waiting for me in the e-Hub queue?
  - id: submitAB2BMessage
    intent: Submit a B2B message to the e-Hub
    question: How do I send a business-to-business message to the e-Hub?
  phrasing_ops: 4
  slug: aemo-b2bmessagingpull-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO B2 M Messaging Pull API
  phrasing_intents:
  - id: getMessages
    intent: Pull queued messages from the hub
    question: How do I fetch messages waiting in my participant hub queue?
  - id: getQueueMetaData
    intent: Get hub queue metadata
    question: How many messages are waiting in my participant hub queue?
  - id: submitMessageAcknowledgements
    intent: Acknowledge received messages
    question: How do I acknowledge a message I've received from the hub?
  - id: submitMessages
    intent: Submit messages to the hub
    question: How do I submit a message to the participant hub?
  phrasing_ops: 4
  slug: aemo-b2mmessagingpull-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO B2 M Messaging Sync API
  phrasing_intents:
  - id: generateC1Report
    intent: Get a C1 report for a table
    question: How do I pull a C1 report for a table between two dates?
  - id: generateC4Report
    intent: Get a Single NMI Master (C4) report
    question: How do I get the Single NMI Master report for an NMI?
  - id: getMeterRead
    intent: Get metering data for an NMI
    question: How do I get meter readings for an NMI?
  - id: getMSATSLimits
    intent: Get MSATS limits
    question: What are my MSATS limits?
  - id: getNMIDetail
    intent: Get details of an NMI
    question: How do I look up the details of an NMI?
  - id: getParticipantSystemStatus
    intent: Check a participant's system status
    question: Is my participant system up?
  - id: nMIDiscovery
    intent: Discover NMIs by address or meter
    question: How do I find an NMI by address?
  phrasing_ops: 7
  slug: aemo-b2mmessagingsync-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Balancing Reports v2.5
  name: AEMO Balancing Reports v2.5 API
  slug: aemo-balancing-reports-v2-5-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Balancing Submission v2
  name: AEMO Balancing Submission v2 API
  phrasing_intents:
  - id: uploadBalancingStandingSubmission
    intent: Submit a balancing standing offer
    question: How do I submit a standing offer for the next trading period?
  - id: uploadBalancingStandingSubmissionDocuments
    intent: Upload balancing standing submission documents
    question: Can I attach supporting documents to a standing offer?
  - id: uploadBalancingVariationSubmission
    intent: Submit a balancing variation offer
    question: How do I submit a variation offer for a trading period?
  - id: uploadBalancingVariationSubmissionDocuments
    intent: Upload balancing variation submission documents
    question: Can I attach documents to a balancing variation submission?
  - id: validateBalancingStandingSubmission
    intent: Validate a balancing standing offer
    question: Can I check a standing offer is valid before submitting it?
  - id: validateBalancingStandingSubmissionDocuments
    intent: Validate balancing standing submission documents
    question: Can I validate the documents I attached to a standing offer?
  - id: validateBalancingVariationSubmission
    intent: Validate a balancing variation offer
    question: Can I check a variation offer is valid before submitting it?
  - id: validateBalancingVariationSubmissionDocuments
    intent: Validate balancing variation submission documents
    question: Can I validate the documents I attached to a variation offer?
  phrasing_ops: 8
  slug: aemo-balancing-submission-v2-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Bilateral/Stem Submission v1
  name: AEMO Bilateral/Stem Submission v1 API
  phrasing_intents:
  - id: submitAction
    intent: Submit a bilateral or stem submission
    question: How do I submit a bilateral or stem offer through the API?
  - id: submitActionBody
    intent: Submit a bilateral submission body
    question: How do I post the submission body for a bilateral offer?
  phrasing_ops: 2
  slug: aemo-bilateral-stem-submission-v1-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO Blind Update API
  phrasing_intents:
  - id: downloadFile
    intent: Download a processed blind update file
    question: How do I download the processed CSV file from a blind update submission?
  - id: submissionList
    intent: List blind update submissions
    question: Which blind update files have I submitted?
  - id: uploadCSVFile
    intent: Upload a blind update CSV file
    question: How do I upload a CSV file with blind update data?
  phrasing_ops: 3
  slug: aemo-blindupdate-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Capacity
  name: AEMO Capacity API
  phrasing_intents:
  - id: getAListOfAllTheServicePointsZonesAndPipelineSegments
    intent: List service points, zones and pipeline segments
    question: Which service points, zones and pipeline segments are registered for capacity transfer?
  - id: getAllParticipantsCurrentlyRegisteredInTheGSHCTPAndDAAMarkets
    intent: List participants registered in GSH, CTP and DAA
    question: Which participants are registered in the GSH, CTP and DAA markets?
  - id: provideAListOfValidShipperContractsForAFacility
    intent: Replace a facility's valid shipper contract list
    question: What shipper contracts can shippers choose from when trading capacity on my facility?
  - id: provideAStatusOfCapacityTransferForEachCapacityTransferNotice
    intent: Report capacity transfer status per notice
    question: Can I send partial status updates for capacity transfer notices?
  - id: provideAEMOWithNoticeOfAnAuctionServiceCurtailmentOnAnAuctionFacilityDuringAGasDay
    intent: Report an auction service curtailment
    question: How do I tell AEMO a facility's auction service was curtailed during a gas day?
  - id: provideAEMOWithNoticeOfCurtailedShipperNominationsAgainstSecondaryFirmRights
    intent: Notify AEMO of curtailed secondary firm nominations
    question: How do I tell AEMO that shipper nominations were curtailed against secondary firm rights?
  - id: provideConfirmationToFacilityOperatorThatShipperIsNotifiedOfACapacityTransferOutcome
    intent: Confirm shippers were notified of a transfer outcome
    question: Has the shipper been notified of a capacity transfer outcome?
  - id: provideTheActualAuctionQuantitiesAndFinalNominationsAfterTheEndOfEachGasDay
    intent: Submit final auction quantities after a gas day
    question: Where do I submit final auction quantities and nominations once a gas day has ended?
  phrasing_ops: 13
  slug: aemo-capacity-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: CapacityAuction
  name: AEMO Capacity Auction API
  phrasing_intents:
  - id: getGSHFutureData
    intent: Get gas future physical data
    question: How do I pull the physical gas future data for a capacity auction?
  - id: retrieveASpecificBidProfile
    intent: Get one bid profile for a gas date
    question: Can I see the bid profile I submitted for a particular gas date?
  - id: retrieveBidSubmissions
    intent: List successful bid submissions
    question: Which bid submissions went through for a range of gas dates?
  - id: submitBidsForTheDayAheadAuction
    intent: Submit bids for the Day Ahead Auction
    question: How do I submit bids for the Day Ahead Auction?
  - id: submitFutureTradeData
    intent: Submit physical gas future data
    question: How do I upload my physical gas future trade data?
  phrasing_ops: 5
  slug: aemo-capacityauction-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO CDR API
  slug: aemo-cdr-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: CDR Common
  name: AEMO CDR Common API
  phrasing_intents:
  - id: getOutages
    intent: List scheduled network outages
    question: What network outages are scheduled for my network?
  - id: getStatus
    intent: Check the status of the CDR implementation
    question: Is the CDR implementation up and responding?
  phrasing_ops: 2
  slug: aemo-cdr-common-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Data Holder Customer endpoints
  name: AEMO Data Holder Customers API
  phrasing_intents:
  - id: getCustomer
    intent: Get basic details of the logged-in customer
    question: Can I get the basic information of the customer who authorised my current session?
  - id: getCustomerDetail
    intent: Get detailed information about the authorised customer
    question: Is there a more detailed customer record than the basic one for the session holder?
  phrasing_ops: 2
  slug: aemo-data-holder-customers-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Data Holder Operations endpoints
  name: AEMO Data Holder Operations API
  phrasing_intents:
  - id: getStatus
    intent: Check the data holder's health status
    question: Is the data holder up and responding right now?
  - id: getOutages
    intent: List scheduled outages
    question: When are the next scheduled outages for the data holder?
  phrasing_ops: 2
  slug: aemo-data-holder-operations-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO DER Registration For Account Holders API
  phrasing_intents:
  - id: authorize
    intent: Complete the OAuth authorization code flow
    question: How do I finish the OAuth flow with an authorization code?
  - id: azureLogout
    intent: Log out from the Azure login
    question: How do I log out of the Azure login?
  - id: generateTokenUsingClientCredentials
    intent: Get a bearer token with client credentials
    question: How do I get a bearer token for the API?
  - id: getAccessStatus
    intent: Check access status for a participant
    question: Does this participant have access to the market?
  - id: getDER
    intent: Get the full history of a DER record
    question: Can I see every version of a DER record?
  - id: getDetailsOfASingleOrMultipleDERRecords
    intent: Get DER records by filter
    question: Can I look up DER records by a filter?
  - id: getExpiryDateStatus
    intent: Check the expiry date status of DER records
    question: When do DER records expire?
  - id: getInverterPreference
    intent: Get inverter settings preferences
    question: What inverter settings have I previously submitted?
  phrasing_ops: 31
  slug: aemo-der-registration-for-account-holders-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Distributed Energy Resource endpoints
  name: AEMO Distributed Energy Resources API
  phrasing_intents:
  - id: getElectricityDERForServicePoint
    intent: Get distributed energy data for one service point
    question: How do I get the distributed energy generation data for a single meter service point?
  - id: listElectricityDERBulk
    intent: Get DER data for all service points
    question: How do I get distributed energy resource data for every service point the customer owns?
  - id: listElectricityDERForSpecificServicePoints
    intent: Get DER data for a list of service points
    question: How do I get DER data for a specific set of service points in one request?
  phrasing_ops: 3
  slug: aemo-distributed-energy-resources-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO EE Simulation Status Update API
  phrasing_intents:
  - id: requestAToken
    intent: Request an access token for EE simulations
    question: How do I get a bearer token to submit EE simulation status updates?
  - id: submitSimulationStatusUpdateForOperationalNonOperationalModelFromEEEnergyExemplar
    intent: Submit an EE simulation status update
    question: How does EE send the status update for a simulation it submitted?
  phrasing_ops: 2
  slug: aemo-ee-simulation-status-update-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Electricity Service Point endpoints
  name: AEMO Electricity Service Points API
  phrasing_intents:
  - id: listElectricityServicePoints
    intent: List electricity service points
    question: Which electricity service points does my customer own?
  - id: getElectricityServicePointDetail
    intent: Get an electricity service point
    question: What standing information is held for one electricity service point?
  phrasing_ops: 2
  slug: aemo-electricity-service-points-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Electricity Usage endpoints
  name: AEMO Electricity Usage API
  phrasing_intents:
  - id: getElectricityServicePointUsage
    intent: Get electricity usage for one service point
    question: How much electricity did a single service point use in a date range?
  - id: listElectricityUsageBulk
    intent: Get electricity usage for all my service points
    question: How do I pull electricity usage for every meter I own in one call?
  - id: listElectricityUsageForServicePoints
    intent: Get electricity usage for a list of service points
    question: How do I get usage for a specific set of meters in one request?
  phrasing_ops: 3
  slug: aemo-electricity-usage-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: EnablementInstruction
  name: AEMO Enablement Instruction API
  phrasing_intents:
  - id: thisIsToViewTheInstructionsSentOutToTheParticipants
    intent: View enablement instructions sent to participants
    question: What enablement instructions have been sent to participants?
  phrasing_ops: 1
  slug: aemo-enablementinstruction-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Energy Account Balance endpoints
  name: AEMO Energy Account Balances API
  phrasing_intents:
  - id: getEnergyAccountBalance
    intent: Get one energy account's balance
    question: What is the current balance on a specific energy account?
  - id: listEnergyAccountBalancesBulk
    intent: Get balances for all energy accounts
    question: What is the current balance for every energy account?
  - id: listEnergyAccountBalancesSpecificAccounts
    intent: Get balances for a list of energy accounts
    question: Can I request balances for a specific set of energy accounts?
  phrasing_ops: 3
  slug: aemo-energy-account-balances-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Energy Account Billing endpoints
  name: AEMO Energy Account Billing API
  phrasing_intents:
  - id: getEnergyAccountInvoices
    intent: List invoices for an energy account
    question: What invoices have been issued to a specific energy account?
  - id: listEnergyAccountInvoicesBulk
    intent: List invoices for all energy accounts
    question: Can I pull invoices for every energy account at once?
  - id: listEnergyInvoicesForSpecificAccounts
    intent: List invoices for selected energy accounts
    question: Can I fetch invoices for a specific list of energy accounts in one request?
  - id: getBillingForEnergyAccount
    intent: List billing transactions for an account
    question: What billing transactions have been recorded for a specific energy account?
  - id: listEnergyAccountBillingBulk
    intent: List billing transactions for all accounts
    question: Can I pull billing transactions for every energy account in one call?
  - id: listEnergyAccountBillingForSpecificAccounts
    intent: List billing for selected energy accounts
    question: Can I fetch billing transactions for a specific list of energy accounts in one request?
  phrasing_ops: 6
  slug: aemo-energy-account-billing-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Energy Account endpoints
  name: AEMO Energy Accounts API
  phrasing_intents:
  - id: listEnergyAccounts
    intent: List energy accounts
    question: Which energy accounts does the customer have under their consent?
  - id: getEnergyAccountDetail
    intent: Get an energy account's details
    question: What are the details of a specific energy account?
  - id: getEnergyAccountPaymentSchedule
    intent: Get an energy account's payment schedule
    question: What is the agreed payment schedule for an energy account?
  - id: getEnergyAccountConcessions
    intent: Get concessions on an energy account
    question: What concessions or arrangements apply to an energy account?
  phrasing_ops: 4
  slug: aemo-energy-accounts-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Energy Plan endpoints
  name: AEMO Energy Plans API
  phrasing_intents:
  - id: listEnergyPlans
    intent: List energy plans on offer
    question: What energy plans are currently offered to the market?
  - id: getEnergyPlanDetail
    intent: Get a market energy plan's details
    question: What does a specific energy plan offer?
  phrasing_ops: 2
  slug: aemo-energy-plans-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: This API is intended for AEMO's use only, used by AEMO web pages and is not supported for any other use. It can change at any time. See https://dev.aemo.com.au/ for information on using AEMO APIs.
  name: AEMO GasBB Reporting Public Data API
  phrasing_intents:
  - id: adhocReportForLinepackCapacityAdequacy
    intent: Report linepack capacity adequacy for pipelines
    question: Is linepack capacity adequate for each pipeline for the next two gas days?
  - id: adhocReportForNameplateRatingForEachConnectionPointIdInBB
    intent: Report nameplate ratings for connection points
    question: What is the nameplate rating of each connection point on a BB pipeline?
  - id: adhocReportForNameplateRatingOwnerAndOperatorForEachGateStationConnectedToABBPipeline
    intent: Report nameplate rating, owner and operator of gate stations
    question: Who owns and operates each gate station connected to a BB pipeline?
  - id: adhocReportForRegisteredContactDetailsForEachParticipant
    intent: Report registered contact details for participants
    question: What contact details are registered for each participant?
  - id: adhocReportForStandingNameplateCapacity
    intent: Report standing nameplate capacity of facilities
    question: What is the standing nameplate capacity of all BB facilities?
  - id: adhocReportOnStates
    intent: List the states of the gas bulletin board
    question: Which states are currently open on the gas bulletin board?
  - id: adhocReportOnTheDailyNominationsAndForecasts
    intent: Report daily nominations and forecasts
    question: What daily nominations and forecasts have been submitted?
  - id: adhocReportOnTheDailyProductionAndFlow
    intent: Report daily production and flow
    question: What was the daily production and flow for each facility?
  phrasing_ops: 29
  slug: aemo-gasbb-reporting-public-data-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: The Generator Recall API is used by generators to send information about recall times into the Generator Recall web-based interface in the EMMS Markets Portal. The system will then transfer the inform
  name: AEMO Generator Recall API
  phrasing_intents:
  - id: getRecallPlan
    intent: Get the latest version of a recall plan
    question: How do I fetch the most recent version of a recall plan?
  - id: listRecallPlans
    intent: List recall plans
    question: Which recall plans exist for my market?
  - id: submitRecallPlan
    intent: Submit a recall plan
    question: How do I submit a new recall plan?
  phrasing_ops: 3
  slug: aemo-generatorrecall-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO Hub Message Management API
  phrasing_intents:
  - id: getAlert
    intent: List participants with B2B stop files
    question: Which participants have a B2B stop file?
  - id: getStatusOfCoreEHubApplications
    intent: Ping core e-Hub applications
    question: Is the e-Hub operational?
  phrasing_ops: 2
  slug: aemo-hubmessagemanagement-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO Hub Message Management V2 API
  phrasing_intents:
  - id: getAlerts
    intent: Get B2B and B2M stop file alerts
    question: Has a B2B or B2M stop file been published?
  phrasing_ops: 1
  slug: aemo-hubmessagemanagementv2-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO Identity Service(v2) API
  phrasing_intents:
  - id: authPost
    intent: Change an MSAT password
    question: How do I replace my old MSAT password with a new one?
  phrasing_ops: 1
  slug: aemo-identityservice-v2-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO Intermittent Generation Availability Submissions API
  phrasing_intents:
  - id: submitIntermittentGenerationAvailabilityForMTPASA
    intent: Submit MTPASA availability for a generator
    question: How do I submit a generator's MTPASA availability for the next trading period?
  - id: submitIntermittentGenerationAvailabilityForPDSTPASA
    intent: Submit PD and STPASA availability
    question: How do I submit a generator's availability for 30-minute PD and STPASA intervals?
  phrasing_ops: 2
  slug: aemo-intermittent-generation-availability-submissions-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: LFAS Reports v2
  name: AEMO LFAS Reports v2 API
  phrasing_intents:
  - id: getLoadFollowingMeritOrders
    intent: Get load-following merit orders
    question: What merit order did generators submit for the next day?
  - id: getLoadFollowingPrices
    intent: Get load-following prices
    question: What are the load-following prices for a given day?
  - id: getLoadFollowingQuantityPrices
    intent: Get load following price for a region
    question: What is the load following price for a region when the market is in settlement?
  - id: getLoadFollowingSubmissions
    intent: Get load-following submissions
    question: Which generators submitted load-following submissions?
  phrasing_ops: 4
  slug: aemo-lfas-reports-v2-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: LFAS Submission v2
  name: AEMO LFAS Submission v2 API
  phrasing_intents:
  - id: uploadLoadFollowingStandingSubmission
    intent: Submit a load following standing offer
    question: How do I submit a standing load following offer for a dispatch period?
  - id: uploadLoadFollowingStandingSubmissionDocuments
    intent: Upload documents for a standing submission
    question: How do I attach supporting documents to a load following standing submission?
  - id: uploadLoadFollowingVariationSubmission
    intent: Submit a load following variation offer
    question: How do I submit a variation to an existing load following offer?
  - id: uploadLoadFollowingVariationSubmissionDocuments
    intent: Upload documents for a variation submission
    question: How do I attach documents to a load following variation submission?
  - id: validateLoadFollowingStandingSubmission
    intent: Validate a standing load following submission
    question: Can I check a load following standing offer for errors before submitting it?
  - id: validateLoadFollowingStandingSubmissionDocuments
    intent: Validate standing load-following submissions
    question: Can I validate the documents I submitted for a standing load-following offer?
  - id: validateLoadFollowingVariation
    intent: Validate a variation of an offer
    question: Can I validate a variation to an existing offer before submitting it?
  - id: validateLoadFollowingVariationSubmissionDocuments
    intent: Validate documents for a variation submission
    question: Can I validate the documents I submitted for a variation?
  phrasing_ops: 8
  slug: aemo-lfas-submission-v2-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Market Reports v2
  name: AEMO Market Reports v2 API
  phrasing_intents:
  - id: getMarketAdvisories
    intent: Get market advisories
    question: What market advisories are currently in effect?
  phrasing_ops: 1
  slug: aemo-market-reports-v2-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: The Meter Exemptions API enables registered Metering Coordinators (MCs) to create and manage metering exemptions within MSATS.
  name: AEMO Meter Exemption API
  phrasing_intents:
  - id: exemptionDetails
    intent: Get a meter exemption and its history
    question: How do I see the contact details and history of one meter exemption?
  - id: exemptionList
    intent: List meter exemptions
    question: Which meter exemptions are still active?
  - id: submitExemption
    intent: Submit or update a meter exemption
    question: How do I submit a new meter exemption?
  phrasing_ops: 3
  slug: aemo-meterexemption-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Bidding Service Open API specification
  name: AEMO NEM Dispatch Bidding API
  phrasing_intents:
  - id: getBid
    intent: Get one bid or offer
    question: Can I fetch a single Energy or FCAS bid submitted by my participant?
  - id: getBids
    intent: List bids and offers
    question: Which bids and offers have I submitted across a date range?
  - id: getSubmission
    intent: Find a bid submission by reference
    question: Can I look up a bid submission by its reference ID?
  - id: getSubmissions
    intent: List bidding submissions
    question: Which offers did my participant submit into the NEM market?
  - id: submitBids
    intent: Submit bids and offers
    question: How do I submit Energy, FCAS and MNSP bids in one request?
  phrasing_ops: 5
  slug: aemo-nemdispatchbidding-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: OIP
  name: AEMO OIP API
  phrasing_intents:
  - id: networkOperatorPlanSubmissionPOST
    intent: Submit a network operator plan
    question: How do I submit a network operator plan for a market?
  phrasing_ops: 1
  slug: aemo-oip-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Outage Management
  name: AEMO Outage Management API
  phrasing_intents:
  - id: createANewGeneratorOutageInOutageManagementSystem
    intent: Report a generator outage
    question: How is a generator outage reported to the Outage Management System?
  - id: createANewNetworkOutageInOutageManagementSystem
    intent: Report a network outage
    question: How is a network outage reported to the Outage Management System?
  - id: getParticularOutage
    intent: Get a single outage
    question: What is the status of one specific outage?
  - id: retrieveLatestOutageStatusForNetworkOperator
    intent: Get the latest outage status
    question: What is the latest outage status update for my network operator?
  - id: retrieveOutageFromOutageManagement
    intent: Search network outages
    question: Which network outages are currently reported?
  - id: updateExistingNetworkOutageInOutageManagementSystem
    intent: Update a network outage
    question: How do I correct an existing network outage report?
  - id: withdrawExistingNetworkOutageInOutageManagementSystem
    intent: Withdraw a network outage
    question: How do I withdraw a transmission outage I reported by mistake?
  - id: withdrawExistingNetworkOutagesInOutageManagementSystem
    intent: Withdraw several network outages
    question: Can I withdraw a batch of transmission outages at once?
  phrasing_ops: 8
  slug: aemo-outage-management-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Pre-Balancing Reports v8
  name: AEMO Pre-Balancing Reports v8 API
  phrasing_intents:
  - id: getAdminBalPricesReport
    intent: Get the admin balancing prices report
    question: What were the admin balancing prices for the last dispatch period?
  - id: getAdvInfoReport
    intent: Get advanced information for a report
    question: Where can I get advanced information details for a report?
  - id: getAncServFacilitiesReport
    intent: Get a report on ancillary service facilities
    question: Which ancillary service facilities are set up?
  - id: getAncServReport
    intent: Get the ancillary services report
    question: What does the main ancillary services report contain for pre-balancing?
  - id: getApprResvBltDeclarationsReport
    intent: Get approved reserve blackout declarations
    question: Which reserve blackout declarations were approved?
  - id: getBalSubmissionReport
    intent: Get a balancing submission report
    question: What submissions were submitted for balancing?
  - id: getBilateralStndConvReport
    intent: Get a bilaterals standard conversion report
    question: What are the bilateral standard conversion results?
  - id: getBilatSubmissionReport
    intent: Get a bilateral submissions report
    question: Which bilaterals were submitted?
  phrasing_ops: 73
  slug: aemo-pre-balancing-reports-v8-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: This API supports the various operations performed on Prudentials dashboard
  name: AEMO Prudentials API
  phrasing_intents:
  - id: getBankGuarantees
    intent: Get bank guarantees for a date range
    question: What bank guarantees have been issued for my participant?
  - id: getCumulativePrice
    intent: Get cumulative price for a participant
    question: What is the cumulative price for my participant?
  - id: getForecastCompanySummary
    intent: Get a company's forecast summary
    question: What does my company forecast look like for a given date?
  - id: getForecastRegionalPrice
    intent: Get regional forecast prices
    question: What regional prices are forecast for a date and run?
  - id: getForecastRevenue
    intent: Get forecast revenue for a date and run
    question: What revenue is forecast for a date and run?
  - id: getForecastRunVersion
    intent: Get the forecast run version
    question: Which version is the current forecast run?
  - id: getPrudentialCalendar
    intent: Get the prudential calendar
    question: What dates are on the prudential calendar?
  - id: getPrudentialCompanyAttributes
    intent: Get a company's prudential attributes
    question: What attributes are set on a company for prudentials?
  phrasing_ops: 10
  slug: aemo-prudentials-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: RCM Operations
  name: AEMO RCM Operations API
  slug: aemo-rcm-operations-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO Reallocations API
  phrasing_intents:
  - id: authoriseReallocation
    intent: Authorise a reallocation
    question: How do I confirm both parties agree to a reallocation?
  - id: cancelReallocation
    intent: Cancel a reallocation
    question: How do I stop a reallocation from being processed further?
  - id: getAgreementTypes
    intent: List reallocation agreement types
    question: What kinds of reallocation agreements are available?
  - id: getcalendar
    intent: Get a calendar's public holidays
    question: Which public holidays are in a given calendar?
  - id: getCalendars
    intent: List calendars for a region and date range
    question: Which reallocation calendars cover a region between two dates?
  - id: getMarketPriceCap
    intent: Get the VOLL price cap for a date
    question: What is the Value of Lost Load price cap effective on a given date?
  - id: getParticipants
    intent: List reallocation participants
    question: Who are the market participants allowed to submit reallocations?
  - id: getProfileTypes
    intent: List reallocation profile types
    question: What profile types can reallocations use?
  phrasing_ops: 13
  slug: aemo-reallocations-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Report
  name: AEMO Report API
  phrasing_intents:
  - id: adhocReportForLinepackCapacityAdequacy
    intent: Get linepack capacity adequacy for pipelines
    question: Is there a linepack capacity adequacy report for each pipeline for the current and next two gas days?
  - id: adhocReportForNameplateRatingForEachConnectionPointIdInBB
    intent: Get nameplate ratings for connection points
    question: What is the nameplate rating of each connection point on a Bulletin Board pipeline?
  - id: adhocReportForNameplateRatingOwnerAndOperatorForEachGateStationConnectedToABBPipeline
    intent: Get gate station nameplate ratings, owners and operators
    question: Who owns and operates each gate station connected to a Bulletin Board pipeline?
  - id: adhocReportForRegisteredContactDetailsForEachParticipant
    intent: Get each participant's registered contact
    question: Who is the contact listed for each registered participant?
  - id: adhocReportForStandingNameplateCapacity
    intent: Get standing nameplate capacity of Bulletin Board facilities
    question: What is the standing nameplate capacity of Bulletin Board facilities?
  - id: adhocReportOnStates
    intent: List Bulletin Board states
    question: What states are currently active on the Bulletin Board?
  - id: adhocReportOnTheDailyNominationsAndForecasts
    intent: Get daily nominations and forecasts
    question: What daily nominations and forecasts are on the Bulletin Board?
  - id: adhocReportOnTheDailyProductionAndFlow
    intent: Get daily production and flow data
    question: What daily production and flow data is available?
  phrasing_ops: 22
  slug: aemo-report-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: The WEM-Reform API for Real-Time Market submissions available to all Market Participants.
  name: AEMO RTMS API
  phrasing_intents:
  - id: aPIEndpointThatHandlesRetrievingBatchedConsolidatedDispatchIntervalsForMultipleFacilitiesMarketsAndTradingDays
    intent: Get consolidated dispatch intervals for a date range
    question: Can I pull the consolidated dispatch intervals for several facilities across a date range?
  - id: aPIEndpointThatHandlesSearchingTheDSPConsolidatedDispatchIntervalsUsingTheProvidedSearchCriteria
    intent: Get DSP facility dispatch intervals
    question: How can I see the consolidated view of DSP facility submissions for a trading day?
  - id: aPIEndpointThatHandlesSearchingTheEnergyConsolidatedDispatchIntervalsUsingTheProvidedSearchCriteria
    intent: Get consolidated energy dispatch intervals
    question: Where can I see the consolidated view of non-DSP facility energy submissions?
  - id: aPIEndpointThatHandlesSearchingTheESSConsolidatedDispatchIntervalsUsingTheProvidedSearchCriteria
    intent: Get consolidated ESS dispatch intervals
    question: What does the ESS market service dispatch view show?
  - id: createANewDSPSubmissionByEmbeddedTheDSPSubmissionJSONInTheRequestAndWaitForTheValidationToCompleteBlockingCall
    intent: Submit a DSP facility submission and wait
    question: How long does the DSP submission wait-for-validation endpoint time out after?
  - id: createANewSubmissionByEmbeddedTheSubmissionJSONInTheRequestAndWaitForTheValidationToCompleteBlockingCall
    intent: Submit an RTM submission and wait for validation
    question: Can I submit a real-time market submission and block until validation finishes?
  - id: createANewSubmissionByProvidingTheSubmissionDataAsAJsonEmbeddedInTheRequest
    intent: Submit a dispatch submission asynchronously
    question: Can I submit a dispatch submission without waiting for validation?
  - id: getAListOfSubmissionsPagedUseTheQueryParametersToRefineAndApplyASearchCriteria
    intent: List dispatch submissions
    question: Can I page through dispatch submissions submitted by a participant?
  phrasing_ops: 15
  slug: aemo-rtms-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO Self Forecast API
  phrasing_intents:
  - id: submitDispatchForecast
    intent: Submit a dispatch self-forecast
    question: How do I submit a dispatch self-forecast for a DUID?
  - id: submitPreDispatchForecast
    intent: Submit a 5-minute pre-dispatch solar forecast
    question: How do I forecast solar generation per 5-minute period for a DUID?
  phrasing_ops: 2
  slug: aemo-selfforecast-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: This API supports the various operations performed in Settlement Direct API
  name: AEMO Settlement Direct API
  phrasing_intents:
  - id: downloadFiles
    intent: Download files from Settlement Direct
    question: How do I download files using Settlement Direct?
  - id: getAvailableFiles
    intent: List files available for download
    question: Which files are available to download for my participant?
  - id: getCalendars
    intent: Get publishing calendars
    question: What calendars are available for a publishing business?
  - id: getContacts
    intent: List contacts
    question: Who are the contacts I can subscribe to?
  - id: getDeliveryChannels
    intent: List settlement delivery channels
    question: What delivery channels can I send settlement data to?
  - id: getDeliveryLogEntries
    intent: List delivery log entries
    question: Which files were delivered to me and when?
  - id: getPublishingCategories
    intent: List publishing categories
    question: What publishing categories exist for a business?
  - id: getPublishingPeriodClasses
    intent: List publishing period classes
    question: What period classes exist for a publishing type?
  phrasing_ops: 13
  slug: aemo-settlement-direct-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Submission
  name: AEMO Submission API
  phrasing_intents:
  - id: addNewConnectionPointNameplateRating
    intent: Submit a connection point nameplate rating
    question: How do I report the nameplate rating of a connection point on a gas pipeline?
  - id: addNewDailyProductionAndFlow
    intent: Report daily gas flow and compression data
    question: How do I submit a facility operator's daily gas receipts and deliveries for a gas day?
  - id: addNewDailyStorage
    intent: Report end-of-day gas held in storage
    question: How do I report the quantity of gas held in a storage facility at the end of a gas day?
  - id: addNewDomesticSupplyForecast
    intent: Submit a domestic gas supply forecast
    question: How do I provide a domestic supply forecast to the Bulletin Board?
  - id: addNewExpectedDailyGasDemand
    intent: Submit expected daily gas demand
    question: How do I submit expected daily gas demand information?
  - id: addNewExportForecast
    intent: Submit an export forecast
    question: How do I provide an export forecast to the Bulletin Board?
  - id: addNewFacilityDevelopment
    intent: Report facility development projects
    question: How do I report a facility development project?
  - id: addNewGasFieldInterest
    intent: Submit field interest reserve and resource data
    question: How do I report reserve and resource information for a BB field interest?
  phrasing_ops: 37
  slug: aemo-submission-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: System Management Reports v2.2
  name: AEMO System Management Reports v2.2 API
  phrasing_intents:
  - id: getAncillaryServicesActivationInstructions
    intent: Get ancillary services activation instructions
    question: What activation instructions do I need to start an ancillary service?
  - id: getAncillaryServicesExPostQuantities
    intent: Get ancillary services ex-post quantities
    question: What were the ancillary service quantities after the fact?
  - id: getDispatchAdvisories
    intent: Get dispatch advisories
    question: What dispatch advisories are currently in place?
  - id: getDispatchInstructions
    intent: Get dispatch instructions
    question: What dispatch instructions are available for a facility?
  - id: getFacilityScada
    intent: Get facility SCADA data
    question: What SCADA data is available for a facility?
  - id: getFacilityScadaEoiMw
    intent: Get facility SCADA energy offer data
    question: What energy offer SCADA data does a facility have?
  - id: getFacilityScadaMwh
    intent: Get facility SCADA generation MWh
    question: How do I get one facility's SCADA-generated energy in megawatt-hours?
  - id: getOperatingInstructions
    intent: Get operating instructions
    question: What operating instructions are available for a facility?
  phrasing_ops: 10
  slug: aemo-system-management-reports-v2-2-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: 'The TLS Certificate Management API allows authorised participants to self-manage their AEMO-signed TLS certificates. This API provides the following features:'
  name: AEMO TLS Certificate Mgmt v1 API
  phrasing_intents:
  - id: createANewCertificate
    intent: Create a new TLS certificate and order
    question: How do I get a brand new AEMO-signed TLS certificate?
  - id: downloadACertificate
    intent: Download a TLS certificate
    question: Can I download a certificate and its chain in PEM format?
  - id: getAllCertificateOrders
    intent: List certificate orders
    question: What certificate orders exist under my participant ID?
  - id: getDetailsOnACertificateOrder
    intent: Get details of a certificate order
    question: Which certificates belong to a particular order?
  - id: getTheScopeForAUser
    intent: Check a user's TLS certificate scope
    question: What rights does a user have for TLS certificate management?
  - id: reissueACertificate
    intent: Reissue a TLS certificate
    question: How do I reissue a certificate with a new CSR?
  - id: renewACertificate
    intent: Renew a TLS certificate
    question: Can I renew a certificate before it expires?
  - id: revokeACertificate
    intent: Revoke a TLS certificate
    question: How do I revoke a certificate whose private key was compromised?
  phrasing_ops: 8
  slug: aemo-tls-certificate-mgmt-v1-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: VariableParameter
  name: AEMO Variable Parameter API
  phrasing_intents:
  - id: editAssetAvailabilityAndOperationalParameters
    intent: Edit contract unit availability
    question: How do I change a generator's availability under a contract?
  - id: viewAssetAvailabilitySearchResult
    intent: Search contract unit availability
    question: Which generators are available under a contract between two dates?
  phrasing_ops: 2
  slug: aemo-variableparameter-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEM Attributes Report
  name: AEMO WEM Attributes Report API
  phrasing_intents:
  - id: getAListOfAttributesByDate
    intent: Get the WEM attributes for a date
    question: What attributes were in effect on a given trading day?
  - id: getAListOfAttributesForToday
    intent: Get the WEM attributes for today
    question: What attributes are in effect today?
  phrasing_ops: 2
  slug: aemo-wem-attributes-report-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO WEM DER Installation V2 API
  phrasing_intents:
  - id: createDERInstallationRecord
    intent: Register a new DER installation
    question: How do I register a new distributed energy resource installation in the register?
  - id: retrieveDERInstallationRecords
    intent: Search DER installation records
    question: Which DER installations are in the register for a given NMI?
  - id: retrieveDERInstallationHistory
    intent: View a DER installation's history
    question: What has changed on a DER installation over time?
  - id: retrieveDERInstallationRecord
    intent: Get the latest DER installation record
    question: What is the latest DER record stored for an NMI?
  - id: updateDERInstallationRecord
    intent: Update a DER installation record
    question: How do I correct or add details to an existing DER installation record?
  phrasing_ops: 5
  slug: aemo-wem-der-installation-v2-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: Introduction
  name: AEMO WEM DER NMI API
  phrasing_intents:
  - id: createsANewNMIRecord
    intent: Register a new NMI
    question: How do I register a new NMI for a new meter?
  - id: returnsTheCurrentNMIDetails
    intent: Get an NMI record
    question: What are the current details of an NMI?
  - id: updatesANMIRecord
    intent: Update an NMI record
    question: How do I correct details on an existing NMI?
  phrasing_ops: 3
  slug: aemo-wem-der-nmi-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEMDE DispatchCase
  name: AEMO WEMDE DispatchCase API
  phrasing_intents:
  - id: retrievesCaseDataFromTheCentralDispatchProcessThroughARangeOfPastPrimaryDispatchIntervals
    intent: Get central dispatch case data over a date range
    question: Can I pull central dispatch case data for a whole period of primary dispatch intervals?
  - id: retrievesCaseDataFromTheCentralDispatchProcessThroughARangeOfPastPrimaryDispatchIntervals2
    intent: Get past primary dispatch case data
    question: How do I get the SCADA and constraint results for a past primary dispatch interval?
  - id: retrievesTheCaseDataForDispatchRun
    intent: Get the case data for a dispatch run
    question: Where do I get the case data for a completed dispatch run?
  - id: retrievesTheCaseDataForWeekAheadDispatchRun
    intent: Get the case data for a week-ahead dispatch run
    question: Can I get week-ahead dispatch case data for a future interval?
  phrasing_ops: 4
  slug: aemo-wemde-dispatchcase-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEMDE DispatchInstruction
  name: AEMO WEMDE DispatchInstruction API
  phrasing_intents:
  - id: retrievesTheRecentDispatchInstructionForEachParticipant
    intent: Get recent dispatch instructions for each participant
    question: What is the most recent dispatch instruction for each participant?
  phrasing_ops: 1
  slug: aemo-wemde-dispatchinstruction-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEMDE DispatchSolution
  name: AEMO WEMDE DispatchSolution API
  phrasing_intents:
  - id: retrievesSolutionDataFromTheCentralDispatchProcessThroughARangeOfPastPrimaryDispatchIntervals
    intent: Get central dispatch solution data for a range of intervals
    question: How do I get the central dispatch solution for a range of past primary dispatch intervals?
  - id: retrievesTheSolutionDataForDispatchRun
    intent: Get the solution data for a dispatch run
    question: What did the central dispatch run produce for a given dispatch interval?
  - id: retrievesTheSolutionDataForPreDispatchRun
    intent: Get pre-dispatch solution data
    question: What pre-dispatch solution data is available for a time range?
  - id: retrievesTheSolutionDataForWeekAheadDispatchRun
    intent: Get week-ahead dispatch solution data
    question: What week-ahead dispatch solution data is available for a time range?
  phrasing_ops: 4
  slug: aemo-wemde-dispatchsolution-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEMDE DispatchSummary
  name: AEMO WEMDE DispatchSummary API
  phrasing_intents:
  - id: retrievesDispatchSummaryDataFromTheCentralDispatchProcessThroughARangeOfPastPrimaryDispatchIntervals
    intent: Get central dispatch outcomes for a range of intervals
    question: How do I get the central dispatch outcomes for a range of past primary dispatch intervals?
  - id: retrievesTheDispatchSummaryDataForDispatchRun
    intent: Get the latest dispatch summary data
    question: What did the most recent dispatch run produce?
  - id: retrievesTheDispatchSummaryDataForPreDispatchRun
    intent: Get pre-dispatch summary data
    question: What does the pre-dispatch run show before the final dispatch?
  - id: retrievesTheDispatchSummaryDataForWeekAheadDispatchRun
    intent: Get week-ahead dispatch summary data
    question: What does the week-ahead dispatch run forecast?
  phrasing_ops: 4
  slug: aemo-wemde-dispatchsummary-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEMDE DSPDispatchInstruction
  name: AEMO WEMDE DSPDispatchInstruction API
  phrasing_intents:
  - id: acknowledgeTheDispatchInstruction
    intent: Acknowledge a dispatch instruction
    question: How do I acknowledge a DSP dispatch instruction I received?
  - id: preDispatchDSPScheduleInformationForTheASpecifiedIntervalForPreDispatch2DaysBetweenStartAndEndDatesOfTheRequest
    intent: Get pre-dispatch schedule for a 2-day interval
    question: What pre-dispatch schedule is available for a two-day interval?
  - id: retrievesParticipantWiseDSPDispatchInstructionForEachParticipant
    intent: Get participant-wise dispatch instructions
    question: Which dispatch instructions were sent to each participant?
  - id: retrievesTheDSPDispatchInstructionForAllParticipants
    intent: Get dispatch instructions for all participants
    question: What dispatch instructions were issued to every participant?
  - id: weekAheadDispatchDSPScheduleInformationForTheASpecifiedInterval7DaysBetweenStartAndEndDatesForWeekAhead
    intent: Get week-ahead dispatch schedule
    question: What week-ahead dispatch schedule is available for a seven-day interval?
  phrasing_ops: 5
  slug: aemo-wemde-dspdispatchinstruction-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEMDE NCESS
  name: AEMO WEMDE NCESS API
  phrasing_intents:
  - id: retrievesContractdetailsForTheAEMOProcuredParticipants
    intent: Get AEMO-procured contract details
    question: What did AEMO procure for a facility over a dispatch period?
  - id: retrievesContractdetailsForTheNetworkOperatorProcuredParticipants
    intent: Get network operator procured contract details
    question: How do I pull contract details for network operator procured participants over a dispatch period?
  phrasing_ops: 2
  slug: aemo-wemde-ncess-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEMDE NotInServiceCapacity
  name: AEMO WEMDE NotInServiceCapacity API
  phrasing_intents:
  - id: quantitiesGET
    intent: Get not-in-service quantities for a market
    question: What not-in-service capacity quantities are recorded for a market?
  phrasing_ops: 1
  slug: aemo-wemde-notinservicecapacity-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEMDE ReferenceTradingPrice
  name: AEMO WEMDE ReferenceTradingPrice API
  phrasing_intents:
  - id: referenceTradingPricesGET
    intent: Get reference trading prices
    question: What is the reference trading price for a market over a date range?
  phrasing_ops: 1
  slug: aemo-wemde-referencetradingprice-api
- baseURL: https://visualisations.aemo.com.au/aemo/apps/api/report
  baseurl_source: declared
  description: WEMDE TradingDayReport
  name: AEMO WEMDE TradingDayReport API
  phrasing_intents:
  - id: retrievesTheTradingDayReport
    intent: Get the trading day report
    question: Where can I get the trading day report for a settlement date?
  phrasing_ops: 1
  slug: aemo-wemde-tradingdayreport-api
artifact_total: 174
asyncapis:
- description: ''
  name: Aemo Ehub Events
  slug: aemo-ehub-events
collections:
- collection_type: open
  name: WEM Attributes Report
  slug: open-aemo-attributes-report-external-v1
- collection_type: open
  name: B2BMessagingAsync
  slug: open-aemo-b2bmessaging-async-v1
- collection_type: open
  name: B2BMessagingPull
  slug: open-aemo-b2bmessaging-pull-v1
- collection_type: open
  name: B2BMessagingSync
  slug: open-aemo-b2bmessaging-sync-v1
- collection_type: open
  name: B2MMessagingAsync
  slug: open-aemo-b2mmessaging-async-v1
- collection_type: open
  name: B2MMessagingPull
  slug: open-aemo-b2mmessaging-pull-v1
- collection_type: open
  name: B2MMessagingSync
  slug: open-aemo-b2mmessaging-sync-v1
- collection_type: open
  name: Balancing Reports v2.1
  slug: open-aemo-balancing-reports-v2-1
- collection_type: open
  name: Balancing Reports v2.2
  slug: open-aemo-balancing-reports-v2-2
- collection_type: open
  name: Balancing Reports v2.3
  slug: open-aemo-balancing-reports-v2-3
- collection_type: open
  name: Balancing Reports v2.4
  slug: open-aemo-balancing-reports-v2-4
- collection_type: open
  name: Balancing Reports v2.5
  slug: open-aemo-balancing-reports-v2-5
- collection_type: open
  name: Balancing Reports v2
  slug: open-aemo-balancing-reports-v2
- collection_type: open
  name: Balancing Submission v2
  slug: open-aemo-balancing-submission-v2
- collection_type: open
  name: NEMDispatchBidding
  slug: open-aemo-bidding-v1
- collection_type: open
  name: Bilateral/Stem Submission v1
  slug: open-aemo-bilateral-stem-submission-v1
- collection_type: open
  name: BlindUpdate
  slug: open-aemo-blindupdate-v1
- collection_type: open
  name: Capacity
  slug: open-aemo-capacity-v1
- collection_type: open
  name: CapacityAuction
  slug: open-aemo-capacityAuction-v1
- collection_type: open
  name: CDR Common
  slug: open-aemo-cdr-common
- collection_type: open
  name: CDR
  slug: open-aemo-cdr
- collection_type: open
  name: CDR Common API
  slug: open-aemo-cds-common-api
- collection_type: open
  name: CDR Energy API
  slug: open-aemo-cds-energy-api
- collection_type: open
  name: DER Registration for NSPs
  slug: open-aemo-der-business-registration-v1
- collection_type: open
  name: DER Registration For Account Holders
  slug: open-aemo-der-consumer-registration-v1
- collection_type: open
  name: WEM DER Installation V2
  slug: open-aemo-der-register-installation-v2
- collection_type: open
  name: WEM DER NMI
  slug: open-aemo-der-register-nmi-v1
- collection_type: open
  name: EE Simulation Status Update
  slug: open-aemo-ee-simulation-status-update-v1
- collection_type: open
  name: EnablementInstruction
  slug: open-aemo-enablementinstruction-v1
- collection_type: open
  name: GasBB Reporting Public Data
  slug: open-aemo-gasbb-reporting-public-data
- collection_type: open
  name: GeneratorRecall
  slug: open-aemo-generatorRecall-v1
- collection_type: open
  name: HubMessageManagement
  slug: open-aemo-hubmsgmgt-v1
- collection_type: open
  name: HubMessageManagementV2
  slug: open-aemo-hubmsgmgt-v2
- collection_type: open
  name: IdentityService(v2)
  slug: open-aemo-identityService-v2
- collection_type: open
  name: LFAS Reports v2
  slug: open-aemo-lfas-reports-v2
- collection_type: open
  name: LFAS Submission v2
  slug: open-aemo-lfas-submission-v2
- collection_type: open
  name: Market Reports v2
  slug: open-aemo-market-reports-v2
- collection_type: open
  name: MeterExemption
  slug: open-aemo-meterexemption-external-v1
- collection_type: open
  name: MT PASA Offers
  slug: open-aemo-mtpasaoffers-v1
- collection_type: open
  name: oauth-v1
  slug: open-aemo-oauth-v1
- collection_type: open
  name: OIP
  slug: open-aemo-oip-external-v1
- collection_type: open
  name: Intermittent Generation Availability Submissions
  slug: open-aemo-opsforecasting-intermittentgen-v1
- collection_type: open
  name: Outage Management
  slug: open-aemo-outage-management-external-v1
- collection_type: open
  name: P2PMessagingSync
  slug: open-aemo-p2pmessaging-sync-v1
- collection_type: open
  name: Pre-Balancing Reports v6
  slug: open-aemo-pre-balancing-reports-v6
- collection_type: open
  name: Pre-Balancing Reports v7.1
  slug: open-aemo-pre-balancing-reports-v7-1
- collection_type: open
  name: Pre-Balancing Reports v7
  slug: open-aemo-pre-balancing-reports-v7
- collection_type: open
  name: Pre-Balancing Reports v8
  slug: open-aemo-pre-balancing-reports-v8
- collection_type: open
  name: Prudentials
  slug: open-aemo-prudentials-v1
- collection_type: open
  name: RCM Operations
  slug: open-aemo-rcm-ops-external-v1
- collection_type: open
  name: Reallocations
  slug: open-aemo-reallocations-v1
- collection_type: open
  name: Report
  slug: open-aemo-report-v1
- collection_type: open
  name: RTMS
  slug: open-aemo-rtms-external-v1
- collection_type: open
  name: SelfForecast
  slug: open-aemo-selfForecast-v1
- collection_type: open
  name: Settlement Direct
  slug: open-aemo-settlementDirect-v1
- collection_type: open
  name: Submission
  slug: open-aemo-submission-v1
- collection_type: open
  name: System Management Reports v2.1
  slug: open-aemo-system-management-reports-v2-1
- collection_type: open
  name: System Management Reports v2.2
  slug: open-aemo-system-management-reports-v2-2
- collection_type: open
  name: System Management Reports v2.3
  slug: open-aemo-system-management-reports-v2-3
- collection_type: open
  name: System Management Reports v2.4
  slug: open-aemo-system-management-reports-v2-4
- collection_type: open
  name: System Management Reports v2.5
  slug: open-aemo-system-management-reports-v2-5
- collection_type: open
  name: System Management Reports v2.6
  slug: open-aemo-system-management-reports-v2-6
- collection_type: open
  name: System Management Reports v2
  slug: open-aemo-system-management-reports-v2
- collection_type: open
  name: TLS Certificate Mgmt v1
  slug: open-aemo-tls-certificate-mgmt-v1
- collection_type: open
  name: VariableParameter
  slug: open-aemo-variableparameter-v1
- collection_type: open
  name: WEMDE DispatchCase
  slug: open-aemo-wemde-dispatchcase-external-v1
- collection_type: open
  name: WEMDE DispatchCase V2
  slug: open-aemo-wemde-dispatchcase-external-v2
- collection_type: open
  name: WEMDE DispatchInstruction
  slug: open-aemo-wemde-dispatchinstruction-external-v1
- collection_type: open
  name: WEMDE DispatchSolution
  slug: open-aemo-wemde-dispatchsolution-external-v1
- collection_type: open
  name: WEMDE DispatchSolution V2
  slug: open-aemo-wemde-dispatchsolution-external-v2
- collection_type: open
  name: WEMDE DispatchSummary
  slug: open-aemo-wemde-dispatchsummary-external-v1
- collection_type: open
  name: WEMDE DSPDispatchInstruction
  slug: open-aemo-wemde-dspdispatchinstruction-external-v1
- collection_type: open
  name: WEMDE NCESS
  slug: open-aemo-wemde-ncess-external-v1
- collection_type: open
  name: WEMDE NotInServiceCapacity
  slug: open-aemo-wemde-notinservicecapacity-external-v1
- collection_type: open
  name: WEMDE ReferenceTradingPrice
  slug: open-aemo-wemde-referencetradingprice-external-v1
- collection_type: open
  name: WEMDE TradingDayReport
  slug: open-aemo-wemde-tradingdayreport-external-v1
common:
- group: agent
  href: https://artifacts.apis.io/aemo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aemo/rules/aemo-rules.yml
  title: ''
  type: Spectral
  url: rules/aemo-rules.yml
- group: design
  href: https://artifacts.apis.io/aemo/json-ld/aemo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aemo-context.jsonld
- group: design
  href: https://artifacts.apis.io/aemo/vocabulary/aemo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aemo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aemo/errors/aemo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aemo-problem-types.yml
- group: other
  href: https://artifacts.apis.io/aemo/hosts/aemo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aemo-hosts.yml
- group: other
  href: https://artifacts.apis.io/aemo/vendors/aemo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aemo-vendors.yml
- group: other
  href: https://artifacts.apis.io/aemo/capabilities/aemo-capability-edges.yml
  title: AEMO Business Capability Map
  type: CapabilityMap
  url: capabilities/aemo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/aemo/overlays/aemo-cds-energy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aemo-cds-energy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aemo/overlays/aemo-cds-common-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aemo-cds-common-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aemo/agentic-access/aemo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aemo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aemo/security/aemo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aemo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aemo/authentication/aemo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aemo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aemo.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.aemo.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.aemo.com.au/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://dev.aemo.com.au/developer/apis?api-version=2022-04-01-preview
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.aemo.com.au/working-with-aemo-apis
- group: start
  title: ''
  type: SignUp
  url: https://dev.aemo.com.au/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.aemo.com.au/terms
- group: auth
  title: ''
  type: Authentication
  url: https://dev.aemo.com.au/urm-username-password
- group: auth
  title: ''
  type: OAuth
  url: https://dev.aemo.com.au/oauth
- group: build
  title: ''
  type: PostmanCollection
  url: https://documenter.getpostman.com/view/10032049/2s93CNNDaK
- group: other
  title: ''
  type: ConsumerDataRight
  url: https://aemo.com.au/initiatives/major-programs/cdr-at-aemo
- group: other
  title: ''
  type: APIStandards
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: other
  title: ''
  type: Regulator
  url: https://www.cdr.gov.au/
- group: other
  title: ''
  type: DataFeed
  url: https://nemweb.com.au/Reports/Current/
- group: other
  title: ''
  type: DataFeed
  url: https://data.wa.aemo.com.au/public/
- group: other
  title: ''
  type: Dashboard
  url: https://visualisations.aemo.com.au/aemo/apps/visualisations/index.html
- group: other
  title: ''
  type: GasBulletinBoard
  url: https://gbbwa.aemo.com.au/
- group: start
  title: ''
  type: MarketsPortalHelp
  url: https://markets-portal-help.docs.public.aemo.com.au/Content/API_Reference/API_introduction.htm
- group: other
  title: ''
  type: Registration
  url: https://www.aemo.com.au/energy-systems/registration
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/aemo
- group: operate
  title: AEMO Information and Support Hub
  type: Support
  url: https://dev.aemo.com.au/contact-us
- group: operate
  title: Developer portal FAQs
  type: HelpCenter
  url: https://dev.aemo.com.au/faqs
- group: company
  title: AEMO news updates
  type: Blog
  url: https://www.aemo.com.au/newsroom/news-updates
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aemo.com.au/en/privacy-and-legal-notices/privacy-policy
- group: operate
  title: IT change and release management — forward change schedule and business service status history
  type: StatusPage
  url: https://www.aemo.com.au/energy-systems/market-it-systems/it-change-and-release-management
- group: operate
  title: Change and retirement of market IT interfaces
  type: Deprecation
  url: https://www.aemo.com.au/energy-systems/market-it-systems/it-change-and-release-management
- group: auth
  title: Report a security issue to AEMO Cyber Security
  type: Security
  url: https://www.aemo.com.au/.well-known/security.txt
- group: operate
  title: Market Notices — MARKET SYSTEMS
  type: ChangeLog
  url: https://aemo.com.au/market-notices?marketNoticeFacets=MARKET+SYSTEMS
- group: build
  title: AEMO Postman collection
  type: Postman
  url: https://documenter.getpostman.com/view/10032049/2s93CNNDaK
- group: other
  title: DER Register consumer registration (Azure AD B2C)
  type: OpenIDConnect
  url: https://login.aemo.com.au/login.aemo.com.au/v2.0/.well-known/openid-configuration?p=B2C_1A_DERR_SIGNUPSIGNIN
- group: auth
  href: https://artifacts.apis.io/aemo/scopes/aemo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aemo-scopes.yml
- group: design
  href: https://artifacts.apis.io/aemo/conventions/aemo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aemo-conventions.yml
- group: design
  href: https://artifacts.apis.io/aemo/errors/aemo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aemo-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/aemo/rate-limits/aemo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aemo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aemo/lifecycle/aemo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aemo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aemo/conformance/aemo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aemo-conformance.yml
- group: design
  href: https://artifacts.apis.io/aemo/vocabulary/aemo-glossary.yml
  title: AEMO Glossary and Rules Terms (1,151 terms)
  type: Vocabulary
  url: vocabulary/aemo-glossary.yml
- group: design
  href: https://artifacts.apis.io/aemo/data-model/aemo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aemo-data-model.yml
- group: start
  href: https://artifacts.apis.io/aemo/sandbox/aemo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aemo-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/aemo/well-known/aemo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aemo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aemo/well-known/aemo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aemo-security.txt
- group: auth
  href: https://artifacts.apis.io/aemo/security/aemo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aemo-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/aemo/asyncapi/aemo-ehub-events.yml
  title: Seven packaged Agent Skills grounded in verified operationIds
  type: Webhooks
  url: asyncapi/aemo-ehub-events.yml
- group: agent
  href: https://artifacts.apis.io/aemo/mcp/aemo-mcp.yml
  title: Candidate MCP tool design derived from the OpenAPI — AEMO publishes no MCP server
  type: MCPCandidate
  url: mcp/aemo-mcp.yml
- group: other
  href: https://artifacts.apis.io/aemo/privacy/aemo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aemo-privacy-policy.yml
created: '2026-07-27'
description: 'AEMO, the Australian Energy Market Operator, is the independent system and market operator for Australia''s electricity and gas systems — it dispatches and prices the National Electricity Market across Queensland, New South Wales, Victoria, South Australia and Tasmania every five minutes, runs the Wholesale Electricity Market and the Gas Bulletin Board in Western Australia, operates the Victorian gas declared wholesale market and the Gas Supply Hubs, maintains the MSATS metering registry and the national Distributed Energy Resources register, and publishes the Integrated System Plan. It sits at the centre of the value chain: it does not generate, network or retail energy, it clears the market and holds the settlement-grade metering data that every other participant depends on. Under the Consumer Data Right extended to energy, AEMO is the designated SECONDARY data holder and gateway — retailers are the primary data holders, and AEMO serves NMI standing data, distributed energy
  resource records and up to twenty-four months of interval meter data through mandated Consumer Data Standards endpoints. Its API posture splits cleanly in two, and the split is the whole story: the market-data half is genuinely, radically open — 103 live NEMWeb report directories plus 68 archive directories of dispatch, price, demand, bidding, constraint and settlement data downloadable by anyone with no key, no account and no licence, alongside anonymous JSON endpoints behind the public NEM dashboard; the participant and consumer half is completely closed — a public developer portal at dev.aemo.com.au catalogues 74 APIs and 771 operations that anyone may read, but every one of them requires registration as an AEMO market participant, a Participant ID, MSATS user rights and an AEMO-signed mutual-TLS client certificate, and the OpenAPI documents the portal exports publicly are empty shells that declare zero paths and point at internal hostnames.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aemo.png
json_schemas:
- name: EnergyAccountDetailResponseV4
  property_count: 3
  slug: aemo-energy-account-detail-response-v4
- name: EnergyAccountListResponseV2
  property_count: 3
  slug: aemo-energy-account-list-response-v2
- name: EnergyBalanceListResponse
  property_count: 3
  slug: aemo-energy-balance-list-response
- name: EnergyBalanceResponse
  property_count: 3
  slug: aemo-energy-balance-response
- name: EnergyBillingListResponseV3
  property_count: 3
  slug: aemo-energy-billing-list-response-v3
- name: EnergyConcessionsResponse
  property_count: 3
  slug: aemo-energy-concessions-response
- name: EnergyDerDetailResponse
  property_count: 3
  slug: aemo-energy-der-detail-response
- name: EnergyDerListResponse
  property_count: 3
  slug: aemo-energy-der-list-response
- name: EnergyInvoiceListResponse
  property_count: 3
  slug: aemo-energy-invoice-list-response
- name: EnergyPaymentScheduleResponse
  property_count: 3
  slug: aemo-energy-payment-schedule-response
- name: EnergyPlanListResponse
  property_count: 3
  slug: aemo-energy-plan-list-response
- name: EnergyPlanResponseV3
  property_count: 3
  slug: aemo-energy-plan-response-v3
- name: EnergyServicePointDetailResponseV2
  property_count: 3
  slug: aemo-energy-service-point-detail-response-v2
- name: EnergyServicePointListResponseV2
  property_count: 3
  slug: aemo-energy-service-point-list-response-v2
- name: EnergyUsageListResponse
  property_count: 3
  slug: aemo-energy-usage-list-response
- name: ResponseCommonCustomerDetailV2
  property_count: 3
  slug: aemo-response-common-customer-detail-v2
- name: ResponseCommonCustomer
  property_count: 3
  slug: aemo-response-common-customer
- name: ResponseCommonDiscoveryStatus
  property_count: 3
  slug: aemo-response-common-discovery-status
- name: ResponseDiscoveryOutagesList
  property_count: 3
  slug: aemo-response-discovery-outages-list
jsonld:
- class_count: 120
  name: Aemo Context
  property_count: 309
  slug: aemo-context
layout: provider
modified: '2026-07-27'
name: AEMO
nav: Providers
network: true
overview: 'AEMO publishes 76 API contracts, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including B2 B Messaging Pull API, B2 M Messaging Pull API, B2 M Messaging Sync API, and 60 more. Tagged areas include Energy, Australia, Electricity, Gas, and Energy Markets.


  The AEMO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AEMO''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 51 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 0
  name: AEMO Rate Limits
  slug: aemo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: AEMO API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 13
  slug: aemo-rules
scopes:
- name: AEMO Scopes
  scope_count: 2
  slug: aemo-scopes
  summary_line: 2 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 13.2
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.93
  coverage:
    artifact_dirs: 38
    catalog_earned: 69.5
    catalog_earned_first_party: 5.0
    catalog_gap: 45.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 33.3
    contract_quality: 63.9
    developer_ergonomics: 73.7
    discoverability: 71.4
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 60
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/aemo/aemo-2026-08-07T160947.png
security:
- kind: authentication
  name: AEMO Authentication
  slug: aemo-authentication
  summary_line: apiKey · 8 schemes
- kind: domain-security
  name: AEMO Domain Security
  slug: aemo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AEMO Vulnerability Disclosure
  slug: aemo-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: read-consumer-data-right-energy-data-from-aemo
  slug: aemo-cdr-energy-data-sharing
  url: https://artifacts.apis.io/aemo/skills/aemo-cdr-energy-data-sharing.md
- name: maintain-der-register-installation-and-nmi-records
  slug: aemo-der-register-installation
  url: https://artifacts.apis.io/aemo/skills/aemo-der-register-installation.md
- name: exchange-b2b-and-b2m-messages-through-the-aemo-e-hub
  slug: aemo-ehub-b2b-messaging
  url: https://artifacts.apis.io/aemo/skills/aemo-ehub-b2b-messaging.md
- name: pull-gas-bulletin-board-reports
  slug: aemo-gas-bulletin-board-reports
  url: https://artifacts.apis.io/aemo/skills/aemo-gas-bulletin-board-reports.md
- name: lodge-and-manage-network-and-generator-outages
  slug: aemo-manage-network-outages
  url: https://artifacts.apis.io/aemo/skills/aemo-manage-network-outages.md
- name: submit-and-verify-nem-dispatch-bids-and-offers
  slug: aemo-submit-nem-dispatch-bids
  url: https://artifacts.apis.io/aemo/skills/aemo-submit-nem-dispatch-bids.md
- name: manage-aemo-signed-tls-client-certificates
  slug: aemo-tls-certificate-lifecycle
  url: https://artifacts.apis.io/aemo/skills/aemo-tls-certificate-lifecycle.md
slug: aemo
tags:
- Energy
- Australia
- Electricity
- Gas
- Energy Markets
- Grid
- Market Operator
- System Operator
- Open Energy Data
- Consumer Data Right
- CDR
- Smart Metering
- Distributed Energy Resources
- Renewables
- Utilities
website: https://aemo.com.au/
---
