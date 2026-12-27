---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 0
  name: Eliq Agentic Access
  operation_count: 148
  slug: eliq-agentic-access
  summary_line: 148 operations · 59 acting
api_count: 4
apis:
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Advice API from Eliq — 3 operation(s) for advice.
  name: Eliq Advice API
  phrasing_intents:
  - id: get-v3-location-advice
    intent: Get advice for a location
    question: What advice does Eliq have for a location?
  - id: patch-v3-location-advice-adviceId
    intent: Mark advice as read or dismissed
    question: How do I mark an advice item as read?
  - id: get-v3-location-advice-monetary-sources
    intent: List monetary sources for savings estimates
    question: Which monetary sources feed the estimated savings for a location?
  phrasing_ops: 3
  slug: eliq-advice-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Anomalies API from Eliq — 1 operation(s) for anomalies.
  name: Eliq Anomalies API
  phrasing_intents:
  - id: get-v3-location-anomalies
    intent: Get anomalies for a location
    question: What anomalies were detected at a location during the last run?
  phrasing_ops: 1
  slug: eliq-anomalies-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Authentication API from Eliq — 2 operation(s) for authentication.
  name: Eliq Authentication API
  phrasing_intents:
  - id: post-v3-auth-user-token
    intent: Generate a user access token for Insights
    question: How do I get an access token to call the Eliq Insights API from my app?
  - id: get-v3-authentication-autologin-ticket
    intent: Generate an autologin ticket
    question: How do I create a ticket that logs a user straight into the Insights web app?
  phrasing_ops: 2
  slug: eliq-authentication-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Breakdown API from Eliq — 1 operation(s) for breakdown.
  name: Eliq Breakdown API
  phrasing_intents:
  - id: get-v3-locations-locationId-breakdown
    intent: Get a location's energy usage breakdown (deprecated)
    question: How was a location's energy usage broken down into categories?
  phrasing_ops: 1
  slug: eliq-breakdown-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Budgets API from Eliq — 2 operation(s) for budgets.
  name: Eliq Budgets API
  phrasing_intents:
  - id: get-v3-locations-locationId-budgets
    intent: Get a location's budget
    question: Is a fuel budget enabled for my location?
  - id: put-v3-locations-locationId-budgets
    intent: Update a location's budget
    question: How do I set a budget limit for a fuel at a location?
  - id: get-v3-locations-locationId-budgets-history
    intent: Get a location's budget history
    question: How has a location's fuel budget performed over time?
  phrasing_ops: 3
  slug: eliq-budgets-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Client details API from Eliq — 1 operation(s) for client details.
  name: Eliq Client details API
  phrasing_intents:
  - id: get-availablelanguages
    intent: List languages available for client details
    question: Which languages can I set for a client's details?
  phrasing_ops: 1
  slug: eliq-client-details-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Dashboards API from Eliq — 1 operation(s) for dashboards.
  name: Eliq Dashboards API
  phrasing_intents:
  - id: postDashboardsByDashboardIdToken
    intent: Mint a token for embedding a dashboard
    question: How do I embed a Databricks AI Agent dashboard in my app?
  phrasing_ops: 1
  slug: eliq-dashboards-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Eliq Connect API from Eliq — 4 operation(s) for eliq connect.
  name: Eliq Eliq Connect API
  phrasing_intents:
  - id: get-v3-users-userId-connections-web-portal-uri
    intent: Get a link to Eliq Connect Web
    question: How do I get a single-use link to send a user to Eliq Connect Web?
  - id: get-v3-users-userId-connections
    intent: List a user's connections
    question: Which energy connections are linked to a user?
  - id: get-v3-connections-connectionId-connection-entities
    intent: List entities on a connection
    question: Which meter and device entities are configured on a connection?
  - id: get-v3-locations-locationId-connection-meta-data
    intent: Check connection status for a location
    question: Is the connection to a location working?
  phrasing_ops: 4
  slug: eliq-eliq-connect-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Energy Data API from Eliq — 8 operation(s) for energy data.
  name: Eliq Energy Data API
  phrasing_intents:
  - id: get-v3-locations-locationId-consumption
    intent: Get a location's energy consumption
    question: How much electricity did a location consume over a date range?
  - id: get-v3-locations-locationId-peakpower
    intent: Get a location's peak power
    question: When did a location hit its highest power draw?
  - id: get-v3-locations-locationId-production
    intent: Get a location's energy production
    question: How much solar energy did a location produce?
  - id: get-v3-locations-locationId-import
    intent: Get a location's energy import
    question: How much electricity did a location import from the grid?
  - id: get-v3-locations-locationId-export
    intent: Get a location's energy export
    question: How much solar energy did a location export to the grid?
  - id: get-v3-locations-locationId-forecast
    intent: Get a location's energy consumption forecast
    question: How much energy will a location use over a forecast period?
  - id: get-v3-locations-locationId-forecast-hourly
    intent: Get a location's hourly energy forecast
    question: Can I get an hourly forecast for a location's energy use?
  - id: get-v3-meters-meterId-energy
    intent: Get energy data for a meter
    question: How much energy did a specific meter record?
  phrasing_ops: 8
  slug: eliq-energy-data-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Energy Performance Certificate API from Eliq — 1 operation(s) for energy performance certificate.
  name: Eliq Energy Performance Certificate API
  phrasing_intents:
  - id: get-v3-locations-locationId-epc-rating
    intent: Get a location's EPC rating
    question: What is the Energy Performance Certificate rating for a property?
  phrasing_ops: 1
  slug: eliq-energy-performance-certificate-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Energy Usage Categories API from Eliq — 1 operation(s) for energy usage categories.
  name: Eliq Energy Usage Categories API
  phrasing_intents:
  - id: get-v3-locations-locationId-euc
    intent: Get a location's energy usage by category
    question: How much electricity and gas did a location use last year, broken down by category?
  phrasing_ops: 1
  slug: eliq-energy-usage-categories-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Health API from Eliq — 1 operation(s) for health.
  name: Eliq Health API
  phrasing_intents:
  - id: get-v3-heartbeat
    intent: Check whether the API is up
    question: Is the Eliq Insights API up and running right now?
  phrasing_ops: 1
  slug: eliq-health-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Home Profile API from Eliq — 2 operation(s) for home profile.
  name: Eliq Home Profile API
  phrasing_intents:
  - id: get-v3-locations-locationId-homeprofile
    intent: Get a location's home profile
    question: What details are stored on a home profile for a location?
  - id: patch-v3-locations-locationId-homeprofile
    intent: Update a location's home profile
    question: How do I update a home profile on a location?
  - id: get-v3-locations-locationId-homeprofile-completion
    intent: Check a location's home profile completion
    question: What percentage of a home profile is filled in?
  phrasing_ops: 3
  slug: eliq-home-profile-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Info API from Eliq — 3 operation(s) for info.
  name: Eliq Info API
  phrasing_intents:
  - id: getInfoAuth
    intent: Get the application's Entra authentication info
    question: What Entra authentication settings does my application use?
  - id: getInfoMe
    intent: Get information about the current user
    question: Who am I logged in as when using the Intelligence API?
  - id: getInfoConfiguration
    intent: Get the Intelligence API client configuration
    question: What configuration is set for the Intelligence API client?
  phrasing_ops: 3
  slug: eliq-info-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Jobs API from Eliq — 8 operation(s) for jobs.
  name: Eliq Jobs API
  phrasing_intents:
  - id: create-job
    intent: Create a job to upsert, delete or export data
    question: How do I create a job to upsert data from a file?
  - id: cancel-job
    intent: Cancel a job before it finishes
    question: How do I cancel a job that is still running?
  - id: get-jobs
    intent: List data management jobs
    question: Which data management jobs have been run?
  - id: get-job
    intent: Get a data management job
    question: What is the status of a specific data management job?
  - id: get-job-failures
    intent: List errors from a data management job
    question: Why did my data management job fail?
  - id: get-job-content
    intent: Download the input file of a job
    question: Where can I download the file I uploaded for a job?
  - id: get-job-result
    intent: Get the result of an export job
    question: What did my export job produce?
  - id: get-job-result-page
    intent: Get a page of a long-running job's result
    question: How do I fetch one page of results from a large data export job?
  phrasing_ops: 8
  slug: eliq-jobs-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Location API from Eliq — 3 operation(s) for location.
  name: Eliq Location API
  phrasing_intents:
  - id: put-locations-locationId
    intent: Create or update a location
    question: How do I create a new location?
  - id: delete-locations-locationId
    intent: Delete a location
    question: Can I delete a location?
  - id: get-locations-locationId
    intent: Get a location
    question: Can I look up one location by its id?
  - id: get-locations
    intent: List locations
    question: Can I page through all my locations?
  - id: get-locations-locationId-meters
    intent: List meters at a location
    question: Which meters are installed at a location?
  phrasing_ops: 5
  slug: eliq-location-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Location home profile API from Eliq — 1 operation(s) for location home profile.
  name: Eliq Location home profile API
  phrasing_intents:
  - id: get-locations-locationId-homeprofile
    intent: Get a location's home profile
    question: What home profile settings are stored for a location?
  - id: put-locations-locationId-homeprofile
    intent: Replace a location's home profile
    question: How do I overwrite a location's home profile with new values?
  - id: delete-locations-locationId-homeprofile
    intent: Delete a location's home profile
    question: How do I clear all home profile settings from a location?
  - id: post-locations-locationId-homeprofile
    intent: Update one property of a location home profile
    question: Can I change just one setting in a location's home profile?
  phrasing_ops: 4
  slug: eliq-location-home-profile-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Location price formulas API from Eliq — 2 operation(s) for location price formulas.
  name: Eliq Location price formulas API
  phrasing_intents:
  - id: get-locations-locationId-priceformulas
    intent: Get a location's price formulas
    question: What price formulas are set for a location?
  - id: post-locations-locationId-priceformulas
    intent: Create or update a location's price formula
    question: How do I set a new price formula for a location?
  - id: delete-locations-locationId-priceformulas
    intent: Delete a location price formula
    question: How do I remove a price formula from a location?
  - id: delete-locations-all-priceformulas
    intent: Delete all price formulas for a location
    question: How do I clear every price formula from a location?
  phrasing_ops: 4
  slug: eliq-location-price-formulas-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Location profile API from Eliq — 7 operation(s) for location profile.
  name: Eliq Location profile API
  phrasing_intents:
  - id: set-locations-locationId-profile-type
    intent: Set a location's profile type
    question: How do I mark a location as residential?
  - id: get-locations-locationId-profile-type
    intent: Get a location's profile type
    question: What type of profile is set on a location?
  - id: set-locations-locationId-profile-values
    intent: Set a location's profile values
    question: How do I set several profile values on a location at once?
  - id: get-locations-locationId-profile
    intent: Get a location's profile values
    question: What profile values are set on a location?
  - id: patch-locations-locationId-profile-value
    intent: Update a location profile value
    question: How do I correct a mistake in a location's profile value?
  - id: delete-locations-locationId-profile
    intent: Delete a location profile value
    question: How do I remove a single profile value from a location?
  - id: get-v3-location-profile-type
    intent: Get a location's profile type (v3)
    question: What profile type is set on a location in the v3 API?
  - id: post-v3-location-profile-type
    intent: Set a location's profile type (v3)
    question: How do I set a location's profile type in the v3 API?
  phrasing_ops: 13
  slug: eliq-location-profile-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Locations API from Eliq — 8 operation(s) for locations.
  name: Eliq Locations API
  phrasing_intents:
  - id: get-v3-locations-locationId
    intent: Get a location by internal ID
    question: How do I look up a location using its internal ID?
  - id: get-v3-locations-locationExtref
    intent: Find a location by external reference
    question: Can I find a location using my own external reference ID?
  - id: get-v3-locations-notification
    intent: List notifications for a location
    question: What notifications have been generated for a location?
  - id: get-v3-locations-notification-settings
    intent: Get a location's notification settings
    question: Which notification types are enabled for a location?
  - id: put-v3-locations-locationId-notifications-settings
    intent: Enable or mute a notification type for a location
    question: How do I stop a notification type going out to email for a location?
  - id: get-v3-locations-locationId-yearly_estimates
    intent: Get a location's manual annual consumption
    question: What annual energy consumption has a user entered for a location?
  - id: post-v3-locations-locationId-yearly_estimates
    intent: Submit a location's annual consumption
    question: How do I enter a user's annual energy consumption for a location?
  - id: delete-v3-locations-locationId-yearly_estimates
    intent: Delete a location's annual consumption value
    question: Can I remove a user-entered annual consumption value for a location?
  phrasing_ops: 10
  slug: eliq-locations-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The LocationSegmentation API from Eliq — 6 operation(s) for locationsegmentation.
  name: Eliq Location Segmentation API
  phrasing_intents:
  - id: postLocationsSegmentationFilter
    intent: Filter segmented locations
    question: How do I filter segmented locations by tariff or other criteria?
  - id: postLocationsSegmentationExportCreate
    intent: Export segmented locations to CSV
    question: How do I export all segmented locations to a CSV file?
  - id: getLocationsSegmentationExportByJobId
    intent: Check a segmented locations export job
    question: Has my segmented locations export finished?
  - id: getLocationsSegmentationExportByJobIdDownload
    intent: Download a segmented locations export
    question: How do I download the CSV file of segmented locations I exported?
  - id: getLocationsSegmentationFilterTariffValues
    intent: Get tariff options for location segmentation
    question: Which tariff values can I filter segmented locations by?
  - id: postLocationsSegmentationMap
    intent: Create a map of segmented locations
    question: How do I generate a map of segmented locations?
  phrasing_ops: 6
  slug: eliq-locationsegmentation-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Market Price API from Eliq — 2 operation(s) for market price.
  name: Eliq Market Price API
  phrasing_intents:
  - id: get-v3-locations-locationId-marketprice-prices
    intent: Get hourly or daily market prices for a location
    question: What were the hourly market prices at a location last month?
  - id: get-v3-locations-locationId-marketprice-price-summary
    intent: Summarize a location's market prices
    question: What was the average, highest and lowest market price at a location this month?
  phrasing_ops: 2
  slug: eliq-market-price-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Meter API from Eliq — 2 operation(s) for meter.
  name: Eliq Meter API
  phrasing_intents:
  - id: put-meter-meterid
    intent: Create or update a meter
    question: How do I register a new meter at a location?
  - id: get-meter-meterid
    intent: Get a meter by external reference
    question: How do I look up a meter using its external reference?
  - id: delete-meter-meterid
    intent: Delete a meter
    question: How do I remove a meter I no longer use?
  - id: get-meters
    intent: List meters
    question: Which meters were created after a certain date?
  phrasing_ops: 4
  slug: eliq-meter-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Meter Energy Day API from Eliq — 1 operation(s) for meter energy day.
  name: Eliq Meter Energy Day API
  phrasing_intents:
  - id: post-daily-energy-meterid
    intent: Record or update a meter's daily energy data
    question: How do I upload daily energy readings for a meter?
  - id: delete-daily-energy-meterid
    intent: Delete a meter's daily energy data
    question: How do I clear daily energy data for a meter?
  - id: get-daily-energy-meterid
    intent: Get a meter's daily energy data
    question: How much energy did a meter produce each day over a date range?
  phrasing_ops: 3
  slug: eliq-meter-energy-day-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Meter Energy High Resolution API from Eliq — 2 operation(s) for meter energy high resolution.
  name: Eliq Meter Energy High Resolution API
  phrasing_intents:
  - id: post-high-resolution-energy-meterid
    intent: Create or update a meter's high-resolution energy data
    question: How do I load hourly energy data into a meter?
  - id: delete-high-resolution-energy-meterid-2
    intent: Delete a meter's high-resolution energy data
    question: How do I clear high-resolution energy data for a meter?
  - id: get-high-resolution-energy-meterid
    intent: Get a meter's high-resolution energy data
    question: How do I pull hourly energy readings for a meter?
  - id: delete-high-resolution-energy-meterid
    intent: Delete a meter's high-resolution energy data (legacy path)
    question: Is there an older endpoint that deletes a meter's high-resolution energy data?
  phrasing_ops: 4
  slug: eliq-meter-energy-high-resolution-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Meter Energy Period API from Eliq — 1 operation(s) for meter energy period.
  name: Eliq Meter Energy Period API
  phrasing_intents:
  - id: post-period-energy-data-meterid
    intent: Store a meter's periodic energy data
    question: How do I upload a meter's monthly energy data?
  - id: get-period-energy-data-meterid
    intent: Get a meter's periodic energy data
    question: How much energy did a meter produce each month?
  - id: delete-period-energy-data-meterid
    intent: Delete a meter's periodic energy data
    question: How do I clear a meter's stored energy data?
  phrasing_ops: 3
  slug: eliq-meter-energy-period-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Meter Energy Reads API from Eliq — 1 operation(s) for meter energy reads.
  name: Eliq Meter Energy Reads API
  phrasing_intents:
  - id: post-meter-reads-meterid
    intent: Store or update a meter's energy reads
    question: How do I record new energy reads for a meter?
  - id: get-meter-reads-meterid
    intent: Get a meter's stored energy reads
    question: What energy reads are stored for a meter?
  - id: delete-meter-reads-meterid
    intent: Delete a meter's stored energy reads
    question: Can I clear the stored reads for a meter?
  phrasing_ops: 3
  slug: eliq-meter-energy-reads-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Meter Max Demand API from Eliq — 2 operation(s) for meter max demand.
  name: Eliq Meter Max Demand API
  phrasing_intents:
  - id: post-max-demand-meterid
    intent: Set or update a meter's max demand data
    question: How do I record a new peak demand value for a meter?
  - id: get-max-demand-meterid
    intent: Get a meter's max demand data
    question: What was the highest power demand recorded for a meter?
  - id: delete-max-demand-meterid
    intent: Delete a meter's max demand data
    question: How do I clear the stored max demand data for a meter?
  - id: delete-max-demand-limit-meterid
    intent: Delete a meter's max demand limits
    question: How do I remove the max demand limits from a meter?
  - id: post-max-demand-limit-meterid
    intent: Set or update a meter's max demand limits
    question: How do I set a maximum demand limit for a meter?
  - id: get-max-demand-limit-meterid
    intent: Get a meter's max demand limits
    question: What are the max demand limits set for a meter?
  phrasing_ops: 6
  slug: eliq-meter-max-demand-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Meter Price Formulas API from Eliq — 3 operation(s) for meter price formulas.
  name: Eliq Meter Price Formulas API
  phrasing_intents:
  - id: get-meter-meterid-price-formulas
    intent: Get a meter's price formulas
    question: What price formulas apply to a given meter?
  - id: add-or-update-meter-price-formulas
    intent: Set or update a meter's price formulas
    question: How do I set the tariff elements on a meter?
  - id: delete-meter-from-date-price-formulas
    intent: Delete a meter's price formulas from a date
    question: How do I remove a meter's price formulas that start on or before a date?
  - id: delete-meter-all-price-formulas
    intent: Delete all price formulas on a meter
    question: How do I clear every price formula from a meter?
  phrasing_ops: 4
  slug: eliq-meter-price-formulas-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Portfolio Accounts API from Eliq — 3 operation(s) for portfolio accounts.
  name: Eliq Portfolio Accounts API
  phrasing_intents:
  - id: put-portfolio-accounts
    intent: Create or update a portfolio account
    question: How do I create a new portfolio account?
  - id: delete-portfolio-accounts
    intent: Delete a portfolio account
    question: How do I delete a portfolio account?
  - id: get-portfolio-accounts
    intent: Get a portfolio account
    question: How do I look up one portfolio account by its id?
  - id: get-portfolio-accounts-by-name
    intent: Find a portfolio account by name
    question: How do I find a portfolio account using its name?
  - id: get-portfolio-accounts-list
    intent: List all portfolio accounts
    question: Which portfolio accounts exist in my portfolio?
  phrasing_ops: 5
  slug: eliq-portfolio-accounts-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Portfolio Groups API from Eliq — 2 operation(s) for portfolio groups.
  name: Eliq Portfolio Groups API
  phrasing_intents:
  - id: put-portfolio-groups
    intent: Create a portfolio group
    question: How do I group several locations together for an aggregate view?
  - id: get-portfolio-groups-list
    intent: List groups on a portfolio account
    question: Which groups are set up on my portfolio account?
  - id: delete-portfolio-groups
    intent: Delete a portfolio group
    question: Can I delete a group I created on my portfolio account?
  - id: get-portfolio-groups
    intent: Get a portfolio group
    question: What locations and users belong to a specific portfolio group?
  phrasing_ops: 4
  slug: eliq-portfolio-groups-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Portfolio Locations API from Eliq — 2 operation(s) for portfolio locations.
  name: Eliq Portfolio Locations API
  phrasing_intents:
  - id: put-portfolio-locations
    intent: Create or update a location on a portfolio account
    question: How do I connect a location to a portfolio account?
  - id: delete-portfolio-locations
    intent: Remove a location from a portfolio account
    question: Can I disconnect a location from a portfolio account?
  - id: get-portfolio-locations
    intent: Get a location on a portfolio account
    question: What are the details of one location on a portfolio account?
  - id: get-portfolio-locations-list
    intent: List locations on a portfolio account
    question: Which locations are connected to a portfolio account?
  phrasing_ops: 4
  slug: eliq-portfolio-locations-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Portfolio Users API from Eliq — 2 operation(s) for portfolio users.
  name: Eliq Portfolio Users API
  phrasing_intents:
  - id: put-portfolio-users
    intent: Create or update a portfolio user
    question: How do I add a new user to a portfolio account?
  - id: delete-portfolio-users
    intent: Delete a user from a portfolio account
    question: How do I remove a user from a portfolio account?
  - id: get-portfolio-users
    intent: Get a user on a portfolio account
    question: How do I look up one user on a portfolio account?
  - id: get-portfolio-users-list
    intent: List users on a portfolio account
    question: Who are the users on a portfolio account?
  phrasing_ops: 4
  slug: eliq-portfolio-users-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Price Formulas API from Eliq — 1 operation(s) for price formulas.
  name: Eliq Price Formulas API
  phrasing_intents:
  - id: get-v3-locations-locationId-price-formula
    intent: Get a location's price formulas
    question: What price formulas apply to a location and its meters?
  phrasing_ops: 1
  slug: eliq-price-formulas-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Similar Homes API from Eliq — 3 operation(s) for similar homes.
  name: Eliq Similar Homes API
  phrasing_intents:
  - id: get-v3-locations-locationId-similarhomes
    intent: See which homes a location is compared to
    question: Which homes is this location compared against in the similar homes group?
  - id: get-v3-locations-locationId-similarhomes-consumption
    intent: Get average energy consumption of similar homes
    question: What is the average energy consumption of homes like mine?
  - id: get-v3-locations-locationId-similarhomes-report
    intent: Get energy consumption for similar homes
    question: How do similar homes at my location spend on gas or electricity?
  phrasing_ops: 3
  slug: eliq-similar-homes-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The User API from Eliq — 4 operation(s) for user.
  name: Eliq User API
  phrasing_intents:
  - id: put-users-userId
    intent: Create or update a user
    question: How do I create a new user with an Eliq ID?
  - id: delete-users-userId
    intent: Delete a user
    question: How do I remove a user from the system?
  - id: get-users-userId
    intent: Get a user
    question: What details are stored for a single user?
  - id: get-users
    intent: List users
    question: How do I list all users?
  - id: post-users-userId-notification
    intent: Send a notification to a user
    question: How do I send a notification to a user?
  - id: get-users-userId-locations
    intent: List a user's locations
    question: Which locations belong to a user?
  phrasing_ops: 6
  slug: eliq-user-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Users API from Eliq — 5 operation(s) for users.
  name: Eliq Users API
  phrasing_intents:
  - id: get-v3-users-userId
    intent: Get a user by internal ID
    question: How do I look up a user's profile using their internal Eliq ID?
  - id: get-v3-users-userId-consents
    intent: Get a user's consents
    question: What consents has a user given?
  - id: put-v3-users-userId-consents
    intent: Update a user's consents
    question: How do I update the consents a user has given?
  - id: get-v3-users-userExtref
    intent: Get a user by external reference
    question: How do I find a user using the client's own ID?
  - id: get--v3-users-userId-locations
    intent: Get a user's locations
    question: Which locations are attached to a user?
  - id: get-v3-users-userId-notifications
    intent: Get a user's sent notifications
    question: Which notifications have been sent to a user?
  phrasing_ops: 6
  slug: eliq-users-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Eliq — 2 operation(s) for .well known.
  name: Eliq .well Known API
  phrasing_intents:
  - id: get-jwks
    intent: Get the public keys for JWT verification
    question: Where do I get the public keys to verify signed JWTs from Eliq?
  - id: get-openid-configuration
    intent: Get the OpenID Connect discovery document
    question: What endpoints and claim types does the OpenID Connect discovery document list?
  phrasing_ops: 2
  slug: eliq-well-known-api
