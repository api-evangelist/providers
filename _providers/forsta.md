---
access_model:
  confidence: high
  label: Enterprise, contact sales
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: half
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 190
  human_in_the_loop: 6
  name: Forsta Agentic Access
  operation_count: 344
  slug: forsta-agentic-access
  summary_line: 344 operations · 190 acting · 6 human-in-the-loop
api_count: 8
apis:
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Abandon Section API from Forsta — 1 operation(s) for abandon section.
  name: Forsta Abandon Section API
  phrasing_intents:
  - id: createSurveySectionRevert
    intent: Abandon changes to a survey section
    question: How do I undo the changes I made to a survey section?
  phrasing_ops: 1
  slug: forsta-abandon-section-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The API Keys API from Forsta — 2 operation(s) for api keys.
  name: Forsta API Keys API
  phrasing_intents:
  - id: getHRApiKeys
    intent: List API keys
    question: Which API keys exist in my company?
  - id: createRHApiKey
    intent: Create an API key
    question: How do I generate a new API key for a user?
  - id: rekeyRHApiKey
    intent: Rotate an API key's secret
    question: Can I rotate an API key's secret without losing its history?
  - id: getRHApiKey
    intent: Get an API key
    question: What restrictions are on a particular API key?
  - id: updateRHApiKey
    intent: Change an API key's restrictions
    question: How do I tighten the restrictions on an existing API key?
  - id: deleteRHApiKey
    intent: Retire an API key
    question: How do I deactivate an API key that was never used?
  phrasing_ops: 6
  slug: forsta-api-keys-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The APISpec API from Forsta — 1 operation(s) for apispec.
  name: Forsta API Spec API
  phrasing_intents:
  - id: getV10AppApispec
    intent: Get my app's API configuration
    question: What endpoints does my app need to implement for the marketplace?
  - id: patchV10AppApispec
    intent: Update my app's API configuration
    question: How do I change the endpoints my app exposes to the marketplace?
  phrasing_ops: 2
  slug: forsta-apispec-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The App API from Forsta — 1 operation(s) for app.
  name: Forsta App API
  phrasing_intents:
  - id: getV10App
    intent: Get my app's information
    question: What app information is stored in the system for my marketplace app?
  phrasing_ops: 1
  slug: forsta-app-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Archival Reports API from Forsta — 4 operation(s) for archival reports.
  name: Forsta Archival Reports API
  phrasing_intents:
  - id: getArchivesDeletion
    intent: List archived surveys at risk of deletion
    question: Which archived surveys are going to be deleted automatically in the next 90 days?
  - id: getArchivesDataDeletion
    intent: List archived participant data at risk of deletion
    question: What participant data in archived surveys is scheduled for deletion?
  - id: getArchivesDeleted
    intent: List recently deleted archives
    question: Which archived surveys were deleted in the last 90 days?
  - id: getArchivesScheduled
    intent: List surveys scheduled to be archived
    question: Which surveys are scheduled to be archived soon?
  phrasing_ops: 4
  slug: forsta-archival-reports-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Archives API from Forsta — 6 operation(s) for archives.
  name: Forsta Archives API
  phrasing_intents:
  - id: getSurveyCanArchive
    intent: Check whether a survey can be archived
    question: Can this survey be archived yet, or do I need to wait?
  - id: createSurveyArchive
    intent: Archive a survey
    question: How do I archive a survey that is no longer in use?
  - id: createSurveyUnarchive
    intent: Restore an archived survey
    question: How do I bring an archived survey back into the active survey list?
  - id: getHibernationStatus
    intent: Check a survey's hibernation status
    question: Is this survey currently hibernated?
  - id: getArchivesPlanned
    intent: List surveys scheduled for archiving or data clearing
    question: Which surveys are scheduled to be archived automatically?
  - id: deleteArchive
    intent: Purge collected data from an archived survey
    question: How do I permanently wipe collected data from an archived survey?
  phrasing_ops: 6
  slug: forsta-archives-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: Endpoints related to augeo callback
  name: Forsta Augeo Callback API
  phrasing_intents:
  - id: vendorCallbackAugeoAuthentication
    intent: Get an OAuth2 token for Augeo
    question: How do I get an OAuth2 access token for Augeo?
  - id: vendorCallbackAugeoUser
    intent: Look up an Augeo panelist user
    question: What Augeo panelist user details can I look up by user ID?
  - id: vendorCallbackAugeoRedeem
    intent: Redeem points for an Augeo panelist
    question: How does an Augeo panelist redeem points?
  - id: vendorCallbackAugeoRefund
    intent: Refund a points redemption
    question: How do I refund a points redemption made by an Augeo panelist?
  phrasing_ops: 4
  slug: forsta-augeo-callback-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Auth API from Forsta — 5 operation(s) for auth.
  name: Forsta Auth API
  phrasing_intents:
  - id: portal.auth.login
    intent: Log in as a panelist and get a session
    question: How do I log in as a panelist and get a session key for the community API?
  - id: portal.auth.logout
    intent: Log out of the current panelist session
    question: How do I log out of my panelist session?
  - id: portal.auth.validate
    intent: Check that a panelist session is still valid
    question: Is my current panelist session still valid?
  - id: createSession
    intent: Create an integration session token
    question: How do I get a session token for the integration API?
  - id: terminateSession
    intent: Invalidate an integration session
    question: How do I terminate an integration session?
  phrasing_ops: 5
  slug: forsta-auth-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Autoclose API from Forsta — 1 operation(s) for autoclose.
  name: Forsta Autoclose API
  phrasing_intents:
  - id: getAutoclosePlanned
    intent: See surveys scheduled to close automatically
    question: Which surveys are set to close automatically in the next few days?
  phrasing_ops: 1
  slug: forsta-autoclose-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Available Project Parameters API from Forsta — 1 operation(s) for available project parameters.
  name: Forsta Available Project Parameters API
  phrasing_intents:
  - id: getParametersListSurvey
    intent: List a survey's project parameters
    question: Which project parameters can I set on a survey?
  phrasing_ops: 1
  slug: forsta-available-project-parameters-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Available Sections API from Forsta — 1 operation(s) for available sections.
  name: Forsta Available Sections API
  phrasing_intents:
  - id: getSurveySections
    intent: List sections available for multi-user editing
    question: Which sections of a survey can be edited by several people at once?
  phrasing_ops: 1
  slug: forsta-available-sections-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Bounced Emails API from Forsta — 1 operation(s) for bounced emails.
  name: Forsta Bounced Emails API
  phrasing_intents:
  - id: createBulkBounced
    intent: Check a batch of emails for bounce-backs
    question: How do I check a list of email addresses against known bounce-backs?
  phrasing_ops: 1
  slug: forsta-bounced-emails-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Campaign API from Forsta — 4 operation(s) for campaign.
  name: Forsta Campaign API
  phrasing_intents:
  - id: campaignCreateWithCommunity
    intent: Schedule a panelist invitation campaign
    question: How do I send email or SMS invitations to panelists?
  - id: campaignListing
    intent: List scheduled campaigns
    question: Which campaigns are scheduled across my integrations?
  - id: campaignGet
    intent: Get a panelist campaign
    question: What settings does a specific panelist campaign use?
  - id: scheduleCampaign
    intent: List samples and reminders for a campaign
    question: Which samples and reminders are scheduled for a campaign?
  phrasing_ops: 4
  slug: forsta-campaign-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Campaign Email Invites API from Forsta — 1 operation(s) for campaign email invites.
  name: Forsta Campaign Email Invites API
  phrasing_intents:
  - id: getSurveyCampaignInvite
    intent: Get a survey email invite
    question: What does the email invite for a survey campaign say?
  - id: editSurveyCampaignInvite
    intent: Edit a survey email invite
    question: How do I change the subject of a survey campaign's email invite?
  phrasing_ops: 2
  slug: forsta-campaign-email-invites-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Campaign Exports API from Forsta — 4 operation(s) for campaign exports.
  name: Forsta Campaign Exports API
  phrasing_intents:
  - id: getSurveyCampaignBlocks
    intent: Get blocks for a survey campaign
    question: Which emails in a survey campaign were blocked?
  - id: getSurveyCampaignBounces
    intent: Get bounce-backs for a survey campaign
    question: Which emails bounced in a survey campaign?
  - id: getSurveyCampaignOptouts
    intent: Get optouts for a survey campaign
    question: Which email addresses opted out of a survey campaign?
  - id: getSurveyCampaignSpam
    intent: Get spam reports for a survey campaign
    question: Which emails reported a survey campaign as spam?
  phrasing_ops: 4
  slug: forsta-campaign-exports-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Campaign Lists API from Forsta — 1 operation(s) for campaign lists.
  name: Forsta Campaign Lists API
  phrasing_intents:
  - id: getSurveyCampaignList
    intent: Get a campaign's recipient list
    question: How do I download the email list a campaign sent to?
  - id: updateSurveyCampaignList
    intent: Replace a campaign's recipient list
    question: How do I upload a new email list to a campaign?
  phrasing_ops: 2
  slug: forsta-campaign-lists-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Campaign Sends API from Forsta — 3 operation(s) for campaign sends.
  name: Forsta Campaign Sends API
  phrasing_intents:
  - id: getSurveyCampaignSends
    intent: List sends for a campaign
    question: Which sends have been sent for a survey campaign?
  - id: createSurveyCampaignSend
    intent: Start a send for a campaign
    question: How do I start a new send for a survey campaign?
  - id: getSurveyCampaignSend
    intent: Get a campaign send
    question: What are the details of one send in a campaign?
  - id: createSurveyCampaignSendCancel
    intent: Cancel a campaign send
    question: How do I stop a survey send that is in progress?
  phrasing_ops: 4
  slug: forsta-campaign-sends-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Campaign Status Lists API from Forsta — 1 operation(s) for campaign status lists.
  name: Forsta Campaign Status Lists API
  phrasing_intents:
  - id: getSurveyCampaignListSend
    intent: Get the status of an email send
    question: How do I check whether the emails in a survey send were delivered?
  phrasing_ops: 1
  slug: forsta-campaign-status-lists-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Campaigns API from Forsta — 2 operation(s) for campaigns.
  name: Forsta Campaigns API
  phrasing_intents:
  - id: getSurveyCampaigns
    intent: List a survey's email campaigns
    question: Which email campaigns are set up for a survey?
  - id: createSurveyCampaign
    intent: Create an email campaign for a survey
    question: How do I create a new email campaign for a survey?
  - id: getSurveyCampaign
    intent: Get a survey campaign
    question: What are the settings of one survey campaign?
  - id: updateSurveyCampaign
    intent: Edit a survey campaign
    question: How do I change the subject or sender of an existing survey campaign?
  - id: deleteSurveyCampaign
    intent: Delete a survey campaign
    question: How do I delete a survey campaign and its seed files?
  phrasing_ops: 5
  slug: forsta-campaigns-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Categories API from Forsta — 1 operation(s) for categories.
  name: Forsta Categories API
  phrasing_intents:
  - id: getRHSurveysCategories
    intent: List categories for surveys
    question: What categories can I use for surveys?
  phrasing_ops: 1
  slug: forsta-categories-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Category API from Forsta — 1 operation(s) for category.
  name: Forsta Category API
  phrasing_intents:
  - id: categoryListing
    intent: List integration categories
    question: What integration categories are defined for my panel?
  phrasing_ops: 1
  slug: forsta-category-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The CATI API from Forsta — 1 operation(s) for cati.
  name: Forsta CATI API
  phrasing_intents:
  - id: updateCatiServer
    intent: Start, stop or restart the CATI server
    question: How do I restart the CATI server?
  phrasing_ops: 1
  slug: forsta-cati-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Check In Section API from Forsta — 1 operation(s) for check in section.
  name: Forsta Check In Section API
  phrasing_intents:
  - id: createSurveySectionCheckin
    intent: Check in a survey section
    question: How do I merge a checked-out section back into a survey?
  phrasing_ops: 1
  slug: forsta-check-in-section-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Check Out Section API from Forsta — 1 operation(s) for check out section.
  name: Forsta Check Out Section API
  phrasing_intents:
  - id: createSurveySectionCheckout
    intent: Check out a survey section for editing
    question: How do I check out a section of a survey so I can edit it?
  phrasing_ops: 1
  slug: forsta-check-out-section-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Community API from Forsta — 5 operation(s) for community.
  name: Forsta Community API
  phrasing_intents:
  - id: communityCreateSession
    intent: Create a session for a panelist by username
    question: How do I get a session token for a panelist so I can use the Portal API?
  - id: communityCreateSessionWithPID
    intent: Create a portal session from a panelist ID
    question: Can I log a panelist in to the Portal API without sending their password?
  - id: communityCreateSessionWithIdentifier
    intent: Start a portal session from a panelist identifier
    question: Can I open a Portal API session for a panelist using their identifier and no password?
  - id: communityGetLandingPage
    intent: Get a community landing page by encoded string
    question: How do I show a community landing page when the portal is in API mode?
  - id: communityisUniqueOpened
    intent: Check if an open-ended response is unique
    question: How do I check whether an open-ended answer is already in the panel database?
  phrasing_ops: 5
  slug: forsta-community-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Companies API from Forsta — 6 operation(s) for companies.
  name: Forsta Companies API
  phrasing_intents:
  - id: getRHCompanies
    intent: List companies in the system
    question: Which companies exist on my Decipher instance?
  - id: getRHCompanyPreferences
    intent: List a company's preferences
    question: What preferences are set for a company?
  - id: updateRHCompanyPreferencesKey
    intent: Set a company preference
    question: How do I change a preference value for a company?
  - id: getRHCompanyPreferenceHistory
    intent: View a company preference's change history
    question: Who changed a company preference and when?
  - id: getRHCompaniesGroups
    intent: List user groups in a company
    question: Which user groups exist within a company?
  - id: getRHCompanyRetention
    intent: Get a company's data retention settings
    question: What data retention settings does a company have?
  phrasing_ops: 6
  slug: forsta-companies-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Company Element API from Forsta — 1 operation(s) for company element.
  name: Forsta Company Element API
  phrasing_intents:
  - id: createLibrariesCompanyElement
    intent: Add an element to a library
    question: How do I add a new survey element to a library?
  - id: getLibrariesCompanyElement
    intent: Get a library element
    question: How do I download one element from a Decipher library?
  - id: updateLibrariesCompanyElement
    intent: Update a library element
    question: Can I rename or re-tag an existing library element?
  - id: deleteLibrariesCompanyElement
    intent: Delete a library element
    question: How do I remove an element from a library?
  phrasing_ops: 4
  slug: forsta-company-element-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Company Elements API from Forsta — 1 operation(s) for company elements.
  name: Forsta Company Elements API
  phrasing_intents:
  - id: createLibrariesCompanyElements
    intent: Add survey elements to a library
    question: How do I add new survey elements to a company's library?
  - id: getLibrariesCompanyElements
    intent: List survey elements in a library
    question: Which survey elements are available in a company's Decipher library?
  phrasing_ops: 2
  slug: forsta-company-elements-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Crosstabs API from Forsta — 1 operation(s) for crosstabs.
  name: Forsta Crosstabs API
  phrasing_intents:
  - id: getRHCompanyCrosstabReportDefaults
    intent: Get a company's Crosstab report preferences
    question: What Crosstab report preferences does a company have configured?
  - id: updateRHCompanyCrosstabReportDefaults
    intent: Update a company's Crosstab report preferences
    question: How do I change the Crosstab report preferences for a company?
  phrasing_ops: 2
  slug: forsta-crosstabs-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Crosstabs Configuration API from Forsta — 1 operation(s) for crosstabs configuration.
  name: Forsta Crosstabs Configuration API
  phrasing_intents:
  - id: getSurveyCrosstabsConfiguration
    intent: Get a survey's crosstabs configuration
    question: Which segments and weighting variables are configured for a survey's crosstabs?
  phrasing_ops: 1
  slug: forsta-crosstabs-configuration-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Crosstabs Execution API from Forsta — 1 operation(s) for crosstabs execution.
  name: Forsta Crosstabs Execution API
  phrasing_intents:
  - id: createSurveyCrosstabsExecute
    intent: Run crosstabs on a survey
    question: How do I get cross-tabulated results for a survey?
  phrasing_ops: 1
  slug: forsta-crosstabs-execution-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Crosstabs Nets API from Forsta — 1 operation(s) for crosstabs nets.
  name: Forsta Crosstabs Nets API
  phrasing_intents:
  - id: updateSurveyCrosstabsNets
    intent: Create or update crosstab nets
    question: How do I set up nets for a crosstab table?
  phrasing_ops: 1
  slug: forsta-crosstabs-nets-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Crosstabs Rim Weighting API from Forsta — 1 operation(s) for crosstabs rim weighting.
  name: Forsta Crosstabs Rim Weighting API
  phrasing_intents:
  - id: updateSurveyCrosstabsWeightingRim
    intent: Weight survey records by RIM variables
    question: How do I weight survey records by gender and age breaks?
  phrasing_ops: 1
  slug: forsta-crosstabs-rim-weighting-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Crosstabs Table Settings API from Forsta — 3 operation(s) for crosstabs table settings.
  name: Forsta Crosstabs Table Settings API
  phrasing_intents:
  - id: deleteSurveyCrosstabsTablesettings
    intent: Reset crosstab table settings
    question: How do I reset customized crosstab tables back to their programmed state?
  - id: getSurveyCrosstabsTargetSettings
    intent: Get crosstab settings for a question or globally
    question: What crosstab settings are customized for a particular question?
  - id: updateSurveyCrosstabsTargetSetting
    intent: Update a crosstab setting for a question or globally
    question: How do I change the title shown for a question in crosstabs?
  - id: deleteSurveyCrosstabsTargetSetting
    intent: Delete a crosstab setting for a question or globally
    question: How do I remove a customized crosstab setting so the question uses the default?
  phrasing_ops: 4
  slug: forsta-crosstabs-table-settings-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Crosstabs Validation API from Forsta — 1 operation(s) for crosstabs validation.
  name: Forsta Crosstabs Validation API
  phrasing_intents:
  - id: getSurveyCrosstabsValidate
    intent: Validate crosstab logic
    question: Is my crosstab logic valid before I run it?
  phrasing_ops: 1
  slug: forsta-crosstabs-validation-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Dashboards API from Forsta — 2 operation(s) for dashboards.
  name: Forsta Dashboards API
  phrasing_intents:
  - id: getSurveyDashboards
    intent: List a survey's dashboards
    question: Which dashboards exist for a survey?
  - id: getSurveyDashboard
    intent: Get one survey dashboard
    question: How do I fetch a single dashboard's details?
  - id: updateSurveyDashboard
    intent: Publish or unpublish a dashboard
    question: How do I publish a dashboard so others can see it?
  - id: deleteSurveyDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard from a survey?
  phrasing_ops: 4
  slug: forsta-dashboards-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Data API from Forsta — 5 operation(s) for data.
  name: Forsta Data API
  phrasing_intents:
  - id: getSurveyData
    intent: Download survey responses as tab, flat or fixed-width
    question: How do I export survey responses as a tab-delimited file?
  - id: createSurveyData
    intent: Post survey responses with many fields
    question: Can I post a long list of fields to export survey responses?
  - id: getSurveyDatamap
    intent: Get a survey's question datamap
    question: What does the datamap of a survey look like?
  - id: getSurveyLayouts
    intent: List a survey's data layouts
    question: Which data layouts are configured for a survey?
  - id: getSurveyLayout
    intent: Get one survey data layout
    question: What are the details of a specific survey layout?
  - id: getSurveyCoverage
    intent: Run a coverage report for a survey
    question: How many participants saw each question in a survey?
  phrasing_ops: 6
  slug: forsta-data-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: Get data from multiple live surveys using a single API endpoint (optionally restrict by date and survey paths). A paginated response (10,000 records at a time) with data will be received; once it’s ex
  name: Forsta Data Feed API
  phrasing_intents:
  - id: getDatafeed
    intent: Get new data from a data feed
    question: How do I pull new survey data into my data feed?
  - id: updateDatafeed
    intent: Replace a data feed's state
    question: How do I overwrite the state of a data feed?
  - id: deleteDatafeed
    intent: Reset a data feed's state
    question: How do I clear a data feed so it starts over?
  - id: getDatafeedState
    intent: Get a data feed's internal state
    question: What is the internal state of my data feed?
  - id: createDatafeedAck
    intent: Acknowledge a data feed request
    question: How do I move a data feed forward after a partial response?
  phrasing_ops: 5
  slug: forsta-data-feed-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Datapoint API from Forsta — 3 operation(s) for datapoint.
  name: Forsta Datapoint API
  phrasing_intents:
  - id: datapointCreate
    intent: Add a new datapoint to the panel
    question: How do I add a new datapoint to my panel?
  - id: datapointDelete
    intent: Delete a datapoint and its stored data
    question: How do I remove a datapoint from my panel?
  - id: datapointIdFromLabel
    intent: Look up a datapoint's ID by label
    question: How do I find the ID of a datapoint from its label?
  phrasing_ops: 3
  slug: forsta-datapoint-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: Append, replace or delete data for a datasource. The data argument can be either an array of objects (JSON), a tab delimited file encoded as a single string (utf8 only) or an Excel 2007 file encoded a
  name: Forsta Datasources Data API
  phrasing_intents:
  - id: createSurveyDatasourceData
    intent: Append data to a survey datasource
    question: How do I add new rows to a survey datasource?
  - id: getSurveyDatasourceData
    intent: List a survey datasource's data
    question: How do I read the data in a survey datasource?
  - id: updateSurveyDatasourceData
    intent: Replace a survey datasource's data
    question: How do I overwrite all data in a survey datasource?
  - id: deleteSurveyDatasourceData
    intent: Clear a survey datasource's data
    question: How do I wipe all data out of a survey datasource?
  phrasing_ops: 4
  slug: forsta-datasources-data-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Discrete Choice Model API Calls API from Forsta — 2 operation(s) for discrete choice model api calls.
  name: Forsta Discrete Choice Model API Calls API
  phrasing_intents:
  - id: getSurveyConjointStatus
    intent: Get conjoint statuses for a survey
    question: What conjoint statuses are available for each discrete choice question in a survey?
  - id: getSurveyConjointReport
    intent: Get utilities for a survey conjoint question
    question: How do I get the utilities for one discrete choice question in a survey?
  phrasing_ops: 2
  slug: forsta-discrete-choice-model-api-calls-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The DQ-Specific API Calls API from Forsta — 1 operation(s) for dq-specific api calls.
  name: Forsta DQ-Specific API Calls API
  phrasing_intents:
  - id: getSurveyDqapiLabelName
    intent: Call a DQ API function on a survey question
    question: How do I call a custom DQ API function on a survey question?
  phrasing_ops: 1
  slug: forsta-dq-specific-api-calls-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Email API from Forsta — 4 operation(s) for email.
  name: Forsta Email API
  phrasing_intents:
  - id: portal.email.sendOptOutConfirmation
    intent: Send an unsubscribe confirmation email
    question: How do I send a panelist a confirmation link to unsubscribe?
  - id: portal.email.sendReferFriend
    intent: Send a refer-a-friend email
    question: How do I send a friend referral email that rewards the referrer with points?
  - id: portal.email.sendResetPassword
    intent: Send a password reset email
    question: How do I email a panelist a link to reset their password?
  - id: portal.email.sendOptInConfirmation
    intent: Send an opt-in confirmation email
    question: How do I send an opt-in confirmation to a new panelist's email address?
  phrasing_ops: 4
  slug: forsta-email-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Email Distribution API from Forsta — 1 operation(s) for email distribution.
  name: Forsta Email Distribution API
  phrasing_intents:
  - id: createDistributeEmail
    intent: Send an email with API-generated attachments
    question: How do I email a saved crosstab export to my team?
  phrasing_ops: 1
  slug: forsta-email-distribution-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: 'The Estimate resources are used to determine the pricing and feasibility of a potential sample bid. The Forsta Sample Marketplace expects responses to these calls within 10 seconds before terminating '
  name: Forsta Estimates API
  phrasing_intents:
  - id: demo.post_estimate
    intent: Estimate the cost of a sample
    question: How much will a sample of a given size cost?
  phrasing_ops: 1
  slug: forsta-estimates-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Global Search API from Forsta — 2 operation(s) for global search.
  name: Forsta Global Search API
  phrasing_intents:
  - id: createGlobalsearchEmails
    intent: Find who was sent bulk emails
    question: Which participants received a bulk email sent through Decipher?
  - id: createGlobalsearchEvars
    intent: Find participants with extra variable values
    question: Which participants have a given extra variable value?
  phrasing_ops: 2
  slug: forsta-global-search-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The LM Application Data API from Forsta — 1 operation(s) for lm application data.
  name: Forsta LM Application Data API
  phrasing_intents:
  - id: getSurveyMLSApplicationData
    intent: Get Language Manager application data
    question: Where can I read the language model application data for a survey?
  phrasing_ops: 1
  slug: forsta-lm-application-data-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The LM Application Translations API from Forsta — 1 operation(s) for lm application translations.
  name: Forsta LM Application Translations API
  phrasing_intents:
  - id: updateSurveyMLSApplicationTranslations
    intent: Update Language Manager app translations
    question: How do I update the Language Manager application's translations for a survey?
  phrasing_ops: 1
  slug: forsta-lm-application-translations-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Logic Events API from Forsta — 1 operation(s) for logic events.
  name: Forsta Logic Events API
  phrasing_intents:
  - id: getSchedule
    intent: List scheduled logic events
    question: Which logic events are scheduled across my surveys?
  phrasing_ops: 1
  slug: forsta-logic-events-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Logic Nodes API from Forsta — 2 operation(s) for logic nodes.
  name: Forsta Logic Nodes API
  phrasing_intents:
  - id: createSurveyLogicTrigger
    intent: Run a survey logic node
    question: How do I execute the code behind a logic node in a survey?
  - id: getSurveyLogicDebug
    intent: Read debug messages for a logic node
    question: What debug messages has a survey logic node produced?
  phrasing_ops: 2
  slug: forsta-logic-nodes-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The MaxDiff API Calls API from Forsta — 3 operation(s) for maxdiff api calls.
  name: Forsta MaxDiff API Calls API
  phrasing_intents:
  - id: getSurveyDqapiLabelMaxdiffHitrate
    intent: Calculate MaxDiff hit rate for a DQ label
    question: How often do respondents' answers match the stored coefficients for a MaxDiff question?
  - id: getSurveyDqapiLabelMaxdiffMxd
    intent: Export MaxDiff data for Sawtooth
    question: Can I export MaxDiff results in a format Sawtooth can read?
  - id: getSurveyDqapiLabelMaxdiffTricked
    intent: Export MaxDiff data in tricked format
    question: Can I export MaxDiff responses in tricked format for R's mlogit?
  phrasing_ops: 3
  slug: forsta-maxdiff-api-calls-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: 'Download media files collected via `mediatestimonial` questions. The download process is asynchronous: start a job, poll `/status?id={ident}` until complete, then retrieve the ZIP file via `/status/co'
  name: Forsta Media Testimonial API Calls API
  phrasing_intents:
  - id: createSurveyReportsMedia
    intent: Start a media download for a media testimonial question
    question: How do I download all media files from a media testimonial question?
  phrasing_ops: 1
  slug: forsta-media-testimonial-api-calls-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Miscellaneous API from Forsta — 7 operation(s) for miscellaneous.
  name: Forsta Miscellaneous API
  phrasing_intents:
  - id: getHello
    intent: Say hello to Decipher
    question: How do I say hello to the Decipher API?
  - id: getMeta
    intent: List all implemented API calls
    question: Which API calls does Decipher currently support?
  - id: getSurveyTestToken
    intent: Get a test token for a survey
    question: How do I get a temporary token to test a survey?
  - id: getExceptionsSearch
    intent: Find a logged error by lookup code
    question: How do I look up a logged error using its lookup code?
  - id: getStatus
    intent: Get the status of an async task
    question: Has my long-running async task finished?
  - id: deleteStatus
    intent: Cancel async tasks
    question: How do I cancel a background task?
  - id: getStatusContent
    intent: Download the content of an async task
    question: How do I download the file a background task generated?
  - id: deleteStatusContent
    intent: Delete async task content
    question: How do I free up disk space by deleting async task content?
  phrasing_ops: 9
  slug: forsta-miscellaneous-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: Allows for modification of the participant data. Depending on verb selected you are either deleting/disqualifying participants, modifying data of an existing participant or creating completely new par
  name: Forsta Modifying Data API
  phrasing_intents:
  - id: createSurveyDataEdit
    intent: Create new survey participant records
    question: How do I add new participants to a survey?
  - id: updateSurveyDataEdit
    intent: Update existing survey participant data
    question: How do I change the answers of participants already in a survey?
  - id: deleteSurveyDataEdit
    intent: Delete or disqualify survey participants
    question: How do I delete participants from a survey?
  - id: updateSurveyDataEditMarkers
    intent: Recompute participant markers
    question: How do I fix outdated markers on survey participants?
  - id: createSurveyDataRespondentsImport
    intent: Import survey data from a file
    question: How do I import a tab-delimited file into a survey?
  - id: getSurveyEdits
    intent: Get survey response edits
    question: What edits were made to a survey's responses?
  - id: createSurveyDataDelphiConversion
    intent: Convert a survey to Delphi format
    question: How do I convert a non-Delphi survey to Delphi?
  phrasing_ops: 7
  slug: forsta-modifying-data-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Notes API from Forsta — 2 operation(s) for notes.
  name: Forsta Notes API
  phrasing_intents:
  - id: panelistNoteGetNotes
    intent: List a panelist's notes
    question: What notes have been recorded for a panelist?
  - id: panelistNoteCreateNote
    intent: Add a note for a panelist
    question: How do I record a note about a panelist?
  - id: panelistNoteModifyNote
    intent: Edit a panelist note
    question: Can I change the text of a note I already wrote?
  - id: panelistNoteDeleteNote
    intent: Delete a panelist note
    question: How do I remove a note about a panelist?
  phrasing_ops: 4
  slug: forsta-notes-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Other Survey Languages API from Forsta — 1 operation(s) for other survey languages.
  name: Forsta Other Survey Languages API
  phrasing_intents:
  - id: updateSurveyMLSLanguage
    intent: Add a language to a survey's otherLanguages
    question: How do I add a language to a survey's otherLanguages list?
  - id: deleteSurveyMLSLanguage
    intent: Remove a language from a survey's otherLanguages
    question: How do I remove a language from a survey's otherLanguages?
  phrasing_ops: 2
  slug: forsta-other-survey-languages-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Panel API from Forsta — 3 operation(s) for panel.
  name: Forsta Panel API
  phrasing_intents:
  - id: portal.panel.validateSource
    intent: Check whether a source ID belongs to a panel
    question: Is a particular source ID valid for a panel?
  - id: portal.panel.validateEmail
    intent: Check that an email is valid for a panel
    question: How do I check whether a particular email is valid for a panel?
  - id: panelSelect
    intent: Switch the active panel
    question: How do I switch which panel I'm working on?
  phrasing_ops: 3
  slug: forsta-panel-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Panel Data API from Forsta — 2 operation(s) for panel data.
  name: Forsta Panel Data API
  phrasing_intents:
  - id: getPanelRegistration
    intent: Get a panel's registration survey path
    question: Where is the registration survey for a panel hosted?
  - id: getPanelLink
    intent: Get a panel participant link
    question: How do I get a survey link for a panel participant?
  phrasing_ops: 2
  slug: forsta-panel-data-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Panel Datapoints API from Forsta — 1 operation(s) for panel datapoints.
  name: Forsta Panel Datapoints API
  phrasing_intents:
  - id: getPanelDatapoints
    intent: List datapoints on a panel
    question: What datapoints are on a Kinesis Panel?
  - id: createPanelDatapoints
    intent: Push survey datapoints to a panel
    question: How do I push survey questions as datapoints to a Kinesis Panel?
  phrasing_ops: 2
  slug: forsta-panel-datapoints-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Panelist API from Forsta — 26 operation(s) for panelist.
  name: Forsta Panelist API
  phrasing_intents:
  - id: portal.panelist.create
    intent: Create a panelist on a panel
    question: How do I add a new panelist to a panel with their data points?
  - id: portal.panelist.update
    intent: Update a panelist's data
    question: How do I change a panelist's demographic data?
  - id: portal.panelist.optOut
    intent: Unsubscribe a panelist
    question: How do I unsubscribe a panelist without deleting them?
  - id: portal.panelist.read
    intent: Get a panelist's data
    question: What data points does a panelist have stored?
  - id: portal.panelist.confirm
    intent: Confirm a panelist's join
    question: How do I confirm a panelist actually wants to join the panel?
  - id: portal.panelist.referralHash
    intent: Get a referrer's referral hash
    question: How do I get a referral hash for a referrer?
  - id: portal.panelist.contactFrequenciesGet
    intent: Get the contact frequency settings
    question: Which contact frequency settings are set for a panelist?
  - id: portal.panelist.contactFrequenciesSet
    intent: Set a panelist's contact frequencies
    question: How do I limit how many SMS messages a panelist receives?
  phrasing_ops: 26
  slug: forsta-panelist-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: Endpoints related to panelists
  name: Forsta Panelists API
  phrasing_intents:
  - id: webhookPanelistEvents
    intent: Receive panelist events from webhooks
    question: What does a webhook payload look like when a panelist event happens?
  phrasing_ops: 1
  slug: forsta-panelists-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Panels API from Forsta — 1 operation(s) for panels.
  name: Forsta Panels API
  phrasing_intents:
  - id: getRHCompanyPanels
    intent: List Kinesis Panels for a company
    question: Which Kinesis Panels are available to my company?
  phrasing_ops: 1
  slug: forsta-panels-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Participant Source API from Forsta — 1 operation(s) for participant source.
  name: Forsta Participant Source API
  phrasing_intents:
  - id: getV10AppSamplesource
    intent: Get my participant source configuration
    question: What exit links and entry variables does my app's participant source use?
  - id: patchV10AppSamplesource
    intent: Update my participant source configuration
    question: How do I change the exit links on my participant source?
  phrasing_ops: 2
  slug: forsta-participant-source-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Participant Sources API from Forsta — 3 operation(s) for participant sources.
  name: Forsta Participant Sources API
  phrasing_intents:
  - id: getSurveySampleLinks
    intent: Get participant source links for a sample
    question: Where are the participant source links for a sample in my survey?
  - id: createSurveySamplesourceSign
    intent: Sign participant source links
    question: How do I sign survey links for a participant source?
  - id: createSurveySamplesourceVerify
    intent: Verify signed participant source links
    question: Can I check that participant source links are properly signed?
  phrasing_ops: 3
  slug: forsta-participant-sources-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Points API from Forsta — 5 operation(s) for points.
  name: Forsta Points API
  phrasing_intents:
  - id: portal.points.total
    intent: Get a panelist's available reward points
    question: How many reward points does a panelist have left after using some?
  - id: portal.points.earned
    intent: Get a panelist's total points earned
    question: How many points has a panelist earned overall?
  - id: portal.points.surveys
    intent: Get points earned from surveys
    question: How many points did a panelist earn from completing surveys?
  - id: portal.points.referred
    intent: Get points from referring other panelists
    question: How many points has a panelist earned for referring others?
  - id: portal.points.other
    intent: Get administrator-given points
    question: How many points did an administrator give a panelist?
  phrasing_ops: 5
  slug: forsta-points-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Primary Survey Language API from Forsta — 1 operation(s) for primary survey language.
  name: Forsta Primary Survey Language API
  phrasing_intents:
  - id: updateSurveyMLSLanguagesPrimary
    intent: Set a survey's primary language
    question: How do I change which language is the primary language of a survey?
  phrasing_ops: 1
  slug: forsta-primary-survey-language-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Project API from Forsta — 8 operation(s) for project.
  name: Forsta Project API
  phrasing_intents:
  - id: projectSelect
    intent: Select a project for the connection
    question: How do I pick a project so all my next actions use it?
  - id: projectRewards
    intent: List rewards given out for the selected project
    question: How many reward points have been given out for the project I selected?
  - id: projectCreate
    intent: Create a new project in the selected panel
    question: How do I create a new project in the panel I'm working in?
  - id: projectClose
    intent: Close a project
    question: How do I close a project so no more panelists can start it?
  - id: projectStatsDelivery
    intent: Get delivery stats for a project
    question: How many panelists received the survey message for a project?
  - id: projectStatsReward
    intent: Get reward distribution stats for a project
    question: How are reward points distributed among panelists in a project?
  - id: projectStatsActivity
    intent: Get activity stats for a project
    question: What percentage of invited panelists started a survey for a project?
  - id: projectListing
    intent: List all projects
    question: Which projects exist in my panel?
  phrasing_ops: 8
  slug: forsta-project-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Project Parameters Configuration API from Forsta — 2 operation(s) for project parameters configuration.
  name: Forsta Project Parameters Configuration API
  phrasing_intents:
  - id: createParametersConfig
    intent: Set project parameters for a folder
    question: How do I set the project parameters for a company subdirectory?
  - id: updateParametersConfig
    intent: Disable project parameters for a folder
    question: How do I turn off project parameters for a company subdirectory?
  phrasing_ops: 2
  slug: forsta-project-parameters-configuration-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Project resources are used to create organizational containers for Samples. The Forsta Sample Marketplace expects responses to these calls within 10 seconds before terminating the request.
  name: Forsta Projects API
  phrasing_intents:
  - id: demo.get_project
    intent: Get a project's data
    question: How do I look up a project's details by its ID?
  - id: demo.patch_project
    intent: Update a project's name
    question: Can I rename an existing project?
  - id: demo.post_project
    intent: Create a project
    question: How do I create a new project?
  phrasing_ops: 3
  slug: forsta-projects-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Quickpoll API from Forsta — 6 operation(s) for quickpoll.
  name: Forsta Quickpoll API
  phrasing_intents:
  - id: portal.quickpoll.available
    intent: List quick polls available to the panelist
    question: Which quick polls are available for me to take right now?
  - id: portal.quickpoll.availableCount
    intent: Count quick polls available to the panelist
    question: How many quick polls are still open for me to take?
  - id: portal.quickpoll.completed
    intent: List quick polls the panelist has completed
    question: Which quick polls have I already completed?
  - id: portal.quickpoll.completedCount
    intent: Count completed quick polls
    question: How many quick polls have I already completed?
  - id: portal.quickpoll.saveResponse
    intent: Save a panelist's quick poll response
    question: How do I record the answers a panelist gave to a quick poll?
  - id: portal.quickpoll.stats
    intent: Get results for a quick poll
    question: What are the results of a quick poll my panelists answered?
  phrasing_ops: 6
  slug: forsta-quickpoll-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Redemption API from Forsta — 2 operation(s) for redemption.
  name: Forsta Redemption API
  phrasing_intents:
  - id: portal.redemption.create
    intent: Request a reward redemption
    question: How do I redeem a reward through the panel portal?
  - id: portal.redemption.read
    intent: List a panelist's redemption requests
    question: What reward redemptions has this panelist made?
  phrasing_ops: 2
  slug: forsta-redemption-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Reminder API from Forsta — 1 operation(s) for reminder.
  name: Forsta Reminder API
  phrasing_intents:
  - id: reminderCreate
    intent: Send a reminder to samples in a campaign
    question: How do I remind people who haven't responded to a scheduled invitation?
  phrasing_ops: 1
  slug: forsta-reminder-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Response Summary API from Forsta — 3 operation(s) for response summary.
  name: Forsta Response Summary API
  phrasing_intents:
  - id: getSurveySummaryCompletions
    intent: List completions in a response summary
    question: How do I see the completions tab of a response summary report?
  - id: getSurveySummaryCampaigns
    intent: List campaigns in a response summary
    question: How do I see the campaigns tab of a response summary report?
  - id: getSurveySummarySummarySplits
    intent: List split names for a response summary
    question: Which splits can I break a survey's response summary down by?
  phrasing_ops: 3
  slug: forsta-response-summary-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Reward API from Forsta — 4 operation(s) for reward.
  name: Forsta Reward API
  phrasing_intents:
  - id: portal.reward.types
    intent: List reward types
    question: What reward types can panelists choose from?
  - id: portal.reward.skus
    intent: List SKUs for a reward type
    question: What redemption SKUs are available for a reward type?
  - id: portal.reward.history
    intent: List a panelist's reward history
    question: What rewards has a panelist redeemed?
  - id: portal.reward.historyCount
    intent: Count a panelist's reward history
    question: How many rewards has a panelist redeemed?
  phrasing_ops: 4
  slug: forsta-reward-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Sample API from Forsta — 2 operation(s) for sample.
  name: Forsta Sample API
  phrasing_intents:
  - id: sampleCreate
    intent: Create a sample from panelist identifiers
    question: How do I create a sample from panelist IDs?
  - id: sampleUpdate
    intent: Append data to an existing sample
    question: How do I add more panelist data to a sample I already have?
  phrasing_ops: 2
  slug: forsta-sample-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Sample resources are used to create or alter sample purchases. The Forsta Sample Marketplace expects responses to these calls within 10 seconds before terminating the request.
  name: Forsta Samples API
  phrasing_intents:
  - id: demo.get_sample
    intent: Get sample data
    question: How do I fetch the data behind a sample?
  - id: demo.patch_sample
    intent: Update a sample
    question: How do I change a sample's status or name?
  - id: demo.post_sample
    intent: Create a sample
    question: How do I create a sample for a project?
  phrasing_ops: 3
  slug: forsta-samples-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Saved Crosstabs API from Forsta — 3 operation(s) for saved crosstabs.
  name: Forsta Saved Crosstabs API
  phrasing_intents:
  - id: getSurveyCrosstabsSaved
    intent: List saved crosstabs on a survey
    question: Which saved crosstabs have I created on a survey?
  - id: createSurveyCrosstabsSavedExecute
    intent: Run a saved crosstab report
    question: How do I run a saved crosstab report and get its data?
  - id: createSurveyCrosstabsSavedExport
    intent: Export a saved crosstab report
    question: How do I export a saved crosstab as PowerPoint, Excel or PDF?
  phrasing_ops: 3
  slug: forsta-saved-crosstabs-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Saved Project Parameters API from Forsta — 3 operation(s) for saved project parameters.
  name: Forsta Saved Project Parameters API
  phrasing_intents:
  - id: getParametersSurvey
    intent: Get saved project parameters
    question: What project parameters are saved for a survey?
  - id: getParametersValidateSurvey
    intent: Validate saved project parameters
    question: Are the saved parameters for a survey valid?
  - id: updateParametersUpdateSurvey
    intent: Update saved project parameters
    question: How do I change the stored parameters of a survey?
  phrasing_ops: 3
  slug: forsta-saved-project-parameters-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Section Editor API from Forsta — 1 operation(s) for section editor.
  name: Forsta Section Editor API
  phrasing_intents:
  - id: getSurveySectionEditor
    intent: Get who edits a survey section
    question: Who is the editor of a particular section in my survey?
  phrasing_ops: 1
  slug: forsta-section-editor-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Session API from Forsta — 2 operation(s) for session.
  name: Forsta Session API
  phrasing_intents:
  - id: getSessionGet
    intent: Get a panelist session's status
    question: How do I check whether a panelist has finished their session?
  - id: getSessionUpdate
    intent: Mark a panelist session complete and award points
    question: How do I mark a panelist's session as complete?
  phrasing_ops: 2
  slug: forsta-session-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The SFTP Distribution API from Forsta — 1 operation(s) for sftp distribution.
  name: Forsta SFTP Distribution API
  phrasing_intents:
  - id: createDistributeFtp
    intent: Send API output to an SFTP server
    question: How do I upload saved crosstabs or data exports to an SFTP server?
  phrasing_ops: 1
  slug: forsta-sftp-distribution-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Share Link API from Forsta — 1 operation(s) for share link.
  name: Forsta Share Link API
  phrasing_intents:
  - id: postSurveySummaryShareLink
    intent: Enable or disable a survey summary share link
    question: How do I generate a share link for a survey's response summary?
  - id: getSurveySummaryShareLink
    intent: Get a survey response summary share link
    question: How do I get the shareable link for a survey's response summary?
  phrasing_ops: 2
  slug: forsta-share-link-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Shared Campaign Lists API from Forsta — 1 operation(s) for shared campaign lists.
  name: Forsta Shared Campaign Lists API
  phrasing_intents:
  - id: createSurveyCampaignShared
    intent: Upload a shared recipient list for a survey
    question: How do I share a recipient list with campaigns in a survey?
  phrasing_ops: 1
  slug: forsta-shared-campaign-lists-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Simulated Data API from Forsta — 1 operation(s) for simulated data.
  name: Forsta Simulated Data API
  phrasing_intents:
  - id: createSurveySst
    intent: Run simulated data for a survey
    question: How do I generate simulated responses for a survey?
  phrasing_ops: 1
  slug: forsta-simulated-data-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Slack Distribution API from Forsta — 1 operation(s) for slack distribution.
  name: Forsta Slack Distribution API
  phrasing_intents:
  - id: createDistributeSlack
    intent: Send a message to a Slack channel or user
    question: How do I post a message to a Slack channel from Decipher?
  phrasing_ops: 1
  slug: forsta-slack-distribution-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Supression Lists API from Forsta — 2 operation(s) for supression lists.
  name: Forsta Supression Lists API
  phrasing_intents:
  - id: getSurveyCampaignsSupressions
    intent: List suppression lists for a survey
    question: Which suppression lists exist for a survey?
  - id: updateSurveyCampaignsSupression
    intent: Create a suppression list for a survey
    question: How do I stop a survey from emailing certain recipients?
  - id: getSurveyCampaignsSupression
    intent: Get one suppression list
    question: What emails are on a specific suppression list?
  phrasing_ops: 3
  slug: forsta-supression-lists-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: Endpoints related to survey activities
  name: Forsta Survey Activity API
  phrasing_intents:
  - id: webhookSurveyActivityEvents
    intent: Receive survey activity events
    question: What does a survey activity event look like?
  phrasing_ops: 1
  slug: forsta-survey-activity-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey API from Forsta — 11 operation(s) for survey.
  name: Forsta Survey API
  phrasing_intents:
  - id: portal.survey.completed
    intent: List completed surveys for a panelist
    question: Which surveys has this panelist already completed?
  - id: portal.survey.completedByCategory
    intent: List completed surveys in a category
    question: Which surveys has this panelist completed in a particular category?
  - id: portal.survey.completedCount
    intent: Count completed surveys for a panelist
    question: How many surveys has this panelist completed?
  - id: portal.survey.completedCountByCategory
    intent: Count completed surveys in a category
    question: How many surveys has this panelist completed in a category?
  - id: portal.survey.available
    intent: List surveys available to a panelist
    question: Which surveys are available for me to take?
  - id: portal.survey.availableByCategory
    intent: List surveys available in a category
    question: Which surveys are available in a particular category?
  - id: portal.survey.availableCount
    intent: Count surveys available to a panelist
    question: How many surveys are available for me to take?
  - id: portal.survey.availableCountByCategory
    intent: Count surveys available in a category
    question: How many surveys are available in a particular category?
  phrasing_ops: 11
  slug: forsta-survey-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Element Report Settings API from Forsta — 1 operation(s) for survey element report settings.
  name: Forsta Survey Element Report Settings API
  phrasing_intents:
  - id: createLibrariesCompanySurveyReport
    intent: Save report settings for a library survey element
    question: How do I set the question label on a library report element?
  phrasing_ops: 1
  slug: forsta-survey-element-report-settings-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Elements API from Forsta — 1 operation(s) for survey elements.
  name: Forsta Survey Elements API
  phrasing_intents:
  - id: getLibrariesCompanySurveyElements
    intent: Get the elements of a survey
    question: What questions and elements are in a survey?
  phrasing_ops: 1
  slug: forsta-survey-elements-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Evaluate API from Forsta — 1 operation(s) for survey evaluate.
  name: Forsta Survey Evaluate API
  phrasing_intents:
  - id: createSurveyEvaluate
    intent: Evaluate a survey condition in context
    question: How do I check what a survey condition evaluates to for a participant's context?
  phrasing_ops: 1
  slug: forsta-survey-evaluate-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Files API from Forsta — 3 operation(s) for survey files.
  name: Forsta Survey Files API
  phrasing_intents:
  - id: getSurveyFiles
    intent: List a survey's files
    question: Which system and static files belong to a survey?
  - id: getSurveyFile
    intent: Download a survey file
    question: How do I download a survey's survey.xml or quota.xls?
  - id: updateSurveyFile
    intent: Upload or replace a survey file
    question: How do I upload a new survey.xml to a survey?
  - id: deleteSurveyFile
    intent: Delete a survey file
    question: How do I delete a file from a survey directory?
  - id: getSurveyFileHeaders
    intent: Get column headers of a survey data file
    question: What column headers does a .dat or .txt file in a survey have?
  phrasing_ops: 5
  slug: forsta-survey-files-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: Endpoints related to survey invitations
  name: Forsta Survey Invitation API
  phrasing_intents:
  - id: webhookSurveyInvitationEvents
    intent: Receive survey invitation events
    question: What does a survey invitation event look like in a webhook?
  phrasing_ops: 1
  slug: forsta-survey-invitation-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Panels API from Forsta — 2 operation(s) for survey panels.
  name: Forsta Survey Panels API
  phrasing_intents:
  - id: getSurveyPanels
    intent: List Kinesis panels for a survey
    question: Which Kinesis panels are attached to my survey?
  - id: updateSurveyPanelLink
    intent: Regenerate panel survey IDs
    question: How do I refresh the survey IDs for a survey's Kinesis panels?
  phrasing_ops: 2
  slug: forsta-survey-panels-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Quotas API from Forsta — 2 operation(s) for survey quotas.
  name: Forsta Survey Quotas API
  phrasing_intents:
  - id: getSurveyQuota
    intent: Get a survey's quota limits
    question: What are the current quota limits for a survey?
  - id: updateSurveyQuotaEdit
    intent: Update a survey's quota limits
    question: How do I raise the participant limit for a quota cell?
  phrasing_ops: 2
  slug: forsta-survey-quotas-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey State API from Forsta — 4 operation(s) for survey state.
  name: Forsta Survey State API
  phrasing_intents:
  - id: createSurveyStateLive
    intent: Launch a survey
    question: How do I go live with a survey?
  - id: getSurveyStateLiveWarnings
    intent: List launch warnings
    question: What warnings block a survey from going live?
  - id: getSurveyStateWarnings
    intent: List survey warnings
    question: What warnings are showing up in a live survey?
  - id: createSurveyStateClose
    intent: Close a survey
    question: How do I close a survey so no new participants can start?
  phrasing_ops: 4
  slug: forsta-survey-state-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Subscribers API from Forsta — 1 operation(s) for survey subscribers.
  name: Forsta Survey Subscribers API
  phrasing_intents:
  - id: addSurveySubscribers
    intent: Subscribe users to a survey
    question: How do I add new respondents to a survey?
  - id: removeSurveySubscribers
    intent: Unsubscribe users from a survey
    question: How do I remove respondents from a survey?
  - id: getSurveySubscribers
    intent: List a survey's subscribers
    question: Who is subscribed to a survey?
  phrasing_ops: 3
  slug: forsta-survey-subscribers-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Tasks API from Forsta — 4 operation(s) for survey tasks.
  name: Forsta Survey Tasks API
  phrasing_intents:
  - id: getSurveyTasks
    intent: List tasks on a survey
    question: What tasks are assigned to a particular question on my survey?
  - id: createSurveyTask
    intent: Assign a task to a survey question
    question: How do I assign a reviewer task to a specific question on a survey?
  - id: deleteSurveyTask
    intent: Delete a survey task
    question: Can I remove a task from a survey?
  - id: getSurveyTask
    intent: Get one survey task
    question: What is the status of a specific task on a survey?
  - id: updateSurveyTask
    intent: Update a survey task
    question: Can I mark a survey task as complete?
  - id: createSurveyTaskComment
    intent: Comment on a survey task
    question: How do I leave a comment on a survey task?
  - id: updateSurveyTaskReassignLabel
    intent: Reassign all tasks to a question
    question: Can I reassign every task on one question to a different question?
  phrasing_ops: 7
  slug: forsta-survey-tasks-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Terms API from Forsta — 1 operation(s) for survey terms.
  name: Forsta Survey Terms API
  phrasing_intents:
  - id: getSurveysTerms
    intent: Get the term elements of a survey
    question: What terms and conditions does a survey use?
  phrasing_ops: 1
  slug: forsta-survey-terms-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Users API from Forsta — 2 operation(s) for survey users.
  name: Forsta Survey Users API
  phrasing_intents:
  - id: getSurveyUsers
    intent: List users and groups on a survey
    question: Who has access to a survey and what permissions do they have?
  - id: addSurveyUsers
    intent: Add users and groups to a survey
    question: How do I give a user or group access to a survey?
  - id: removeSurveyUsers
    intent: Remove users and groups from a survey
    question: How do I revoke a user's access to a survey?
  - id: getSurveyUser
    intent: Check one user's survey permissions
    question: What permissions does a specific user have on a survey?
  phrasing_ops: 4
  slug: forsta-survey-users-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Survey Warnings API from Forsta — 1 operation(s) for survey warnings.
  name: Forsta Survey Warnings API
  phrasing_intents:
  - id: getSurveyWarnings
    intent: Get warnings from a survey
    question: What warnings have been reported for a survey?
  phrasing_ops: 1
  slug: forsta-survey-warnings-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Surveys API from Forsta — 8 operation(s) for surveys.
  name: Forsta Surveys API
  phrasing_intents:
  - id: getRHCompanySurveys
    intent: List surveys across companies
    question: Which surveys are available to me across all companies?
  - id: createRHCompanySurvey
    intent: Create a survey for a company
    question: How do I create a new survey in a company?
  - id: getRHSurveysCurrent
    intent: List current survey paths
    question: What survey paths am I allowed to access right now?
  - id: getRHSurveysHistorical
    intent: List all survey paths I've had access to
    question: Which surveys has my user had access to historically?
  - id: getRHSurveysArchived
    intent: List archived surveys
    question: Which surveys have been archived?
  - id: createRhSurveysTemplateCopy
    intent: Create a survey from a template
    question: How do I create a survey from a template?
  - id: createRhSurveyCopy
    intent: Copy an existing survey
    question: How do I duplicate an existing survey?
  - id: getRHSurvey
    intent: Get survey information
    question: What information is shown for a survey in Research Hub?
  phrasing_ops: 10
  slug: forsta-surveys-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Sync Section API from Forsta — 1 operation(s) for sync section.
  name: Forsta Sync Section API
  phrasing_intents:
  - id: createSurveySectionSync
    intent: Merge a survey section into the main survey
    question: How do I push a section of my survey back into the main survey?
  phrasing_ops: 1
  slug: forsta-sync-section-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The System API from Forsta — 1 operation(s) for system.
  name: Forsta System API
  phrasing_intents:
  - id: portal.system.carriers
    intent: List all carriers
    question: Which carriers are available in the system?
  phrasing_ops: 1
  slug: forsta-system-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The System Information API from Forsta — 2 operation(s) for system information.
  name: Forsta System Information API
  phrasing_intents:
  - id: getSysinfo
    intent: Get Beacon system version and hardware info
    question: Which Beacon version and hardware is my instance running?
  - id: updateSysinfo
    intent: Update client contact settings
    question: How do I change the client name or contact details on Beacon?
  - id: getSysinfoConfig
    intent: Get Beacon configuration settings
    question: What configuration settings does Beacon use?
  phrasing_ops: 3
  slug: forsta-system-information-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Token API from Forsta — 1 operation(s) for token.
  name: Forsta Token API
  phrasing_intents:
  - id: getToken
    intent: Check a long-running import or export
    question: Has my bulk panelist import finished?
  phrasing_ops: 1
  slug: forsta-token-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Translation Deltas API from Forsta — 1 operation(s) for translation deltas.
  name: Forsta Translation Deltas API
  phrasing_intents:
  - id: getTranslationDelta
    intent: Get untranslated or outdated translations
    question: Which survey translations are still missing or out of date?
  phrasing_ops: 1
  slug: forsta-translation-deltas-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The translation reservation system is used to mark translations which have already been pulled for translating and to prevent deltas from being pulled multiple times.
  name: Forsta Translation Reservations API
  phrasing_intents:
  - id: getTranslationDeltaReservations
    intent: List active translation reservations
    question: Which translation jobs have active reservations?
  - id: createTranslationDeltaReservation
    intent: Reserve a translation job
    question: How do I reserve a job for translation?
  - id: createTranslationDeltaReservationsDelete
    intent: Cancel translation reservations
    question: How do I cancel several translation reservations at once?
  phrasing_ops: 3
  slug: forsta-translation-reservations-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Translation Resources API from Forsta — 1 operation(s) for translation resources.
  name: Forsta Translation Resources API
  phrasing_intents:
  - id: updateSurveyMLSTranslationResource
    intent: Translate a survey's machine learning text
    question: How do I translate a machine learning text resource in a survey?
  phrasing_ops: 1
  slug: forsta-translation-resources-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Translations API from Forsta — 1 operation(s) for translations.
  name: Forsta Translations API
  phrasing_intents:
  - id: createTranslation
    intent: Post translations for a survey
    question: How do I add translations for a survey in a given language?
  - id: getTranslation
    intent: Get translations for surveys
    question: How do I pull translations for the surveys that need them?
  phrasing_ops: 2
  slug: forsta-translations-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Umerge API from Forsta — 1 operation(s) for umerge.
  name: Forsta Umerge API
  phrasing_intents:
  - id: postSurveysUmerge
    intent: Merge survey data with a target survey
    question: How do I merge a survey's data into another survey?
  phrasing_ops: 1
  slug: forsta-umerge-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Unused Survey Languages API from Forsta — 1 operation(s) for unused survey languages.
  name: Forsta Unused Survey Languages API
  phrasing_intents:
  - id: updateSurveyMLSLanguagesUnused
    intent: Mark a language as unused
    question: How do I stop a language from being used on a survey?
  - id: deleteSurveyMLSLanguagesUnused
    intent: Restore a language previously marked unused
    question: How do I bring back a language I marked as unused?
  phrasing_ops: 2
  slug: forsta-unused-survey-languages-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Usage API from Forsta — 1 operation(s) for usage.
  name: Forsta Usage API
  phrasing_intents:
  - id: getRHUsage
    intent: Get usage data for a date range
    question: How many participants did my projects generate last month?
  phrasing_ops: 1
  slug: forsta-usage-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Users API from Forsta — 8 operation(s) for users.
  name: Forsta Users API
  phrasing_intents:
  - id: getRHUsers
    intent: List users in the system
    question: Which users exist on the Decipher system?
  - id: getRHUser
    intent: Get a user's profile
    question: What is a user's full profile?
  - id: updateRHUser
    intent: Activate, deactivate or move a user
    question: How do I disable a user who left the company?
  - id: createRHUserSendPasswordReset
    intent: Send a password reset email
    question: How do I send a password reset to a user?
  - id: createRHUserReset2FA
    intent: Reset a user's two-factor device
    question: How do I clear a user's two-factor device so they can set up a new one?
  - id: getRHUserStatus
    intent: Check a user's active status
    question: Is a given user active or disabled?
  - id: getRHUserWhiteboard
    intent: Get a user's whiteboard preferences
    question: What preferences are saved on a user's whiteboard?
  - id: deleteRHUserWhiteboardFragement
    intent: Clear part of a user's whiteboard
    question: How do I clear a user's whiteboard settings for one app?
  phrasing_ops: 9
  slug: forsta-users-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Validate Section API from Forsta — 1 operation(s) for validate section.
  name: Forsta Validate Section API
  phrasing_intents:
  - id: getSurveySectionValidate
    intent: Validate a survey section
    question: Can I check that a single section of my survey is valid?
  phrasing_ops: 1
  slug: forsta-validate-section-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Videos API from Forsta — 2 operation(s) for videos.
  name: Forsta Videos API
  phrasing_intents:
  - id: getSurveyVideos
    intent: List videos in a survey
    question: Which videos have been uploaded to a survey?
  - id: createSurveyVideo
    intent: Upload a video to a survey
    question: How do I upload a video to a survey?
  - id: getSurveyVideo
    intent: Get one video from a survey
    question: How do I fetch a single video from a survey?
  phrasing_ops: 3
  slug: forsta-videos-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Warnings Summary API from Forsta — 1 operation(s) for warnings summary.
  name: Forsta Warnings Summary API
  phrasing_intents:
  - id: getRHWarningsSummary
    intent: Summarize project warnings
    question: How many warnings are showing up for each company's projects?
  phrasing_ops: 1
  slug: forsta-warnings-summary-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The Watermarked Videos API from Forsta — 3 operation(s) for watermarked videos.
  name: Forsta Watermarked Videos API
  phrasing_intents:
  - id: updateSurveyVideo
    intent: Increase the number of unique watermarked videos
    question: How do I add more unique watermarked videos to a survey?
  - id: createSurveyVideoCreateDBFile
    intent: Create the watermark database file
    question: How does the Video Player DQ assign watermarked videos to participants?
  - id: getSurveyVideosWatermarkVideos
    intent: List watermarked videos for a survey video
    question: Which watermark IDs are assigned to a particular watermarked video?
  phrasing_ops: 3
  slug: forsta-watermarked-videos-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: The OAuth2 resources are used to validate authentication tokens to allow communication between the applications.
  name: Forsta O Auth2 API
  phrasing_intents:
  - id: demo.post_token
    intent: Get an access token with client credentials
    question: How do I get an access token for the Forsta APIs using my client ID and secret?
  phrasing_ops: 1
  slug: forsta-oauth2-api
