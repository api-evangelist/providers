---
access_model:
  confidence: medium
  gated_conflict: 'x-api-posture: private but 25 published API entries'
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The Auth API from ev.energy — 1 operation(s) for auth.
  name: ev.energy Auth API
  phrasing_intents:
  - id: post-auth-password_reset
    intent: Request a password reset email
    question: How do I send a password reset link to a user?
  phrasing_ops: 1
  slug: ev-energy-auth-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The Boundary Meters API from ev.energy — 8 operation(s) for boundary meters.
  name: ev.energy Boundary Meters API
  phrasing_intents:
  - id: get-boundary_meter_makes
    intent: List boundary meter makes
    question: Which makes of boundary meters does ev.energy support?
  - id: get-boundary_meter_makes-boundary_meter_make_id
    intent: Get a boundary meter make
    question: What details are stored for one boundary meter make?
  - id: get-boundary_meter_models
    intent: List boundary meter models
    question: Which models of boundary meters exist for a given make?
  - id: get-boundary_meter_models-boundary_meter_model_id
    intent: Get a boundary meter model
    question: What are the specifications of one boundary meter model?
  - id: get-boundary_meters
    intent: List boundary meters
    question: Which boundary meters do I have access to?
  - id: get-boundary_meters-boundary_meter_id
    intent: Get a boundary meter
    question: What are the details of one boundary meter?
  - id: get-boundary_meters-boundary_meter_id-status_logs
    intent: List a boundary meter's status logs
    question: What was the historical status of a boundary meter over time?
  - id: get-boundary_meters-boundary_meter_id-status_logs-timestamp
    intent: Get one boundary meter status log
    question: What state was a boundary meter in at a specific time?
  phrasing_ops: 8
  slug: ev-energy-boundary-meters-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with carbon intensity data.
  name: ev.energy Carbon API
  phrasing_intents:
  - id: get-carbon_feeds
    intent: List carbon intensity data feeds
    question: Which carbon intensity data feeds are available for my region?
  - id: get-carbon_feeds-carbon_feed_id
    intent: Get a carbon feed
    question: What does a particular carbon feed cover?
  - id: get-carbon_feeds-carbon_feed_id-carbon_intensities
    intent: List carbon intensity data points
    question: What were the carbon intensity values for a feed over a time range?
  phrasing_ops: 3
  slug: ev-energy-carbon-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints related to records of charging. See [Understanding charging data](docs/understanding/charging_sessions.md) for how charging sessions (plug-in episodes), charging sub-sessions (per-mode segme
  name: ev.energy Charging Sessions API
  phrasing_intents:
  - id: get-charging_sessions
    intent: List charging sessions
    question: Which charging sessions did my EV records since the feature launched?
  - id: get-charging_sessions-charging_session_id
    intent: Get one charging plug-in episode
    question: How long was my car plugged in for a single session?
  - id: post-charging_sessions-charging_session_id-boost_start
    intent: Start boost charging on a session
    question: How do I force a car to charge at full power right now?
  - id: post-charging_sessions-charging_session_id-boost_end
    intent: End boost charging on a session
    question: How do I stop boost charging and go back to smart charging?
  - id: get-charging_sub_sessions
    intent: List charging sub-sessions
    question: How do I see every time my car switched between smart and boost charging?
  - id: get-charging_sub_sessions-charging_sub_session_id
    intent: Retrieve a charging sub-session
    question: What charging mode was active during a period of my session?
  - id: get-charging_sub_sessions-charging_sub_session_id-energy_usage
    intent: Get when energy was actually delivered in a sub-session
    question: When did my car actually receive energy during a charging sub-session?
  - id: get-charging_sub_sessions-charging_sub_session_id-flags
    intent: Get flags for a charging sub-session
    question: What flags were raised during a charging sub-session?
  phrasing_ops: 14
  slug: ev-energy-charging-sessions-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The CT Clamps API from ev.energy — 4 operation(s) for ct clamps.
  name: ev.energy CT Clamps API
  phrasing_intents:
  - id: get-ct-clamps
    intent: List CT clamps
    question: Which current transformer clamps have I got access to?
  - id: get-ct-clamps-ct_clamp_id
    intent: Get a CT clamp
    question: What are the details of one CT clamp?
  - id: get-ct-clamps-ct_clamp_id-logs
    intent: List a CT clamp's logs
    question: What current measurements has a CT clamp recorded?
  - id: get-ct-clamps-ct_clamp_id-logs-sampled_at
    intent: Get one CT clamp log
    question: What reading did a CT clamp record at a specific time?
  phrasing_ops: 4
  slug: ev-energy-ct-clamps-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints for interacting with EVSEs.
  name: ev.energy EVS Es API
  phrasing_intents:
  - id: get-evse_compatibility-check
    intent: Check whether an EVSE model works in a country
    question: Is this EVSE model supported in the country where it will be installed?
  - id: get-evses
    intent: List EVSEs
    question: Which EVSEs do I have access to?
  - id: get-evses-evse_id
    intent: Get one EVSE
    question: What are the details of a specific EVSE?
  - id: patch-evses-evse_id
    intent: Move an EVSE's location
    question: Can I update the location of an EVSE?
  - id: delete-evses-evse_id
    intent: Decommission an EVSE
    question: How do I disconnect a charge point from ev.energy?
  - id: get-evse_models
    intent: List EVSE models
    question: Which EVSE models are supported?
  - id: get-evse_models-evse_model_id
    intent: Get one EVSE model
    question: What are the details of a specific EVSE model?
  - id: get-evse_makes
    intent: List EVSE makes
    question: Which EVSE manufacturers are supported?
  phrasing_ops: 25
  slug: ev-energy-evses-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The Grid API from ev.energy — 3 operation(s) for grid.
  name: ev.energy Grid API
  phrasing_intents:
  - id: get-grid_feeds
    intent: List grid feeds
    question: Which grid feeds can I use for smart charging decisions?
  - id: get-grid_feeds-grid_feed_id
    intent: Retrieve a grid feed
    question: What are the details of one grid feed?
  - id: get-grid_feeds-grid_feed_id-levels
    intent: List levels for a grid feed
    question: What signal values does a grid feed return over time?
  phrasing_ops: 3
  slug: ev-energy-grid-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The HEM Systems API from ev.energy — 4 operation(s) for hem systems.
  name: ev.energy HEM Systems API
  phrasing_intents:
  - id: get-hem_systems
    intent: List home energy management systems
    question: Which home energy management systems can I see?
  - id: get-hem_systems-hem_system_id
    intent: Get a home energy management system
    question: What are the details of one HEM system?
  - id: get-hem_systems-hem_system_id-energy_stats
    intent: Get energy statistics for a HEM system
    question: How much energy did a home energy management system produce or use over a period?
  - id: get-hem_systems-hem_system_id-live_power
    intent: Get live power data for a HEM system
    question: What is the home energy management system drawing or exporting right now?
  phrasing_ops: 4
  slug: ev-energy-hem-systems-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with home batteries.
  name: ev.energy Home Batteries API
  phrasing_intents:
  - id: get-home_battery_makes
    intent: List home battery makes
    question: Which home battery makes does ev.energy support?
  - id: get-home_battery_makes-home_battery_make_id
    intent: Get a home battery make
    question: What details are stored for one home battery make?
  - id: get-home_battery_models
    intent: List home battery models
    question: Which battery models are available for a given make?
  - id: get-home_battery_models-home_battery_model_id
    intent: Get a home battery model
    question: What specs and details come with a home battery model?
  - id: get-home_batteries
    intent: List home batteries
    question: Which home batteries do I have access to?
  - id: get-home_batteries-home_battery_id
    intent: Get a home battery
    question: What are the details of one home battery?
  - id: get-home_batteries-home_battery_id-status_logs
    intent: List a home battery's status logs
    question: What state has my home battery reported over time?
  - id: get-home_batteries-home_battery_id-status_logs-timestamp
    intent: Get a home battery status log
    question: What was my home battery's state at a specific time?
  phrasing_ops: 8
  slug: ev-energy-home-batteries-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for communicating notifications.
  name: ev.energy Notifications API
  phrasing_intents:
  - id: get-notifications
    intent: List my notifications
    question: What notifications have I received in my inbox?
  - id: patch-notifications-notification_id
    intent: Mark a notification read
    question: How do I mark a notification as read?
  - id: get-notifications-notification_id
    intent: Read a notification
    question: What does a specific notification say?
  phrasing_ops: 3
  slug: ev-energy-notifications-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints related to incentivised charging programs.
  name: ev.energy Programs API
  phrasing_intents:
  - id: get-programs-program_id-vehicle_compatibility
    intent: List a program's vehicle compatibility
    question: Which car models are supported by a given program?
  - id: get-programs
    intent: List energy programs
    question: What EV charging programs are available in my area?
  - id: get-programs-program_id
    intent: Get an EV charging program
    question: What details are available for one EV program?
  - id: get-incentive_schemes
    intent: List incentive schemes a user qualifies for
    question: Which incentive schemes is the logged-in user eligible for?
  - id: post-programs-user-verification
    intent: Verify a user's utility account for a program
    question: How do I upload utility account info to verify a user for a program?
  - id: post-programs-program_id-join
    intent: Enrol a user in a program
    question: How do I enrol a user in an EV program?
  - id: get-programs-program_id-tiers
    intent: List the tiers of a program
    question: What tiers does a program offer?
  - id: get-programs-program_id-tiers-tier_id
    intent: Get one program tier
    question: What does a specific program tier include?
  phrasing_ops: 13
  slug: ev-energy-programs-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with rebates.
  name: ev.energy Rebates API
  phrasing_intents:
  - id: get-rebate_types
    intent: List rebate types
    question: Which rebate types are available to apply for?
  - id: get-rebate_types-rebate_type_id
    intent: Get one rebate type
    question: What are the details of a specific rebate type?
  - id: get-rebate_evidence_types
    intent: List evidence types for rebates
    question: What evidence types do I need to submit for a rebate?
  - id: get-rebate_types-rebate_evidence_type_id
    intent: Get one evidence type
    question: What does a particular evidence type require?
  - id: post-rebates
    intent: Apply for a rebate
    question: How do I start a new rebate application?
  - id: get-rebates
    intent: List my rebate applications
    question: Which rebate applications have I submitted?
  - id: get-rebates-application_id
    intent: Get a rebate application
    question: What is the status of one of my rebate applications?
  - id: patch-user_rebates-application_id
    intent: Attach evidence to a rebate application
    question: How do I upload proof documents to a rebate application?
  phrasing_ops: 13
  slug: ev-energy-rebates-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The Reference Data API from ev.energy — 2 operation(s) for reference data.
  name: ev.energy Reference Data API
  phrasing_intents:
  - id: get-timezones
    intent: List IANA timezones
    question: Which IANA timezone IDs can I use for charging schedules?
  - id: get-timezones-timezone_id
    intent: Get one timezone
    question: What are the details of a specific timezone?
  phrasing_ops: 2
  slug: ev-energy-reference-data-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Geographic regions and region groups used for program eligibility and tariffs.
  name: ev.energy Regions API
  phrasing_intents:
  - id: get-regions
    intent: List regions
    question: Which regions have been created in my organisation?
  - id: post-regions
    intent: Create a region
    question: How do I draw a new region on the map and save it?
  - id: get-regions-region_id
    intent: Get a region's geometry
    question: What is the full boundary of a region I created?
  - id: get-region_groups
    intent: List region groups
    question: What region groups exist in my organisation?
  - id: post-region_groups
    intent: Create a region group with its regions
    question: Can I create a region group along with its member regions in one request?
  - id: get-region_groups-region_group_id
    intent: Get a region group
    question: What regions belong to a region group?
  - id: post-region_groups:validate
    intent: Validate a region group upload
    question: Can I check a region group upload for name clashes before saving it?
  phrasing_ops: 7
  slug: ev-energy-regions-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The root endpoint which lists all the top-level collections.
  name: ev.energy Root API
  phrasing_intents:
  - id: get-root
    intent: Get the API root
    question: What resources does the ev.energy API expose?
  phrasing_ops: 1
  slug: ev-energy-root-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with sites containing multiple EVSEs.
  name: ev.energy Sites API
  phrasing_intents:
  - id: get-evse_sites
    intent: List EVSE sites
    question: Which EVSE sites are available to me?
  - id: get-evse_sites-evse_site_id
    intent: Get an EVSE site
    question: What are the details of one EVSE site?
  - id: get-cpms_providers
    intent: List CPMS providers
    question: Which ChargePoint Management System providers do you integrate with?
  - id: get-cpms_providers-provider_id
    intent: Get a CPMS provider
    question: What details are available for one CPMS provider?
  phrasing_ops: 4
  slug: ev-energy-sites-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with solar arrays and inverters.
  name: ev.energy Solar API
  phrasing_intents:
  - id: get-solar-arrays
    intent: List solar arrays
    question: Which solar arrays do I have access to?
  - id: post-solar-arrays
    intent: Create a solar array
    question: How do I add a solar array to my account?
  - id: get-solar-arrays-solar_array_id
    intent: Get a solar array
    question: What are the details of one solar array?
  - id: patch-solar_arrays-solar_array_id
    intent: Update a solar array
    question: How do I change the capacity of an existing solar array?
  - id: post-inverters
    intent: Create an inverter on a solar array
    question: How do I add an inverter to a solar array?
  - id: get-inverters
    intent: List inverters
    question: Which inverters are linked to my account?
  - id: get-inverters-inverter_id
    intent: Get an inverter
    question: What details are stored for one inverter?
  - id: get-inverter_makes
    intent: List inverter makes
    question: What inverter makes are available to me?
  phrasing_ops: 12
  slug: ev-energy-solar-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with solar forecasts and their logs.
  name: ev.energy Solar Forecasts API
  phrasing_intents:
  - id: get-solar-forecasts
    intent: List solar forecasts
    question: Which solar forecasts do I have access to?
  - id: get-solar-forecasts-solar_forecast_id
    intent: Get a solar forecast
    question: What are the details of one solar forecast?
  - id: get-solar-forecasts-solar_forecast_id-forecast_logs
    intent: List a solar forecast's logs
    question: What historical forecast logs exist for a solar forecast?
  - id: get-solar-forecasts-solar_forecast_id-forecast_logs-valid_period_start
    intent: Get a solar forecast log
    question: What did a solar forecast predict for one valid period?
  phrasing_ops: 4
  slug: ev-energy-solar-forecasts-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with user subscriptions.
  name: ev.energy Subscriptions API
  phrasing_intents:
  - id: get-subscriptions
    intent: List my subscriptions
    question: Which subscriptions do I have access to?
  - id: get-subscription-offerings-offering_id
    intent: Get a subscription offering
    question: What does a particular subscription offering include?
  phrasing_ops: 2
  slug: ev-energy-subscriptions-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with customer support tickets.
  name: ev.energy Support Tickets API
  phrasing_intents:
  - id: get-support_tickets
    intent: List support tickets
    question: Which support tickets have been opened by a particular user?
  - id: get-support_tickets-support_ticket_id
    intent: Get a support ticket
    question: What is the subject and status of a specific support ticket?
  - id: patch-support_tickets-support_ticket_id
    intent: Update a support ticket
    question: How do I change the priority or status of a support ticket?
  - id: get-support_tickets-support_ticket_id-messages
    intent: List messages in a support ticket
    question: What has been said in a support ticket conversation?
  - id: get-support_tickets-support_ticket_id-messages-message_id
    intent: Read one message from a support ticket
    question: Can I view a single message from the support ticket conversation?
  - id: get-support_tickets-categories
    intent: List support ticket categories
    question: What categories and subcategories are available for tickets?
  - id: get-support_ticket_stats-sankey
    intent: Get ticket category flow Sankey data
    question: How do tickets flow from category to subcategory?
  - id: get-support_ticket_stats-volume
    intent: Get ticket volume over time
    question: How many support tickets come in each day?
  phrasing_ops: 13
  slug: ev-energy-support-tickets-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints related to energy suppliers and their tariffs.
  name: ev.energy Tariffs API
  phrasing_intents:
  - id: get-suppliers
    intent: List energy suppliers
    question: Which energy suppliers are available to me?
  - id: get-suppliers-suppler_id
    intent: Get an energy supplier
    question: What details are available for one energy supplier?
  - id: get-tariffs
    intent: List energy tariffs
    question: What energy tariffs are available to me?
  - id: get-tariffs-tariff_id
    intent: Get an energy tariff
    question: What are the details of one energy tariff?
  - id: get-tariff-prices
    intent: List a tariff's price periods
    question: When did the prices on a tariff change over time?
  phrasing_ops: 5
  slug: ev-energy-tariffs-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with users.
  name: ev.energy Users API
  phrasing_intents:
  - id: get-users
    intent: List users
    question: Who are the users in the ev.energy system?
  - id: post-users
    intent: Create a user
    question: How do I add a new user to ev.energy?
  - id: get-users-user_id
    intent: Get a user
    question: What details are stored for a specific user?
  - id: patch-users-user_id
    intent: Update a user
    question: How do I change a user's email or full name?
  - id: get-users-user_id-notification_preferences
    intent: Get a user's notification preferences
    question: Which notification groups is a user subscribed to?
  - id: patch-users-user_id-notification_preferences
    intent: Update a user's notification preferences
    question: How do I turn off email notifications for a user?
  - id: get-users-user_id-route_planner_preferences
    intent: Get a user's route planner preferences
    question: What default vehicle and charger power does a user prefer for route planning?
  - id: patch-users-user_id-route_planner_preferences
    intent: Update a user's route planner preferences
    question: How do I change a user's default vehicle for route planning?
  phrasing_ops: 16
  slug: ev-energy-users-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with vehicles.
  name: ev.energy Vehicles API
  phrasing_intents:
  - id: get-vehicles-vehicle_id-connectors
    intent: List a vehicle's DC-fast connectors
    question: Which DC-fast charging connectors does a vehicle carry, and which one is its native plug?
  - id: patch-vehicles-vehicle_id-connectors
    intent: Update a vehicle's charging connectors
    question: How do I set a vehicle's native DC-fast connector?
  - id: get-vehicles-vehicle_id-state_of_charge
    intent: Get a vehicle's battery state of charge
    question: What is a vehicle's current battery percentage for route planning?
  - id: patch-vehicles-vehicle_id-state_of_charge
    intent: Set a vehicle's battery state of charge
    question: How do I manually set a vehicle's battery percentage?
  - id: get-vehicles
    intent: List vehicles
    question: Which vehicles does my token have access to?
  - id: post-vehicles
    intent: Create an unintegrated vehicle
    question: How do I record a car that can't be integrated with ev.energy?
  - id: get-vehicles-vehicle_id
    intent: Retrieve a vehicle
    question: What details are stored for a specific vehicle?
  - id: patch-vehicles
    intent: Update a vehicle
    question: Can I change a vehicle's battery size or smart charging settings?
  phrasing_ops: 38
  slug: ev-energy-vehicles-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for virtual power plant - dispatch coordination and reporting.
  name: ev.energy VPP API
  phrasing_intents:
  - id: get-evses-evse_id-vpp_modes
    intent: List VPP modes for an EVSE
    question: Which VPP control modes does a given EVSE support?
  - id: get-vehicles-vehicle_id-vpp_modes
    intent: List VPP modes for a vehicle
    question: Which VPP control modes does a particular EV support?
  - id: get-dispatch_coordinators
    intent: List dispatch coordinators
    question: Which dispatch coordinators are available for fleet dispatch?
  - id: get-dispatch_coordinators-dispatch_coordinator_id
    intent: Get a dispatch coordinator
    question: What are the details of one dispatch coordinator?
  - id: post-dispatch_coordinators-dispatch_coordinator_id-dispatch_events
    intent: Create a dispatch event
    question: How do I send a charging dispatch event to a coordinator?
  - id: post-dispatch_coordinators-dispatch_coordinator_id-dispatch_events-dispatch_event_id-cancel
    intent: Cancel a dispatch event
    question: Can I stop a scheduled or active dispatch event?
  - id: get-dispatch_coordinators-dispatch_coordinator_id-dispatch_logs
    intent: List a coordinator's dispatch logs
    question: What has the fleet been charging at over time?
  - id: get-dispatch_coordinators-dispatch_coordinator_id-dispatch_logs-timestamp
    intent: Get one dispatch log for a coordinator
    question: What was the fleet charging power at a specific moment?
  phrasing_ops: 8
  slug: ev-energy-vpp-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for configuring and managing webhooks.
  name: ev.energy Webhooks API
  phrasing_intents:
  - id: get-webhook_portal
    intent: Get a link to the webhook portal
    question: How do I get a one-time link to configure webhooks?
  phrasing_ops: 1
  slug: ev-energy-webhooks-api
artifact_total: 38
asyncapis:
- description: ''
  name: Ev Energy Webhooks
  slug: ev-energy-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/ev-energy/rate-limits/ev-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ev-energy-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/ev-energy/capabilities/ev-energy-capability-edges.yml
  title: ev.energy Business Capability Map
  type: CapabilityMap
  url: capabilities/ev-energy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ev-energy/overlays/ev-energy-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ev-energy-api-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.ev.energy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ev.energy/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ev.energy/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developers.ev.energy/ev.energy-api-v2
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.ev.energy/docs/intro
- group: operate
  title: ''
  type: Support
  url: https://support.ev.energy/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.ev.energy/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ev-energy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ev.energy/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ev.energy/privacy
- group: commercial
  href: https://artifacts.apis.io/ev-energy/plans/ev-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ev-energy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ev-energy/llms/ev-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ev-energy-llms.txt
- group: agent
  href: https://artifacts.apis.io/ev-energy/mcp/ev-energy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ev-energy-mcp.yml
- group: build
  href: https://artifacts.apis.io/ev-energy/mcp/ev-energy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ev-energy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ev-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ev-energy/well-known/ev-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ev-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ev-energy/well-known/ev-energy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ev-energy-security.txt
- group: auth
  href: https://artifacts.apis.io/ev-energy/security/ev-energy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ev-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ev-energy/security/ev-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ev-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ev-energy/security/ev-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ev-energy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ev-energy/terms/ev-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ev-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ev-energy/privacy/ev-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ev-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ev-energy/eligibility/ev-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ev-energy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ev-energy/ai-preferences/ev-energy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ev-energy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ev-energy/data-license/ev-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ev-energy-data-license.yml
created: '2026-08-12'
description: ev.energy is a London- and Palo-Alto-based smart electric-vehicle charging platform. Its cloud software connects EV drivers, vehicles, EVSEs (chargers), home batteries, solar inverters and utility programs so charging can be shifted to cheaper, greener periods and aggregated as grid flexibility. The company operates a consumer driver app across the UK, EU, US and Canada, a white-label platform for utilities and e-mobility businesses, an EV Flex virtual power plant product, and the Smart Charge API — a public OpenAPI 3.1 REST contract at api.ev.energy covering vehicles, EVSEs, charging sessions, schedules, tariffs, solar, home batteries, VPP dispatch, rebates and utility program enrollment.
finops:
- has_sources: true
  method: derived
  name: ev.energy Finops
  primary_unit: ''
  service_category: ''
  slug: ev-energy-finops
  template: true
image: https://cdn.prod.website-files.com/6278ea1f9c10c9550411fdd7/627a9ce3111e36661da5018c_ev-logo-256px.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.ev.energy; 6 tools listed.
  name: ev.energy API Docs MCP Server
  slug: ev-energy-api-docs-mcp-server
modified: '2026-08-12'
name: ev.energy
nav: Providers
network: true
overview: 'ev.energy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Auth API, Boundary Meters API, Carbon API, and 22 more. Tagged areas include Company, Energy, Electric Vehicles, EV Charging, and Smart Charging.


  The ev.energy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ev.energy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 23 more developer resources.'
plans:
- name: ev.energy Plans Pricing
  plan_count: 0
  slug: ev-energy-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: ev.energy Rate Limits
  slug: ev-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: ev.energy API Rules
  rule_count: 76
  severity_counts:
    error: 53
    hint: 0
    info: 5
    warn: 18
  slug: ev-energy-rules
scopes:
- name: ev.energy Scopes
  scope_count: 35
  slug: ev-energy-scopes
  summary_line: 35 scopes
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 13.2
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.11
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 62.4
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 40.5
  previous_composite: 56.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ev-energy/ev-energy-2026-08-17T080920.png
security:
- kind: authentication
  name: ev.energy Authentication
  slug: ev-energy-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ev.energy Domain Security
  slug: ev-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ev.energy Vulnerability Disclosure
  slug: ev-energy-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: ev-energy-dispatch-vpp-event
  slug: ev-energy-dispatch-vpp-event
  url: https://artifacts.apis.io/ev-energy/skills/ev-energy-dispatch-vpp-event.md
- name: ev-energy-onboard-driver-vehicle
  slug: ev-energy-onboard-driver-vehicle
  url: https://artifacts.apis.io/ev-energy/skills/ev-energy-onboard-driver-vehicle.md
- name: ev-energy-read-charging-sessions
  slug: ev-energy-read-charging-sessions
  url: https://artifacts.apis.io/ev-energy/skills/ev-energy-read-charging-sessions.md
slug: ev-energy
tags:
- Company
- Energy
- Electric Vehicles
- EV Charging
- Smart Charging
- Utilities
- Sustainability
- Virtual Power Plant
- Demand Response
- Solar
- Home Energy
- IoT
website: https://www.ev.energy/
---