- baseURL: https://auth-api.eliq.com
  baseurl_source: declared
  description: The Oauth API from Eliq — 1 operation(s) for oauth.
  name: Eliq OAUTH API
  phrasing_intents:
  - id: post-oauth-token
    intent: Request an access token
    question: How do I get an access token for the data management API?
  phrasing_ops: 1
  slug: eliq-oauth-api
artifact_total: 129
asyncapis:
- description: GENERATED by API Evangelist from Eliq's published webhook documentation (https://developer.eliq.com/doc/webhooks), 2026-09-06. Eliq publishes no AsyncAPI document of its own. Every channel, message an
  name: Eliq Notifications (webhooks)
  slug: eliq-notifications-asyncapi
- description: ''
  name: Eliq Webhooks
  slug: eliq-webhooks
common:
- group: other
  href: https://artifacts.apis.io/eliq/capabilities/eliq-capability-edges.yml
  title: Eliq Business Capability Map
  type: CapabilityMap
  url: capabilities/eliq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eliq/agentic-access/eliq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eliq-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eliq/rules/eliq-rules.yml
  title: ''
  type: Spectral
  url: rules/eliq-rules.yml
- group: design
  href: https://artifacts.apis.io/eliq/json-ld/eliq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eliq-context.jsonld
- group: design
  href: https://artifacts.apis.io/eliq/vocabulary/eliq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eliq-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/eliq/hosts/eliq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eliq-hosts.yml