- baseURL: https://{server}/api/v1
  baseurl_source: declared
  description: Create new questions in a survey (reporting or survey time). This corresponds to Import Data Element.
  name: Forsta Data Sources API
  phrasing_intents:
  - id: getSurveyDatasources
    intent: List a survey's data sources
    question: Which data sources feed a survey?
  - id: getSurveyDatasource
    intent: Get one survey data source
    question: How do I see the questions and settings of one data source?
  - id: updateSurveyDatasource
    intent: Create or update a survey data source
    question: How do I add a data source to a survey?
  - id: deleteSurveyDatasource
    intent: Delete a survey data source
    question: How do I remove a data source from a survey?
  phrasing_ops: 4
  slug: forsta-data-sources-api
artifact_total: 136
asyncapis:
- description: ''
  name: Forsta Panel Management Webhooks
  slug: forsta-panel-management-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/forsta/finops/forsta-finops.yml
  title: ''
  type: FinOps
  url: finops/forsta-finops.yml
- group: other
  href: https://artifacts.apis.io/forsta/capabilities/forsta-capability-edges.yml
  title: Forsta Business Capability Map
  type: CapabilityMap
  url: capabilities/forsta-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/forsta/overlays/forsta-decipher-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forsta-decipher-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/forsta/overlays/forsta-panel-management-integration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forsta-panel-management-integration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/forsta/overlays/forsta-panel-management-community-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forsta-panel-management-community-overlay.yaml
- group: other
  href: https://artifacts.apis.io/forsta/overlays/forsta-panel-management-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forsta-panel-management-webhooks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/forsta/overlays/forsta-panel-management-vendor-callback-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forsta-panel-management-vendor-callback-overlay.yaml
- group: other
  href: https://artifacts.apis.io/forsta/overlays/forsta-sample-marketplace-partner-contract-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forsta-sample-marketplace-partner-contract-overlay.yaml
- group: other
  href: https://artifacts.apis.io/forsta/overlays/forsta-sample-marketplace-partner-setup-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forsta-sample-marketplace-partner-setup-overlay.yaml
- group: other
  href: https://artifacts.apis.io/forsta/overlays/forsta-sample-marketplace-qualification-list-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forsta-sample-marketplace-qualification-list-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.forsta.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.developer.focusvision.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developer.focusvision.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.developer.focusvision.com/docs/decipher/api
- group: operate
  title: ''
  type: Support
  url: https://help.forsta.com/
- group: company
  title: ''
  type: Blog
  url: https://www.forsta.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ForstaGlobal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forstainfo
- group: start
  title: ''
  type: Login
  url: https://www.forsta.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.forsta.com/legal/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.forsta.com/legal/privacy-notice/
- group: auth
  title: ''
  type: Compliance
  url: https://www.forsta.com/legal-privacy/pg-forsta-technical-and-organizational-measures/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hxplatform.com/