- group: other
  href: https://artifacts.apis.io/eliq/vendors/eliq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eliq-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/eliq/finops/eliq-finops.yml
  title: ''
  type: FinOps
  url: finops/eliq-finops.yml
- group: other
  href: https://artifacts.apis.io/eliq/overlays/eliq-auth-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eliq-auth-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eliq/overlays/eliq-data-management-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eliq-data-management-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eliq/overlays/eliq-insights-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eliq-insights-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eliq/overlays/eliq-intelligence-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eliq-intelligence-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/eliq/authentication/eliq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eliq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eliq/security/eliq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eliq-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetEliq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eliq
- group: company
  title: ''
  type: Website
  url: https://eliq.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.eliq.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.eliq.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.eliq.com/learn/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.eliq.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.eliq.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.eliq.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.eliq.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://developer.eliq.com/create-account
- group: start
  title: ''
  type: Login
  url: https://developer.eliq.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eliq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eliq.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/eliq/conventions/eliq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eliq-conventions.yml
- group: design
  href: https://artifacts.apis.io/eliq/conventions/eliq-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eliq-conventions.yml
- group: design
  href: https://artifacts.apis.io/eliq/errors/eliq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eliq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eliq/lifecycle/eliq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eliq-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/eliq/lifecycle/eliq-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/eliq-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/eliq/changelog/eliq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eliq-changelog.yml
- group: operate
  href: https://artifacts.apis.io/eliq/rate-limits/eliq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eliq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eliq/plans/eliq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eliq-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/eliq/scopes/eliq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eliq-scopes.yml
- group: design
  href: https://artifacts.apis.io/eliq/conformance/eliq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eliq-conformance.yml
- group: design
  href: https://artifacts.apis.io/eliq/data-model/eliq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eliq-data-model.yml
- group: build
  href: https://artifacts.apis.io/eliq/examples/eliq-examples.yml
  title: ''
  type: Examples
  url: examples/eliq-examples.yml
- group: build
  href: https://artifacts.apis.io/eliq/packages/eliq-packages.yml
  title: ''
  type: Packages
  url: packages/eliq-packages.yml
- group: build
  href: https://artifacts.apis.io/eliq/packages/eliq-packages.yml
  title: ''
  type: SDKs
  url: packages/eliq-packages.yml
- group: design
  href: https://artifacts.apis.io/eliq/components/eliq-components.yml
  title: ''
  type: Components
  url: components/eliq-components.yml
- group: start
  href: https://artifacts.apis.io/eliq/sandbox/eliq-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eliq-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/eliq/well-known/eliq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eliq-well-known.yml
- group: agent
  href: https://artifacts.apis.io/eliq/mcp/eliq-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eliq-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eliq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eliq/asyncapi/eliq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eliq-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/eliq/asyncapi/eliq-notifications-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/eliq-notifications-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/eliq/terms/eliq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eliq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eliq/privacy/eliq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eliq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eliq/eligibility/eliq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eliq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eliq/data-license/eliq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eliq-data-license.yml