- group: operate
  href: https://artifacts.apis.io/forsta/lifecycle/forsta-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/forsta-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forsta/lifecycle/forsta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forsta-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/forsta/changelog/forsta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/forsta-changelog.yml
- group: auth
  href: https://artifacts.apis.io/forsta/authentication/forsta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forsta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/forsta/scopes/forsta-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/forsta-scopes.yml
- group: design
  href: https://artifacts.apis.io/forsta/conventions/forsta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forsta-conventions.yml
- group: design
  href: https://artifacts.apis.io/forsta/errors/forsta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forsta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forsta/data-model/forsta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forsta-data-model.yml
- group: design
  href: https://artifacts.apis.io/forsta/conformance/forsta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forsta-conformance.yml
- group: build
  href: https://artifacts.apis.io/forsta/packages/forsta-packages.yml
  title: ''
  type: Packages
  url: packages/forsta-packages.yml
- group: build
  href: https://artifacts.apis.io/forsta/packages/forsta-packages.yml
  title: ''
  type: SDKs
  url: packages/forsta-packages.yml
- group: build
  href: https://artifacts.apis.io/forsta/cli/forsta-cli.yml
  title: ''
  type: CLI
  url: cli/forsta-cli.yml
- group: start
  href: https://artifacts.apis.io/forsta/sandbox/forsta-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/forsta-sandbox.yml