created: '2025-05-02'
description: 'Eliq is a Swedish energy-data company (Eliq AB, Gothenburg) that gives utilities and energy-app developers an API layer over household energy data. Its Data Management API ingests users, locations, meters, consumption readings and tariff price formulas — synchronously or as asynchronous NDJSON bulk jobs — and its Insights API returns presentation-ready analytics on top of that data: consumption and cost by day, week, month and year, CO2 footprint, appliance-level disaggregation (NILM), day-ahead market prices, peak power and dynamic capacity, tariff comparison, PV production, forecasting, anomaly detection, similar-homes benchmarking, budgets and personalised advice. An Intelligence API adds portfolio segmentation for utility service and growth teams, and an OAuth 2.0 Auth API issues app and delegated tokens for all of it. Eliq also ships 20 embeddable web components and pushes notification webhooks signed with HMAC-SHA256. Access is commercial — credentials are issued by an
  account manager — but all four OpenAPI contracts are published publicly.'
finops:
- has_sources: true
  method: derived
  name: Eliq Finops
  primary_unit: ''
  service_category: ''
  slug: eliq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eliq.png
json_schemas:
- name: AcceptedResult
  property_count: 6
  slug: eliq-accepted-result
- name: AdvicePatchInput
  property_count: 3
  slug: eliq-advice-patch-input
- name: Advice
  property_count: 18
  slug: eliq-advice
- name: Anomaly
  property_count: 3
  slug: eliq-anomaly
- name: AuthInfoResult
  property_count: 2
  slug: eliq-auth-info-result
- name: BudgetHistory
  property_count: 7
  slug: eliq-budget-history
- name: Budget
  property_count: 10
  slug: eliq-budget
- name: ConnectionEntity
  property_count: 5
  slug: eliq-connection-entity
- name: ConnectionMetaData
  property_count: 1
  slug: eliq-connection-meta-data
- name: Connection
  property_count: 4
  slug: eliq-connection
- name: Consent
  property_count: 9
  slug: eliq-consent
- name: DashboardEmbedTokenResult
  property_count: 5
  slug: eliq-dashboard-embed-token-result
- name: DeviceMaxDemandLimit
  property_count: 4
  slug: eliq-device-max-demand-limit
- name: DeviceMaxDemand
  property_count: 3
  slug: eliq-device-max-demand
- name: EliqConnectUriResponse
  property_count: 1
  slug: eliq-eliq-connect-uri-response
- name: EnergyDailyData
  property_count: 5
  slug: eliq-energy-daily-data
- name: EnergyHighResolutionData
  property_count: 4
  slug: eliq-energy-high-resolution-data