- group: design
  href: https://artifacts.apis.io/forsta/asyncapi/forsta-panel-management-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/forsta-panel-management-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/forsta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/forsta/mcp/forsta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forsta-mcp.yml
- group: agent
  href: https://artifacts.apis.io/forsta/agentic-access/forsta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forsta-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/forsta/llms/forsta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forsta-llms.txt
- group: operate
  href: https://artifacts.apis.io/forsta/rate-limits/forsta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forsta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forsta/plans/forsta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forsta-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/forsta/security/forsta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forsta-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forsta/security/forsta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forsta-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pressganey.com/responsible-disclosure-policy/
- group: commercial
  href: https://artifacts.apis.io/forsta/terms/forsta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forsta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forsta/privacy/forsta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forsta-privacy-policy.yml
created: '2025-02-12'
description: 'Forsta is the customer experience and market research technology company formed from the 2021 merger of Confirmit, FocusVision and Dapresy, and acquired by Press Ganey in 2022 to trade as PG Forsta. Its HX Platform spans survey data collection (Decipher / Forsta Surveys), panel and sample management, qualitative research, text and social analytics, and dashboard visualization for customer, employee and brand experience programs. Forsta publishes eight OpenAPI documents covering 345 operations at docs.developer.focusvision.com: the Decipher REST API for survey automation and data extraction, the Panel Management Integration, Community, webhook and vendor-callback contracts, and the Sample Marketplace partner contract that sample providers must implement to be listed.'
finops:
- has_sources: true
  method: derived
  name: Forsta Finops
  primary_unit: ''
  service_category: ''
  slug: forsta-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/forsta.png