- name: EnergyMonthlyData
  property_count: 8
  slug: eliq-energy-monthly-data
- name: EpcRatingResponse
  property_count: 6
  slug: eliq-epc-rating-response
- name: EUC
  property_count: 6
  slug: eliq-euc
- name: ExportJob
  property_count: 2
  slug: eliq-export-job
- name: FilterRequest
  property_count: 1
  slug: eliq-filter-request
- name: FilterResponse
  property_count: 3
  slug: eliq-filter-response
- name: HomeprofileOptions
  property_count: 10
  slug: eliq-home-profile-option
- name: HomeProfileProperty
  property_count: 3
  slug: eliq-home-profile-property
- name: Homeprofile
  property_count: 5
  slug: eliq-homeprofile
- name: IntelligenceApiConfiguration
  property_count: 2
  slug: eliq-intelligence-api-configuration
- name: JobEntry
  property_count: 12
  slug: eliq-job-entry
- name: JobFailedRow
  property_count: 3
  slug: eliq-job-failed-row
- name: JobResultRow
  property_count: 4
  slug: eliq-job-result-row
- name: LocationNotificationSettingsInput
  property_count: 6
  slug: eliq-location-notification-settings-input
- name: LocationPriceFormula
  property_count: 9
  slug: eliq-location-price-formula
- name: LocationProfileSettings_2
  property_count: 2
  slug: eliq-location-profile-settings-2
- name: LocationProfileSettings
  property_count: 2
  slug: eliq-location-profile-settings
- name: LocationProfileValueRequest_2
  property_count: 3
  slug: eliq-location-profile-value-request-2
- name: LocationProfileValueResponse_2
  property_count: 4
  slug: eliq-location-profile-value-response-2
- name: LocationProfileValueResponse
  property_count: 4
  slug: eliq-location-profile-value-response
- name: Location
  property_count: 10
  slug: eliq-location
- name: MapSegmentationResponseDto
  property_count: 1
  slug: eliq-map-segmentation-response-dto
- name: MarketPriceResponseDto
  property_count: 5
  slug: eliq-market-price-response-dto
- name: MarketPriceSummaryDto
  property_count: 5
  slug: eliq-market-price-summary-dto
- name: MeterDataResult
  property_count: 6
  slug: eliq-meter-data-result
- name: MeterPriceFormula
  property_count: 8
  slug: eliq-meter-price-formula
- name: Meter
  property_count: 14
  slug: eliq-meter
- name: MyInfoResult
  property_count: 2
  slug: eliq-my-info-result
- name: NoContentResult
  property_count: 1
  slug: eliq-no-content-result
- name: NonSmartMeterReadDto
  property_count: 6
  slug: eliq-non-smart-meter-read-dto
- name: NotificationDto
  property_count: 4
  slug: eliq-notification-dto
- name: Notification
  property_count: 7
  slug: eliq-notification
- name: NotificationSettingsResponse
  property_count: 8
  slug: eliq-notification-settings-response
- name: OkObjectResult
  property_count: 5
  slug: eliq-ok-object-result
- name: PagedFilterRequest
  property_count: 2
  slug: eliq-paged-filter-request
- name: PatchDocument
  property_count: 0
  slug: eliq-patch-document
- name: PatchLocationProfileRequestModel_2
  property_count: 2
  slug: eliq-patch-location-profile-request-model-2
- name: PeakPowerResponse
  property_count: 12
  slug: eliq-peak-power-response
- name: PortfolioAccount
  property_count: 3
  slug: eliq-portfolio-account
- name: PortfolioGroupAddDto
  property_count: 3
  slug: eliq-portfolio-group-add-dto
- name: PortfolioGroup
  property_count: 8
  slug: eliq-portfolio-group
- name: PortfolioLocation
  property_count: 3
  slug: eliq-portfolio-location
- name: PortfolioUser
  property_count: 6
  slug: eliq-portfolio-user
- name: PriceFormula
  property_count: 7
  slug: eliq-price-formula
- name: Result wrapper
  property_count: 2
  slug: eliq-result-wrapper
- name: SavingMonetarySource
  property_count: 3
  slug: eliq-saving-monetary-source
- name: SimilarHomesConsumptionResultModel
  property_count: 2
  slug: eliq-similar-homes-consumption-result-model
- name: SimilarHomesGroupResultModel
  property_count: 2
  slug: eliq-similar-homes-group-result-model
- name: SimilarHomesReportResultModel
  property_count: 2
  slug: eliq-similar-homes-report-result-model
- name: TariffFilterOptions
  property_count: 2
  slug: eliq-tariff-filter-options
- name: Temperature data
  property_count: 4
  slug: eliq-temperature-data
- name: TimeSeriesData
  property_count: 13
  slug: eliq-time-series-data
- name: Time series data
  property_count: 10
  slug: eliq-timeseries-data
- name: Token request
  property_count: 9
  slug: eliq-token-request
- name: Token response
  property_count: 5
  slug: eliq-token-response
- name: UserNotification
  property_count: 6
  slug: eliq-user-notification
- name: User
  property_count: 8
  slug: eliq-user
- name: YearlyEstimate
  property_count: 5
  slug: eliq-yearly-estimate
jsonld:
- class_count: 120
  name: Eliq Context
  property_count: 217
  slug: eliq-context
layout: provider
modified: '2026-09-06'
name: Eliq
nav: Providers
network: true
overview: 'Eliq publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Advice API, Anomalies API, Authentication API, and 36 more. Tagged areas include Energy, Utilities, Analytics, Sustainability, and Energy Data.


  The Eliq catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Eliq''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, signup flow, and 46 more developer resources.'
plans:
- name: Eliq Plans Pricing
  plan_count: 0
  slug: eliq-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Eliq Rate Limits
  slug: eliq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Eliq API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 3
  slug: eliq-rules
scopes:
- name: Eliq Scopes
  scope_count: 4
  slug: eliq-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.2
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.93
  coverage:
    artifact_dirs: 45
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 71.5
    discoverability: 71.4
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 9.1
      derived: 0
      marker_coverage: 5.1
      total: 39
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/eliq/eliq-2026-06-20T180608.png
security:
- kind: authentication
  name: Eliq Authentication
  slug: eliq-authentication
  summary_line: oauth2/http · 1 scheme
- kind: domain-security
  name: Eliq Domain Security
  slug: eliq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: eliq-bulk-load-energy-data
  slug: eliq-bulk-load-energy-data
  url: https://artifacts.apis.io/eliq/skills/eliq-bulk-load-energy-data.md
- name: eliq-consume-webhooks
  slug: eliq-consume-webhooks
  url: https://artifacts.apis.io/eliq/skills/eliq-consume-webhooks.md
- name: eliq-onboard-customer
  slug: eliq-onboard-customer
  url: https://artifacts.apis.io/eliq/skills/eliq-onboard-customer.md
- name: eliq-present-energy-insights
  slug: eliq-present-energy-insights
  url: https://artifacts.apis.io/eliq/skills/eliq-present-energy-insights.md
slug: eliq
tags:
- Energy
- Utilities
- Analytics
- Sustainability
- Energy Data
- Smart Meter
- Disaggregation
- Forecasting
- Segmentation
- Consumption
- Tariffs
- Insights
website: https://eliq.com
---