layout: provider
mcp_servers:
- description: MCP server; 14 tools listed. A candidate, not confirmed as published by the provider.
  name: Forsta MCP Server
  slug: forsta
modified: '2026-09-10'
name: Forsta
nav: Providers
network: true
overview: 'Forsta publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 120 APIs, including Abandon Section API, API Keys API, API Spec API, and 117 more. Tagged areas include Customer Insights, Feedback, Market Research, Surveys, and Customer Experience.


  The Forsta catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Forsta''s developer surface includes documentation, API reference, support, engineering blog, changelog, authentication, CLI, and 41 more developer resources.'
plans:
- name: Forsta Plans Pricing
  plan_count: 0
  slug: forsta-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Forsta Rate Limits
  slug: forsta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Forsta API Rules
  rule_count: 67
  severity_counts:
    error: 32
    hint: 0
    info: 17
    warn: 18
  slug: forsta-rules
scopes:
- name: Forsta Scopes
  scope_count: 0
  slug: forsta-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.75
      facet: regulatory
      mean: 15.1
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 50.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.29
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 58.3
    developer_ergonomics: 43.6
    discoverability: 78.6
    operational_transparency: 57.1
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 97.4
      derived: 0
      marker_coverage: 0.0
      total: 120
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/forsta/forsta-2026-06-20T181437.png
security:
- kind: authentication
  name: Forsta Authentication
  slug: forsta-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: Forsta Domain Security
  slug: forsta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Forsta Vulnerability Disclosure
  slug: forsta-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 5
skills:
- name: Produce a Forsta crosstab report
  slug: forsta-crosstab-reporting
  url: https://artifacts.apis.io/forsta/skills/forsta-crosstab-reporting.md
- name: Export Forsta survey data without timing out
  slug: forsta-export-survey-data
  url: https://artifacts.apis.io/forsta/skills/forsta-export-survey-data.md
- name: Launch and monitor a Forsta (Decipher) survey
  slug: forsta-launch-and-monitor-survey
  url: https://artifacts.apis.io/forsta/skills/forsta-launch-and-monitor-survey.md
- name: Provision and rotate Forsta API keys
  slug: forsta-manage-api-keys
  url: https://artifacts.apis.io/forsta/skills/forsta-manage-api-keys.md
- name: Run a Forsta survey email campaign
  slug: forsta-run-email-campaign
  url: https://artifacts.apis.io/forsta/skills/forsta-run-email-campaign.md
slug: forsta
tags:
- Customer Insights
- Feedback
- Market Research
- Surveys
- Customer Experience
- Employee Experience
- Panel Management
- Data Collection
- Analytics
- Voice of the Customer
website: https://www.forsta.com/
---
