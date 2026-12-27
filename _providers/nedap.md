---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The API for iD Cloud, Nedap's RFID item-level inventory platform for unified commerce, used to integrate store and supply-chain stock data with ERP and point-of-sale systems on top of an EPCIS engine.
  name: Nedap Retail iD Cloud API
  slug: nedap-retail-id-cloud-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Address API from Nedap — 15 operation(s) for address.
  name: Nedap Address API
  phrasing_intents:
  - id: AddressAPI.byId
    intent: Get an address by id
    question: Can I fetch a single address record by its id?
  - id: AddressAPI.byCareProviderId
    intent: List addresses of a care provider
    question: Which addresses belong to a care provider?
  - id: AddressAPI.byClientContactRelationId
    intent: List addresses of a client contact relation
    question: What addresses are linked to a client contact relation?
  - id: AddressAPI.byClientContactRelationId2
    intent: List addresses of a client contact relation (legacy)
    question: Is there an older endpoint for client contact relation addresses?
  - id: AddressAPI.byClientId
    intent: List addresses of a client
    question: Which addresses are on file for a client?
  - id: AddressAPI.mainAddressByClientId
    intent: Find a client's current residence address
    question: Where does a client currently live?
  - id: AddressAPI.byEmployeeId
    intent: List addresses of an employee
    question: Which addresses are on file for an employee?
  - id: AddressAPI.mainAddressByEmployeeId
    intent: Find an employee's current main address
    question: What is an employee's currently active main address?
  phrasing_ops: 15
  slug: nedap-address-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The admin.BackgroundImage API from Nedap — 2 operation(s) for admin.backgroundimage.
  name: Nedap Admin.Background Image API
  phrasing_intents:
  - id: admin.BackgroundImageAPI.get
    intent: Get the admin background image
    question: What background image is shown on the admin interface?
  - id: getV0AdministrationAdminBackgroundImage
    intent: Get the v0 admin background image
    question: Can I fetch the admin background image from the v0 administration endpoint?
  phrasing_ops: 2
  slug: nedap-admin-backgroundimage-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The admin.License API from Nedap — 2 operation(s) for admin.license.
  name: Nedap Admin.License API
  phrasing_intents:
  - id: admin.LicenseAPI.all
    intent: List all licenses
    question: Which licenses are available in the LicenseAPI?
  - id: getV0AdministrationAdminLicenses
    intent: List licenses via the v0 admin endpoint
    question: Is there an older v0 admin endpoint for licenses?
  phrasing_ops: 2
  slug: nedap-admin-license-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The admin.LogoImage API from Nedap — 4 operation(s) for admin.logoimage.
  name: Nedap Admin.Logo Image API
  phrasing_intents:
  - id: admin.LogoImageAPI.get
    intent: Get the admin logo image
    question: What logo image is currently set for the admin interface?
  - id: admin.LogoImageAPI.download
    intent: Download the admin logo image
    question: How do I download the admin logo image?
  - id: getV0AdministrationAdminLogoImage
    intent: View the organization's logo image details
    question: What does the logo image record for our Nedap organization look like?
  - id: getV0AdministrationAdminLogoImageDownload
    intent: Download the organization's logo image file
    question: Is it possible to download the organization logo as an image file?
  phrasing_ops: 4
  slug: nedap-admin-logoimage-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The admin.TimesheetConfig API from Nedap — 2 operation(s) for admin.timesheetconfig.
  name: Nedap Admin.Timesheet Config API
  phrasing_intents:
  - id: admin.TimesheetConfigAPI.get
    intent: Get the timesheet configuration
    question: Which tables and planning text are enabled in the timesheet config?
  - id: admin.TimesheetConfigAPI.update
    intent: Update the timesheet configuration
    question: Can I turn on the worked hours table in the timesheet config?
  - id: getV0AdministrationAdminTimesheetconfig
    intent: Get the v0 timesheet config
    question: What does the v0 timesheet configuration return?
  - id: putV0AdministrationAdminTimesheetconfig
    intent: Update the v0 timesheet config
    question: Can I update the v0 timesheet config with a new planning text?
  phrasing_ops: 4
  slug: nedap-admin-timesheetconfig-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The admin.Version API from Nedap — 2 operation(s) for admin.version.
  name: Nedap Admin.Version API
  phrasing_intents:
  - id: admin.VersionAPI.get
    intent: Get the current version
    question: Which version of the administration API is the server on?
  - id: getV0AdministrationAdminVersion
    intent: Get the v0 admin version
    question: What version does the v0 administration endpoint report?
  phrasing_ops: 2
  slug: nedap-admin-version-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Agbcode API from Nedap — 6 operation(s) for agbcode.
  name: Nedap Agbcode API
  phrasing_intents:
  - id: AgbcodeAPI.all
    intent: List all AG-B codes
    question: What AG-B codes are available in the AG-B code API?
  - id: AgbcodeAPI.byId
    intent: Get an AG-B code by ID
    question: How do I look up one AG-B code by its ID?
  - id: AgbcodeAPI.sortedByClientId
    intent: List a client's AG-B codes sorted by location depth
    question: How do I get the AG-B codes of a client's locations sorted by tree depth?
  - id: getV0AdministrationAgbcodes
    intent: List all AG-B codes (v0 admin)
    question: Can I get the full list of AG-B codes through the v0 administration endpoint?
  - id: getV0AdministrationAgbcodesById
    intent: Get an AG-B code by ID (v0 admin)
    question: How do I fetch one AG-B code through the v0 administration API?
  - id: getV0AdministrationAgbcodesByClientIdByIdSorted
    intent: List a client's AG-B codes (v0 admin)
    question: Can the v0 administration endpoint list a client's AG-B codes sorted by location depth?
  phrasing_ops: 6
  slug: nedap-agbcode-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The agenda.AgendaOccurrence API from Nedap — 18 operation(s) for agenda.agendaoccurrence.
  name: Nedap Agenda.Agenda Occurrence API
  phrasing_intents:
  - id: agenda.AgendaOccurrenceAPI.byId
    intent: Get one appointment occurrence
    question: How do I read a single appointment occurrence by its id?
  - id: agenda.AgendaOccurrenceAPI.destroyFollowing
    intent: Delete an appointment occurrence and all later ones
    question: How do I delete an appointment occurrence and every occurrence after it?
  - id: agenda.AgendaOccurrenceAPI.destroyIncidentally
    intent: Delete only one appointment occurrence
    question: How do I delete just one appointment occurrence without affecting the rest of the series?
  - id: agenda.AgendaOccurrenceAPI.updateFollowing
    intent: Update an appointment occurrence and all later ones
    question: How do I change an appointment occurrence and every occurrence after it?
  - id: agenda.AgendaOccurrenceAPI.updateIncidentally
    intent: Update an occurrence without updating the following ones
    question: Can I change just one occurrence of a recurring appointment?
  - id: agenda.AgendaOccurrenceAPI.byClientId
    intent: List a client's appointment occurrences
    question: Which appointments are scheduled for a particular client?
  - id: agenda.AgendaOccurrenceAPI.byEmployeeId
    intent: List an employee's appointment occurrences
    question: Which appointments are scheduled for a particular employee?
  - id: agenda.AgendaOccurrenceAPI.byGroupUuid
    intent: List a group's appointment occurrences
    question: Which appointments are scheduled for a particular group?
  phrasing_ops: 18
  slug: nedap-agenda-agendaoccurrence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The agenda.AgendaSeries API from Nedap — 6 operation(s) for agenda.agendaseries.
  name: Nedap Agenda.Agenda Series API
  phrasing_intents:
  - id: agenda.AgendaSeriesAPI.create
    intent: Create an agenda series
    question: How do I create a recurring appointment series in Agenda?
  - id: agenda.AgendaSeriesAPI.archiveGroup
    intent: Archive an agenda series from a group
    question: How do I archive an agenda series that belongs to a groupcare group?
  - id: agenda.AgendaSeriesAPI.updateGroup
    intent: Update group information on an agenda series
    question: How do I change the group assigned to an existing agenda series?
  - id: postV0AgendaAgendaSeries
    intent: Create a recurring agenda appointment series
    question: What do I need to schedule a repeating appointment that happens every few weeks in Nedap Agenda?
  - id: postV0AgendaAgendaSeriesArchiveGroup
    intent: Archive an agenda series under a group
    question: How do I archive an agenda series from a groupcare group?
  - id: putV0AgendaAgendaSeriesUpdateGroup
    intent: Change group information on an agenda series
    question: Can I update which group an agenda series belongs to?
  phrasing_ops: 6
  slug: nedap-agenda-agendaseries-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The agenda.ClientAbsenceOccurrence API from Nedap — 4 operation(s) for agenda.clientabsenceoccurrence.
  name: Nedap Agenda.Client Absence Occurrence API
  phrasing_intents:
  - id: agenda.ClientAbsenceOccurrenceAPI.byId
    intent: Get a client absence occurrence
    question: How do I look up one absence occurrence for a client?
  - id: agenda.ClientAbsenceOccurrenceAPI.byClientInPeriod
    intent: List a client's absence occurrences in a period
    question: Which absence occurrences did a client have between two dates?
  - id: getV0AgendaClientAbsenceOccurrencesById
    intent: Get a client absence occurrence (v0)
    question: How do I fetch a client absence occurrence using the v0 endpoint?
  - id: getV0AgendaClientAbsenceOccurrencesByClientInPeriod
    intent: List absence occurrences for a client
    question: Which absence occurrences did a client have in a given period?
  phrasing_ops: 4
  slug: nedap-agenda-clientabsenceoccurrence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The agenda.Label API from Nedap — 2 operation(s) for agenda.label.
  name: Nedap Agenda.Label API
  phrasing_intents:
  - id: agenda.LabelAPI.all
    intent: List appointment labels (v1)
    question: Which appointment labels are available in the v1 Label API?
  - id: getV0AgendaLabels
    intent: List appointment labels (v0)
    question: What appointment labels exist in the v0 Label API?
  phrasing_ops: 2
  slug: nedap-agenda-label-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The agenda.RegistrationStatus API from Nedap — 2 operation(s) for agenda.registrationstatus.
  name: Nedap Agenda.Registration Status API
  phrasing_intents:
  - id: agenda.RegistrationStatusAPI.byTypeIds
    intent: Get Agenda registration status for ids
    question: How do I get the Agenda registration status for employees or clients in a date range?
  - id: getV0AgendaAgendaRegistrationStatus
    intent: Check agenda registration status for a period
    question: What does a student registration look like on Agenda for a given week?
  phrasing_ops: 2
  slug: nedap-agenda-registrationstatus-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The agenda.ReservationCreate API from Nedap — 2 operation(s) for agenda.reservationcreate.
  name: Nedap Agenda.Reservation Create API
  phrasing_intents:
  - id: agenda.ReservationCreateAPI.createReservation
    intent: Create a recurring agenda reservation
    question: How do I book a recurring meeting for an employee in Agenda?
  - id: postV0AgendaEntriesReservations
    intent: Create a reservation for an employee
    question: How do I reserve time in the agenda for a specific employee?
  phrasing_ops: 2
  slug: nedap-agenda-reservationcreate-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The agenda.ReservationOccurrence API from Nedap — 6 operation(s) for agenda.reservationoccurrence.
  name: Nedap Agenda.Reservation Occurrence API
  phrasing_intents:
  - id: agenda.ReservationOccurrenceAPI.byEmployeeId
    intent: List an employee's reservation occurrences
    question: What reservations does a colleague have booked in a given period?
  - id: agenda.ReservationOccurrenceAPI.deleteInstance
    intent: Delete one reservation occurrence
    question: Can I remove just a single occurrence from a recurring reservation?
  - id: agenda.ReservationOccurrenceAPI.updateInstance
    intent: Change one reservation occurrence
    question: Can I move the time of just one occurrence in a recurring reservation?
  - id: agenda.ReservationOccurrenceAPI.deleteFollowing
    intent: Delete one occurrence and all later ones
    question: Can I end a recurring reservation series by deleting one occurrence and everything after it?
  - id: agenda.ReservationOccurrenceAPI.updateFollowing
    intent: Change one occurrence and all later ones
    question: Can I reschedule every occurrence in a series starting from one date?
  - id: getV0AgendaEmployeesByEmployeeIdEntriesReservation
    intent: List an employee's reservations in a date range
    question: Which reservations does a staff member have between two dates?
  - id: deleteV0AgendaEntriesReservationsOccurrencesByOccurrenceId
    intent: Delete a single reservation occurrence
    question: How do I delete one occurrence of a reservation series?
  - id: patchV0AgendaEntriesReservationsOccurrencesByOccurrenceId
    intent: Update a single reservation occurrence
    question: How do I change the start or end time of one reservation occurrence?
  phrasing_ops: 10
  slug: nedap-agenda-reservationoccurrence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The agenda.Unavailability API from Nedap — 2 operation(s) for agenda.unavailability.
  name: Nedap Agenda.Unavailability API
  phrasing_intents:
  - id: agenda.UnavailabilityAPI.create
    intent: Create an unavailability for an employee
    question: How do I record that an employee is unavailable for a meeting?
  - id: postV0AgendaUnavailabilities
    intent: Create an unavailability via the v0 endpoint
    question: Can I still create employee unavailabilities through the v0 endpoint?
  phrasing_ops: 2
  slug: nedap-agenda-unavailability-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The arrangement.Intent API from Nedap — 10 operation(s) for arrangement.intent.
  name: Nedap Arrangement.Intent API
  phrasing_intents:
  - id: arrangement.IntentAPI.create
    intent: Create an arrangement intent (deprecated)
    question: Can I still create an arrangement intent with the older intent endpoint?
  - id: arrangement.IntentAPI.update
    intent: Update a care arrangement intent
    question: How do I change an existing care arrangement intent?
  - id: arrangement.IntentAPI.delete
    intent: Delete an arrangement intent
    question: How do I remove an arrangement intent?
  - id: arrangement.IntentAPI.byClientInPeriodPlannable
    intent: List a client's intents for a period
    question: Which care intents are planned for a client in a given period?
  - id: arrangement.IntentAPI.byEmployeeId
    intent: List an employee's intents
    question: What care intents are planned for an employee?
  - id: arrangement.IntentAPI.createOrUpdateTimeline
    intent: Create or update a timeline of intents
    question: Can I replace all intents on a timeline in one call?
  - id: arrangement.IntentAPI.deleteTimeline
    intent: Delete a timeline of intents
    question: Can I remove every intent on a timeline at once?
  - id: postV0AdministrationArrangementIntents
    intent: Create an arrangement intent (v0 admin)
    question: Can I still create an arrangement intent through the v0 administration endpoint?
  phrasing_ops: 14
  slug: nedap-arrangement-intent-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The arrangement.IntentPreference API from Nedap — 10 operation(s) for arrangement.intentpreference.
  name: Nedap Arrangement.Intent Preference API
  phrasing_intents:
  - id: arrangement.IntentPreferenceAPI.addIntentToTimeSlot
    intent: Add an Intent to a time slot
    question: How do I add an Intent to a time slot?
  - id: arrangement.IntentPreferenceAPI.forClientInPeriod
    intent: List a client's Intent preferences in a period
    question: Which Intents have a client preference in a given period?
  - id: arrangement.IntentPreferenceAPI.removeIntentFromTimeSlot
    intent: Remove an Intent from a time slot
    question: How do I take an Intent off a time slot?
  - id: arrangement.IntentPreferenceAPI.setIntentToTimeSlots
    intent: Connect an Intent to a list of time slots
    question: How do I tie an Intent to several time slots at once?
  - id: arrangement.IntentPreferenceAPI.setTimeSlotToIntents
    intent: Connect a time slot to a list of Intents
    question: How do I attach a time slot to several Intents?
  - id: postV0AdministrationArrangementIntentPreferencesAddIntentToTimeSlotByIntentUuid
    intent: Add an intent to a time slot (v0 admin)
    question: How do I give a time slot its first Intent using the v0 administration endpoint?
  - id: getV0AdministrationArrangementIntentPreferencesForClientInPeriodByClientUuid
    intent: List a client's Intent preferences in a period (v0 admin)
    question: Which Intents have a client preference in a period, using v0 admin?
  - id: deleteV0AdministrationArrangementIntentPreferencesRemoveIntentFromTimeSlotByIntentUuid
    intent: Remove an intent from a time slot (v0 admin)
    question: How do I unlink a single Intent from a time slot using the v0 administration endpoint?
  phrasing_ops: 10
  slug: nedap-arrangement-intentpreference-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The arrangement.Stakeholder API from Nedap — 8 operation(s) for arrangement.stakeholder.
  name: Nedap Arrangement.Stakeholder API
  phrasing_intents:
  - id: arrangement.StakeholderAPI.create
    intent: Create a stakeholder on an intent
    question: How do I register a person as a stakeholder on an intent?
  - id: arrangement.StakeholderAPI.byUuid
    intent: Get a stakeholder by UUID
    question: What intent and timeline is a stakeholder registered on?
  - id: arrangement.StakeholderAPI.update
    intent: Update a stakeholder on an intent
    question: How do I change the responsible team on an existing stakeholder?
  - id: arrangement.StakeholderAPI.delete
    intent: Delete a stakeholder
    question: How do I remove a stakeholder from an intent?
  - id: arrangement.StakeholderAPI.byIntentUuid
    intent: List stakeholders on an intent
    question: Which stakeholders are registered on a given intent?
  - id: arrangement.StakeholderAPI.byTimelineUuid
    intent: List stakeholders on a timeline
    question: What stakeholders belong to a particular timeline?
  - id: postV0AdministrationArrangementStakeholders
    intent: Create a stakeholder (v0 admin)
    question: How do I create a stakeholder through the v0 administration endpoint?
  - id: getV0AdministrationArrangementStakeholdersByUuid
    intent: Get a stakeholder (v0 admin)
    question: Can I fetch one stakeholder by UUID using the v0 admin endpoint?
  phrasing_ops: 12
  slug: nedap-arrangement-stakeholder-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The arrangement.TimeSlot API from Nedap — 10 operation(s) for arrangement.timeslot.
  name: Nedap Arrangement.Time Slot API
  phrasing_intents:
  - id: arrangement.TimeSlotAPI.create
    intent: Create a time slot for a client
    question: How do I add a recurring time slot for a client's appointments?
  - id: arrangement.TimeSlotAPI.byUuid
    intent: Get a time slot by UUID
    question: What day and time does a particular time slot cover?
  - id: arrangement.TimeSlotAPI.update
    intent: Update a time slot
    question: Can I change the start and end time of an existing time slot?
  - id: arrangement.TimeSlotAPI.delete
    intent: Delete a time slot
    question: How do I remove a time slot I no longer need?
  - id: arrangement.TimeSlotAPI.allForClient
    intent: List all time slots for a client
    question: Which time slots have been set up for a client?
  - id: arrangement.TimeSlotAPI.allForIntent
    intent: List time slots for an intent
    question: Which time slots are connected to a given intent?
  - id: arrangement.TimeSlotAPI.genericForClient
    intent: List generic time slots for a client
    question: What time slots are generic to a client and not tied to any intent?
  - id: postV0AdministrationArrangementTimeSlots
    intent: Create a generic time slot
    question: Can I reserve a generic time slot on a client's calendar?
  phrasing_ops: 14
  slug: nedap-arrangement-timeslot-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The authorization.provisioning.DefaultScope API from Nedap — 2 operation(s) for authorization.provisioning.defaultscope.
  name: Nedap Authorization.provisioning.Default Scope API
  phrasing_intents:
  - id: authorization.provisioning.DefaultScopeAPI.update
    intent: Set a user's default scope (tagged)
    question: How do I set the default scope of a user with the tagged scope endpoint?
  - id: putV0AuthorizationProvisioningUsersByUserUuidScopes
    intent: Set a user's default scope (v0)
    question: How do I set a user's default scope through the v0 endpoint?
  phrasing_ops: 2
  slug: nedap-authorization-provisioning-defaultscope-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The authorization.provisioning.MyLocations API from Nedap — 2 operation(s) for authorization.provisioning.mylocations.
  name: Nedap Authorization.provisioning.My Locations API
  phrasing_intents:
  - id: authorization.provisioning.MyLocationsAPI.set
    intent: Set a user's MyLocations (v0)
    question: How do I set the complete list of MyLocations for a user on the v0 path?
  - id: putV0AuthorizationProvisioningUsersByUserUuidMyLocations
    intent: Set a user's My Locations
    question: How do I list exactly which locations a user has access to?
  phrasing_ops: 2
  slug: nedap-authorization-provisioning-mylocations-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The authorization.provisioning.MyTeams API from Nedap — 2 operation(s) for authorization.provisioning.myteams.
  name: Nedap Authorization.provisioning.My Teams API
  phrasing_intents:
  - id: authorization.provisioning.MyTeamsAPI.set
    intent: Set a user's MyTeams (v0)
    question: How do I set exactly which teams a user is assigned to?
  - id: putV0AuthorizationProvisioningUsersByUserUuidMyTeams
    intent: Set a user's MyTeams
    question: How do I set which teams a user has access to?
  phrasing_ops: 2
  slug: nedap-authorization-provisioning-myteams-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The authorization.provisioning.Role API from Nedap — 2 operation(s) for authorization.provisioning.role.
  name: Nedap Authorization.provisioning.Role API
  phrasing_intents:
  - id: authorization.provisioning.RoleAPI.all
    intent: List provisioning roles
    question: Which roles can be assigned to users in the provisioning API?
  - id: getV0AuthorizationProvisioningRoles
    intent: List roles from the Role Provisioning API
    question: Which roles does the role provisioning service understand?
  phrasing_ops: 2
  slug: nedap-authorization-provisioning-role-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The authorization.provisioning.User API from Nedap — 2 operation(s) for authorization.provisioning.user.
  name: Nedap Authorization.provisioning.User API
  phrasing_intents:
  - id: authorization.provisioning.UserAPI.update
    intent: Assign roles to a user (v1)
    question: How do I give a user specific roles scoped to teams and locations?
  - id: putV0AuthorizationProvisioningUsersByUserUuid
    intent: Assign roles to a user (v0)
    question: Can I set a user's roles scoped to teams and locations with the v0 endpoint?
  phrasing_ops: 2
  slug: nedap-authorization-provisioning-user-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The authorization.provisioning.UserDuties API from Nedap — 2 operation(s) for authorization.provisioning.userduties.
  name: Nedap Authorization.provisioning.User Duties API
  phrasing_intents:
  - id: authorization.provisioning.UserDutiesAPI.update
    intent: Assign roles and scopes to a user (v1)
    question: How do I give a user roles scoped to certain clients or employees?
  - id: putV0AuthorizationProvisioningUsersByUserUuidDuties
    intent: Assign roles and scopes to a user (v0)
    question: Can I set a user's scoped roles through the v0 provisioning endpoint?
  phrasing_ops: 2
  slug: nedap-authorization-provisioning-userduties-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The authorization.provisioning.UserScopeSettings API from Nedap — 2 operation(s) for authorization.provisioning.userscopesettings.
  name: Nedap Authorization.provisioning.User Scope Settings API
  phrasing_intents:
  - id: authorization.provisioning.UserScopeSettingsAPI.set
    intent: Set a user's scope settings (v0)
    question: How do I set a user's legacy scope settings through the v0 endpoint?
  - id: putV0AuthorizationProvisioningUsersByUserUuidScopeSettings
    intent: Set a user's legacy scope settings
    question: How do I set every scope a user is allowed to see, replacing any old ones?
  phrasing_ops: 2
  slug: nedap-authorization-provisioning-userscopesettings-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Bsn API from Nedap — 6 operation(s) for bsn.
  name: Nedap Bsn API
  phrasing_intents:
  - id: BsnAPI.create
    intent: Create a BSN record
    question: How do I create a BSN record for a person?
  - id: BsnAPI.byId
    intent: Get a BSN record by id
    question: How do I look up a BSN record by its id?
  - id: BsnAPI.byClientId
    intent: Get a client's BSN
    question: What BSN does a client have on file?
  - id: BsnAPI.updateBsn
    intent: Update a client's BSN
    question: How do I change the BSN on a client's record?
  - id: postV0AdministrationBsns
    intent: Create a BSN record (v0)
    question: How do I create a BSN record through the v0 administration endpoint?
  - id: getV0AdministrationBsnsById
    intent: Retrieve a BSN record by its id
    question: Which BSN record belongs to a specific record id?
  - id: getV0AdministrationClientsByClientIdBsn
    intent: Get the BSN of a given client
    question: Which BSN is stored for a particular client?
  - id: putV0AdministrationClientsByClientIdBsn
    intent: Update a client's national insurance number
    question: How do I change a client's national insurance number?
  phrasing_ops: 8
  slug: nedap-bsn-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The capacity.CapacityProfile API from Nedap — 6 operation(s) for capacity.capacityprofile.
  name: Nedap Capacity.Capacity Profile API
  phrasing_intents:
  - id: capacity.CapacityProfileAPI.all
    intent: List all capacity profiles
    question: Which capacity profiles exist across the organization?
  - id: capacity.CapacityProfileAPI.byId
    intent: Get a capacity profile
    question: How do I look up one capacity profile by id?
  - id: capacity.CapacityProfileAPI.allActive
    intent: List capacity profiles active on a date
    question: Which capacity profiles were active on a given date?
  - id: getV0AdministrationCapacityCapacityProfiles
    intent: List capacity profiles (v0 admin)
    question: Can I get all capacity profiles through the v0 administration endpoint?
  - id: getV0AdministrationCapacityCapacityProfilesById
    intent: Get a capacity profile (v0 admin)
    question: How do I fetch one capacity profile through the v0 admin endpoint?
  - id: getV0AdministrationCapacityCapacityProfilesAllActive
    intent: List active capacity profiles (v0 admin)
    question: Which capacity profiles were active on a date through the v0 admin endpoint?
  phrasing_ops: 6
  slug: nedap-capacity-capacityprofile-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The CareAllocation API from Nedap — 12 operation(s) for careallocation.
  name: Nedap Care Allocation API
  phrasing_intents:
  - id: CareAllocationAPI.create
    intent: Create a care allocation
    question: How do I allocate a care provider to a client?
  - id: CareAllocationAPI.byId
    intent: Get a care allocation
    question: What care allocation is recorded for a given ID?
  - id: CareAllocationAPI.updateCareAllocationById
    intent: Update a care allocation
    question: How do I change an existing care allocation?
  - id: CareAllocationAPI.byClientId
    intent: List a client's care allocations
    question: Which care allocations are recorded for a client?
  - id: CareAllocationAPI.streamAll
    intent: Stream all care allocations
    question: Can I stream every care allocation in real time?
  - id: CareAllocationAPI.streamDeletes
    intent: Stream deleted care allocations
    question: Can I stream care allocations that were deleted?
  - id: CareAllocationAPI.streamUpdates
    intent: Stream updated care allocations
    question: Can I stream care allocations that were changed?
  - id: postV0AdministrationCareallocations
    intent: Create a care allocation (v0)
    question: How do I create a care allocation through the v0 administration endpoint?
  phrasing_ops: 14
  slug: nedap-careallocation-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The CareArrangement API from Nedap — 6 operation(s) for carearrangement.
  name: Nedap Care Arrangement API
  phrasing_intents:
  - id: CareArrangementAPI.byClientId
    intent: List a client's care arrangements
    question: What care arrangements does a client have in effect between two dates?
  - id: CareArrangementAPI.streamAll
    intent: Stream all care arrangements
    question: How do I stream every care arrangement model?
  - id: CareArrangementAPI.streamUpdates
    intent: Stream care arrangements updated since a date
    question: Which care arrangements were changed since a given date?
  - id: getV0AdministrationClientsByClientIdCareArrangements
    intent: Get a client's care arrangements
    question: What care arrangements does a client have between two dates?
  - id: getV0XstreamCareArrangementsData
    intent: Stream all care arrangements (v0)
    question: How do I stream all care arrangements with the v0 xstream endpoint?
  - id: getV0XstreamCareArrangementsUpdates
    intent: Stream care arrangement updates (v0)
    question: Which care arrangements changed since a date, using the v0 xstream endpoint?
  phrasing_ops: 6
  slug: nedap-carearrangement-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The carepath.CarePath API from Nedap — 4 operation(s) for carepath.carepath.
  name: Nedap Carepath.Care Path API
  phrasing_intents:
  - id: carepath.CarePathAPI.byId
    intent: Get a care path by UUID
    question: How do I fetch a care path when I have its UUID?
  - id: carepath.CarePathAPI.getActiveByClientId
    intent: Get a client's active care path
    question: Which care path is currently active for a client?
  - id: getV0ZorgpadenCarepathByUuid
    intent: Get a care path by UUID (v0)
    question: Can I fetch a care path by UUID using the v0 zorgpaden endpoint?
  - id: getV0ZorgpadenCarepathActiveByClientId
    intent: Get a client's active care path (v0)
    question: What is the currently active care path for a given client in the v0 zorgpaden API?
  phrasing_ops: 4
  slug: nedap-carepath-carepath-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The carepath.Template API from Nedap — 4 operation(s) for carepath.template.
  name: Nedap Carepath.Template API
  phrasing_intents:
  - id: carepath.TemplateAPI.create
    intent: Create a care path template (v2)
    question: How do I create a care path template with its modules in the v2 API?
  - id: carepath.TemplateAPI.byId
    intent: Get a care path template (v2)
    question: How do I fetch a care path template by its UUID in the v2 API?
  - id: postV0ZorgpadenTemplateV2
    intent: Create a care path template (v0)
    question: How do I create a care path template using the v0 zorgpaden endpoint?
  - id: getV0ZorgpadenTemplateV2ByUuid
    intent: Get a care path template (v0)
    question: How do I fetch a care path template by its UUID using the v0 zorgpaden endpoint?
  phrasing_ops: 4
  slug: nedap-carepath-template-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The CareProvider API from Nedap — 16 operation(s) for careprovider.
  name: Nedap Care Provider API
  phrasing_intents:
  - id: CareProviderAPI.create
    intent: Create an external care provider
    question: How do I add a new external care provider to the system?
  - id: CareProviderAPI.assignCareProviderToClient
    intent: Assign an external care provider to a client
    question: How do I attach an external care provider to a client?
  - id: CareProviderAPI.unassignCareProviderFromClient
    intent: Unassign an external care provider from a client
    question: How do I detach an external care provider from a client?
  - id: CareProviderAPI.byId
    intent: Get an external care provider
    question: How do I look up an external care provider by id?
  - id: CareProviderAPI.byCategoryAndIdentification
    intent: Get a care provider by category and ID
    question: Can I look up a care provider using its category and identification?
  - id: CareProviderAPI.byIdentification
    intent: Find an external care provider by identification
    question: How do I find an external care provider by its identification?
  - id: CareProviderAPI.byUraNumber
    intent: Find external care providers by URA number
    question: How do I find external care providers by URA number?
  - id: CareProviderAPI.byClientId
    intent: List a client's care providers
    question: Which care providers are assigned to a client?
  phrasing_ops: 16
  slug: nedap-careprovider-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The CareProviderAddress API from Nedap — 4 operation(s) for careprovideraddress.
  name: Nedap Care Provider Address API
  phrasing_intents:
  - id: CareProviderAddressAPI.create
    intent: Create a care provider address
    question: How do I add a home address for a care provider?
  - id: CareProviderAddressAPI.byId
    intent: Get a care provider address
    question: What is the postal address of a care provider?
  - id: postV0AdministrationCareProviderAddresses
    intent: Create a care provider address (v0 administration)
    question: Which fields can I set when registering a new address for a care provider through the v0 administration endpoint?
  - id: getV0AdministrationCareProviderAddressesById
    intent: Get a care provider address (v0)
    question: What does the v0 endpoint return for a care provider address?
  phrasing_ops: 4
  slug: nedap-careprovideraddress-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The caretech.Order API from Nedap — 6 operation(s) for caretech.order.
  name: Nedap Caretech.Order API
  phrasing_intents:
  - id: caretech.OrderAPI.getOrdersServerGateway
    intent: List care tech orders (server gateway)
    question: Which care technology orders have been placed through the server gateway?
  - id: caretech.OrderAPI.getOrderServerGateway
    intent: Get a care tech order (server gateway)
    question: How do I look up one care technology order through the server gateway?
  - id: caretech.OrderAPI.updateOrderStatus
    intent: Accept or reject a care tech order (server gateway)
    question: How do I accept a care technology order through the server gateway?
  - id: getV0CaretechServerOrders
    intent: List care tech orders (v0)
    question: Which care technology orders exist in the v0 API?
  - id: getV0CaretechServerOrdersByOrderId
    intent: Get a care tech order (v0)
    question: How do I fetch one care technology order from the v0 API?
  - id: patchV0CaretechServerOrdersByOrderIdStatus
    intent: Accept or reject a care tech order (v0)
    question: How do I accept a care technology order in the v0 API?
  phrasing_ops: 6
  slug: nedap-caretech-order-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The caretech.ProductAllocation API from Nedap — 2 operation(s) for caretech.productallocation.
  name: Nedap Caretech.Product Allocation API
  phrasing_intents:
  - id: caretech.ProductAllocationAPI.createProductAllocationServerGateway
    intent: Allocate a product instance to a client
    question: How do I allocate a new caretech product instance to a client?
  - id: postV0CaretechServerProductAllocations
    intent: Allocate a product instance to a client (v0)
    question: Can I allocate a product instance to a client through the v0 endpoint?
  phrasing_ops: 2
  slug: nedap-caretech-productallocation-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The caretech.ReturnRequest API from Nedap — 6 operation(s) for caretech.returnrequest.
  name: Nedap Caretech.Return Request API
  phrasing_intents:
  - id: caretech.ReturnRequestAPI.getReturnRequests
    intent: List care tech return requests
    question: Which care technology return requests have been filed?
  - id: caretech.ReturnRequestAPI.getReturnRequest
    intent: Get a care tech return request
    question: What are the details of one care technology return request?
  - id: caretech.ReturnRequestAPI.updateReturnRequest
    intent: Update a care tech return request status
    question: How do I accept or decline a care technology return request?
  - id: getV0CaretechServerReturnRequests
    intent: List care tech return requests
    question: Which care technology devices have been requested for return?
  - id: getV0CaretechServerReturnRequestsByReturnRequestId
    intent: Get one care tech return request via the v0 server API
    question: What are the details of a specific care technology return request in the v0 API?
  - id: patchV0CaretechServerReturnRequestsByReturnRequestIdStatus
    intent: Update a care tech return request status (v0)
    question: How do I accept or decline a v0 return request?
  phrasing_ops: 6
  slug: nedap-caretech-returnrequest-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Client API from Nedap — 42 operation(s) for client.
  name: Nedap Client API
  phrasing_intents:
  - id: ClientAPI.create
    intent: Create a client
    question: How do I add a new client to the care system?
  - id: ClientAPI.lastVisitedClients
    intent: List clients an employee visited recently
    question: Which clients did a particular employee visit in a given period?
  - id: ClientAPI.byId
    intent: Get a client by ID
    question: How do I look up a client's record by its primary key?
  - id: ClientAPI.update
    intent: Update a client's record
    question: How do I change a client's address or phone number?
  - id: ClientAPI.byBSN
    intent: Find a client by BSN
    question: Can I look up a client using their Dutch social security number?
  - id: ClientAPI.byBSNUnsafe
    intent: Find a client by BSN in a path
    question: Is there a path-based lookup for a client's BSN?
  - id: ClientAPI.bySkn
    intent: Find a client by SKN
    question: Can I find a client using their strafrechtketennummer?
  - id: ClientAPI.byUUID
    intent: Find a client by UUID
    question: How do I find a client using its UUID?
  phrasing_ops: 44
  slug: nedap-client-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The client_story.ChangeSet API from Nedap — 2 operation(s) for client_story.changeset.
  name: Nedap Client Story.Change Set API
  phrasing_intents:
  - id: client_story.ChangeSetAPI.mostRecentByClient
    intent: Get the most recent change set for a client
    question: What was the most recent change set for a client?
  - id: getV0ClientStoryChangeSetsMostRecentByClientByClientId
    intent: Get a client's most recent change set
    question: Which change set was last applied to a given client's story?
  phrasing_ops: 2
  slug: nedap-client-story-changeset-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The client_story.Story API from Nedap — 14 operation(s) for client_story.story.
  name: Nedap Client Story.Story API
  phrasing_intents:
  - id: client_story.StoryAPI.authorizedImageByClientIdAndReference
    intent: Get an authorized client story image
    question: How do I get a base64 image from a client story by client and reference?
  - id: client_story.StoryAPI.authorizedFullByClient
    intent: Get a client's full story (authorized)
    question: Can I read a client's full story with the authorized endpoint?
  - id: client_story.StoryAPI.createPermission
    intent: Request care provider access to a client story
    question: How does a care provider request permission to view a client's story?
  - id: client_story.StoryAPI.imageByClientIdAndReference
    intent: Get a client story image by client and reference
    question: How do I fetch a client story image by its reference?
  - id: client_story.StoryAPI.saveAnswer
    intent: Save a client story incrementally
    question: How do I save updates to a client's story without resending it all?
  - id: client_story.StoryAPI.fullByClient
    intent: Get the full client story (original)
    question: Can I get every category in a client's story from the original client story endpoint?
  - id: client_story.StoryAPI.singleAnswerFullByClient
    intent: Get a client's story collapsed to one answer
    question: Can I get a client's story as one collapsed answer?
  - id: getV0ClientStoryAuthorizedClientsByClientIdClientStoryImages
    intent: Get a client story image through the authorized route
    question: Which route returns a story image for a client when authorization is enforced?
  phrasing_ops: 14
  slug: nedap-client-story-story-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientAbsence API from Nedap — 10 operation(s) for clientabsence.
  name: Nedap Client Absence API
  phrasing_intents:
  - id: ClientAbsenceAPI.create
    intent: Record a client absence
    question: How do I log a client's absence in Cupido?
  - id: ClientAbsenceAPI.byId
    intent: Get a client absence
    question: What are the details of one client absence?
  - id: ClientAbsenceAPI.update
    intent: Update a client absence
    question: Can I change the end date of a client absence?
  - id: ClientAbsenceAPI.delete
    intent: Delete a client absence
    question: Can I remove a client absence record?
  - id: ClientAbsenceAPI.byClientId
    intent: List a client's absences over a date range
    question: Which absences did a client take between two dates?
  - id: ClientAbsenceAPI.byClientIdAndType
    intent: List one absence type for a client
    question: What user absences did a client take in a period?
  - id: ClientAbsenceAPI.streamAll
    intent: Stream all client absences
    question: Can I stream every client absence in real time?
  - id: postV0AdministrationClientAbsences
    intent: Create a client absence via the v0 endpoint
    question: How do I create a new client absence through the v0 administration endpoint?
  phrasing_ops: 14
  slug: nedap-clientabsence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientAbsenceReason API from Nedap — 4 operation(s) for clientabsencereason.
  name: Nedap Client Absence Reason API
  phrasing_intents:
  - id: ClientAbsenceReasonAPI.byId
    intent: Get a client absence reason by id
    question: How do I look up one absence reason by its id?
  - id: ClientAbsenceReasonAPI.all
    intent: List all client absence reasons
    question: Which absence reasons can I use for client absences?
  - id: getV0AdministrationClientAbsenceReasonsById
    intent: Get a client absence reason (v0)
    question: How do I fetch a client absence reason using the v0 administration endpoint?
  - id: getV0AdministrationClientAbsenceReasonsAll
    intent: List all client absence reasons (v0)
    question: What absence reasons does the v0 administration endpoint return?
  phrasing_ops: 4
  slug: nedap-clientabsencereason-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientAddress API from Nedap — 8 operation(s) for clientaddress.
  name: Nedap Client Address API
  phrasing_intents:
  - id: ClientAddressAPI.create
    intent: Create a client address
    question: How do I add a new address for a client?
  - id: ClientAddressAPI.byId
    intent: Get a client address
    question: What is stored for a client's address record?
  - id: ClientAddressAPI.update
    intent: Update a client address
    question: How do I change a client's address?
  - id: ClientAddressAPI.streamAll
    intent: Stream all client addresses
    question: Can I get every client address in one stream?
  - id: ClientAddressAPI.streamUpdates
    intent: Stream client address changes since a date
    question: How do I get client addresses changed since a date?
  - id: postV0AdministrationClientAddresses
    intent: Create a client address (v0 admin)
    question: How do I create a client address through the v0 administration endpoint?
  - id: getV0AdministrationClientAddressesById
    intent: Get a client address (v0 admin)
    question: What does the v0 administration endpoint return for one client address?
  - id: putV0AdministrationClientAddressesById
    intent: Update a client address (v0 admin)
    question: How do I update a client address through the v0 administration endpoint?
  phrasing_ops: 10
  slug: nedap-clientaddress-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientCard API from Nedap — 2 operation(s) for clientcard.
  name: Nedap Client Card API
  phrasing_intents:
  - id: ClientCardAPI.byClientId
    intent: List a client's client cards
    question: What client cards are valid for a client between two dates?
  - id: getV0AdministrationClientsByClientIdClippedCards
    intent: List clipped cards for a client
    question: Which cards have been clipped on a client's account over a date range?
  phrasing_ops: 2
  slug: nedap-clientcard-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientContactRelation API from Nedap — 12 operation(s) for clientcontactrelation.
  name: Nedap Client Contact Relation API
  phrasing_intents:
  - id: ClientContactRelationAPI.all
    intent: List all client contact relations
    question: Which client contact relations are stored in the legacy administration API?
  - id: ClientContactRelationAPI.create
    intent: Create a client contact relation
    question: How do I add a contact relation for a client?
  - id: ClientContactRelationAPI.byId
    intent: Get a client contact relation
    question: What relation type and organization does a specific contact relation have?
  - id: ClientContactRelationAPI.update
    intent: Update a client contact relation
    question: How do I change the relation type of an existing contact relation?
  - id: ClientContactRelationAPI.delete
    intent: Delete a client contact relation
    question: How do I remove a contact relation?
  - id: ClientContactRelationAPI.byClientIds
    intent: List contact relations for several clients
    question: Which contact relations belong to a list of clients?
  - id: ClientContactRelationAPI.byClientId
    intent: List a client's contact relations
    question: Who are the contact relations of a particular client?
  - id: ClientContactRelationAPI.streamAll
    intent: Stream all client contact relations
    question: Is there a streaming endpoint for every contact relation?
  phrasing_ops: 18
  slug: nedap-clientcontactrelation-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientContactRelationAddress API from Nedap — 8 operation(s) for clientcontactrelationaddress.
  name: Nedap Client Contact Relation Address API
  phrasing_intents:
  - id: ClientContactRelationAddressAPI.create
    intent: Create a client contact relation address
    question: How do I add a home or postal address for a client contact relation?
  - id: ClientContactRelationAddressAPI.byId
    intent: Get a client contact relation address
    question: What address is stored for a client contact relation?
  - id: ClientContactRelationAddressAPI.streamAll
    intent: Stream all client contact relation addresses
    question: Can I stream every address on a client contact relation?
  - id: ClientContactRelationAddressAPI.streamUpdates
    intent: Stream relation address changes
    question: Which relation addresses changed since a given time?
  - id: postV0AdministrationClientContactRelationAddresses
    intent: Create a client contact relation address (v0)
    question: How do I create a relation address through the v0 administration endpoint?
  - id: getV0AdministrationClientContactRelationAddressesById
    intent: Get a client contact relation address (v0)
    question: What does the v0 administration endpoint return for one relation address?
  - id: getV0XstreamClientContactRelationAddressesData
    intent: Stream client contact relation addresses
    question: How do I stream all client contact relation addresses over X-Stream?
  - id: getV0XstreamClientContactRelationAddressesUpdates
    intent: Stream updated client contact relation addresses
    question: How do I get only the client contact relation addresses that changed since a timestamp?
  phrasing_ops: 8
  slug: nedap-clientcontactrelationaddress-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientContactRelationType API from Nedap — 4 operation(s) for clientcontactrelationtype.
  name: Nedap Client Contact Relation Type API
  phrasing_intents:
  - id: ClientContactRelationTypeAPI.all
    intent: List client contact relation types (v1)
    question: What client contact relation types exist in the v1 administration API?
  - id: ClientContactRelationTypeAPI.byId
    intent: Get a client contact relation type (v1)
    question: How do I look up one relation type by id in the v1 API?
  - id: getV0AdministrationClientContactRelationTypes
    intent: List client contact relation types (v0)
    question: Which client contact relation types are available in the v0 administration API?
  - id: getV0AdministrationClientContactRelationTypesById
    intent: Get a client contact relation type (v0)
    question: How do I fetch one relation type by id in the v0 API?
  phrasing_ops: 4
  slug: nedap-clientcontactrelationtype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientEmployeeRelation API from Nedap — 8 operation(s) for clientemployeerelation.
  name: Nedap Client Employee Relation API
  phrasing_intents:
  - id: ClientEmployeeRelationAPI.create
    intent: Create a client-employee relation
    question: How do I link an employee to a client in the administration API?
  - id: ClientEmployeeRelationAPI.byId
    intent: Get a client-employee relation
    question: What relation type and validity period does a specific client-employee relation have?
  - id: ClientEmployeeRelationAPI.update
    intent: Update a client-employee relation
    question: Can I change the validity period of an existing client-employee relation?
  - id: ClientEmployeeRelationAPI.delete
    intent: Delete a client-employee relation
    question: How do I remove a client-employee relation?
  - id: ClientEmployeeRelationAPI.byClientId
    intent: List a client's employee relations
    question: Which employees are linked to a given client?
  - id: ClientEmployeeRelationAPI.byEmployeeId
    intent: List client relations for an employee
    question: Which clients are a specific employee related to under the deprecated administration API?
  - id: postV0AdministrationClientEmployeeRelations
    intent: Create a client-employee relation (v0)
    question: How do I create a client-employee relation with the v0 administration endpoint?
  - id: getV0AdministrationClientEmployeeRelationsById
    intent: Get a client-employee relation (v0)
    question: What relation type and validity period does a v0 client-employee relation have?
  phrasing_ops: 12
  slug: nedap-clientemployeerelation-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientEmployeeRelationType API from Nedap — 4 operation(s) for clientemployeerelationtype.
  name: Nedap Client Employee Relation Type API
  phrasing_intents:
  - id: ClientEmployeeRelationTypeAPI.all
    intent: List client employee relation types (v1)
    question: What relation types exist between clients and employees?
  - id: ClientEmployeeRelationTypeAPI.byId
    intent: Get a client employee relation type (v1)
    question: What does one client employee relation type contain?
  - id: getV0AdministrationClientEmployeeRelationTypes
    intent: List client employee relation types (v0)
    question: Which client employee relation types are available in the v0 API?
  - id: getV0AdministrationClientEmployeeRelationTypesById
    intent: Get a client employee relation type (v0)
    question: Can I fetch one relation type by id with the v0 API?
  phrasing_ops: 4
  slug: nedap-clientemployeerelationtype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ClientsInCare API from Nedap — 4 operation(s) for clientsincare.
  name: Nedap Clients In Care API
  phrasing_intents:
  - id: ClientsInCareAPI.allInPeriod
    intent: List clients in and out of care over a period
    question: Which clients were in or out of care between two dates?
  - id: ClientsInCareAPI.allInPeriodOldMethod
    intent: List clients with the legacy care status method
    question: Is there an older way to get care status for a period?
  - id: getV0AdministrationClientsInCare
    intent: List clients in and out of care over a period
    question: Which clients were in care between two dates?
  - id: getV0AdministrationClientsInCareOldMethod
    intent: List clients in care using the old invoicing method
    question: What's the older method for getting invoicing-ready clients in care?
  phrasing_ops: 4
  slug: nedap-clientsincare-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The CostCenterSelectionOption API from Nedap — 2 operation(s) for costcenterselectionoption.
  name: Nedap Cost Center Selection Option API
  phrasing_intents:
  - id: CostCenterSelectionOptionAPI.costCenterSelectionOptions
    intent: List cost center options for a date
    question: Which cost centers can an employee select on a given date?
  - id: getV0AdministrationCostCentersCostCenterSelectionOptions
    intent: Get cost center options for employees
    question: Which cost centers can an employee select from a given date?
  phrasing_ops: 2
  slug: nedap-costcenterselectionoption-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The DashboardProfile API from Nedap — 2 operation(s) for dashboardprofile.
  name: Nedap Dashboard Profile API
  phrasing_intents:
  - id: DashboardProfileAPI.all
    intent: List dashboard profiles (v0)
    question: Which dashboard profiles exist in the v0 administration API?
  - id: getV0AdministrationDashboardProfiles
    intent: List dashboard profiles
    question: Which dashboard profiles exist for my user?
  phrasing_ops: 2
  slug: nedap-dashboardprofile-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dbc.DBCSubTraject API from Nedap — 6 operation(s) for dbc.dbcsubtraject.
  name: Nedap Dbc.DBC Sub Traject API
  phrasing_intents:
  - id: dbc.DBCSubTrajectAPI.byId
    intent: Get one DBC sub-traject
    question: How do I look up a single DBC sub-traject by id?
  - id: dbc.DBCSubTrajectAPI.byPeriod
    intent: List DBC sub-trajects active in a period
    question: Which DBC sub-trajects were active between two dates?
  - id: dbc.DBCSubTrajectAPI.byDBCTrajectId
    intent: List sub-trajects of a DBC traject
    question: What sub-trajects belong to a DBC traject?
  - id: getV0AdministrationDbcDbcSubTrajectsById
    intent: Get a DBC sub-traject (v0 admin)
    question: Can the v0 administration endpoint fetch one DBC sub-traject?
  - id: getV0AdministrationDbcDbcSubTrajectsInPeriod
    intent: List DBC sub-trajects in a period (v0 admin)
    question: Which v0 admin call returns sub-trajects active in a period?
  - id: getV0AdministrationDbcDbcTrajectsByDbcTrajectIdDbcSubTrajects
    intent: List sub-trajects of a DBC traject (v0 admin)
    question: Which v0 admin call returns the sub-trajects of a traject?
  phrasing_ops: 6
  slug: nedap-dbc-dbcsubtraject-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dbc.DBCTraject API from Nedap — 4 operation(s) for dbc.dbctraject.
  name: Nedap Dbc.DBC Traject API
  phrasing_intents:
  - id: dbc.DBCTrajectAPI.byId
    intent: Get a DBCTraject by id
    question: How do I look up one DBCTraject by its id?
  - id: dbc.DBCTrajectAPI.byClientId
    intent: List DBCTrajects for a client
    question: Which DBCTrajects belong to a client?
  - id: getV0AdministrationDbcDbcTrajectsById
    intent: Get a DBCTraject via the administration API
    question: How do I fetch a DBCTraject through the administration endpoint?
  - id: getV0AdministrationDbcDbcTrajectsByClientByClientId
    intent: List a client's DBCTrajects via admin API
    question: Which DBCTrajects does the administration API list for a client?
  phrasing_ops: 4
  slug: nedap-dbc-dbctraject-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dbc.ggz.DiagnoseToekenning API from Nedap — 2 operation(s) for dbc.ggz.diagnosetoekenning.
  name: Nedap Dbc.ggz.Diagnose Toekenning API
  phrasing_intents:
  - id: dbc.ggz.DiagnoseToekenningAPI.createDiagnoseToekenningen
    intent: Assign diagnoses to a care trajectory (v1)
    question: How do I assign ICD-10 diagnoses to a care trajectory in the v1 API?
  - id: dbc.ggz.DiagnoseToekenningAPI.deleteDiagnoseToekenningen
    intent: Remove a diagnosis from a care trajectory (v1)
    question: How do I remove one diagnosis from a care trajectory in the v1 API?
  - id: postV0DbcGgzZorgtrajectByZorgtrajectIdDiagnoseToekenningen
    intent: Assign diagnoses to a care trajectory (v0)
    question: How do I assign diagnoses to a care trajectory in the v0 API?
  - id: deleteV0DbcGgzZorgtrajectByZorgtrajectIdDiagnoseToekenningen
    intent: Remove a diagnosis from a GGZ care trajectory
    question: How do I remove a diagnosis from a GGZ care trajectory by its external ID?
  phrasing_ops: 4
  slug: nedap-dbc-ggz-diagnosetoekenning-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dbc.ggz.fz.Subtraject API from Nedap — 6 operation(s) for dbc.ggz.fz.subtraject.
  name: Nedap Dbc.ggz.fz.Subtraject API
  phrasing_intents:
  - id: dbc.ggz.fz.SubtrajectAPI.all
    intent: List subtrajecten for a period
    question: Which subtrajecten were active between two dates?
  - id: dbc.ggz.fz.SubtrajectAPI.getValueAt
    intent: Get a subtraject's value at a date
    question: What was the financial value of a subtraject on a given date?
  - id: dbc.ggz.fz.SubtrajectAPI.geslotenTrajectenV2
    intent: List subtrajecten closed in a period
    question: Which subtrajecten closed between two dates?
  - id: getV0DbcFzSubtraject
    intent: List financial subtrajects for a period
    question: How do I list fiscal subtrajecten for a date range?
  - id: getV0DbcFzSubtrajectByIdHistory
    intent: Look up a subtraject's historical value
    question: What was a subtraject worth at a chosen reference date in the past?
  - id: getV0DbcFzSubtrajectGesloten
    intent: List closed financial subtrajecten
    question: Which subtrajecten were closed in a given period?
  phrasing_ops: 6
  slug: nedap-dbc-ggz-fz-subtraject-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dbc.ggz.PresenceLogSynchronisationError API from Nedap — 4 operation(s) for dbc.ggz.presencelogsynchronisationerror.
  name: Nedap Dbc.ggz.Presence Log Synchronisation Error API
  phrasing_intents:
  - id: dbc.ggz.PresenceLogSynchronisationErrorAPI.byId
    intent: Get a GGZ presence log sync error
    question: How do I look up one GGZ presence log synchronization error by ID?
  - id: dbc.ggz.PresenceLogSynchronisationErrorAPI.byPeriod
    intent: List GGZ presence log sync errors in a date range
    question: Which GGZ presence log synchronization errors happened between two dates?
  - id: getV0DbcPresencelogSyncErrorById
    intent: Get a presence log sync error (v0)
    question: How do I fetch a presence log synchronization error using the v0 path?
  - id: getV0DbcPresencelogSyncErrorInPeriod
    intent: List presence log sync errors in a date range (v0)
    question: Can I get presence log sync errors for a date range with the v0 path?
  phrasing_ops: 4
  slug: nedap-dbc-ggz-presencelogsynchronisationerror-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dbc.ggz.Subtraject API from Nedap — 10 operation(s) for dbc.ggz.subtraject.
  name: Nedap Dbc.ggz.Subtraject API
  phrasing_intents:
  - id: dbc.ggz.SubtrajectAPI.geslotenJeugdTrajecten
    intent: List closed youth subtrajecten (legacy)
    question: Which youth subtrajecten were closed between two dates on the legacy endpoint?
  - id: dbc.ggz.SubtrajectAPI.all
    intent: List subtrajecten in a period
    question: Which subtrajecten were active between two dates?
  - id: dbc.ggz.SubtrajectAPI.byId
    intent: Get a subtraject
    question: What are the details of one subtraject?
  - id: dbc.ggz.SubtrajectAPI.getValueAt
    intent: Get a subtraject's value at a date
    question: What was the financial value of a subtraject on a past date?
  - id: dbc.ggz.SubtrajectAPI.geslotenTrajectenV2
    intent: List closed subtrajecten (v2)
    question: Which subtrajecten closed between two dates on the v2 endpoint?
  - id: getV0DbcGgzJwSubtrajectGesloten
    intent: List closed youth subtrajecten (v0)
    question: Which youth subtrajecten closed between two dates on the v0 endpoint?
  - id: getV0DbcGgzSubtraject
    intent: List subtrajecten (v0)
    question: Which subtrajecten were active between two dates on the v0 endpoint?
  - id: getV0DbcGgzSubtrajectById
    intent: Get a subtraject (v0)
    question: What are the details of one subtraject on the v0 endpoint?
  phrasing_ops: 10
  slug: nedap-dbc-ggz-subtraject-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dbc.ggz.ValidationError API from Nedap — 4 operation(s) for dbc.ggz.validationerror.
  name: Nedap Dbc.ggz.Validation Error API
  phrasing_intents:
  - id: dbc.ggz.ValidationErrorAPI.bySubtraject
    intent: List GGZ validation errors for one subtraject
    question: Which GGZ validation errors apply to a single subtraject?
  - id: dbc.ggz.ValidationErrorAPI.bySubtrajects
    intent: List GGZ validation errors for several subtrajects
    question: Can I fetch validation errors for several subtrajects in one call?
  - id: getV0DbcGgzSubtrajectBySubtrajectIdValidationErrors
    intent: List GGZ validation errors for one subtraject (v0)
    question: Can I get the GGZ validation errors for one subtraject using the v0 path?
  - id: getV0DbcGgzSubtrajectValidationErrors
    intent: List GGZ validation errors for several subtrajects (v0)
    question: Can I get validation errors for many subtrajects through the v0 endpoint?
  phrasing_ops: 4
  slug: nedap-dbc-ggz-validationerror-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dbc.ggz.Zorgtraject API from Nedap — 6 operation(s) for dbc.ggz.zorgtraject.
  name: Nedap Dbc.ggz.Zorgtraject API
  phrasing_intents:
  - id: dbc.ggz.ZorgtrajectAPI.byClient
    intent: List a client's GGZ zorgtrajecten
    question: Which GGZ zorgtrajecten are open for a client?
  - id: dbc.ggz.ZorgtrajectAPI.create
    intent: Create a GGZ zorgtraject
    question: How do I open a zorgtraject for a client?
  - id: dbc.ggz.ZorgtrajectAPI.byId
    intent: Get a zorgtraject
    question: What are the details of one zorgtraject?
  - id: getV0DbcGgzClientByClientIdZorgtrajecten
    intent: List a client's GGZ zorgtrajecten (v0)
    question: Which zorgtrajecten are open for a client on the v0 path?
  - id: postV0DbcGgzZorgtraject
    intent: Create a zorgtraject via the v0 endpoint
    question: How do I register a new GGZ zorgtraject for a client through the v0 path?
  - id: getV0DbcGgzZorgtrajectById
    intent: Get a zorgtraject (v0)
    question: What are the details of a zorgtraject on the v0 path?
  phrasing_ops: 6
  slug: nedap-dbc-ggz-zorgtraject-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Debtor API from Nedap — 10 operation(s) for debtor.
  name: Nedap Debtor API
  phrasing_intents:
  - id: DebtorAPI.byClientId
    intent: List debtors for a client
    question: Which debtors belong to a particular client?
  - id: DebtorAPI.all
    intent: List all debtors
    question: What debtor types exist in the system?
  - id: DebtorAPI.byId
    intent: Get a debtor
    question: How do I look up one debtor by id?
  - id: DebtorAPI.streamAll
    intent: Stream all debtors
    question: Can I get every debtor in a continuous stream?
  - id: DebtorAPI.streamUpdates
    intent: Stream debtors changed since a date
    question: Which debtors have changed since a given date?
  - id: getV0AdministrationClientsByClientIdDebtors
    intent: List the debtors of a client
    question: Who are the debtors linked to a specific client?
  - id: getV0AdministrationDebtors
    intent: List all debtors (v0)
    question: What debtor types exist in the v0 administration API?
  - id: getV0AdministrationDebtorsById
    intent: Look up a debtor
    question: Can I look up one debtor by id?
  phrasing_ops: 10
  slug: nedap-debtor-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dienst_verwijzen_module.BundleWrapper API from Nedap — 2 operation(s) for dienst_verwijzen_module.bundlewrapper.
  name: Nedap Dienst Verwijzen Module.Bundle Wrapper API
  phrasing_intents:
  - id: dienst_verwijzen_module.BundleWrapperAPI.createByWrapper
    intent: Create a wrapped FHIR R3 bundle
    question: How do I wrap a FHIR R3 bundle in a JSON object for Dienst Verwijzen?
  - id: postV0DienstVerwijzenModuleCupidoFhirR3BundleWrapper
    intent: Create a wrapped FHIR R3 bundle (v0)
    question: Can I create a wrapped FHIR R3 bundle using the v0 endpoint?
  phrasing_ops: 2
  slug: nedap-dienst-verwijzen-module-bundlewrapper-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Document API from Nedap — 17 operation(s) for document.
  name: Nedap Document API
  phrasing_intents:
  - id: DocumentAPI.create
    intent: Upload a document for a client
    question: How do I upload a document for an employee to a client?
  - id: DocumentAPI.byClientIdAndDocumentId
    intent: Find a document by client and document id
    question: How do I look up a document when I know both the client and document id?
  - id: DocumentAPI.downloadByClientIdAndDocumentId
    intent: Download a document by client and document id
    question: How do I download an uploaded document when I know both ids?
  - id: DocumentAPI.byClientIdAndEmployeeIdAndDate
    intent: List a client's documents
    question: Which documents has a given employee uploaded for a client?
  - id: DocumentAPI.documentsByClientInPeriodIncludeArchived
    intent: List all documents including archived ones
    question: How do I list every document for a client, including the archived ones?
  - id: DocumentAPI.updateStatus
    intent: Update a document's status
    question: How do I archive or delete a document by its object id?
  - id: DocumentAPI.streamAll
    intent: Stream all documents
    question: Can I stream every document in the document store?
  - id: DocumentAPI.streamDeletes
    intent: Stream documents deleted since a date
    question: Which documents were deleted since a given date?
  phrasing_ops: 18
  slug: nedap-document-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.Action API from Nedap — 12 operation(s) for dossier.action.
  name: Nedap Dossier.Action API
  phrasing_intents:
  - id: dossier.ActionAPI.create
    intent: Create an action in the care dossier
    question: How do I add a new action to a patient's care dossier?
  - id: dossier.ActionAPI.byId
    intent: Get a care dossier action
    question: What goal and definition does a specific action have?
  - id: dossier.ActionAPI.update
    intent: Update a care dossier action
    question: How do I change the goal of an existing action?
  - id: dossier.ActionAPI.delete
    intent: Delete a care dossier action
    question: How do I remove an action from a care dossier?
  - id: dossier.ActionAPI.multiple
    intent: Fetch several care dossier actions by ID
    question: How do I load a batch of actions by their IDs?
  - id: dossier.ActionAPI.search
    intent: Search care dossier actions
    question: Which actions mention a keyword in their definition?
  - id: dossier.ActionAPI.byDomainId
    intent: List actions for a care domain
    question: What actions belong to a particular care domain?
  - id: dossier.ActionAPI.byGoalId
    intent: List actions for a care goal
    question: Which actions are part of a specific care goal?
  phrasing_ops: 16
  slug: nedap-dossier-action-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.ActionEntry API from Nedap — 6 operation(s) for dossier.actionentry.
  name: Nedap Dossier.Action Entry API
  phrasing_intents:
  - id: dossier.ActionEntryAPI.create
    intent: Add an action entry to a care plan
    question: How do I log a care plan action entry for a patient?
  - id: dossier.ActionEntryAPI.update
    intent: Update an action entry
    question: How do I edit an existing action entry on a care plan?
  - id: dossier.ActionEntryAPI.delete
    intent: Delete an action entry
    question: How do I remove an action entry from a care plan?
  - id: dossier.ActionEntryAPI.byCarePlanEntryId
    intent: List action entries for a care plan entry
    question: Which actions have been logged on a care plan entry?
  - id: postV0AdministrationDossierActionEntries
    intent: Add an action entry (v0 admin)
    question: Can the administration create an action entry through the v0 admin API?
  - id: putV0AdministrationDossierActionEntriesById
    intent: Update an action entry (v0 admin)
    question: Can the administration edit an action entry through the v0 admin API?
  - id: deleteV0AdministrationDossierActionEntriesById
    intent: Delete an action entry (v0 admin)
    question: Can the administration delete an action entry through the v0 admin API?
  - id: getV0AdministrationDossierCarePlanEntriesByCarePlanEntryIdActionEntries
    intent: List action entries for a care plan entry (v0 admin)
    question: Can the administration list action entries for a care plan entry via v0 admin?
  phrasing_ops: 8
  slug: nedap-dossier-actionentry-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.ActionEntrySummary API from Nedap — 2 operation(s) for dossier.actionentrysummary.
  name: Nedap Dossier.Action Entry Summary API
  phrasing_intents:
  - id: dossier.ActionEntrySummaryAPI.lastByPersistentIds
    intent: Get the latest action entry summaries
    question: What is the most recent action entry summary for each dossier persistent ID?
  - id: getV0DossierBackChannelUnauthorizedActionEntrySummariesLastByPersistentIds
    intent: Get latest action entry summaries by id
    question: How do I get the most recent action entry summaries for a set of persistent ids?
  phrasing_ops: 2
  slug: nedap-dossier-actionentrysummary-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.ActiveCarePlanMetadata API from Nedap — 2 operation(s) for dossier.activecareplanmetadata.
  name: Nedap Dossier.Active Care Plan Metadata API
  phrasing_intents:
  - id: dossier.ActiveCarePlanMetadataAPI.byClientIds
    intent: Get active care plan metadata for clients
    question: Which active care plans are assigned to a set of clients?
  - id: getV0DossierBackChannelAuthorizedActiveCarePlanMetadata
    intent: Get active care plan metadata via back channel
    question: What active care plan metadata is available through the authorized back-channel for my clients?
  phrasing_ops: 2
  slug: nedap-dossier-activecareplanmetadata-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.admin.alerts.Topic API from Nedap — 4 operation(s) for dossier.admin.alerts.topic.
  name: Nedap Dossier.admin.alerts.Topic API
  phrasing_intents:
  - id: dossier.admin.alerts.TopicAPI.all
    intent: List alert topics (t/dossier)
    question: What alert topics are defined in the t/dossier admin API?
  - id: dossier.admin.alerts.TopicAPI.create
    intent: Create an alert topic (t/dossier)
    question: How do I add a new alert topic to the t/dossier admin API?
  - id: dossier.admin.alerts.TopicAPI.byId
    intent: Get an alert topic (t/dossier)
    question: How do I look up one alert topic by id in the t/dossier admin API?
  - id: dossier.admin.alerts.TopicAPI.update
    intent: Update an alert topic (t/dossier)
    question: Can I change the icon or alert type of a t/dossier topic?
  - id: dossier.admin.alerts.TopicAPI.delete
    intent: Delete an alert topic (t/dossier)
    question: How do I remove an alert topic from the t/dossier admin API?
  - id: getV0DossierBackChannelAuthorizedAdminAlertsTopics
    intent: List alert topics (v0 back-channel)
    question: Which alert topics are available to back-channel authorized admins?
  - id: postV0DossierBackChannelAuthorizedAdminAlertsTopics
    intent: Create an alert topic (v0 back-channel)
    question: How do I create an alert topic for back-channel authorized admins?
  - id: getV0DossierBackChannelAuthorizedAdminAlertsTopicsById
    intent: Get an alert topic (v0 back-channel)
    question: How do I fetch one back-channel alert topic by id?
  phrasing_ops: 10
  slug: nedap-dossier-admin-alerts-topic-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.Alert API from Nedap — 8 operation(s) for dossier.alert.
  name: Nedap Dossier.Alert API
  phrasing_intents:
  - id: dossier.AlertAPI.create
    intent: Create an alert in the dossier
    question: How do I create a new alert in the dossier?
  - id: dossier.AlertAPI.byId
    intent: Get a dossier alert
    question: How do I read one alert from the dossier?
  - id: dossier.AlertAPI.update
    intent: Update a dossier alert
    question: How do I change an existing dossier alert?
  - id: dossier.AlertAPI.unauthorizedById
    intent: Get an unauthorized dossier alert
    question: How do I read an alert from the unauthorized dossier endpoint?
  - id: dossier.AlertAPI.unauthorizedByClientIds
    intent: Get unauthorized dossier alerts by client IDs
    question: How do I fetch dossier alerts for several clients at once from the unauthorized endpoint?
  - id: postV0DossierBackChannelAuthorizedAlerts
    intent: Create an alert via the back-channel authorized endpoint
    question: How do I create a dossier alert through the back-channel authorized endpoint?
  - id: getV0DossierBackChannelAuthorizedAlertsById
    intent: Get a back-channel authorized dossier alert
    question: How do I read a dossier alert from the back-channel authorized endpoint?
  - id: putV0DossierBackChannelAuthorizedAlertsById
    intent: Update a dossier alert
    question: How do I change the active period of an alert in a back-channel dossier?
  phrasing_ops: 10
  slug: nedap-dossier-alert-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.CarePlan API from Nedap — 16 operation(s) for dossier.careplan.
  name: Nedap Dossier.Care Plan API
  phrasing_intents:
  - id: dossier.CarePlanAPI.create
    intent: Create a care plan for an employee
    question: How do I create a care plan for an employee in Dossier?
  - id: dossier.CarePlanAPI.byId
    intent: Get a care plan
    question: What does a care plan record contain?
  - id: dossier.CarePlanAPI.update
    intent: Update a care plan
    question: How do I change the entries in an existing care plan?
  - id: dossier.CarePlanAPI.delete
    intent: Delete a care plan
    question: How do I delete a care plan I no longer need?
  - id: dossier.CarePlanAPI.activate
    intent: Activate a care plan
    question: How do I activate a care plan so it starts?
  - id: dossier.CarePlanAPI.archive
    intent: Archive a care plan
    question: How do I archive a care plan?
  - id: dossier.CarePlanAPI.byClientId
    intent: List a client's care plans
    question: Which care plans exist for a client?
  - id: dossier.CarePlanAPI.activeCarePlanByClientId
    intent: Get a client's active care plan
    question: What care plan is currently active for a client?
  phrasing_ops: 20
  slug: nedap-dossier-careplan-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.CarePlanAgreement API from Nedap — 2 operation(s) for dossier.careplanagreement.
  name: Nedap Dossier.Care Plan Agreement API
  phrasing_intents:
  - id: dossier.CarePlanAgreementAPI.byId
    intent: Get a care plan agreement
    question: Can I fetch a care plan agreement by its id?
  - id: getV0DossierBackChannelUnauthorizedCarePlanByIdAgreement
    intent: Get an unauthorized care plan agreement
    question: Can I read a care plan agreement from the back channel without an auth token?
  phrasing_ops: 2
  slug: nedap-dossier-careplanagreement-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.CarePlanEntry API from Nedap — 8 operation(s) for dossier.careplanentry.
  name: Nedap Dossier.Care Plan Entry API
  phrasing_intents:
  - id: dossier.CarePlanEntryAPI.create
    intent: Create a care plan entry in the deprecated endpoint
    question: How do I add a care plan entry through the older deprecated endpoint?
  - id: dossier.CarePlanEntryAPI.byId
    intent: Get a care plan entry
    question: How do I fetch one care plan entry by ID?
  - id: dossier.CarePlanEntryAPI.update
    intent: Update a care plan entry in the deprecated endpoint
    question: How do I update a care plan entry with the deprecated endpoint?
  - id: dossier.CarePlanEntryAPI.delete
    intent: Delete a care plan entry in the deprecated endpoint
    question: How do I delete a care plan entry with the deprecated endpoint?
  - id: dossier.CarePlanEntryAPI.createEntry
    intent: Create a care plan entry (administration)
    question: How do I create a care plan entry through the administration API?
  - id: dossier.CarePlanEntryAPI.byCarePlanId
    intent: List care plan entries for a care plan
    question: What care plan entries belong to a care plan?
  - id: postV0AdministrationDossierCarePlanEntries
    intent: Create a care plan entry in the v0 admin API
    question: How do I create a care plan entry through the v0 administration endpoint?
  - id: getV0AdministrationDossierCarePlanEntriesById
    intent: Retrieve a care plan entry by ID
    question: What are the details of one care plan entry in the v0 administration API?
  phrasing_ops: 12
  slug: nedap-dossier-careplanentry-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.CarePlanReportRight API from Nedap — 2 operation(s) for dossier.careplanreportright.
  name: Nedap Dossier.Care Plan Report Right API
  phrasing_intents:
  - id: dossier.CarePlanReportRightAPI.getReportRightsForMostRecentReportByClientAndEmployee
    intent: Get rights on a client's most recent care plan report
    question: Which care plan report rights does a staff member have on a client's latest report?
  - id: getV0AdministrationDossierCarePlanReportRightsLastReport
    intent: Get rights on a client's most recent care plan report (v0)
    question: Can I get the care plan report rights for a client's latest report through the v0 admin endpoint?
  phrasing_ops: 2
  slug: nedap-dossier-careplanreportright-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.CarePlanSignatureRequirement API from Nedap — 2 operation(s) for dossier.careplansignaturerequirement.
  name: Nedap Dossier.Care Plan Signature Requirement API
  phrasing_intents:
  - id: dossier.CarePlanSignatureRequirementAPI.byId
    intent: Get a care plan signature requirement
    question: What does a care plan signature requirement require?
  - id: getV0DossierBackChannelUnauthorizedCarePlanByIdSignatureRequirement
    intent: Get an unauthorized care plan signature requirement
    question: What does the signature requirement say for an unauthorized care plan?
  phrasing_ops: 2
  slug: nedap-dossier-careplansignaturerequirement-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.ClientNote API from Nedap — 6 operation(s) for dossier.clientnote.
  name: Nedap Dossier.Client Note API
  phrasing_intents:
  - id: dossier.ClientNoteAPI.all
    intent: List client notes (legacy)
    question: How do I pull all client notes from the legacy client notes endpoint?
  - id: dossier.ClientNoteAPI.create
    intent: Create a client note
    question: How do I add a note to a client's dossier?
  - id: dossier.ClientNoteAPI.byId
    intent: Get a client note
    question: How do I read one client note by its id?
  - id: dossier.ClientNoteAPI.update
    intent: Update a client note
    question: How do I edit an existing client note?
  - id: dossier.ClientNoteAPI.delete
    intent: Delete a client note
    question: How do I remove a client note?
  - id: dossier.ClientNoteAPI.byClientId
    intent: List a client's notes (legacy)
    question: How do I list all notes for one client on the legacy endpoint?
  - id: getV0AdministrationDossierClientNotes
    intent: List client notes across all clients
    question: What client notes exist across all clients in Dossier?
  - id: postV0AdministrationDossierClientNotes
    intent: Create a client note (v0 admin)
    question: How do I create a client note through the v0 administration endpoint?
  phrasing_ops: 12
  slug: nedap-dossier-clientnote-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.Demand API from Nedap — 8 operation(s) for dossier.demand.
  name: Nedap Dossier.Demand API
  phrasing_intents:
  - id: dossier.DemandAPI.create
    intent: Create a dossier demand
    question: How do I create a new dossier demand for a care plan domain?
  - id: dossier.DemandAPI.byId
    intent: Get a dossier demand
    question: What does a single dossier demand contain?
  - id: dossier.DemandAPI.update
    intent: Update a dossier demand
    question: How do I change the definition of an existing demand?
  - id: dossier.DemandAPI.delete
    intent: Delete a dossier demand
    question: How do I delete a demand I no longer need?
  - id: dossier.DemandAPI.multiple
    intent: Fetch several dossier demands by ID
    question: Can I fetch multiple demands at once by their IDs?
  - id: dossier.DemandAPI.byDomainId
    intent: List demands in a domain
    question: Which demands belong to a given domain?
  - id: postV0AdministrationDossierDemands
    intent: Create a demand (v0 admin)
    question: Is there an admin endpoint for creating dossier demands?
  - id: getV0AdministrationDossierDemandsById
    intent: Get a demand (v0 admin)
    question: Can I fetch one demand through the v0 administration path?
  phrasing_ops: 12
  slug: nedap-dossier-demand-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.DemandEntry API from Nedap — 4 operation(s) for dossier.demandentry.
  name: Nedap Dossier.Demand Entry API
  phrasing_intents:
  - id: dossier.DemandEntryAPI.create
    intent: Create a care plan demand entry
    question: How do I add an attention point from a care plan to a dossier?
  - id: dossier.DemandEntryAPI.delete
    intent: Delete a care plan demand entry
    question: How do I remove an attention point from a dossier?
  - id: postV0AdministrationDossierDemandEntries
    intent: Create a care plan demand entry
    question: How do I register a new DemandEntry in a client's care plan dossier?
  - id: deleteV0AdministrationDossierDemandEntriesById
    intent: Delete a care plan demand entry
    question: What happens when I permanently delete a DemandEntry from a dossier?
  phrasing_ops: 4
  slug: nedap-dossier-demandentry-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.Domain API from Nedap — 6 operation(s) for dossier.domain.
  name: Nedap Dossier.Domain API
  phrasing_intents:
  - id: dossier.DomainAPI.all
    intent: List domains via the t endpoint
    question: Which domains exist in the t/dossier/domains endpoint?
  - id: dossier.DomainAPI.create
    intent: Create a domain via the t endpoint
    question: How do I create a new domain through the t endpoint?
  - id: dossier.DomainAPI.byId
    intent: Look up a dossier domain by ID
    question: Which dossier domain does a stored domain ID refer to?
  - id: dossier.DomainAPI.update
    intent: Update a domain via the t endpoint
    question: How do I rename an existing domain through the t endpoint?
  - id: dossier.DomainAPI.multiple
    intent: Fetch several domains via the t endpoint
    question: Can I fetch multiple domains by ID through the t endpoint?
  - id: getV0AdministrationDossierDomains
    intent: List domains via the v0 administration endpoint
    question: Which domains exist in the v0 administration endpoint?
  - id: postV0AdministrationDossierDomains
    intent: Create a domain via the v0 administration endpoint
    question: How do I create a new domain through the v0 administration endpoint?
  - id: getV0AdministrationDossierDomainsById
    intent: Get a dossier domain from the v0 administration path
    question: What does the v0 administration endpoint return when I pass a dossier domain ID?
  phrasing_ops: 10
  slug: nedap-dossier-domain-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.episodes.Action API from Nedap — 8 operation(s) for dossier.episodes.action.
  name: Nedap Dossier.episodes.Action API
  phrasing_intents:
  - id: dossier.episodes.ActionAPI.create
    intent: Create an action in an episode
    question: How do I add a new action to a patient's episode?
  - id: dossier.episodes.ActionAPI.update
    intent: Replace an episode action
    question: How do I overwrite an action's title and sub goal?
  - id: dossier.episodes.ActionAPI.patch
    intent: Change an episode action
    question: How do I mark an action as done without replacing it?
  - id: dossier.episodes.ActionAPI.byEpisodeId
    intent: List actions for an episode
    question: What actions are planned for a patient's episode?
  - id: dossier.episodes.ActionAPI.bySubGoalId
    intent: List actions for a sub goal
    question: Which actions belong to a specific sub goal?
  - id: postV0DossierBackChannelUnauthorizedEpisodesActions
    intent: Create an action via the back channel
    question: How do I create an action through the back channel endpoint?
  - id: putV0DossierBackChannelUnauthorizedEpisodesActionsById
    intent: Replace a back-channel action
    question: How do I overwrite a back-channel action's title?
  - id: patchV0DossierBackChannelUnauthorizedEpisodesActionsById
    intent: Change a back-channel action
    question: How do I mark a back-channel action as done?
  phrasing_ops: 10
  slug: nedap-dossier-episodes-action-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.episodes.Episode API from Nedap — 6 operation(s) for dossier.episodes.episode.
  name: Nedap Dossier.episodes.Episode API
  phrasing_intents:
  - id: dossier.episodes.EpisodeAPI.create
    intent: Create a dossier episode
    question: How do I create a new episode in a client's dossier?
  - id: dossier.episodes.EpisodeAPI.byId
    intent: Get a dossier episode
    question: How do I read one episode from a client's dossier?
  - id: dossier.episodes.EpisodeAPI.update
    intent: Replace a dossier episode
    question: How do I overwrite an entire episode's goal and dates?
  - id: dossier.episodes.EpisodeAPI.patch
    intent: Patch a dossier episode
    question: How do I mark an episode as important without resending it?
  - id: dossier.episodes.EpisodeAPI.byClientId
    intent: List episodes for a client
    question: Which episodes belong to a client in the dossier?
  - id: postV0DossierBackChannelUnauthorizedEpisodes
    intent: Create an episode via the back-channel
    question: How do I create an episode through the back-channel endpoint?
  - id: getV0DossierBackChannelUnauthorizedEpisodesById
    intent: Get a back-channel episode
    question: How do I read an episode created through the back-channel?
  - id: putV0DossierBackChannelUnauthorizedEpisodesById
    intent: Replace a back-channel episode
    question: How do I overwrite a back-channel episode with a full record?
  phrasing_ops: 10
  slug: nedap-dossier-episodes-episode-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.episodes.SubGoal API from Nedap — 6 operation(s) for dossier.episodes.subgoal.
  name: Nedap Dossier.episodes.Sub Goal API
  phrasing_intents:
  - id: dossier.episodes.SubGoalAPI.create
    intent: Create a sub goal on an episode
    question: How do I add a sub goal to an episode in the dossier?
  - id: dossier.episodes.SubGoalAPI.update
    intent: Replace an episode sub goal
    question: How do I overwrite an existing sub goal on an episode?
  - id: dossier.episodes.SubGoalAPI.patch
    intent: Change an episode sub goal
    question: How do I change just the title of an episode sub goal?
  - id: dossier.episodes.SubGoalAPI.byEpisodeId
    intent: List an episode's sub goals
    question: What sub goals are on a given episode?
  - id: postV0DossierBackChannelUnauthorizedEpisodesSubGoals
    intent: Create a sub goal (legacy back-channel)
    question: How do I create a sub goal through the older back-channel endpoint?
  - id: putV0DossierBackChannelUnauthorizedEpisodesSubGoalsById
    intent: Replace a sub goal (legacy back-channel)
    question: How do I fully replace an episode sub goal through the older back-channel?
  - id: patchV0DossierBackChannelUnauthorizedEpisodesSubGoalsById
    intent: Change a sub goal (legacy back-channel)
    question: How do I change just one field of an episode sub goal through the older back-channel?
  - id: getV0DossierBackChannelUnauthorizedEpisodesSubGoalsByEpisodeIdByEpisodeId
    intent: List an episode's sub goals (legacy back-channel)
    question: What sub goals are on a given episode through the older back-channel?
  phrasing_ops: 8
  slug: nedap-dossier-episodes-subgoal-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.Goal API from Nedap — 12 operation(s) for dossier.goal.
  name: Nedap Dossier.Goal API
  phrasing_intents:
  - id: dossier.GoalAPI.byDemandId
    intent: List goals of a demand
    question: What goals are set for a particular care demand?
  - id: dossier.GoalAPI.byDomainId
    intent: List goals of a domain
    question: Which goals belong to a given care domain?
  - id: dossier.GoalAPI.create
    intent: Create a goal
    question: How do I add a new goal to a care demand?
  - id: dossier.GoalAPI.byId
    intent: Get a goal by ID
    question: How do I fetch one goal by its ID?
  - id: dossier.GoalAPI.update
    intent: Update a goal
    question: How do I change the definition of an existing goal?
  - id: dossier.GoalAPI.delete
    intent: Delete a goal
    question: How do I delete a goal?
  - id: dossier.GoalAPI.multiple
    intent: Fetch several goals by ID
    question: How do I fetch multiple goals at once by their IDs?
  - id: dossier.GoalAPI.search
    intent: Search goals by keyword
    question: How do I search goals by keyword?
  phrasing_ops: 16
  slug: nedap-dossier-goal-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.GoalEntry API from Nedap — 4 operation(s) for dossier.goalentry.
  name: Nedap Dossier.Goal Entry API
  phrasing_intents:
  - id: dossier.GoalEntryAPI.create
    intent: Create a care plan goal entry
    question: How do I add a goal to a patient's care plan?
  - id: dossier.GoalEntryAPI.byId
    intent: Get a care plan goal entry
    question: What goal is set for a specific care plan entry?
  - id: dossier.GoalEntryAPI.update
    intent: Update a care plan goal entry
    question: How do I change the goal on a care plan entry?
  - id: dossier.GoalEntryAPI.delete
    intent: Delete a care plan goal entry
    question: How do I remove a goal from a care plan?
  - id: postV0AdministrationDossierGoalEntries
    intent: Create a care plan goal entry (v0)
    question: Can I create a goal entry through the v0 administration endpoint?
  - id: getV0AdministrationDossierGoalEntriesById
    intent: Get a care plan goal entry (v0)
    question: Can I fetch a goal entry through the v0 administration endpoint?
  - id: putV0AdministrationDossierGoalEntriesById
    intent: Update a care plan goal entry (v0)
    question: Can I update a goal entry through the v0 administration endpoint?
  - id: deleteV0AdministrationDossierGoalEntriesById
    intent: Delete a care plan goal entry (v0)
    question: Can I delete a goal entry through the v0 administration endpoint?
  phrasing_ops: 8
  slug: nedap-dossier-goalentry-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.InvoluntaryCareExportEntry API from Nedap — 2 operation(s) for dossier.involuntarycareexportentry.
  name: Nedap Dossier.Involuntary Care Export Entry API
  phrasing_intents:
  - id: dossier.InvoluntaryCareExportEntryAPI.entries
    intent: List involuntary care export entries
    question: Which patients were exported under the Wvggz law for a date range?
  - id: getV0DossierBackChannelUnauthorizedInvoluntaryCareExportEntries
    intent: List unauthorized back-channel care export entries
    question: Can a back-channel client see the unauthorized involuntary care export entries?
  phrasing_ops: 2
  slug: nedap-dossier-involuntarycareexportentry-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.LastMedicalMoment API from Nedap — 2 operation(s) for dossier.lastmedicalmoment.
  name: Nedap Dossier.Last Medical Moment API
  phrasing_intents:
  - id: dossier.LastMedicalMomentAPI.byClientId
    intent: Get the last medical moment timestamp for a client
    question: When was a client's last medical moment recorded?
  - id: getV0DossierBackChannelAuthorizedClientsByClientIdLastMedicalMoments
    intent: Get a client's last medical moment timestamps
    question: Which timestamps mark the last medical moments recorded for a given client?
  phrasing_ops: 2
  slug: nedap-dossier-lastmedicalmoment-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.medical.advance_directives.Context API from Nedap — 6 operation(s) for dossier.medical.advance_directives.context.
  name: Nedap Dossier.medical.advance Directives.Context API
  phrasing_intents:
  - id: dossier.medical.advance_directives.ContextAPI.byClientId
    intent: List advance directive contexts for a client
    question: What advance directive contexts exist for a patient in the t/tenants API?
  - id: dossier.medical.advance_directives.ContextAPI.create
    intent: Create an advance directive context
    question: How do I record a patient's advance directive context in the t/tenants API?
  - id: dossier.medical.advance_directives.ContextAPI.update
    intent: Replace an advance directive context
    question: How do I overwrite an advance directive context in the t/tenants API?
  - id: dossier.medical.advance_directives.ContextAPI.delete
    intent: Delete an advance directive context
    question: How do I delete an advance directive context record?
  - id: dossier.medical.advance_directives.ContextAPI.patch
    intent: Patch an advance directive context
    question: How do I partially update an advance directive context in the t/tenants API?
  - id: getV0DossierBackChannelUnauthorizedClientsByClientIdMedicalAdvanceDirectivesContexts
    intent: List advance directive contexts for a client (back channel)
    question: What advance directive contexts does a patient have in the back-channel v0 path?
  - id: postV0DossierBackChannelUnauthorizedMedicalAdvanceDirectivesContexts
    intent: Create an advance directive context (back channel)
    question: How do I create an advance directive context through the back channel v0 path?
  - id: putV0DossierBackChannelUnauthorizedMedicalAdvanceDirectivesContextsById
    intent: Replace a back-channel advance directive context
    question: How do I update the decision builders of an advance directive context through the unauthorized back channel?
  phrasing_ops: 10
  slug: nedap-dossier-medical-advance-directives-context-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.medical.dsm.Classification API from Nedap — 4 operation(s) for dossier.medical.dsm.classification.
  name: Nedap Dossier.medical.dsm.Classification API
  phrasing_intents:
  - id: dossier.medical.dsm.ClassificationAPI.all
    intent: List DSM classifications
    question: Which DSM-5 classifications are available for medical coding?
  - id: dossier.medical.dsm.ClassificationAPI.byId
    intent: Get a DSM classification
    question: What does a specific DSM classification code mean?
  - id: getV0DossierBackChannelUnauthorizedMedicalDsmClassifications
    intent: List DSM classifications (legacy)
    question: Is there an older back-channel endpoint that returns all DSM classifications?
  - id: getV0DossierBackChannelUnauthorizedMedicalDsmClassificationsById
    intent: Get a DSM classification (legacy)
    question: Can I fetch one DSM classification through the legacy back-channel path?
  phrasing_ops: 4
  slug: nedap-dossier-medical-dsm-classification-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.medical.dsm.ClassificationSeries API from Nedap — 7 operation(s) for dossier.medical.dsm.classificationseries.
  name: Nedap Dossier.medical.dsm.Classification Series API
  phrasing_intents:
  - id: dossier.medical.dsm.ClassificationSeriesAPI.byClientAndCareOrder
    intent: List DSM classification series for a client
    question: Which DSM classification series exist for a client in the t/dossier path?
  - id: dossier.medical.dsm.ClassificationSeriesAPI.create
    intent: Create a DSM classification series
    question: How do I create a DSM classification series for a client?
  - id: dossier.medical.dsm.ClassificationSeriesAPI.diagnosisAssignments
    intent: List diagnosis assignments for a DSM series
    question: Which diagnoses are assigned to a DSM classification series?
  - id: dossier.medical.dsm.ClassificationSeriesAPI.byId
    intent: Get a DSM classification series
    question: What are the details of one DSM classification series?
  - id: getV0DossierBackChannelUnauthorizedClientsByClientIdMedicalDsmClassificationSeries
    intent: List DSM series for a client (back channel)
    question: Which DSM series exist for a client through the back channel?
  - id: postV0DossierBackChannelUnauthorizedMedicalDsmClassificationSeries
    intent: Create a DSM classification series via back channel
    question: How do I start a new DSM-IV or DSM-5 classification series through the unauthorized back channel?
  - id: getV0DossierBackChannelUnauthorizedMedicalDsmClassificationSeriesByClassificationSeriesIdDiagnosisAssignments
    intent: List diagnosis assignments for a DSM series (back channel)
    question: Which diagnoses are assigned to a DSM series through the back channel?
  - id: getV0DossierBackChannelUnauthorizedMedicalDsmClassificationSeriesById
    intent: Get a DSM series (back channel)
    question: What are the details of one DSM series through the back channel?
  phrasing_ops: 8
  slug: nedap-dossier-medical-dsm-classificationseries-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.medical.involuntary_care.Incompetence API from Nedap — 4 operation(s) for dossier.medical.involuntary_care.incompetence.
  name: Nedap Dossier.medical.involuntary Care.Incompetence API
  phrasing_intents:
  - id: dossier.medical.involuntary_care.IncompetenceAPI.create
    intent: Record a medical incompetence decision
    question: How do I record that a patient has been declared legally incompetent?
  - id: dossier.medical.involuntary_care.IncompetenceAPI.byId
    intent: Get an incompetence
    question: What SNOMED expression and dates are on a recorded incompetence?
  - id: dossier.medical.involuntary_care.IncompetenceAPI.update
    intent: Replace an incompetence record
    question: How do I overwrite an existing incompetence record with a new SNOMED expression?
  - id: dossier.medical.involuntary_care.IncompetenceAPI.delete
    intent: Delete an incompetence
    question: How do I remove an incompetence from a patient's dossier?
  - id: dossier.medical.involuntary_care.IncompetenceAPI.patch
    intent: Change part of an incompetence
    question: Can I extend the end date of an existing incompetence without replacing it?
  - id: postV0DossierBackChannelUnauthorizedMedicalInvoluntaryCareIncompetences
    intent: Record an unauthorized medical incompetence
    question: How do I record an incompetence through the back-channel endpoint?
  - id: getV0DossierBackChannelUnauthorizedMedicalInvoluntaryCareIncompetencesById
    intent: Get a medical incompetency declaration
    question: How do I read the details of a patient's medical incompetency declaration?
  - id: putV0DossierBackChannelUnauthorizedMedicalInvoluntaryCareIncompetencesById
    intent: Replace a medical incompetency declaration
    question: How do I overwrite a patient's medical incompetency declaration with new dates and narrative?
  phrasing_ops: 10
  slug: nedap-dossier-medical-involuntary-care-incompetence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.medical.involuntary_care.LegalStatus API from Nedap — 6 operation(s) for dossier.medical.involuntary_care.legalstatus.
  name: Nedap Dossier.medical.involuntary Care.Legal Status API
  phrasing_intents:
  - id: dossier.medical.involuntary_care.LegalStatusAPI.byClientId
    intent: List a client's involuntary care legal statuses
    question: What legal statuses apply to a client in a psychiatric involuntary care setting?
  - id: dossier.medical.involuntary_care.LegalStatusAPI.create
    intent: Create an involuntary care legal status
    question: How do I record that a client is under a court order for psychiatric care?
  - id: dossier.medical.involuntary_care.LegalStatusAPI.byId
    intent: Get an involuntary care legal status
    question: What are the details of one legal status record?
  - id: dossier.medical.involuntary_care.LegalStatusAPI.update
    intent: Replace an involuntary care legal status
    question: How do I overwrite all fields of a legal status record?
  - id: dossier.medical.involuntary_care.LegalStatusAPI.delete
    intent: Delete an involuntary care legal status
    question: How do I permanently remove a legal status record?
  - id: dossier.medical.involuntary_care.LegalStatusAPI.patch
    intent: Patch an involuntary care legal status
    question: Can I change just the end date of a legal status without resending everything?
  - id: getV0DossierBackChannelUnauthorizedClientsByClientIdMedicalInvoluntaryCareLegalStatuses
    intent: List a client's legal statuses (back-channel)
    question: Can the back-channel service list a client's legal statuses for a care report?
  - id: postV0DossierBackChannelUnauthorizedMedicalInvoluntaryCareLegalStatuses
    intent: Create a legal status (back-channel)
    question: How does the back-channel create a legal status for a client?
  phrasing_ops: 12
  slug: nedap-dossier-medical-involuntary-care-legalstatus-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.medical.MedicalSummary API from Nedap — 2 operation(s) for dossier.medical.medicalsummary.
  name: Nedap Dossier.medical.Medical Summary API
  phrasing_intents:
  - id: dossier.medical.MedicalSummaryAPI.filteredByClientIds
    intent: Get medical summaries for clients
    question: Can I pull medical summaries for several clients at once?
  - id: getV0DossierBackChannelUnauthorizedMedicalMedicalSummariesByClientIds
    intent: Get medical summaries for clients (unauthorized)
    question: Can an unauthorized back channel fetch medical summaries for several clients?
  phrasing_ops: 2
  slug: nedap-dossier-medical-medicalsummary-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.medical.Problem API from Nedap — 4 operation(s) for dossier.medical.problem.
  name: Nedap Dossier.medical.Problem API
  phrasing_intents:
  - id: dossier.medical.ProblemAPI.create
    intent: Add a problem to a patient's dossier
    question: How do I record a new problem in a patient's medical dossier?
  - id: dossier.medical.ProblemAPI.byId
    intent: Get a problem from a patient's dossier
    question: What is recorded about a specific problem in a patient's dossier?
  - id: dossier.medical.ProblemAPI.update
    intent: Replace a problem in a patient's dossier
    question: How do I overwrite a problem's details in a patient's dossier?
  - id: dossier.medical.ProblemAPI.delete
    intent: Delete a problem from a patient's dossier
    question: How do I remove a problem from a patient's dossier?
  - id: dossier.medical.ProblemAPI.patch
    intent: Change a problem in a patient's dossier
    question: How do I change just the narrative of a problem in a patient's dossier?
  - id: postV0DossierBackChannelUnauthorizedMedicalProblems
    intent: Add a problem from an unauthorized back channel
    question: How do I add a problem to a patient's dossier through an unauthorized back channel?
  - id: getV0DossierBackChannelUnauthorizedMedicalProblemsById
    intent: Get a back-channel problem
    question: What is recorded about a problem added through an unauthorized back channel?
  - id: putV0DossierBackChannelUnauthorizedMedicalProblemsById
    intent: Replace a back-channel problem
    question: How do I overwrite a problem added through an unauthorized back channel?
  phrasing_ops: 10
  slug: nedap-dossier-medical-problem-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.medical.PropensityToAdverseReaction API from Nedap — 6 operation(s) for dossier.medical.propensitytoadversereaction.
  name: Nedap Dossier.medical.Propensity To Adverse Reaction API
  phrasing_intents:
  - id: dossier.medical.PropensityToAdverseReactionAPI.byClientId
    intent: List a client's allergies (legacy)
    question: How do I get a patient's allergies through the legacy medical dossier endpoint?
  - id: dossier.medical.PropensityToAdverseReactionAPI.create
    intent: Record an allergy or adverse reaction (legacy)
    question: How do I record a new allergy for a patient through the legacy medical dossier endpoint?
  - id: dossier.medical.PropensityToAdverseReactionAPI.byId
    intent: Get one allergy (legacy)
    question: How do I fetch a single allergy by ID through the legacy medical dossier endpoint?
  - id: dossier.medical.PropensityToAdverseReactionAPI.update
    intent: Update an allergy (legacy)
    question: How do I change an existing allergy through the legacy medical dossier endpoint?
  - id: dossier.medical.PropensityToAdverseReactionAPI.delete
    intent: Delete an allergy (legacy)
    question: How do I remove an allergy from a patient through the legacy medical dossier endpoint?
  - id: getV0DossierBackChannelAuthorizedClientsByClientIdMedicalPropensitiesToAdverseReaction
    intent: List a client's allergies (back-channel)
    question: How do I get a patient's allergies through the back-channel authorized dossier endpoint?
  - id: postV0DossierBackChannelAuthorizedMedicalPropensitiesToAdverseReaction
    intent: Record an allergy or adverse reaction (back-channel)
    question: How do I record a new allergy for a patient through the back-channel authorized dossier endpoint?
  - id: getV0DossierBackChannelAuthorizedMedicalPropensitiesToAdverseReactionById
    intent: Get a client's adverse reaction propensity
    question: Can I read a patient's propensity to adverse reaction from the back-channel dossier?
  phrasing_ops: 10
  slug: nedap-dossier-medical-propensitytoadversereaction-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.medical.SimplifiedPropensityToAdverseReaction API from Nedap — 2 operation(s) for dossier.medical.simplifiedpropensitytoadversereaction.
  name: Nedap Dossier.medical.Simplified Propensity To Adverse Reaction API
  phrasing_intents:
  - id: dossier.medical.SimplifiedPropensityToAdverseReactionAPI.update
    intent: Update a simplified propensity to adverse reaction
    question: How do I change the causes listed on a patient's simplified adverse reaction propensity?
  - id: dossier.medical.SimplifiedPropensityToAdverseReactionAPI.create
    intent: Record a simplified propensity to adverse reaction
    question: How do I record a patient's simplified propensity to adverse reaction?
  - id: putV0DossierBackChannelUnauthorizedMedicalSimplifiedPropensitiesToAdverseReaction
    intent: Update a back-channel adverse reaction propensity (v0)
    question: How do I update a simplified adverse reaction propensity through the back-channel v0 endpoint?
  - id: postV0DossierBackChannelUnauthorizedMedicalSimplifiedPropensitiesToAdverseReaction
    intent: Log a simplified propensity to adverse reaction
    question: How do I record a simplified allergy reaction propensity for a patient?
  phrasing_ops: 4
  slug: nedap-dossier-medical-simplifiedpropensitytoadversereaction-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.MedicalNote API from Nedap — 8 operation(s) for dossier.medicalnote.
  name: Nedap Dossier.Medical Note API
  phrasing_intents:
  - id: dossier.MedicalNoteAPI.all
    intent: List medical notes (legacy path)
    question: How do I list all medical notes through the older /t/dossier/medical_notes path?
  - id: dossier.MedicalNoteAPI.create
    intent: Create a medical note (legacy path)
    question: How do I add a medical note through the older /t/dossier/medical_notes path?
  - id: dossier.MedicalNoteAPI.byId
    intent: Get a medical note (legacy path)
    question: How do I fetch one medical note through the older /t/dossier/medical_notes path?
  - id: dossier.MedicalNoteAPI.update
    intent: Update a medical note (legacy path)
    question: How do I edit an existing medical note through the older /t/dossier/medical_notes path?
  - id: dossier.MedicalNoteAPI.delete
    intent: Delete a medical note
    question: How do I remove a medical note from a dossier?
  - id: dossier.MedicalNoteAPI.byClientId
    intent: List a client's active medical notes
    question: How do I list only the active medical notes for a client?
  - id: dossier.MedicalNoteAPI.unfilteredByClientId
    intent: List a client's medical notes including archived
    question: How do I list all medical notes for a client, including archived ones?
  - id: getV0AdministrationDossierMedicalNotes
    intent: List all medical notes
    question: Can I get every medical note in a client dossier?
  phrasing_ops: 14
  slug: nedap-dossier-medicalnote-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.omaha.ClassifiedProblem API from Nedap — 4 operation(s) for dossier.omaha.classifiedproblem.
  name: Nedap Dossier.omaha.Classified Problem API
  phrasing_intents:
  - id: dossier.omaha.ClassifiedProblemAPI.create
    intent: Create an Omaha classified problem
    question: How do I record a patient's Omaha classified problem in the omaha-classified_problems endpoint?
  - id: dossier.omaha.ClassifiedProblemAPI.byId
    intent: Get an Omaha classified problem
    question: What knowledge, behavior and status signal ratings does an Omaha classified problem have?
  - id: dossier.omaha.ClassifiedProblemAPI.update
    intent: Update an Omaha classified problem
    question: How do I change the knowledge or behavior ratings on an existing classified problem?
  - id: dossier.omaha.ClassifiedProblemAPI.delete
    intent: Delete an Omaha classified problem
    question: How do I delete a classified problem I recorded by mistake?
  - id: postV0AdministrationOmahaClassifiedProblems
    intent: Create an Omaha classified problem (v0 admin)
    question: Is there a v0 admin endpoint for recording Omaha classified problems?
  - id: getV0AdministrationOmahaClassifiedProblemsById
    intent: Get an Omaha classified problem (v0 admin)
    question: What does the v0 administration endpoint return for one classified problem?
  - id: putV0AdministrationOmahaClassifiedProblemsById
    intent: Update an Omaha classified problem (v0 admin)
    question: How do I edit an Omaha classified problem through the v0 administration endpoint?
  - id: deleteV0AdministrationOmahaClassifiedProblemsById
    intent: Delete an Omaha classified problem (v0 admin)
    question: Is there a v0 admin endpoint for deleting an Omaha classified problem?
  phrasing_ops: 8
  slug: nedap-dossier-omaha-classifiedproblem-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.omaha.InterventionCategory API from Nedap — 2 operation(s) for dossier.omaha.interventioncategory.
  name: Nedap Dossier.omaha.Intervention Category API
  phrasing_intents:
  - id: dossier.omaha.InterventionCategoryAPI.all
    intent: List intervention categories (v1)
    question: What intervention categories are available in the v1 InterventionCategory API?
  - id: getV0AdministrationOmahaInterventionCategories
    intent: List intervention categories (v0)
    question: Which intervention categories exist in the v0 administration endpoint?
  phrasing_ops: 2
  slug: nedap-dossier-omaha-interventioncategory-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.omaha.InterventionTarget API from Nedap — 2 operation(s) for dossier.omaha.interventiontarget.
  name: Nedap Dossier.omaha.Intervention Target API
  phrasing_intents:
  - id: dossier.omaha.InterventionTargetAPI.all
    intent: List all Omaha intervention targets
    question: Which intervention targets are available through the Omaha InterventionTarget API?
  - id: getV0AdministrationOmahaInterventionTargets
    intent: List intervention targets via the v0 admin endpoint
    question: Is there an older v0 admin endpoint for Omaha intervention targets?
  phrasing_ops: 2
  slug: nedap-dossier-omaha-interventiontarget-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.omaha.OmahaClassification API from Nedap — 6 operation(s) for dossier.omaha.omahaclassification.
  name: Nedap Dossier.omaha.Omaha Classification API
  phrasing_intents:
  - id: dossier.omaha.OmahaClassificationAPI.byId
    intent: Get an Omaha classification
    question: What Omaha classification was generated from a client's survey?
  - id: dossier.omaha.OmahaClassificationAPI.update
    intent: Update an Omaha classification
    question: Can I change the status of an Omaha classification?
  - id: dossier.omaha.OmahaClassificationAPI.newDraft
    intent: Start an Omaha classification for a client (legacy)
    question: How do I start an Omaha classification for a client using the legacy endpoint?
  - id: dossier.omaha.OmahaClassificationAPI.bySurveyResult
    intent: Find an Omaha classification from a survey result
    question: Which Omaha classification was generated from a particular survey?
  - id: getV0AdministrationOmahaClassificationsById
    intent: Get an Omaha classification (v0 admin)
    question: Can an administrator look up an Omaha classification by id?
  - id: putV0AdministrationOmahaClassificationsById
    intent: Update an Omaha classification (v0 admin)
    question: Can an administrator change the status of an Omaha classification?
  - id: postV0AdministrationOmahaClassificationsByClientByClientIdNew
    intent: Start an Omaha classification for a client
    question: How do I create a new Omaha classification for a client through the v0 path?
  - id: getV0AdministrationOmahaClassificationsBySurveyResultBySurveyResultId
    intent: Find an Omaha classification from a survey (v0 admin)
    question: Which v0 admin Omaha classification was generated from a survey?
  phrasing_ops: 8
  slug: nedap-dossier-omaha-omahaclassification-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.omaha.Problem API from Nedap — 2 operation(s) for dossier.omaha.problem.
  name: Nedap Dossier.omaha.Problem API
  phrasing_intents:
  - id: dossier.omaha.ProblemAPI.all
    intent: List Omaha problems (legacy v1)
    question: What problems are returned by the legacy v1 ProblemAPI?
  - id: getV0AdministrationOmahaProblems
    intent: List Omaha problems (v0 admin)
    question: Which problems does the v0 administration ProblemAPI return?
  phrasing_ops: 2
  slug: nedap-dossier-omaha-problem-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.Report API from Nedap — 52 operation(s) for dossier.report.
  name: Nedap Dossier.Report API
  phrasing_intents:
  - id: dossier.ReportAPI.create
    intent: Create a report
    question: How do I create a new care plan report for a client?
  - id: dossier.ReportAPI.byId
    intent: Get a report
    question: How do I fetch one report by its id?
  - id: dossier.ReportAPI.update
    intent: Update a report
    question: How do I edit an existing report?
  - id: dossier.ReportAPI.delete
    intent: Delete a report
    question: How do I delete a report?
  - id: dossier.ReportAPI.childrenByReportId
    intent: List a report's reactions
    question: What reactions have been posted on a report?
  - id: dossier.ReportAPI.findByCarePlanEntryUnescaped
    intent: List reports for a care plan entry (raw)
    question: How do I get reports for a care plan entry without HTML escaping?
  - id: dossier.ReportAPI.findByCarePlanEntry
    intent: List reports filtered by care plan entry
    question: Can I list all reports written for a patient's care plan entry?
  - id: dossier.ReportAPI.findByDate
    intent: List reports for a date range
    question: How do I get all reports for a client in a date range?
  phrasing_ops: 56
  slug: nedap-dossier-report-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.ReportType API from Nedap — 4 operation(s) for dossier.reporttype.
  name: Nedap Dossier.Report Type API
  phrasing_intents:
  - id: dossier.ReportTypeAPI.all
    intent: List report types in the dossier API
    question: Which report types can I use in the dossier API?
  - id: dossier.ReportTypeAPI.byId
    intent: Get a dossier report type
    question: What value type and format does one dossier report type have?
  - id: dossier.ReportTypeAPI.update
    intent: Update a dossier report type
    question: How do I change the default value of a dossier report type?
  - id: getV0AdministrationDossierReportTypes
    intent: List report types in the v0 administration dossier API
    question: Which report types exist in the v0 administration dossier API?
  - id: getV0AdministrationDossierReportTypesById
    intent: Get a report type in the v0 administration dossier API
    question: What format and unit does a report type have in the v0 administration dossier API?
  - id: putV0AdministrationDossierReportTypesById
    intent: Update a report type in the v0 administration dossier API
    question: How do I change the format of a report type in the v0 administration dossier API?
  phrasing_ops: 6
  slug: nedap-dossier-reporttype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.ReportWithActions API from Nedap — 2 operation(s) for dossier.reportwithactions.
  name: Nedap Dossier.Report With Actions API
  phrasing_intents:
  - id: dossier.ReportWithActionsAPI.reportsWithActions
    intent: List dossier reports with actions
    question: Which dossier reports with actions were created by the user?
  - id: getV0DossierBackChannelAuthorizedClientsByClientIdReportsWithActions
    intent: List dossier reports with actions (v0)
    question: Can I get reports with actions through the v0 back-channel path?
  phrasing_ops: 2
  slug: nedap-dossier-reportwithactions-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.RestrictiveMeasureCarePlanEntry API from Nedap — 6 operation(s) for dossier.restrictivemeasurecareplanentry.
  name: Nedap Dossier.Restrictive Measure Care Plan Entry API
  phrasing_intents:
  - id: dossier.RestrictiveMeasureCarePlanEntryAPI.create
    intent: Record a restrictive measure care plan entry
    question: How do I record a restrictive measure care plan entry for a client?
  - id: dossier.RestrictiveMeasureCarePlanEntryAPI.byId
    intent: Get a restrictive measure care plan entry
    question: What reasons and risks are recorded in a restrictive measure care plan entry?
  - id: dossier.RestrictiveMeasureCarePlanEntryAPI.update
    intent: Replace a restrictive measure care plan entry
    question: How do I replace a restrictive measure care plan entry with new reasons and risks?
  - id: dossier.RestrictiveMeasureCarePlanEntryAPI.delete
    intent: Delete a restrictive measure care plan entry
    question: How do I permanently delete a restrictive measure care plan entry?
  - id: dossier.RestrictiveMeasureCarePlanEntryAPI.patch
    intent: Patch a restrictive measure care plan entry
    question: Can I change just the risks narrative on a restrictive measure care plan entry?
  - id: dossier.RestrictiveMeasureCarePlanEntryAPI.byClientId
    intent: List a client's restrictive measure care plan entries
    question: Which restrictive measure care plan entries exist for a client?
  - id: postV0DossierBackChannelUnauthorizedCarePlanRestrictiveMeasures
    intent: Record restrictive measure care plan entries
    question: How do I record restrictive measure entries a client is receiving in their care plan?
  - id: getV0DossierBackChannelUnauthorizedCarePlanRestrictiveMeasuresById
    intent: Get a restrictive measure care plan entry
    question: What are the details of a restrictive measure care plan entry?
  phrasing_ops: 12
  slug: nedap-dossier-restrictivemeasurecareplanentry-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.RestrictiveMeasureRegistration API from Nedap — 6 operation(s) for dossier.restrictivemeasureregistration.
  name: Nedap Dossier.Restrictive Measure Registration API
  phrasing_intents:
  - id: dossier.RestrictiveMeasureRegistrationAPI.create
    intent: Register a restrictive measure in the care plan
    question: How do I record that a restrictive measure was applied to a client?
  - id: dossier.RestrictiveMeasureRegistrationAPI.update
    intent: Update a restrictive measure registration
    question: Can I change the end time of a restrictive measure registration?
  - id: dossier.RestrictiveMeasureRegistrationAPI.byClientId
    intent: List restrictive measure registrations for a client
    question: Which restrictive measures have been registered for a client?
  - id: postV0DossierBackChannelUnauthorizedCarePlanRestrictiveMeasureRegistrations
    intent: Register a restrictive measure (back-channel)
    question: How do I register a restrictive measure through the back-channel endpoint?
  - id: putV0DossierBackChannelUnauthorizedCarePlanRestrictiveMeasureRegistrationsById
    intent: Update a restrictive measure registration (back-channel)
    question: Can I edit a restrictive measure registration through the back-channel endpoint?
  - id: getV0DossierBackChannelUnauthorizedClientsByClientIdCarePlanRestrictiveMeasureRegistrations
    intent: List restrictive measure registrations (back-channel)
    question: Which restrictive measure registrations exist for a client in the back channel?
  phrasing_ops: 6
  slug: nedap-dossier-restrictivemeasureregistration-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The dossier.SystemNote API from Nedap — 4 operation(s) for dossier.systemnote.
  name: Nedap Dossier.System Note API
  phrasing_intents:
  - id: dossier.SystemNoteAPI.all
    intent: List system notes (legacy path)
    question: Can I pull all system notes from the legacy system notes endpoint?
  - id: dossier.SystemNoteAPI.create
    intent: Create a system note (legacy path)
    question: How do I add a system note through the legacy system notes endpoint?
  - id: dossier.SystemNoteAPI.byId
    intent: Get a system note (legacy path)
    question: Can I fetch one system note by id from the legacy system notes path?
  - id: dossier.SystemNoteAPI.update
    intent: Update a system note (legacy path)
    question: How do I edit an existing system note through the legacy system notes endpoint?
  - id: dossier.SystemNoteAPI.delete
    intent: Delete a system note (legacy path)
    question: Can I delete a system note through the legacy system notes endpoint?
  - id: getV0AdministrationDossierSystemNotes
    intent: List system notes (administration path)
    question: Can I list all system notes through the administration system notes endpoint?
  - id: postV0AdministrationDossierSystemNotes
    intent: Create a system note (administration path)
    question: How do I create a system note through the administration system notes endpoint?
  - id: getV0AdministrationDossierSystemNotesById
    intent: Get a system note (administration path)
    question: Can I fetch one system note by id through the administration system notes endpoint?
  phrasing_ops: 10
  slug: nedap-dossier-systemnote-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Employee API from Nedap — 28 operation(s) for employee.
  name: Nedap Employee API
  phrasing_intents:
  - id: EmployeeAPI.coordinatingPractitionerByClientFinanceTypeDate
    intent: Find a client's coordinating practitioner for a date
    question: Who is the coordinating practitioner for a client's GGZ or FZ care order on a given date?
  - id: EmployeeAPI.create
    intent: Create an employee record
    question: How do I add a new employee to the system?
  - id: EmployeeAPI.byId
    intent: Get an employee by ID
    question: How do I look up an employee's record by its object ID?
  - id: EmployeeAPI.update
    intent: Update an employee record
    question: How do I change an existing employee's phone number or email?
  - id: EmployeeAPI.bankAccount
    intent: Get an employee's bank account
    question: What bank account is assigned to an employee?
  - id: EmployeeAPI.byEmail
    intent: Find employees by email
    question: How do I find staff members by their work email address?
  - id: EmployeeAPI.byIdentificationNo
    intent: Find an employee by identification number
    question: How do I find an employee using their staff number?
  - id: EmployeeAPI.byUuid
    intent: Get an employee by UUID (legacy)
    question: Which legacy call returns a single employee by UUID?
  phrasing_ops: 30
  slug: nedap-employee-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The EmployeeAddress API from Nedap — 8 operation(s) for employeeaddress.
  name: Nedap Employee Address API
  phrasing_intents:
  - id: EmployeeAddressAPI.create
    intent: Create an employee address (legacy path)
    question: How do I add an employee's home address through the legacy employee address endpoint?
  - id: EmployeeAddressAPI.byId
    intent: Get an employee address (legacy path)
    question: Can I look up one employee address by id on the legacy path?
  - id: EmployeeAddressAPI.streamAll
    intent: Stream all employee addresses (legacy path)
    question: Is there a streaming endpoint that returns every employee address on the legacy path?
  - id: EmployeeAddressAPI.streamUpdates
    intent: Stream updated employee addresses (legacy path)
    question: Can I get only the employee addresses changed since a given date on the legacy path?
  - id: postV0AdministrationEmployeeAddresses
    intent: Create an employee address (v0 path)
    question: How do I add an employee's address using the v0 administration endpoint?
  - id: getV0AdministrationEmployeeAddressesById
    intent: Get an employee address (v0 path)
    question: Can I fetch one employee address by id on the v0 administration path?
  - id: getV0XstreamEmployeeAddressesData
    intent: Stream all employee addresses (v0 path)
    question: Is there a v0 stream endpoint that returns every employee address?
  - id: getV0XstreamEmployeeAddressesUpdates
    intent: Get employee address changes since a date
    question: Which employee addresses changed since a given date?
  phrasing_ops: 8
  slug: nedap-employeeaddress-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The EmployeePrivacySettings API from Nedap — 2 operation(s) for employeeprivacysettings.
  name: Nedap Employee Privacy Settings API
  phrasing_intents:
  - id: EmployeePrivacySettingsAPI.updateByEmployeeId
    intent: Update an employee's privacy settings (legacy path)
    question: How do I let an employee share their birth date with colleagues?
  - id: putV0AdministrationEmployeesByEmployeeIdPrivacySettings
    intent: Update an employee's privacy settings (v0 path)
    question: How do I control who sees an employee's private phone number?
  phrasing_ops: 2
  slug: nedap-employeeprivacysettings-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The EmployeeWorkflow API from Nedap — 4 operation(s) for employeeworkflow.
  name: Nedap Employee Workflow API
  phrasing_intents:
  - id: EmployeeWorkflowAPI.setTimesheetSubmitDate
    intent: Set when an employee's timesheet was submitted
    question: How do I record the date an employee submitted their timesheet?
  - id: EmployeeWorkflowAPI.setTimesheetSubmitDateAuthorized
    intent: Set an employee's timesheet submit date
    question: Can I approve an employee's timesheets by setting when they can be submitted?
  - id: putV0AdministrationEmployeeWorkflowsByEmployeeIdTimesheetSubmitDate
    intent: Authorize an employee's timesheet submit date
    question: How do I authorize my employee to submit their timesheets on a given date?
  - id: putV0AdministrationEmployeeWorkflowsByEmployeeIdTimesheetSubmitDateAuthorized
    intent: Set an authorized employee workflow timesheet date
    question: How do I set the authorized timesheet date for an employee workflow?
  phrasing_ops: 4
  slug: nedap-employeeworkflow-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The evs.EvsAbility API from Nedap — 2 operation(s) for evs.evsability.
  name: Nedap Evs.Evs Ability API
  phrasing_intents:
  - id: evs.EvsAbilityAPI.ableTo
    intent: Check whether an employee can perform an action
    question: Can a specific employee perform an action in Evs?
  - id: getV0AdministrationEvsabilitiesByAction
    intent: Check Evs abilities for an employee (v0)
    question: Can an employee perform an action through the v0 administration endpoint?
  phrasing_ops: 2
  slug: nedap-evs-evsability-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The evs.ResponseMessage API from Nedap — 2 operation(s) for evs.responsemessage.
  name: Nedap Evs.Response Message API
  phrasing_intents:
  - id: evs.ResponseMessageAPI.send
    intent: Send an EVS response to FVC
    question: How do I send an EVS response back to the FVC after an earlier message?
  - id: putV0AdministrationEvsResponseMessage
    intent: Send an EVS response via the v0 admin path
    question: Is there an administration endpoint for sending EVS responses to FVC?
  phrasing_ops: 2
  slug: nedap-evs-responsemessage-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The expense.Expense API from Nedap — 10 operation(s) for expense.expense.
  name: Nedap Expense.Expense API
  phrasing_intents:
  - id: expense.ExpenseAPI.create
    intent: Create an expense
    question: How do I record an employee's travel or meal expense?
  - id: expense.ExpenseAPI.byId
    intent: Get an expense
    question: What amount and type is a particular expense?
  - id: expense.ExpenseAPI.update
    intent: Update an expense
    question: Can I change the amount or date on an expense?
  - id: expense.ExpenseAPI.delete
    intent: Delete an expense
    question: How do I remove an expense?
  - id: expense.ExpenseAPI.searchByEmployeeId
    intent: List an employee's expenses
    question: Which expenses have been submitted by a given employee?
  - id: expense.ExpenseAPI.updatePositionForExpenseDistance
    intent: Update a route stop on an expense
    question: Can I correct the address of a stop on a mileage expense?
  - id: expense.ExpenseAPI.previewExpense
    intent: Preview an expense without saving it
    question: Can I see what an expense would look like before saving it?
  - id: postV0AdministrationExpenses
    intent: Create an expense (v0 admin)
    question: How do I create an expense through the v0 administration endpoint?
  phrasing_ops: 14
  slug: nedap-expense-expense-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The expense.ExpenseAddressModel API from Nedap — 4 operation(s) for expense.expenseaddressmodel.
  name: Nedap Expense.Expense Address Model API
  phrasing_intents:
  - id: expense.ExpenseAddressModelAPI.getExpenseAddresses
    intent: List an employee's expense addresses
    question: Which departure location is set for an employee's travel calculations?
  - id: expense.ExpenseAddressModelAPI.createOrUpdateExpenseAddress
    intent: Set an employee's departure location
    question: How do I set the address used for an employee's automated travel calculations?
  - id: expense.ExpenseAddressModelAPI.removeExpenseAddress
    intent: Remove an employee's expense address
    question: How do I remove a departure location from an employee?
  - id: getV0AdministrationAuthorizedEmployeesByEmployeeIdExpenseAddress
    intent: List an employee's expense addresses (admin)
    question: Which expense addresses are authorized for an employee?
  - id: putV0AdministrationAuthorizedEmployeesByEmployeeIdExpenseAddress
    intent: Set an employee's departure location (admin)
    question: How does an admin set an employee's departure location?
  - id: deleteV0AdministrationAuthorizedEmployeesByEmployeeIdExpenseAddressByExpenseAddressId
    intent: Remove an employee's expense address (admin)
    question: How does an admin remove an employee's expense address?
  phrasing_ops: 6
  slug: nedap-expense-expenseaddressmodel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The expense.ExpenseType API from Nedap — 4 operation(s) for expense.expensetype.
  name: Nedap Expense.Expense Type API
  phrasing_intents:
  - id: expense.ExpenseTypeAPI.all
    intent: List expense types
    question: What expense types are available for expense claims?
  - id: expense.ExpenseTypeAPI.byId
    intent: Get an expense type
    question: How do I look up one expense type by id?
  - id: getV0AdministrationExpenseTypes
    intent: List expense types (v0)
    question: Which expense types exist in the v0 administration endpoint?
  - id: getV0AdministrationExpenseTypesById
    intent: Get an expense type by id
    question: How do I fetch the details of one expense type from its id in Nedap?
  phrasing_ops: 4
  slug: nedap-expense-expensetype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ExpertiseGroup API from Nedap — 10 operation(s) for expertisegroup.
  name: Nedap Expertise Group API
  phrasing_intents:
  - id: ExpertiseGroupAPI.all
    intent: List expertise groups (legacy path)
    question: Which expertise groups exist in the older v1 path?
  - id: ExpertiseGroupAPI.byId
    intent: Get one expertise group (legacy path)
    question: How do I fetch a single expertise group by id on the legacy v1 path?
  - id: ExpertiseGroupAPI.multiple
    intent: Get several expertise groups (legacy path)
    question: Can I fetch multiple expertise groups by id on the legacy v1 path?
  - id: ExpertiseGroupAPI.streamAll
    intent: Stream all expertise groups (legacy path)
    question: Is there a streaming endpoint for all expertise groups on the legacy v1 path?
  - id: ExpertiseGroupAPI.streamUpdates
    intent: Stream updated expertise groups since a date
    question: How do I get ExpertiseGroup models that changed since a certain date?
  - id: getV0AdministrationExpertiseGroups
    intent: List expertise groups (v0 administration)
    question: Which expertise groups are available through the v0 administration endpoint?
  - id: getV0AdministrationExpertiseGroupsById
    intent: Get one expertise group (v0 administration)
    question: How do I fetch a single expertise group by id through the v0 administration endpoint?
  - id: getV0AdministrationExpertiseGroupsMultiple
    intent: Get several expertise groups (v0 administration)
    question: Can I fetch multiple expertise groups by id through the v0 administration endpoint?
  phrasing_ops: 10
  slug: nedap-expertisegroup-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ExpertiseProfile API from Nedap — 12 operation(s) for expertiseprofile.
  name: Nedap Expertise Profile API
  phrasing_intents:
  - id: ExpertiseProfileAPI.byEmployeeId
    intent: List an employee's expertise profiles
    question: What expertise profiles does a particular employee hold?
  - id: ExpertiseProfileAPI.all
    intent: List all expertise profiles
    question: Which expertise profiles exist across the organization?
  - id: ExpertiseProfileAPI.byId
    intent: Get one expertise profile
    question: What does a single expertise profile contain?
  - id: ExpertiseProfileAPI.multiple
    intent: Get several expertise profiles by id
    question: Can I fetch multiple expertise profiles at once by their ids?
  - id: ExpertiseProfileAPI.streamAll
    intent: Stream all expertise profiles
    question: Can I stream every expertise profile as it comes in?
  - id: ExpertiseProfileAPI.streamUpdates
    intent: Stream expertise profile updates
    question: Which expertise profiles have changed since a given date?
  - id: getV0AdministrationEmployeesByEmployeeIdExpertiseProfiles
    intent: List an employee's expertise profiles (v0)
    question: What expertise profiles does an employee hold in the v0 administration API?
  - id: getV0AdministrationExpertiseProfiles
    intent: List all expertise profiles (v0)
    question: Which expertise profiles exist in the v0 administration API?
  phrasing_ops: 12
  slug: nedap-expertiseprofile-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ExpertiseProfileAssignment API from Nedap — 14 operation(s) for expertiseprofileassignment.
  name: Nedap Expertise Profile Assignment API
  phrasing_intents:
  - id: ExpertiseProfileAssignmentAPI.byEmployeeIdAndDateRange
    intent: List expertise profile assignments for an employee
    question: Which expertise profiles have been assigned to an employee over a date range?
  - id: ExpertiseProfileAssignmentAPI.assignExpertiseProfileToEmployee
    intent: Assign an expertise profile to an employee
    question: How do I give an employee a new expertise profile?
  - id: ExpertiseProfileAssignmentAPI.byId
    intent: Get an expertise profile assignment
    question: What expertise profile is assigned to a given assignment id?
  - id: ExpertiseProfileAssignmentAPI.updateById
    intent: Update an expertise profile assignment
    question: Can I change the expertise profile on an existing assignment?
  - id: ExpertiseProfileAssignmentAPI.deleteById
    intent: Delete an expertise profile assignment
    question: How do I remove an expertise profile assignment?
  - id: ExpertiseProfileAssignmentAPI.byEmployeeIds
    intent: List expertise profile assignments for several employees
    question: Which expertise profiles are assigned to a list of employees?
  - id: ExpertiseProfileAssignmentAPI.multiple
    intent: Get several expertise profile assignments by id
    question: Can I fetch a batch of expertise profile assignments by id?
  - id: ExpertiseProfileAssignmentAPI.streamAll
    intent: Stream all expertise profile assignments
    question: Can I stream every expertise profile assignment?
  phrasing_ops: 18
  slug: nedap-expertiseprofileassignment-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The export.ExportPresenceLog API from Nedap — 6 operation(s) for export.exportpresencelog.
  name: Nedap Export.Export Presence Log API
  phrasing_intents:
  - id: export.ExportPresenceLogAPI.collect
    intent: Export presence logs for an employee
    question: How do I export presence logs for one employee?
  - id: export.ExportPresenceLogAPI.resultByUuid
    intent: Get a presence log export result
    question: Has my presence log export finished?
  - id: export.ExportPresenceLogAPI.statusByUuid
    intent: Check a presence log export status
    question: Is my presence log export still running?
  - id: getV0AdministrationExportExportPresenceLogsCollect
    intent: Export presence logs (v0 admin)
    question: Can the v0 admin endpoint export presence logs for an employee?
  - id: getV0AdministrationExportExportPresenceLogsResultByUuid
    intent: Get a v0 admin presence log export result
    question: Where are the v0 admin presence log export results?
  - id: getV0AdministrationExportExportPresenceLogsStatusByUuid
    intent: Check a v0 admin presence log export status
    question: Is the v0 admin presence log export complete?
  phrasing_ops: 6
  slug: nedap-export-exportpresencelog-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.CareOrder API from Nedap — 14 operation(s) for finance.careorder.
  name: Nedap Finance.Care Order API
  phrasing_intents:
  - id: finance.CareOrderAPI.create
    intent: Create a care order
    question: How do I create a care order for a client?
  - id: finance.CareOrderAPI.byId
    intent: Get a care order
    question: What are the details of one care order?
  - id: finance.CareOrderAPI.update
    intent: Update a care order
    question: How do I change the end date of an existing care order?
  - id: finance.CareOrderAPI.delete
    intent: Delete a care order
    question: How do I delete a care order?
  - id: finance.CareOrderAPI.byClientAndFinanceType
    intent: List care orders for a client and finance type
    question: Which care orders belong to a client and a specific finance type?
  - id: finance.CareOrderAPI.byClient
    intent: List care orders for a client
    question: What care orders exist for a particular client?
  - id: finance.CareOrderAPI.byIdentificationNo
    intent: Find a care order by its identification number
    question: How do I find a care order by its identification number?
  - id: finance.CareOrderAPI.streamAll
    intent: Stream all care orders
    question: Can I get every care order in one stream?
  phrasing_ops: 18
  slug: nedap-finance-careorder-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.CareOrderProduct API from Nedap — 10 operation(s) for finance.careorderproduct.
  name: Nedap Finance.Care Order Product API
  phrasing_intents:
  - id: finance.CareOrderProductAPI.create
    intent: Create a care order product
    question: How do I add a product to a care order?
  - id: finance.CareOrderProductAPI.byId
    intent: Get a care order product
    question: What product is on a given care order?
  - id: finance.CareOrderProductAPI.update
    intent: Update a care order product
    question: Can I change the quantity or end date of a care order product?
  - id: finance.CareOrderProductAPI.delete
    intent: Delete a care order product
    question: How do I remove a product from a care order?
  - id: finance.CareOrderProductAPI.byCareOrderId
    intent: List care order products for a care order
    question: Which products are on a care order?
  - id: finance.CareOrderProductAPI.streamAll
    intent: Stream all care order products
    question: Can I stream every care order product?
  - id: finance.CareOrderProductAPI.streamUpdates
    intent: Stream updated CareOrderProduct models
    question: How do I sync care order product models updated since a given date?
  - id: postV0AdministrationFinanceCareOrderProducts
    intent: Create a care order product (v0 admin)
    question: How do I create a care order product through the v0 admin API?
  phrasing_ops: 14
  slug: nedap-finance-careorderproduct-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.ClientFinancedProduct API from Nedap — 4 operation(s) for finance.clientfinancedproduct.
  name: Nedap Finance.Client Financed Product API
  phrasing_intents:
  - id: finance.ClientFinancedProductAPI.byLocationAndFinanceTypeInPeriod
    intent: List financeable products for one finance type
    question: Which products can a client finance at a location for one finance type?
  - id: finance.ClientFinancedProductAPI.byLocationAndFinanceTypesInPeriod
    intent: List financeable products for a location
    question: Which clients on a location can finance a product type?
  - id: getV0AdministrationFinanceClientFinancedProductsByLocationAndFinanceTypeInPeriod
    intent: 'Admin: List one finance type for a location'
    question: What products can clients finance at a location for a single finance type?
  - id: getV0AdministrationFinanceClientFinancedProductsByLocationAndFinanceTypesInPeriod
    intent: List financeable products across multiple finance types
    question: Can I see financeable products for several finance types at once for one location?
  phrasing_ops: 4
  slug: nedap-finance-clientfinancedproduct-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.DebtorGroup API from Nedap — 6 operation(s) for finance.debtorgroup.
  name: Nedap Finance.Debtor Group API
  phrasing_intents:
  - id: finance.DebtorGroupAPI.all
    intent: List debtor groups (legacy path)
    question: Which debtor groups exist on the legacy finance path?
  - id: finance.DebtorGroupAPI.byId
    intent: Get a debtor group (legacy path)
    question: How do I look up a debtor group by id on the legacy path?
  - id: finance.DebtorGroupAPI.byDebtorId
    intent: Find debtor groups a debtor belongs to (legacy path)
    question: Which debtor groups does a given debtor belong to on the legacy path?
  - id: getV0FinanceDebtorGroups
    intent: List debtor groups (v0 path)
    question: What debtor groups are available on the v0 finance path?
  - id: getV0FinanceDebtorGroupsById
    intent: Get a debtor group (v0 path)
    question: How do I retrieve a debtor group by id on the v0 path?
  - id: getV0FinanceDebtorGroupsByDebtorIdByDebtorId
    intent: Find debtor groups a debtor belongs to (v0 path)
    question: Which debtor groups does a given debtor belong to on the v0 path?
  phrasing_ops: 6
  slug: nedap-finance-debtorgroup-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.DeclarationRule API from Nedap — 10 operation(s) for finance.declarationrule.
  name: Nedap Finance.Declaration Rule API
  phrasing_intents:
  - id: finance.DeclarationRuleAPI.create
    intent: Create a declaration rule for a client
    question: How do I set up a new declaration rule for a client?
  - id: finance.DeclarationRuleAPI.byId
    intent: Get a declaration rule
    question: What tariff and priority does a given declaration rule have?
  - id: finance.DeclarationRuleAPI.update
    intent: Update a declaration rule
    question: How do I change the tariff on an existing declaration rule?
  - id: finance.DeclarationRuleAPI.delete
    intent: Delete a declaration rule
    question: How do I delete a declaration rule?
  - id: finance.DeclarationRuleAPI.byClient
    intent: List declaration rules for a client
    question: Which declaration rules apply to a particular client?
  - id: finance.DeclarationRuleAPI.isVerifiedInPeriod
    intent: Check whether a client's declaration rules are verified
    question: Were a client's declaration rules verified for a date range?
  - id: finance.DeclarationRuleAPI.verifiedUntil
    intent: Get when a client's declaration rules were last verified
    question: When were a client's declaration rules last verified?
  - id: postV0AdministrationFinanceDeclarationRules
    intent: Create a declaration rule (v0 admin)
    question: How do I create a declaration rule through the v0 administration endpoint?
  phrasing_ops: 14
  slug: nedap-finance-declarationrule-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.ExportProfile API from Nedap — 4 operation(s) for finance.exportprofile.
  name: Nedap Finance.Export Profile API
  phrasing_intents:
  - id: finance.ExportProfileAPI.streamAll
    intent: Stream all export profiles
    question: How do I stream every export profile from the finance export profiles endpoint?
  - id: finance.ExportProfileAPI.streamUpdates
    intent: Stream export profile updates since a date
    question: How do I stream only the export profiles that changed since a given date?
  - id: getV0XstreamExportProfilesData
    intent: Stream all export profiles (v0)
    question: How do I stream every export profile using the v0 xstream endpoint?
  - id: getV0XstreamExportProfilesUpdates
    intent: List export profiles changed since a date
    question: Which financial export profiles have been updated since a given date?
  phrasing_ops: 4
  slug: nedap-finance-exportprofile-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.FinanceLog API from Nedap — 4 operation(s) for finance.financelog.
  name: Nedap Finance.Finance Log API
  phrasing_intents:
  - id: finance.FinanceLogAPI.streamAll
    intent: Stream all finance logs
    question: Can I stream every finance log record in real time?
  - id: finance.FinanceLogAPI.streamUpdates
    intent: Stream finance logs updated since a date
    question: How do I get only finance log entries changed since a certain date?
  - id: getV0XstreamFinanceLogsData
    intent: Stream all finance logs (v0)
    question: Is there an older v0 endpoint that streams every finance log?
  - id: getV0XstreamFinanceLogsUpdates
    intent: Stream finance logs updated since a date (v0)
    question: Can the v0 xstream feed return only finance logs changed since a date?
  phrasing_ops: 4
  slug: nedap-finance-financelog-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.FinanceType API from Nedap — 6 operation(s) for finance.financetype.
  name: Nedap Finance.Finance Type API
  phrasing_intents:
  - id: finance.FinanceTypeAPI.byId
    intent: Get a finance type by id
    question: What is the description of a finance type with a given id?
  - id: finance.FinanceTypeAPI.streamAll
    intent: Stream all finance types
    question: How do I get every finance type in one stream?
  - id: finance.FinanceTypeAPI.streamUpdates
    intent: Stream finance type updates since a date
    question: Which finance types were changed since a certain date?
  - id: getV0AdministrationFinanceFinanceTypesById
    intent: Get a finance type by id (v0)
    question: Can I fetch a finance type by id using the v0 administration endpoint?
  - id: getV0XstreamFinanceTypesData
    intent: Stream all finance types (v0)
    question: How do I stream every finance type through the v0 xstream endpoint?
  - id: getV0XstreamFinanceTypesUpdates
    intent: Stream finance type updates since a date (v0)
    question: Which finance types changed since a date, using the v0 xstream path?
  phrasing_ops: 6
  slug: nedap-finance-financetype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.ForensicCareOrder API from Nedap — 4 operation(s) for finance.forensiccareorder.
  name: Nedap Finance.Forensic Care Order API
  phrasing_intents:
  - id: finance.ForensicCareOrderAPI.create
    intent: Create a forensic care order
    question: How do I create a forensic care order for a client?
  - id: finance.ForensicCareOrderAPI.byId
    intent: Get a forensic care order
    question: What placement decision and start date does a forensic care order have?
  - id: finance.ForensicCareOrderAPI.update
    intent: Update a forensic care order
    question: Can I change the end date on an existing forensic care order?
  - id: finance.ForensicCareOrderAPI.delete
    intent: Delete a forensic care order
    question: Can I delete a forensic care order?
  - id: postV0AdministrationFinanceForensicCareOrders
    intent: Create a forensic care order
    question: How do I link a client's forensic care order to a placement decision?
  - id: getV0AdministrationFinanceForensicCareOrdersById
    intent: Get a forensic care order (v0)
    question: What does the v0 endpoint return for one forensic care order?
  - id: putV0AdministrationFinanceForensicCareOrdersById
    intent: Update a forensic care order
    question: Can I extend or shorten the end date of an existing forensic care order?
  - id: deleteV0AdministrationFinanceForensicCareOrdersById
    intent: Delete a forensic care order via v0
    question: Can I permanently delete a forensic care order through the v0 administration endpoint?
  phrasing_ops: 8
  slug: nedap-finance-forensiccareorder-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.GroupActivitySuggestionModel API from Nedap — 4 operation(s) for finance.groupactivitysuggestionmodel.
  name: Nedap Finance.Group Activity Suggestion Model API
  phrasing_intents:
  - id: finance.GroupActivitySuggestionModelAPI.getAllGroupActivities
    intent: List group activity suggestions
    question: Which group activities are suggested for clients?
  - id: finance.GroupActivitySuggestionModelAPI.activityByClientAndGroupActivity
    intent: Get group activity suggestions for clients on a date
    question: What group activity suggestions exist for certain clients on a given date?
  - id: getV0AdministrationFinanceActivitySuggestions
    intent: List group activity suggestions (v0)
    question: Can I get all group activity suggestions through the v0 admin endpoint?
  - id: getV0AdministrationFinanceActivitySuggestionsByGroupActivityObjectId
    intent: Get suggested finance activities for a group
    question: Can I get the finance activity suggestions for a group activity on a specific date?
  phrasing_ops: 4
  slug: nedap-finance-groupactivitysuggestionmodel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.Invoice API from Nedap — 4 operation(s) for finance.invoice.
  name: Nedap Finance.Invoice API
  phrasing_intents:
  - id: finance.InvoiceAPI.streamAll
    intent: Stream all invoices
    question: Can I stream every invoice in the finance system at once?
  - id: finance.InvoiceAPI.streamUpdates
    intent: Stream invoices changed since a date
    question: How do I get only the invoices that changed since a certain date?
  - id: getV0XstreamInvoicesData
    intent: Stream all invoices (v0)
    question: Is there an older v0 endpoint that streams every invoice?
  - id: getV0XstreamInvoicesUpdates
    intent: Stream invoices changed since a date (v0)
    question: Can I stream only changed invoices from the v0 xstream path?
  phrasing_ops: 4
  slug: nedap-finance-invoice-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.InvoiceProviderGroup API from Nedap — 2 operation(s) for finance.invoiceprovidergroup.
  name: Nedap Finance.Invoice Provider Group API
  phrasing_intents:
  - id: finance.InvoiceProviderGroupAPI.all
    intent: List invoice provider groups (v1)
    question: Which invoice provider groups are available through the v1 finance API?
  - id: getV0AdministrationFinanceInvoiceProviderGroups
    intent: List invoice provider groups (v0)
    question: Which invoice provider groups exist in the v0 administration finance API?
  phrasing_ops: 2
  slug: nedap-finance-invoiceprovidergroup-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.InvoiceRow API from Nedap — 4 operation(s) for finance.invoicerow.
  name: Nedap Finance.Invoice Row API
  phrasing_intents:
  - id: finance.InvoiceRowAPI.streamAll
    intent: Stream all invoice rows
    question: Can I stream every invoice row in the finance system?
  - id: finance.InvoiceRowAPI.streamUpdates
    intent: Stream invoice rows changed since a date
    question: Can I get only the invoice rows that changed since a certain date?
  - id: getV0XstreamInvoiceRowsData
    intent: Stream all invoice rows (v0)
    question: Is there an older v0 endpoint that streams every invoice row?
  - id: getV0XstreamInvoiceRowsUpdates
    intent: Stream invoice rows changed since a date (v0)
    question: Can I get v0 invoice row updates since a timestamp?
  phrasing_ops: 4
  slug: nedap-finance-invoicerow-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.InvoiceRowFinanceLog API from Nedap — 2 operation(s) for finance.invoicerowfinancelog.
  name: Nedap Finance.Invoice Row Finance Log API
  phrasing_intents:
  - id: finance.InvoiceRowFinanceLogAPI.streamUpdates
    intent: Stream invoice row finance log updates
    question: Can I get finance log entries for invoice rows changed since a date?
  - id: getV0XstreamInvoiceRowFinanceLogsUpdates
    intent: Stream invoice row finance log updates (v0)
    question: Is there an older v0 stream of invoice row finance log changes?
  phrasing_ops: 2
  slug: nedap-finance-invoicerowfinancelog-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.ParallelCareOrder API from Nedap — 2 operation(s) for finance.parallelcareorder.
  name: Nedap Finance.Parallel Care Order API
  phrasing_intents:
  - id: finance.ParallelCareOrderAPI.byEmployeeAndClientAtDate
    intent: Get parallel care orders for an employee
    question: How do I get parallel care orders for an employee on a given date?
  - id: getV0AdministrationFinanceParallelCareOrdersByEmployeeAndClientAtDateByEmployeeObjectId
    intent: Get parallel care orders (v0 admin)
    question: Can an administrator fetch parallel care orders for an employee?
  phrasing_ops: 2
  slug: nedap-finance-parallelcareorder-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.Product API from Nedap — 8 operation(s) for finance.product.
  name: Nedap Finance.Product API
  phrasing_intents:
  - id: finance.ProductAPI.byFinanceTypeId
    intent: List finance products of a finance type
    question: Which financial products belong to a given finance type?
  - id: finance.ProductAPI.byId
    intent: Get a finance product
    question: How do I look up one financial product by id?
  - id: finance.ProductAPI.streamAll
    intent: Stream all finance products
    question: Can I stream every financial product at once?
  - id: finance.ProductAPI.streamUpdates
    intent: Stream finance product updates since a date
    question: How do I get finance products changed since a certain date?
  - id: getV0AdministrationFinanceFinanceTypesByFinanceTypeIdProducts
    intent: List finance products (v0 admin)
    question: Using the v0 admin API, which products belong to a finance type?
  - id: getV0AdministrationFinanceProductsById
    intent: Get a finance product (v0 admin)
    question: Using the v0 admin API, how do I fetch one finance product?
  - id: getV0XstreamProductsData
    intent: Stream all finance products (v0 xstream)
    question: Using the v0 xstream path, can I stream every finance product?
  - id: getV0XstreamProductsUpdates
    intent: Stream finance product updates (v0 xstream)
    question: Using the v0 xstream path, how do I stream finance products changed since a date?
  phrasing_ops: 8
  slug: nedap-finance-product-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.Restitution API from Nedap — 4 operation(s) for finance.restitution.
  name: Nedap Finance.Restitution API
  phrasing_intents:
  - id: finance.RestitutionAPI.streamAll
    intent: Stream all restitution models
    question: Can I stream every restitution model in the finance system?
  - id: finance.RestitutionAPI.streamUpdates
    intent: Stream restitutions updated since a date
    question: How do I get only the restitution models changed since a certain date?
  - id: getV0XstreamRestitutionsData
    intent: Stream all restitutions (v0)
    question: Is there an older v0 endpoint that streams every restitution?
  - id: getV0XstreamRestitutionsUpdates
    intent: Stream updated restitutions (v0)
    question: Can the v0 x-stream feed return only restitutions changed since a date?
  phrasing_ops: 4
  slug: nedap-finance-restitution-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The finance.VecozoInvoiceRelation API from Nedap — 4 operation(s) for finance.vecozoinvoicerelation.
  name: Nedap Finance.Vecozo Invoice Relation API
  phrasing_intents:
  - id: finance.VecozoInvoiceRelationAPI.streamAll
    intent: Stream all Vecozo invoice relations
    question: Can I stream every Vecozo invoice relation in the finance system?
  - id: finance.VecozoInvoiceRelationAPI.streamUpdates
    intent: Stream Vecozo invoice relations updated since a date
    question: How do I get only the Vecozo invoice relations that changed since a certain date?
  - id: getV0XstreamVecozoInvoiceRelationsData
    intent: Stream Vecozo invoice relations (v0)
    question: Is there an older v0 endpoint that streams all Vecozo invoice relations?
  - id: getV0XstreamVecozoInvoiceRelationsUpdates
    intent: Stream Vecozo invoice relations updated since a date (v0)
    question: Can I get only the Vecozo relation records that changed since a date on the v0 path?
  phrasing_ops: 4
  slug: nedap-finance-vecozoinvoicerelation-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The FreeFieldAssignment API from Nedap — 4 operation(s) for freefieldassignment.
  name: Nedap Free Field Assignment API
  phrasing_intents:
  - id: FreeFieldAssignmentAPI.streamAll
    intent: Stream all free field assignments
    question: Can I stream every free field assignment in the new x-stream connect endpoint?
  - id: FreeFieldAssignmentAPI.streamUpdates
    intent: Stream free field assignment updates since a date
    question: How do I get only the free field assignments changed since a certain date?
  - id: getV0XstreamFreeFieldAssignmentsData
    intent: Stream all free field assignments (v0)
    question: Is there a v0 endpoint that returns every free field assignment?
  - id: getV0XstreamFreeFieldAssignmentsUpdates
    intent: Stream free field assignment updates since a date (v0)
    question: Can I get free field assignment changes since a date on the v0 x-stream endpoint?
  phrasing_ops: 4
  slug: nedap-freefieldassignment-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The FreeFieldCategory API from Nedap — 2 operation(s) for freefieldcategory.
  name: Nedap Free Field Category API
  phrasing_intents:
  - id: FreeFieldCategoryAPI.streamAll
    intent: Stream all free field categories
    question: Can I stream every free field category in one connection?
  - id: getV0XstreamFreeFieldCategoriesData
    intent: Stream free field categories over v0
    question: Can I stream free field categories using the v0 xstream endpoint?
  phrasing_ops: 2
  slug: nedap-freefieldcategory-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The FreeFieldDefinition API from Nedap — 2 operation(s) for freefielddefinition.
  name: Nedap Free Field Definition API
  phrasing_intents:
  - id: FreeFieldDefinitionAPI.streamAll
    intent: Stream all free field definitions
    question: Can I stream every free field definition in one connection?
  - id: getV0XstreamFreeFieldDefinitionsData
    intent: Stream free field definitions via v0
    question: Can I get the v0 stream of free field definitions?
  phrasing_ops: 2
  slug: nedap-freefielddefinition-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The fvc.FvcMessage API from Nedap — 2 operation(s) for fvc.fvcmessage.
  name: Nedap Fvc.Fvc Message API
  phrasing_intents:
  - id: fvc.FvcMessageAPI.send
    intent: Send a message to FVC via the t path
    question: How do I send a message to FVC through the t/fvc/message endpoint?
  - id: postV0FarmedVisieMessage
    intent: Send a message to FVC via the v0 path
    question: How do I send a message to FVC through the v0/farmed_visie/message endpoint?
  phrasing_ops: 2
  slug: nedap-fvc-fvcmessage-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The groepsplanning.Group API from Nedap — 2 operation(s) for groepsplanning.group.
  name: Nedap Groepsplanning.Group API
  phrasing_intents:
  - id: groepsplanning.GroupAPI.streamAll
    intent: Stream all group models from groepsplanning
    question: Can I stream every group model from groepsplanning in real time?
  - id: getV0XstreamGroepsplanningGroupsData
    intent: Stream group models from the v0 endpoint
    question: Can I get all group models from the v0 xstream endpoint?
  phrasing_ops: 2
  slug: nedap-groepsplanning-group-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The groupcare.Group API from Nedap — 6 operation(s) for groupcare.group.
  name: Nedap Groupcare.Group API
  phrasing_intents:
  - id: groupcare.GroupAPI.all
    intent: List active Groupcare groups
    question: Which groups are active today in Groupcare?
  - id: groupcare.GroupAPI.create
    intent: Create a Groupcare group
    question: How do I create a new group in Groupcare?
  - id: groupcare.GroupAPI.byId
    intent: Get a Groupcare group
    question: What are the details of one Groupcare group?
  - id: groupcare.GroupAPI.update
    intent: Update a Groupcare group
    question: How do I change the hours or capacity of an existing group?
  - id: groupcare.GroupAPI.streamAll
    intent: Stream Groupcare groups
    question: Can I stream Groupcare groups in real time?
  - id: getV0GroupcareGroups
    intent: List active groups (v0)
    question: Which groups are active today on the v0 API?
  - id: postV0GroupcareGroups
    intent: Create a group (v0)
    question: How do I create a group with the v0 endpoint?
  - id: getV0GroupcareGroupsById
    intent: Get a group (v0)
    question: What are the details of a group on the v0 API?
  phrasing_ops: 10
  slug: nedap-groupcare-group-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The groupcare.Occurrence API from Nedap — 2 operation(s) for groupcare.occurrence.
  name: Nedap Groupcare.Occurrence API
  phrasing_intents:
  - id: groupcare.OccurrenceAPI.byClientId
    intent: List groupcare occurrences (legacy path)
    question: How do I get the groupcare agenda occurrences for a client on the legacy path?
  - id: getV0GroupcareClientsByClientIdOccurrences
    intent: List groupcare occurrences (v0 path)
    question: What does the v0 endpoint return for a client's groupcare occurrences?
  phrasing_ops: 2
  slug: nedap-groupcare-occurrence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The harmony.ZorgdomeinFhirConnector API from Nedap — 2 operation(s) for harmony.zorgdomeinfhirconnector.
  name: Nedap Harmony.Zorgdomein Fhir Connector API
  phrasing_intents:
  - id: harmony.ZorgdomeinFhirConnectorAPI.create
    intent: Send a zorgdomein FHIR bundle
    question: How do I push a zorgdomein FHIR bundle to the connector?
  - id: postV0KetenverkeerFhirR3BundleWrapper
    intent: Send a ketenverkeer FHIR bundle
    question: How do I send a ketenverkeer FHIR bundle to the connector?
  phrasing_ops: 2
  slug: nedap-harmony-zorgdomeinfhirconnector-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The herald.AnnouncementCount API from Nedap — 2 operation(s) for herald.announcementcount.
  name: Nedap Herald.Announcement Count API
  phrasing_intents:
  - id: herald.AnnouncementCountAPI.byUserId
    intent: Count announcements for a user
    question: How many Herald announcements has a user received?
  - id: getV0AnnouncementsAnnouncementCount
    intent: Count announcements via the v0 endpoint
    question: What does the older v0 announcements endpoint return for a user?
  phrasing_ops: 2
  slug: nedap-herald-announcementcount-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The hermes.CareProviderSettings API from Nedap — 2 operation(s) for hermes.careprovidersettings.
  name: Nedap Hermes.Care Provider Settings API
  phrasing_intents:
  - id: hermes.CareProviderSettingsAPI.get
    intent: Get the care provider settings
    question: What settings does the care provider use for its care plans?
  - id: getV0NotificationCareProviderSettings
    intent: Get the v0 notification care provider settings
    question: Where are the v0 notification care provider settings?
  phrasing_ops: 2
  slug: nedap-hermes-careprovidersettings-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The hermes.ContactMethod API from Nedap — 4 operation(s) for hermes.contactmethod.
  name: Nedap Hermes.Contact Method API
  phrasing_intents:
  - id: hermes.ContactMethodAPI.byClientId
    intent: Get a client's Hermes contact method
    question: What Hermes contact method is set for a client?
  - id: hermes.ContactMethodAPI.setPrimaryType
    intent: Set a client's primary contact method type
    question: How do I make email the primary contact method for a client?
  - id: getV0NotificationClientsByClientIdContactMethod
    intent: Get a client's notification contact method
    question: What contact method does the notification service use for a client?
  - id: postV0NotificationClientsByClientIdContactMethodsSetPrimaryType
    intent: Set a client's primary contact method type
    question: How can I switch a client's primary contact to SMS or Email through the notification service?
  phrasing_ops: 4
  slug: nedap-hermes-contactmethod-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The hermes.Notification API from Nedap — 8 operation(s) for hermes.notification.
  name: Nedap Hermes.Notification API
  phrasing_intents:
  - id: hermes.NotificationAPI.byEmployeeId
    intent: List an employee's Hermes notifications
    question: What Hermes notifications has a particular employee received?
  - id: hermes.NotificationAPI.create
    intent: Send a Hermes notification to an employee
    question: How do I send a push notification to an employee through Hermes?
  - id: hermes.NotificationAPI.byId
    intent: Get a Hermes notification by id
    question: How do I fetch one Hermes notification by its id?
  - id: hermes.NotificationAPI.byUuid
    intent: Get a Hermes notification by uuid
    question: Can I look up a Hermes notification by its uuid?
  - id: getV0NotificationEmployeesByEmployeeIdNotifications
    intent: List an employee's legacy Hermes notifications
    question: What legacy Hermes notifications has an employee received?
  - id: postV0NotificationNotifications
    intent: Send a notification to an employee or user
    question: What's the way to push a new message to an employee's notification inbox in Hermes?
  - id: getV0NotificationNotificationsById
    intent: Get a notification by ID
    question: What is inside a notification whose ID I have?
  - id: getV0NotificationNotificationsByUuidByUuid
    intent: Retrieve a notification by its UUID
    question: Where can I retrieve a notification when all I have is its universally unique identifier?
  phrasing_ops: 8
  slug: nedap-hermes-notification-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The HourTypeCategory API from Nedap — 6 operation(s) for hourtypecategory.
  name: Nedap Hour Type Category API
  phrasing_intents:
  - id: HourTypeCategoryAPI.all
    intent: List time type categories (legacy path)
    question: Which time type categories are available on the legacy time type category path?
  - id: HourTypeCategoryAPI.byId
    intent: Get a time type category by id (legacy path)
    question: How do I look up a time type category by id on the legacy path?
  - id: HourTypeCategoryAPI.byName
    intent: Look up an hour type category by name (v1)
    question: What does the v1 hour type category named holidays return?
  - id: getV0AdministrationHourTypeCategories
    intent: List time type categories (v0 admin path)
    question: Which time type categories are available on the v0 administration path?
  - id: getV0AdministrationHourTypeCategoriesById
    intent: Get a time type category by id (v0 admin path)
    question: How do I look up a time type category by id on the v0 admin path?
  - id: getV0AdministrationHourTypeCategoriesByNameByName
    intent: Look up an hour type category by name (v0)
    question: Which v0 hour type category matches a given name?
  phrasing_ops: 6
  slug: nedap-hourtypecategory-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The HourTypeProductAssignment API from Nedap — 6 operation(s) for hourtypeproductassignment.
  name: Nedap Hour Type Product Assignment API
  phrasing_intents:
  - id: HourTypeProductAssignmentAPI.all
    intent: List all hour type to product assignments
    question: Which products are assigned to each hour type?
  - id: HourTypeProductAssignmentAPI.byId
    intent: Get one hour type product assignment
    question: How do I look up a single hour type product assignment by id?
  - id: HourTypeProductAssignmentAPI.byHourTypeId
    intent: List product assignments for an hour type
    question: Which products are assigned to a given hour type?
  - id: getV0AdministrationHourTypeProductAssignments
    intent: List all hour type product assignments (v0)
    question: Can I fetch every hour type product assignment through the v0 admin endpoint?
  - id: getV0AdministrationHourTypeProductAssignmentsById
    intent: Get one hour type product assignment (v0)
    question: How do I fetch a single hour type product assignment through the v0 admin endpoint?
  - id: getV0AdministrationHourTypesByIdProductAssignments
    intent: List product assignments for an hour type (v0)
    question: Which products are assigned to a given hour type through the v0 admin endpoint?
  phrasing_ops: 6
  slug: nedap-hourtypeproductassignment-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Insurance API from Nedap — 10 operation(s) for insurance.
  name: Nedap Insurance API
  phrasing_intents:
  - id: InsuranceAPI.byClientId
    intent: List a client's insurances
    question: Which insurance policies are on a client's file?
  - id: InsuranceAPI.create
    intent: Create an insurance policy
    question: How do I add a new insurance policy for a client?
  - id: InsuranceAPI.byId
    intent: Get an insurance policy
    question: What are the details of one insurance policy?
  - id: InsuranceAPI.streamAll
    intent: Stream all insurances
    question: Can I get every insurance policy in one stream?
  - id: InsuranceAPI.streamUpdates
    intent: Stream insurance changes since a date
    question: How do I get insurance policies changed since a given date?
  - id: getV0AdministrationClientsByClientIdInsurances
    intent: List a client's insurances (v0)
    question: Which insurance policies are on a client's file, v0 endpoint?
  - id: postV0AdministrationInsurances
    intent: Create a client's insurance
    question: How do I create a new insurance policy for a client?
  - id: getV0AdministrationInsurancesById
    intent: Retrieve an insurance
    question: Can I look up one insurance record by its id?
  phrasing_ops: 10
  slug: nedap-insurance-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The jw.JwZorglegitimatie API from Nedap — 4 operation(s) for jw.jwzorglegitimatie.
  name: Nedap Jw.Jw Zorglegitimatie API
  phrasing_intents:
  - id: jw.JwZorglegitimatieAPI.create
    intent: Create a Jw Zorglegitimatie
    question: How do I import a Jw Zorglegitimatie for a client?
  - id: jw.JwZorglegitimatieAPI.byId
    intent: Get a Jw Zorglegitimatie
    question: What messages are in a Jw Zorglegitimatie?
  - id: jw.JwZorglegitimatieAPI.delete
    intent: Delete a Jw Zorglegitimatie
    question: Can I delete a Jw Zorglegitimatie I imported by mistake?
  - id: postV0AdministrationJwZorglegitimaties
    intent: Create a Jw Zorglegitimatie (v0)
    question: Is there a v0 endpoint for creating Jw Zorglegitimatie?
  - id: getV0AdministrationJwZorglegitimatiesById
    intent: Get a Jw Zorglegitimatie (v0)
    question: Can I fetch a Jw Zorglegitimatie through the v0 administration path?
  - id: deleteV0AdministrationJwZorglegitimatiesById
    intent: Delete a Jw Zorglegitimatie (v0)
    question: Can I delete a Jw Zorglegitimatie using the v0 administration path?
  phrasing_ops: 6
  slug: nedap-jw-jwzorglegitimatie-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The kamino.KaminoSetting API from Nedap — 2 operation(s) for kamino.kaminosetting.
  name: Nedap Kamino.Kamino Setting API
  phrasing_intents:
  - id: kamino.KaminoSettingAPI.byEmployeeId
    intent: Get an employee's Kamino setting (v1)
    question: How do I read an employee's Kamino setting through the v1 API?
  - id: kamino.KaminoSettingAPI.update
    intent: Update an employee's Kamino setting (v1)
    question: How do I change an employee's Kamino setting with the v1 API?
  - id: getV0BerichtenEmployeesByEmployeeIdSetting
    intent: Get an employee's Kamino setting (v0)
    question: How do I read an employee's Kamino setting through the v0 berichten endpoint?
  - id: patchV0BerichtenEmployeesByEmployeeIdSetting
    intent: Update an employee's Kamino setting (v0)
    question: How do I change an employee's Kamino setting with the v0 berichten endpoint?
  phrasing_ops: 4
  slug: nedap-kamino-kaminosetting-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Location API from Nedap — 14 operation(s) for location.
  name: Nedap Location API
  phrasing_intents:
  - id: LocationAPI.byClientId
    intent: List a client's locations for a date range
    question: Which locations were assigned to a client between two dates?
  - id: LocationAPI.mainLocationByClientId
    intent: Get a client's main location
    question: What is the main location of a client?
  - id: LocationAPI.all
    intent: List all locations
    question: What locations exist in the location API?
  - id: LocationAPI.create
    intent: Create a location
    question: How do I add a new location?
  - id: LocationAPI.byId
    intent: Get a location
    question: What are the details of one location?
  - id: LocationAPI.update
    intent: Update a location
    question: How do I change a location's capacity or name?
  - id: LocationAPI.multiple
    intent: Get several locations by id
    question: Can I fetch multiple locations at once by their ids?
  - id: LocationAPI.streamAll
    intent: Stream all locations
    question: Can I stream every location as it arrives?
  phrasing_ops: 18
  slug: nedap-location-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The LocationAssignment API from Nedap — 12 operation(s) for locationassignment.
  name: Nedap Location Assignment API
  phrasing_intents:
  - id: LocationAssignmentAPI.byClientId
    intent: List a client's location assignments
    question: Which locations are assigned to a client?
  - id: LocationAssignmentAPI.mainLocationAssignmentByClientId
    intent: Get a client's main location assignment
    question: What is a client's main location assignment?
  - id: LocationAssignmentAPI.create
    intent: Assign a client to a location
    question: How do I assign a client to a location?
  - id: LocationAssignmentAPI.byId
    intent: Get a location assignment
    question: What are the details of one location assignment?
  - id: LocationAssignmentAPI.update
    intent: Update a location assignment
    question: How do I change an existing location assignment?
  - id: LocationAssignmentAPI.delete
    intent: Delete a location assignment
    question: How do I remove a location assignment?
  - id: LocationAssignmentAPI.streamAll
    intent: Stream all location assignments
    question: Can I stream every location assignment?
  - id: LocationAssignmentAPI.streamUpdates
    intent: Stream location assignment changes
    question: Can I get only the location assignments that changed since a date?
  phrasing_ops: 16
  slug: nedap-locationassignment-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The LocationAssignmentResidence API from Nedap — 6 operation(s) for locationassignmentresidence.
  name: Nedap Location Assignment Residence API
  phrasing_intents:
  - id: LocationAssignmentResidenceAPI.create
    intent: Create a residence location assignment
    question: How do I record that a client lives at a particular location?
  - id: LocationAssignmentResidenceAPI.byId
    intent: Get a residence location assignment
    question: What location and dates are on a residence assignment?
  - id: LocationAssignmentResidenceAPI.update
    intent: Update a residence location assignment
    question: Can I change the dates on a residence assignment?
  - id: LocationAssignmentResidenceAPI.byCareOrder
    intent: List residence assignments for a care order
    question: Which residence assignments belong to a care order?
  - id: postV0AdministrationLocationAssignmentResidences
    intent: Create a residence assignment (v0 admin)
    question: Is there an admin endpoint for creating a residence assignment?
  - id: getV0AdministrationLocationAssignmentResidencesById
    intent: Get a residence assignment (v0 admin)
    question: Can I fetch a residence assignment through the v0 administration path?
  - id: putV0AdministrationLocationAssignmentResidencesById
    intent: Update a residence assignment (v0 admin)
    question: Can I edit a residence assignment through the v0 administration path?
  - id: getV0AdministrationLocationAssignmentResidencesByCareorderByCareOrderObjectId
    intent: List residence assignments (v0 admin)
    question: Which residence assignments does the v0 admin endpoint return for a care order?
  phrasing_ops: 8
  slug: nedap-locationassignmentresidence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The LocationAssignmentWaitingList API from Nedap — 6 operation(s) for locationassignmentwaitinglist.
  name: Nedap Location Assignment Waiting List API
  phrasing_intents:
  - id: LocationAssignmentWaitingListAPI.byClientId
    intent: List a client's waiting list location assignments
    question: Which care locations is a client waiting for?
  - id: LocationAssignmentWaitingListAPI.create
    intent: Add a client to a waiting list location assignment
    question: How do I put a client on a waiting list for a care location?
  - id: LocationAssignmentWaitingListAPI.byId
    intent: Get a waiting list location assignment
    question: What are the details of one waiting list location assignment?
  - id: LocationAssignmentWaitingListAPI.update
    intent: Update a waiting list location assignment
    question: Can I change the status of an existing waiting list location assignment?
  - id: getV0AdministrationClientsByClientIdWaitingListLocations
    intent: List a client's waiting list assignments (v0)
    question: Which waiting list assignments does a client have in the v0 API?
  - id: postV0AdministrationLocationAssignmentWaitingLists
    intent: Add a client to a location waiting list
    question: How do I register a resident on the waiting list for a care location?
  - id: getV0AdministrationLocationAssignmentWaitingListsById
    intent: Get a location assignment waiting list entry
    question: What are the details of a specific waiting list entry for a resident?
  - id: putV0AdministrationLocationAssignmentWaitingListsById
    intent: Update a location assignment waiting list entry
    question: Can I change the move date on an existing waiting list entry?
  phrasing_ops: 8
  slug: nedap-locationassignmentwaitinglist-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The medication.DoubleCheck API from Nedap — 2 operation(s) for medication.doublecheck.
  name: Nedap Medication.Double Check API
  phrasing_intents:
  - id: medication.DoubleCheckAPI.byId
    intent: Get a medication double check
    question: Can I look up a medication double check by its UUID?
  - id: getV0MedicatieLegacyDoubleChecksByUuid
    intent: Get a legacy medication double check
    question: Is there an older v0 endpoint for medication double checks?
  phrasing_ops: 2
  slug: nedap-medication-doublecheck-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The medication.DoubleCheckChange API from Nedap — 2 operation(s) for medication.doublecheckchange.
  name: Nedap Medication.Double Check Change API
  phrasing_intents:
  - id: medication.DoubleCheckChangeAPI.create
    intent: Record a double check decision on a medication order
    question: How do I record that a pharmacist approved a medication double check?
  - id: postV0MedicatieLegacyDoubleCheckChanges
    intent: Record a legacy double check decision
    question: Is there an older v0 endpoint for recording medication double check decisions?
  phrasing_ops: 2
  slug: nedap-medication-doublecheckchange-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The medication.MedicationAdministration API from Nedap — 4 operation(s) for medication.medicationadministration.
  name: Nedap Medication.Medication Administration API
  phrasing_intents:
  - id: medication.MedicationAdministrationAPI.getMedicationAdministrations
    intent: List medication administrations for a client
    question: What medication did a client actually receive on a given day?
  - id: medication.MedicationAdministrationAPI.getMedicationAdministration
    intent: Get one medication administration
    question: Can I fetch a single medication administration by its ID?
  - id: getV0MedicatieLegacyMedicationAdministrations
    intent: Get a client's medication administrations for a day
    question: How do I pull the medications a client actually received on the chart for a given day?
  - id: getV0MedicatieLegacyMedicationAdministrationsById
    intent: Fetch a legacy medication administration by ID
    question: Can I look up one medication administration through the older medicatie_legacy endpoint?
  phrasing_ops: 4
  slug: nedap-medication-medicationadministration-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The medication.MedicationPlan API from Nedap — 6 operation(s) for medication.medicationplan.
  name: Nedap Medication.Medication Plan API
  phrasing_intents:
  - id: medication.MedicationPlanAPI.currentWeekOverview
    intent: List medication plans for the current week
    question: Which medication plans are scheduled for this week?
  - id: medication.MedicationPlanAPI.nextWeekOverview
    intent: List medication plans for next week
    question: Which medication plans are scheduled for next week?
  - id: medication.MedicationPlanAPI.getMedicationPlan
    intent: Get a medication plan as a PDF
    question: Can I download a client's medication plan for a week as a PDF?
  - id: getV0MedicatieLegacyMedicationPlanOverviewsCurrentWeek
    intent: List current week's medication plan overviews
    question: What medication plan overviews exist for this week in the older v0 medicatie_legacy API?
  - id: getV0MedicatieLegacyMedicationPlanOverviewsNextWeek
    intent: List next week's medication plans (legacy)
    question: Can I get the next week's medication plan overviews through the older v0 endpoint?
  - id: getV0MedicatieLegacyMedicationPlansClientsByClientIdWeeksByWeek
    intent: Get a client's medication plan PDF for a week
    question: How do I download a PDF of a client's medication plan for a given week from the v0 legacy API?
  phrasing_ops: 6
  slug: nedap-medication-medicationplan-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The milo.Device API from Nedap — 12 operation(s) for milo.device.
  name: Nedap Milo.Device API
  phrasing_intents:
  - id: milo.DeviceAPI.byDeviceCode
    intent: Look up a device by its code
    question: How do I find the device that has a given device code?
  - id: milo.DeviceAPI.byEmployeeId
    intent: List devices assigned to an employee
    question: Which devices are assigned to a particular employee?
  - id: milo.DeviceAPI.requestOneTimePasswordByEmployee
    intent: Request a one-time password for an employee
    question: How do I ask an employee's device to send a one-time password?
  - id: milo.DeviceAPI.verifyOneTimePasswordByEmployee
    intent: Verify an employee's one-time password
    question: How do I check that an employee entered the correct one-time password?
  - id: milo.DeviceAPI.requestOneTimePassword
    intent: Request a one-time password for a device
    question: How do I get a one-time password for a specific device?
  - id: milo.DeviceAPI.verifyOneTimePassword
    intent: Verify a one-time password for a device
    question: How do I check that a one-time password is valid for a device?
  - id: getV0MobileBackendDevicesByDeviceCodeByDeviceCode
    intent: Look up a mobile backend by its device code
    question: How do I find the device details from a mobile backend device code?
  - id: getV0MobileBackendDevicesByEmployeeByEmployeeId
    intent: List devices assigned to an employee (v0)
    question: Which devices are assigned to an employee in the v0 mobile backend?
  phrasing_ops: 12
  slug: nedap-milo-device-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.Absence API from Nedap — 4 operation(s) for moves.absence.
  name: Nedap Moves.Absence API
  phrasing_intents:
  - id: moves.AbsenceAPI.upsert
    intent: Create or update an absence by remote ID
    question: How do I create an absence in Moves.Absence using a remote ID?
  - id: moves.AbsenceAPI.byRemoteId
    intent: Get an absence by remote ID
    question: Can I look up an absence using its remote ID?
  - id: moves.AbsenceAPI.deleteByRemoteId
    intent: Delete an absence by remote ID
    question: How do I delete an absence when I only have its remote ID?
  - id: postV0PlannenRoosterenEmployeesAbsences
    intent: Create or update an absence
    question: Can I sync an absence from our HR system into the planner?
  - id: getV0PlannenRoosterenEmployeesAbsencesByRemoteAbsenceId
    intent: Retrieve an absence by remote ID
    question: How can I fetch the details of an absence when I only know the ID from our source system?
  - id: deleteV0PlannenRoosterenEmployeesAbsencesByRemoteAbsenceId
    intent: Delete an absence by remote ID (experimental)
    question: Is there an experimental way to permanently erase an absence using the ID from our source system?
  phrasing_ops: 6
  slug: nedap-moves-absence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.Availability API from Nedap — 6 operation(s) for moves.availability.
  name: Nedap Moves.Availability API
  phrasing_intents:
  - id: moves.AvailabilityAPI.streamAll
    intent: Stream all availability models
    question: How do I stream every availability model from the x-stream-connect endpoint?
  - id: moves.AvailabilityAPI.streamDeletes
    intent: Stream deleted availability models
    question: How do I stream availability models that were deleted since a given date?
  - id: moves.AvailabilityAPI.streamUpdates
    intent: Stream availability updates since a date
    question: How do I get availability changes since a given date?
  - id: getV0XstreamAvailabilitiesData
    intent: Stream all availability models
    question: Can I stream every availability model in one feed?
  - id: getV0XstreamAvailabilitiesDeletes
    intent: Stream deleted availability models (v0)
    question: How do I stream availability models deleted since a given date on the v0 x-stream endpoint?
  - id: getV0XstreamAvailabilitiesUpdates
    intent: Stream availability updates since a date (v0)
    question: Can I get v0 availability changes since a timestamp?
  phrasing_ops: 6
  slug: nedap-moves-availability-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.AvailabilityType API from Nedap — 2 operation(s) for moves.availabilitytype.
  name: Nedap Moves.Availability Type API
  phrasing_intents:
  - id: moves.AvailabilityTypeAPI.streamAll
    intent: Stream all availability types
    question: How do I stream every availability type from the x-stream-connect endpoint?
  - id: getV0XstreamAvailabilityTypesData
    intent: Stream availability types from the v0 endpoint
    question: Is there an older v0 endpoint that streams availability types?
  phrasing_ops: 2
  slug: nedap-moves-availabilitytype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.ClientPlannedSchedulePlannedVisit API from Nedap — 2 operation(s) for moves.clientplannedscheduleplannedvisit.
  name: Nedap Moves.Client Planned Schedule Planned Visit API
  phrasing_intents:
  - id: moves.ClientPlannedSchedulePlannedVisitAPI.plannedSchedule
    intent: Get a client's planned schedule for a date
    question: What does a client have planned for a given date?
  - id: getV0PlannenRoosterenClientsByClientIdPlannedSchedule
    intent: Get a client's planned schedule for a date
    question: Which planned visits does a client have on a given date?
  phrasing_ops: 2
  slug: nedap-moves-clientplannedscheduleplannedvisit-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.ClientPlanningFilter API from Nedap — 2 operation(s) for moves.clientplanningfilter.
  name: Nedap Moves.Client Planning Filter API
  phrasing_intents:
  - id: moves.ClientPlanningFilterAPI.byClientId
    intent: List a client's planning filters for a period
    question: Which planning filters apply to a client between two dates?
  - id: getV0PlannenRoosterenClientsByClientIdClientPlanningFilters
    intent: List planning filters for a client (v0)
    question: What planning filters were in effect for a client in the v0 planning roosteren API?
  phrasing_ops: 2
  slug: nedap-moves-clientplanningfilter-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.Container API from Nedap — 2 operation(s) for moves.container.
  name: Nedap Moves.Container API
  phrasing_intents:
  - id: moves.ContainerAPI.search
    intent: Search active containers in a date range
    question: Which active containers were used between two dates?
  - id: postV0PlannenRoosterenContainersSearch
    intent: Search containers in the planning and rostering API
    question: What containers were used in the planning and rostering period?
  phrasing_ops: 2
  slug: nedap-moves-container-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.EmployeeExportJob API from Nedap — 4 operation(s) for moves.employeeexportjob.
  name: Nedap Moves.Employee Export Job API
  phrasing_intents:
  - id: moves.EmployeeExportJobAPI.create
    intent: Request an employee presence export
    question: How do I export a single employee's presence logs for a date?
  - id: moves.EmployeeExportJobAPI.preview
    intent: Preview an employee presence export
    question: Which presence logs would an employee export include without running it?
  - id: postV0PlannenRoosterenEmployeeExportJobsCreate
    intent: Request an employee export (legacy endpoint)
    question: Is there an older endpoint for requesting an employee presence export?
  - id: postV0PlannenRoosterenEmployeeExportJobsPreview
    intent: Preview an employee export job
    question: What will an employee export job include before I run it?
  phrasing_ops: 4
  slug: nedap-moves-employeeexportjob-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.EmployeeHoursReport API from Nedap — 2 operation(s) for moves.employeehoursreport.
  name: Nedap Moves.Employee Hours Report API
  phrasing_intents:
  - id: moves.EmployeeHoursReportAPI.byEmployeeId
    intent: Get an employee's worked and leave hours
    question: How many worked and leave hours has an employee logged this period?
  - id: getV0PlannenRoosterenEmployeesByEmployeeIdHoursReport
    intent: Get an employee's worked and leave hours report
    question: How many hours did an employee work in the current period, and how much leave did they take?
  phrasing_ops: 2
  slug: nedap-moves-employeehoursreport-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.EmployeeMovesProfile API from Nedap — 2 operation(s) for moves.employeemovesprofile.
  name: Nedap Moves.Employee Moves Profile API
  phrasing_intents:
  - id: moves.EmployeeMovesProfileAPI.byEmployeeId
    intent: Get an employee's moves profile (t)
    question: What does the employee moves profile look like for a staff member?
  - id: getV0PlannenRoosterenEmployeesByEmployeeIdEmployeeMovesProfile
    intent: Get an employee's moves profile (v0)
    question: Can I fetch an employee's moves profile from the v0 plannen_roosteren endpoint?
  phrasing_ops: 2
  slug: nedap-moves-employeemovesprofile-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.EmployeePlanning API from Nedap — 4 operation(s) for moves.employeeplanning.
  name: Nedap Moves.Employee Planning API
  phrasing_intents:
  - id: moves.EmployeePlanningAPI.planningByEmployeeId
    intent: Get an employee's planning for a date
    question: How do I see an employee's planned shifts for a single day?
  - id: moves.EmployeePlanningAPI.rosterByEmployeeId
    intent: Get an employee's roster for a date range
    question: What shifts are rostered for an employee over a period?
  - id: getV0PlannenRoosterenEmployeesByEmployeeIdPlanning
    intent: Get an employee's planning (legacy v0)
    question: Can I still get an employee's planning through the older v0 endpoint?
  - id: getV0PlannenRoosterenEmployeesByEmployeeIdRoster
    intent: Get an employee's roster (legacy v0)
    question: Is there a legacy v0 call for an employee's roster?
  phrasing_ops: 4
  slug: nedap-moves-employeeplanning-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.EmployeeSchedule API from Nedap — 2 operation(s) for moves.employeeschedule.
  name: Nedap Moves.Employee Schedule API
  phrasing_intents:
  - id: moves.EmployeeScheduleAPI.byEmployeeId
    intent: Get an employee's schedule for a period
    question: What does an employee have scheduled for a given week?
  - id: getV0PlannenRoosterenEmployeeSchedulesByEmployeeIdByEmployeeId
    intent: Get an employee's schedule for a period
    question: How do I pull an employee's rooster (schedule) for a requested period?
  phrasing_ops: 2
  slug: nedap-moves-employeeschedule-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.ExpertiseProfile API from Nedap — 6 operation(s) for moves.expertiseprofile.
  name: Nedap Moves.Expertise Profile API
  phrasing_intents:
  - id: moves.ExpertiseProfileAPI.streamAll
    intent: Stream all expertise profiles
    question: How do I get every expertise profile in Moves in one stream?
  - id: moves.ExpertiseProfileAPI.streamDeletes
    intent: Stream deleted expertise profiles
    question: Which expertise profiles were deleted since a given date?
  - id: moves.ExpertiseProfileAPI.streamUpdates
    intent: Stream updated expertise profiles
    question: How do I see expertise profile changes since a date?
  - id: getV0XstreamExpertiseProfilesData
    intent: Stream expertise profiles (v0)
    question: Is there a v0 endpoint that streams all expertise profiles?
  - id: getV0XstreamExpertiseProfilesDeletes
    intent: List deleted expertise profiles since a date
    question: Which expertise profiles in Xstream were deleted since a given date?
  - id: getV0XstreamExpertiseProfilesUpdates
    intent: List expertise profile updates since a date
    question: Which expertise profiles were changed recently?
  phrasing_ops: 6
  slug: nedap-moves-expertiseprofile-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.FlexSignup API from Nedap — 2 operation(s) for moves.flexsignup.
  name: Nedap Moves.Flex Signup API
  phrasing_intents:
  - id: moves.FlexSignupAPI.create
    intent: Sign an employee up for a flex request
    question: How do I sign an employee up for a flex request?
  - id: postV0PlannenRoosterenFlexSignups
    intent: Sign an employee up for a flex request (v0)
    question: Can I sign an employee up for a flex request using the v0 endpoint?
  phrasing_ops: 2
  slug: nedap-moves-flexsignup-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.Membership API from Nedap — 6 operation(s) for moves.membership.
  name: Nedap Moves.Membership API
  phrasing_intents:
  - id: moves.MembershipAPI.streamAll
    intent: Stream all Moves memberships
    question: How do I stream every membership record from the Moves platform?
  - id: moves.MembershipAPI.streamDeletes
    intent: Stream deleted Moves memberships
    question: Which Moves memberships were deleted since a given date?
  - id: moves.MembershipAPI.streamUpdates
    intent: Stream updated Moves memberships
    question: Which Moves memberships were updated since a given date?
  - id: getV0XstreamMembershipsData
    intent: Stream all membership models (v0)
    question: How do I stream every membership model using the v0 xstream endpoint?
  - id: getV0XstreamMembershipsDeletes
    intent: Stream deleted membership models (v0)
    question: Which membership models were deleted since a given date, using the v0 stream?
  - id: getV0XstreamMembershipsUpdates
    intent: Get membership changes since a date
    question: Which xStream memberships changed since a given date?
  phrasing_ops: 6
  slug: nedap-moves-membership-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.NavigationAvailability API from Nedap — 2 operation(s) for moves.navigationavailability.
  name: Nedap Moves.Navigation Availability API
  phrasing_intents:
  - id: moves.NavigationAvailabilityAPI.byEmployeeId
    intent: Get an employee's navigation availabilities (t)
    question: What navigation availabilities does an employee have in the t API?
  - id: getV0PlannenRoosterenEmployeesByEmployeeIdNavigationAvailabilities
    intent: Get an employee's navigation availabilities (v0)
    question: What navigation availabilities does an employee have in the v0 API?
  phrasing_ops: 2
  slug: nedap-moves-navigationavailability-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.PlanCardOccurrence API from Nedap — 6 operation(s) for moves.plancardoccurrence.
  name: Nedap Moves.Plan Card Occurrence API
  phrasing_intents:
  - id: moves.PlanCardOccurrenceAPI.incidentalChange
    intent: Apply an incidental change to a plan card occurrence
    question: How do I mark a plan card occurrence as canceled?
  - id: moves.PlanCardOccurrenceAPI.plan
    intent: Plan a plan card into a shift or employee
    question: How do I assign a plan card to a shift or employee?
  - id: moves.PlanCardOccurrenceAPI.search
    intent: Search active plan cards in a date range
    question: Which plan cards are active between two dates?
  - id: patchV0PlannenRoosterenPlanCardsByChecksum
    intent: Update a plan card occurrence's planning data
    question: Can I change the planning of one plan card occurrence using its checksum and timeline id?
  - id: postV0PlannenRoosterenPlanCardsByChecksumPlan
    intent: Plan a plan card into a container
    question: How do I slot a plan card into a shift or employee on a date?
  - id: postV0PlannenRoosterenPlanCardsSearch
    intent: Search active plan cards in a date range
    question: Which plan cards are active in a given week?
  phrasing_ops: 6
  slug: nedap-moves-plancardoccurrence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.PlannedVisit API from Nedap — 4 operation(s) for moves.plannedvisit.
  name: Nedap Moves.Planned Visit API
  phrasing_intents:
  - id: moves.PlannedVisitAPI.byClientId
    intent: List a client's planned visits
    question: Which planned visits are scheduled for a client between two dates?
  - id: moves.PlannedVisitAPI.byEmployeeId
    intent: List an employee's planned visits
    question: What planned visits are scheduled for an employee in a date range?
  - id: getV0PlannenRoosterenPlannedVisitsByClientIdByClientId
    intent: List a client's planned visits (v0)
    question: Which planned visits are scheduled for a client in the v0 planned visits endpoint?
  - id: getV0PlannenRoosterenPlannedVisitsByEmployeeIdByEmployeeId
    intent: List an employee's planned visits (v0)
    question: What planned visits are scheduled for an employee in the v0 planned visits endpoint?
  phrasing_ops: 4
  slug: nedap-moves-plannedvisit-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.RosterSlot API from Nedap — 14 operation(s) for moves.rosterslot.
  name: Nedap Moves.Roster Slot API
  phrasing_intents:
  - id: moves.RosterSlotAPI.byUnitAndPeriod
    intent: List roster slots for a team over a period
    question: Which roster slots are scheduled for a team between two dates?
  - id: moves.RosterSlotAPI.byId
    intent: Get a roster slot by id
    question: What are the details of one roster slot?
  - id: moves.RosterSlotAPI.assign
    intent: Assign an employee to a roster slot
    question: How do I assign a staff member to a roster slot?
  - id: moves.RosterSlotAPI.clearAssignmentsV2
    intent: Clear all assignments from a roster slot
    question: How do I unassign everyone from a roster slot?
  - id: moves.RosterSlotAPI.onCallByUnitAndDate
    intent: List on-call roster slots for a unit on a date
    question: Which on-call roster slots exist for a unit on a given day?
  - id: moves.RosterSlotAPI.onCallByTeamId
    intent: List on-call roster slots for a team (deprecated)
    question: Is there an older endpoint for a team's on-call roster slots?
  - id: moves.RosterSlotAPI.byTeamId
    intent: List roster slots for a team over a period (deprecated)
    question: Is there an older endpoint for a team's roster slots over a date range?
  - id: getV0PlannenRoosterenRosterSlots
    intent: List roster slots for a unit
    question: Which roster slots exist for a work team between two dates?
  phrasing_ops: 14
  slug: nedap-moves-rosterslot-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.Shift API from Nedap — 8 operation(s) for moves.shift.
  name: Nedap Moves.Shift API
  phrasing_intents:
  - id: moves.ShiftAPI.byId
    intent: Get a shift by its ID
    question: How do I look up a shift by its ID in the t/moves/shifts path?
  - id: moves.ShiftAPI.streamAll
    intent: Stream all shifts
    question: Can I stream every shift from the t/moves/shifts path?
  - id: moves.ShiftAPI.streamDeletes
    intent: Stream shifts deleted since a date
    question: How do I get shifts that were deleted since a given date from the t/moves/shifts path?
  - id: moves.ShiftAPI.streamUpdates
    intent: Stream Shift updates since a date
    question: How do I get Shift models changed since a date through the x-stream connect endpoint?
  - id: getV0PlannenRoosterenShiftsById
    intent: Get a shift by its ID
    question: How do I look up a shift by its ID in the v0/plannen_roosteren path?
  - id: getV0XstreamShiftsData
    intent: Stream all shifts
    question: Can I stream every shift from the v0/xstream/shifts path?
  - id: getV0XstreamShiftsDeletes
    intent: Stream shifts deleted since a date
    question: How do I get shifts that were deleted since a given date from the v0/xstream/shifts path?
  - id: getV0XstreamShiftsUpdates
    intent: List Shifts updated since a date
    question: Can I get only the Shift models that changed after a certain date from the v0/xstream/shifts/updates path?
  phrasing_ops: 8
  slug: nedap-moves-shift-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.ShiftAssignment API from Nedap — 4 operation(s) for moves.shiftassignment.
  name: Nedap Moves.Shift Assignment API
  phrasing_intents:
  - id: moves.ShiftAssignmentAPI.upcomingForEmployee
    intent: Get an employee's next shift assignment
    question: What shift is an employee scheduled for next?
  - id: moves.ShiftAssignmentAPI.startingBetween
    intent: Find shift assignments starting in a period
    question: Which shifts start between two times?
  - id: getV0PlannenRoosterenEmployeesByEmployeeIdShiftAssignmentsUpcoming
    intent: Get an employee's next shift (v0)
    question: What is the next shift for an employee in the v0 rostering API?
  - id: getV0PlannenRoosterenShiftAssignmentsStartingBetween
    intent: Find shifts in a period (v0)
    question: Which shifts start between two times in the v0 rostering API?
  phrasing_ops: 4
  slug: nedap-moves-shiftassignment-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.Team API from Nedap — 6 operation(s) for moves.team.
  name: Nedap Moves.Team API
  phrasing_intents:
  - id: moves.TeamAPI.all
    intent: List planning and rostering teams
    question: Which teams are used for planning and rostering?
  - id: moves.TeamAPI.byId
    intent: Get a planning team
    question: How do I look up one planning team by ID?
  - id: moves.TeamAPI.relevantClientsByUnitId
    intent: List clients relevant to a team
    question: Which clients are relevant to a team for a date range?
  - id: getV0PlannenRoosterenUnits
    intent: List planning and rostering teams (v0)
    question: Which units are available in the v0 rostering API?
  - id: getV0PlannenRoosterenUnitsByUnitId
    intent: Get a planning team (v0)
    question: How do I fetch a unit through the v0 rostering API?
  - id: getV0PlannenRoosterenUnitsByUnitIdClients
    intent: List clients for a team (v0)
    question: Which clients are relevant to a team in the v0 rostering API?
  phrasing_ops: 6
  slug: nedap-moves-team-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.Unit API from Nedap — 6 operation(s) for moves.unit.
  name: Nedap Moves.Unit API
  phrasing_intents:
  - id: moves.UnitAPI.streamAll
    intent: Stream all Unit models
    question: How do I stream every Unit model from the new x-stream endpoint?
  - id: moves.UnitAPI.streamDeletes
    intent: Stream deleted Unit models
    question: How do I stream Units that were deleted since a given date?
  - id: moves.UnitAPI.streamUpdates
    intent: Stream updated Unit models
    question: How do I stream Units that were updated since a given date?
  - id: getV0XstreamUnitsData
    intent: Stream all unit models
    question: Can I get every unit model from the xstream endpoint in a continuous stream?
  - id: getV0XstreamUnitsDeletes
    intent: Stream deleted unit models
    question: Which units were deleted since a certain date?
  - id: getV0XstreamUnitsUpdates
    intent: Stream updated unit models
    question: Which units were changed since a given date?
  phrasing_ops: 6
  slug: nedap-moves-unit-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The moves.WorkingEmployeeReport API from Nedap — 2 operation(s) for moves.workingemployeereport.
  name: Nedap Moves.Working Employee Report API
  phrasing_intents:
  - id: moves.WorkingEmployeeReportAPI.between
    intent: List employees working in a period
    question: Which employees were scheduled to work between two dates?
  - id: getV0PlannenRoosterenWorkingEmployeeReport
    intent: List employees working in a period (legacy)
    question: Can I get the legacy rostering working employee list for a period?
  phrasing_ops: 2
  slug: nedap-moves-workingemployeereport-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The NavigationAvailability API from Nedap — 2 operation(s) for navigationavailability.
  name: Nedap Navigation Availability API
  phrasing_intents:
  - id: NavigationAvailabilityAPI.getCupidoNavigationAvailabilities
    intent: Get navigation availabilities for Ons Administration
    question: Which navigation availabilities are open for the Ons Administration?
  - id: getV0AdministrationNavigationAvailabilities
    intent: Get navigation availabilities via the v0 admin path
    question: Is there an older v0 endpoint for navigation availabilities?
  phrasing_ops: 2
  slug: nedap-navigationavailability-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The nexus.ClientContactRelationType API from Nedap — 4 operation(s) for nexus.clientcontactrelationtype.
  name: Nedap Nexus.Client Contact Relation Type API
  phrasing_intents:
  - id: nexus.ClientContactRelationTypeAPI.all
    intent: List client contact relation types (legacy)
    question: What client contact relation types exist in the legacy Nexus endpoint?
  - id: nexus.ClientContactRelationTypeAPI.byId
    intent: Get a client contact relation type (legacy)
    question: How do I look up one client contact relation type by id in the legacy Nexus endpoint?
  - id: getV0OnsNexusClientContactRelationTypes
    intent: List client contact relation types (v0)
    question: Which client contact relation types are available through the v0 onS Nexus endpoint?
  - id: getV0OnsNexusClientContactRelationTypesById
    intent: Get a client contact relation type (v0)
    question: How do I fetch one client contact relation type by id from the v0 onS Nexus endpoint?
  phrasing_ops: 4
  slug: nedap-nexus-clientcontactrelationtype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The nexus.ClientEmployeeRelation API from Nedap — 12 operation(s) for nexus.clientemployeerelation.
  name: Nedap Nexus.Client Employee Relation API
  phrasing_intents:
  - id: nexus.ClientEmployeeRelationAPI.create
    intent: Create a client-employee relation (legacy)
    question: How do I link an employee to a client using the legacy Nexus endpoint?
  - id: nexus.ClientEmployeeRelationAPI.byId
    intent: Get a client-employee relation (legacy)
    question: What relation type and dates exist for a client-employee link?
  - id: nexus.ClientEmployeeRelationAPI.update
    intent: Update a client-employee relation (legacy)
    question: How do I change the relation type on a client-employee link?
  - id: nexus.ClientEmployeeRelationAPI.delete
    intent: Delete a client-employee relation (legacy)
    question: How do I unlink an employee from a client?
  - id: nexus.ClientEmployeeRelationAPI.byClientId
    intent: List client-employee relations for a client (legacy)
    question: Which employees are linked to a given client?
  - id: nexus.ClientEmployeeRelationAPI.byEmployeeId
    intent: List client relations for an employee (deprecated)
    question: Which contracts does an employee have with clients?
  - id: nexus.ClientEmployeeRelationAPI.streamAll
    intent: Stream all client-employee relations (legacy)
    question: How do I stream every client-employee relation at once?
  - id: nexus.ClientEmployeeRelationAPI.streamUpdates
    intent: Stream updated client-employee relations (legacy)
    question: How do I stream only the client-employee relations that changed since a date?
  phrasing_ops: 16
  slug: nedap-nexus-clientemployeerelation-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The nexus.ClientEmployeeRelationType API from Nedap — 4 operation(s) for nexus.clientemployeerelationtype.
  name: Nedap Nexus.Client Employee Relation Type API
  phrasing_intents:
  - id: nexus.ClientEmployeeRelationTypeAPI.all
    intent: List client employee relation types (deprecated)
    question: Can I still list the relation types used for client employees?
  - id: nexus.ClientEmployeeRelationTypeAPI.byId
    intent: Get a client employee relation type (deprecated)
    question: Can I still fetch one relation type by id?
  - id: getV0OnsNexusClientEmployeeRelationTypes
    intent: List client employee relation types (v0)
    question: Can I still list relation types through the v0 endpoint?
  - id: getV0OnsNexusClientEmployeeRelationTypesById
    intent: Get a ClientEmployeeRelationType record
    question: What relation type links a contractor to a client?
  phrasing_ops: 4
  slug: nedap-nexus-clientemployeerelationtype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The nexus.OrganisationCategory API from Nedap — 4 operation(s) for nexus.organisationcategory.
  name: Nedap Nexus.Organisation Category API
  phrasing_intents:
  - id: nexus.OrganisationCategoryAPI.all
    intent: List organisation categories (v1)
    question: Which organisation categories are available in the v1 Nexus API?
  - id: nexus.OrganisationCategoryAPI.byId
    intent: Get an organisation category (v1)
    question: How do I look up one organisation category by id in the v1 Nexus API?
  - id: getV0OnsNexusOrganisationCategories
    intent: List organisation categories (v0)
    question: Which organisation categories exist in the v0 ONs Nexus endpoint?
  - id: getV0OnsNexusOrganisationCategoriesById
    intent: Get an organisation category (v0)
    question: How do I fetch one organisation category by id from the v0 ONs Nexus endpoint?
  phrasing_ops: 4
  slug: nedap-nexus-organisationcategory-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The nexus.PersonalRelationType API from Nedap — 4 operation(s) for nexus.personalrelationtype.
  name: Nedap Nexus.Personal Relation Type API
  phrasing_intents:
  - id: nexus.PersonalRelationTypeAPI.all
    intent: List personal relation types (deprecated)
    question: What personal relation types are available in the deprecated Nexus endpoint?
  - id: nexus.PersonalRelationTypeAPI.byId
    intent: Get a personal relation type (deprecated)
    question: How do I look up one personal relation type by id on the deprecated Nexus path?
  - id: getV0OnsNexusPersonalRelationTypes
    intent: List personal relation types (v0/ons_nexus)
    question: Which personal relation types exist in the v0/ons_nexus namespace?
  - id: getV0OnsNexusPersonalRelationTypesById
    intent: Get a personal relation type (v0/ons_nexus)
    question: How do I fetch one personal relation type by id in the v0/ons_nexus namespace?
  phrasing_ops: 4
  slug: nedap-nexus-personalrelationtype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The nuts.Consent API from Nedap — 4 operation(s) for nuts.consent.
  name: Nedap Nuts.Consent API
  phrasing_intents:
  - id: nuts.ConsentAPI.byClientId
    intent: List a client's consents
    question: Which consents have been given by a client?
  - id: nuts.ConsentAPI.byId
    intent: Get a consent by id
    question: Can I fetch one consent by its id?
  - id: getV0AdministrationClientsByClientIdConsents
    intent: List a client's consents (v0 admin)
    question: Which consents does the v0 administration API list for a client?
  - id: getV0AdministrationConsentsById
    intent: Get a consent by id (v0 admin)
    question: Can I fetch a consent by id through the v0 administration API?
  phrasing_ops: 4
  slug: nedap-nuts-consent-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_administration.EmployeeWorkdaysOverviewModel API from Nedap — 2 operation(s) for ons_administration.employeeworkdaysoverviewmodel.
  name: Nedap Ons Administration.Employee Workdays Overview Model API
  phrasing_intents:
  - id: ons_administration.EmployeeWorkdaysOverviewModelAPI.getWorkdaysForEmployees
    intent: Get workday norms for employees
    question: What workdays are planned for my employees under the workday norm?
  - id: getV0AdministrationEmployeesWorkdayNormsWorkdays
    intent: Get workday norms for employees (v0)
    question: Can I fetch employee workday norms through the v0 endpoint?
  phrasing_ops: 2
  slug: nedap-ons-administration-employeeworkdaysoverviewmodel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_administration.ExtendedEmployeeModel API from Nedap — 2 operation(s) for ons_administration.extendedemployeemodel.
  name: Nedap Ons Administration.Extended Employee Model API
  phrasing_intents:
  - id: ons_administration.ExtendedEmployeeModelAPI.updateEmployeeSnapshot
    intent: Create or update an employee snapshot
    question: How do I push the current state of an employee into the extended employee model?
  - id: putV0AdministrationEmployeesExtendedSnapshot
    intent: Create or update an employee snapshot (v0)
    question: Can I send an employee's complete state to the v0 extended employee endpoint?
  phrasing_ops: 2
  slug: nedap-ons-administration-extendedemployeemodel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_administration.TimeCompensationFactorModel API from Nedap — 2 operation(s) for ons_administration.timecompensationfactormodel.
  name: Nedap Ons Administration.Time Compensation Factor Model API
  phrasing_intents:
  - id: ons_administration.TimeCompensationFactorModelAPI.forEmployeesInPeriod
    intent: Get time compensation factors for a period
    question: What is the time compensation factor for a period?
  - id: getV0AdministrationEmployeesTimeCompensationFactors
    intent: Get time compensation factors (v0)
    question: What does the v0 endpoint return for time compensation factors?
  phrasing_ops: 2
  slug: nedap-ons-administration-timecompensationfactormodel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_administration.WorkdayHourTypeModel API from Nedap — 2 operation(s) for ons_administration.workdayhourtypemodel.
  name: Nedap Ons Administration.Workday Hour Type Model API
  phrasing_intents:
  - id: ons_administration.WorkdayHourTypeModelAPI.getWorkdayHourTypes
    intent: List workday hour types (v1)
    question: What workday hour types are defined in the v1 API?
  - id: getV0AdministrationHourTypesWorkdays
    intent: List workday hour types (v0)
    question: Which workday hour types exist in the v0 administration API?
  phrasing_ops: 2
  slug: nedap-ons-administration-workdayhourtypemodel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_administration.WorkdayNormPeriodModel API from Nedap — 2 operation(s) for ons_administration.workdaynormperiodmodel.
  name: Nedap Ons Administration.Workday Norm Period Model API
  phrasing_intents:
  - id: ons_administration.WorkdayNormPeriodModelAPI.getCurrentPeriodsByEmployee
    intent: Get current workday norm periods for employees
    question: What workday norm periods are currently in effect for an employee?
  - id: getV0AdministrationEmployeesWorkdayNormsCurrent
    intent: Get current workday norms for employees (v0)
    question: Which workday norm periods are current for an employee in the v0 API?
  phrasing_ops: 2
  slug: nedap-ons-administration-workdaynormperiodmodel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_administration.WorkdayNormSettingsModel API from Nedap — 8 operation(s) for ons_administration.workdaynormsettingsmodel.
  name: Nedap Ons Administration.Workday Norm Settings Model API
  phrasing_intents:
  - id: ons_administration.WorkdayNormSettingsModelAPI.getForEmployee
    intent: List an employee's workday norm settings
    question: What workday norm settings apply to a specific employee?
  - id: ons_administration.WorkdayNormSettingsModelAPI.createWorkdayNorm
    intent: Set a workday norm for an employee
    question: How do I set a weekly workday norm for an employee?
  - id: ons_administration.WorkdayNormSettingsModelAPI.getWorkdayNorm
    intent: Get one workday norm setting
    question: What start and end dates does a specific workday norm setting cover?
  - id: ons_administration.WorkdayNormSettingsModelAPI.updateWorkdayNorm
    intent: Update a workday norm setting
    question: Can I change the end date of an existing workday norm?
  - id: ons_administration.WorkdayNormSettingsModelAPI.deleteWorkdayNorm
    intent: Delete a workday norm setting
    question: How do I remove a workday norm setting from an employee?
  - id: ons_administration.WorkdayNormSettingsModelAPI.getCurrentAndFutureForEmployees
    intent: List current and future workday norms for employees
    question: Which employees have a current or future workday norm?
  - id: ons_administration.WorkdayNormSettingsModelAPI.getForEmployeesFrom
    intent: List workday norms valid from a date
    question: What workday norms were valid for employees from a certain date?
  - id: getV0AdministrationEmployeesByEmployeeObjectIdWorkdayNorms
    intent: List an employee's workday norms (v0)
    question: How do I list workday norms for one employee on the v0 path?
  phrasing_ops: 14
  slug: nedap-ons-administration-workdaynormsettingsmodel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_client.SharedResource API from Nedap — 2 operation(s) for ons_client.sharedresource.
  name: Nedap Ons Client.Shared Resource API
  phrasing_intents:
  - id: ons_client.SharedResourceAPI.byClientIdAndResource
    intent: List shared resources for a client
    question: Which shared resources does a client have access to?
  - id: getV0ClientSharedResources
    intent: List shared resources (v0)
    question: What shared resources exist in the v0 client endpoint?
  phrasing_ops: 2
  slug: nedap-ons-client-sharedresource-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_ehr.GgzPlanStatistics API from Nedap — 2 operation(s) for ons_ehr.ggzplanstatistics.
  name: Nedap Ons Ehr.Ggz Plan Statistics API
  phrasing_intents:
  - id: ons_ehr.GgzPlanStatisticsAPI.all
    intent: Get mental healthcare plan statistics
    question: What are the statistics for the mental healthcare plan?
  - id: getV0OpenehrDossierBackChannelUnauthorizedPlanStatisticsGgz
    intent: Get mental healthcare plan stats from back channel
    question: Can I get GGZ plan statistics from the back channel?
  phrasing_ops: 2
  slug: nedap-ons-ehr-ggzplanstatistics-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_ehr.LastVisitedPlan API from Nedap — 2 operation(s) for ons_ehr.lastvisitedplan.
  name: Nedap Ons Ehr.Last Visited Plan API
  phrasing_intents:
  - id: ons_ehr.LastVisitedPlanAPI.byEmployeeId
    intent: Get an employee's last visited plan
    question: Which openEHR care plan did a given employee last open?
  - id: getV0OpenehrDossierBackChannelUnauthorizedEmployeesByEmployeeIdLastVisitedPlan
    intent: Find an employee's last visited plan
    question: What plan did a worker last view in the EHR dossier?
  phrasing_ops: 2
  slug: nedap-ons-ehr-lastvisitedplan-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_ehr.NavigationAvailability API from Nedap — 2 operation(s) for ons_ehr.navigationavailability.
  name: Nedap Ons Ehr.Navigation Availability API
  phrasing_intents:
  - id: ons_ehr.NavigationAvailabilityAPI.byClient
    intent: List navigation keys for a client
    question: Which navigation keys are available for a client?
  - id: getV0OpenehrDossierBackChannelUnauthorizedClientsByClientIdNavigationAvailabilities
    intent: List navigation keys for a client (v0)
    question: Which navigation keys are available for a client on the v0 path?
  phrasing_ops: 2
  slug: nedap-ons-ehr-navigationavailability-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ons_ehr.Setting API from Nedap — 2 operation(s) for ons_ehr.setting.
  name: Nedap Ons Ehr.Setting API
  phrasing_intents:
  - id: ons_ehr.SettingAPI.getAllSettings
    intent: List all OnsEhr settings
    question: What settings does OnsEhr use for its EHR integration?
  - id: getV0OpenehrDossierBackChannelUnauthorizedSettings
    intent: List back-channel settings for unauthorized dossier access
    question: Which settings allow back-channel dossier access without authorization?
  phrasing_ops: 2
  slug: nedap-ons-ehr-setting-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The OnsApiClearanceResponse API from Nedap — 2 operation(s) for onsapiclearanceresponse.
  name: Nedap Ons API Clearance Response API
  phrasing_intents:
  - id: clearanceForUser
    intent: Check a user's clearance for a right
    question: Does a given user have clearance for a right at a client?
  - id: clearanceForEmployee
    intent: Check an employee's clearance for a right
    question: Does an employee have clearance for a right at a client?
  phrasing_ops: 2
  slug: nedap-onsapiclearanceresponse-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The OnsApiScopeResponse API from Nedap — 2 operation(s) for onsapiscoperesponse.
  name: Nedap Ons API Scope Response API
  phrasing_intents:
  - id: scopeForUser
    intent: Get a user's scope for an authorization right
    question: What scope does a particular user have for an Ons authorization right?
  - id: scopeForEmployee
    intent: Get an employee's scope for an authorization right
    question: What scope does an employee have for an Ons authorization right?
  phrasing_ops: 2
  slug: nedap-onsapiscoperesponse-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The onsimport.Run API from Nedap — 22 operation(s) for onsimport.run.
  name: Nedap Onsimport.Run API
  phrasing_intents:
  - id: onsimport.RunAPI.getAll
    intent: List all Ons Import runs
    question: Which Ons Import runs have been created?
  - id: onsimport.RunAPI.create
    intent: Create an Ons Import run
    question: How do I start a new import run?
  - id: onsimport.RunAPI.delete
    intent: Delete an Ons Import run
    question: Can I delete an import run that has already imported records?
  - id: onsimport.RunAPI.getIdList
    intent: Request an ID list for an import run
    question: How do I get a list of IDs from an import run?
  - id: onsimport.RunAPI.getReport
    intent: Request a report for an import run
    question: How do I generate a report for an import run?
  - id: onsimport.RunAPI.getGeneratedReport
    intent: Get an import run's report
    question: Is my import run's report ready?
  - id: onsimport.RunAPI.getStatus
    intent: Get status of an import run
    question: What is the current status of an import run?
  - id: onsimport.RunAPI.getStatusForUpload
    intent: Get status of an import run's upload
    question: Did a particular file upload to my import run pass validation?
  phrasing_ops: 24
  slug: nedap-onsimport-run-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The openehr.ArchetypeWrapper API from Nedap — 10 operation(s) for openehr.archetypewrapper.
  name: Nedap Openehr.Archetype Wrapper API
  phrasing_intents:
  - id: openehr.ArchetypeWrapperAPI.all
    intent: List archetype wrappers
    question: Which archetype wrappers are available in a given format?
  - id: openehr.ArchetypeWrapperAPI.byId
    intent: Get an archetype wrapper
    question: How do I fetch one archetype wrapper by its ID?
  - id: openehr.ArchetypeWrapperAPI.creatable
    intent: List creatable archetype wrappers
    question: Which archetype wrappers can I create in a given format?
  - id: openehr.ArchetypeWrapperAPI.creatableCurrentVersions
    intent: List current-version creatable archetype wrappers
    question: Which current-version archetype wrappers are creatable?
  - id: openehr.ArchetypeWrapperAPI.forClient
    intent: List archetype wrappers for a client
    question: Which archetype wrappers are available to a specific client?
  - id: getV0OpenehrDossierBackChannelUnauthorizedArchetypeWrappers
    intent: List archetype wrappers
    question: What archetype wrappers are available in a given format?
  - id: getV0OpenehrDossierBackChannelUnauthorizedArchetypeWrappersById
    intent: Get a back-channel archetype wrapper
    question: How do I fetch one archetype wrapper for the back-channel dossier service?
  - id: getV0OpenehrDossierBackChannelUnauthorizedArchetypeWrappersCreatable
    intent: List creatable archetypes via unauthorized back-channel
    question: Which archetypes can be created through the unauthorized back-channel dossier endpoint?
  phrasing_ops: 10
  slug: nedap-openehr-archetypewrapper-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The openehr.CarePlanVvtCareProfileLink API from Nedap — 2 operation(s) for openehr.careplanvvtcareprofilelink.
  name: Nedap Openehr.Care Plan Vvt Care Profile Link API
  phrasing_intents:
  - id: openehr.CarePlanVvtCareProfileLinkAPI.linkIds
    intent: Link VVT care profile IDs to care plans
    question: How do I find the care plan IDs behind VVT care profile compositions?
  - id: postV0OpenehrDossierBackChannelUnauthorizedVvtCareProfilesCarePlanLinks
    intent: Link VVT care profile IDs to care plans (back-channel)
    question: Can a back-channel call resolve VVT care profile IDs to care plans?
  phrasing_ops: 2
  slug: nedap-openehr-careplanvvtcareprofilelink-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The openehr.CompositionWrapper API from Nedap — 23 operation(s) for openehr.compositionwrapper.
  name: Nedap Openehr.Composition Wrapper API
  phrasing_intents:
  - id: openehr.CompositionWrapperAPI.all
    intent: List composition wrappers across all clients
    question: How do I list all composition wrappers across every client?
  - id: openehr.CompositionWrapperAPI.createV2
    intent: Create a composition wrapper
    question: How do I create a composition wrapper from a reference model object?
  - id: openehr.CompositionWrapperAPI.deleteMultiple
    intent: Delete several composition wrappers
    question: How do I delete multiple composition wrappers by id?
  - id: openehr.CompositionWrapperAPI.all2
    intent: List composition wrappers (deprecated)
    question: Is there an older deprecated endpoint for listing composition wrappers?
  - id: openehr.CompositionWrapperAPI.byId
    intent: Get a composition wrapper
    question: How do I fetch one composition wrapper by id?
  - id: openehr.CompositionWrapperAPI.updateV2
    intent: Update a composition wrapper
    question: How do I update an existing composition wrapper?
  - id: openehr.CompositionWrapperAPI.delete
    intent: Delete a composition wrapper
    question: How do I delete one composition wrapper by id?
  - id: openehr.CompositionWrapperAPI.compositionVersions
    intent: List versions of a composition
    question: How do I see the version history of a composition?
  phrasing_ops: 31
  slug: nedap-openehr-compositionwrapper-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The openehr.EmployeeGroup API from Nedap — 6 operation(s) for openehr.employeegroup.
  name: Nedap Openehr.Employee Group API
  phrasing_intents:
  - id: openehr.EmployeeGroupAPI.byId
    intent: Get an employee group by ID
    question: How do I look up an employee group by its ID?
  - id: openehr.EmployeeGroupAPI.all
    intent: List all employee groups
    question: Which employee groups exist in the system?
  - id: openehr.EmployeeGroupAPI.byEmployee
    intent: Find employee groups an employee belongs to
    question: Which employee groups is a given employee a member of?
  - id: getV0OpenehrDbUnauthorizedCupidoEmployeeGroupsById
    intent: Get an employee group (cupido path)
    question: How do I fetch an employee group using the cupido database path?
  - id: getV0OpenehrDossierBackChannelUnauthorizedEmployeeGroups
    intent: List employee groups (dossier back channel)
    question: Can I list employee groups through the dossier back channel?
  - id: getV0OpenehrDossierBackChannelUnauthorizedEmployeeGroupsByEmployeeByEmployeeId
    intent: List an employee's past and current groups
    question: Which groups has a specific employee been part of, past or present, per the unauthorized dossier back channel?
  phrasing_ops: 6
  slug: nedap-openehr-employeegroup-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The openehr.ItemTag API from Nedap — 4 operation(s) for openehr.itemtag.
  name: Nedap Openehr.Item Tag API
  phrasing_intents:
  - id: openehr.ItemTagAPI.create
    intent: Tag a composition with a key-value pair
    question: How do I tag a composition with a key and value?
  - id: openehr.ItemTagAPI.delete
    intent: Remove a tag from a composition
    question: How do I remove a tag from a composition?
  - id: postV0OpenehrDossierBackChannelUnauthorizedCompositionWrappersByVersionedCompositionIdItemTags
    intent: Tag a composition via the back-channel endpoint
    question: Can I tag a composition through the back-channel dossier endpoint?
  - id: postV0OpenehrDossierBackChannelUnauthorizedCompositionWrappersByVersionedCompositionIdItemTagsDelete
    intent: Untag a composition via the back-channel endpoint
    question: How do I untag a composition through the back-channel endpoint?
  phrasing_ops: 4
  slug: nedap-openehr-itemtag-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The openehr.MultimediaFile API from Nedap — 8 operation(s) for openehr.multimediafile.
  name: Nedap Openehr.Multimedia File API
  phrasing_intents:
  - id: openehr.MultimediaFileAPI.create
    intent: Upload a multimedia file
    question: How do I upload an image or PDF to store with a patient record?
  - id: openehr.MultimediaFileAPI.byId
    intent: Look up multimedia file metadata
    question: What metadata is stored for a multimedia file?
  - id: openehr.MultimediaFileAPI.download
    intent: Download a stored multimedia file
    question: How do I download the actual file behind a multimedia file?
  - id: openehr.MultimediaFileAPI.thumbnail
    intent: Get a thumbnail of a multimedia file
    question: Can I get a scaled thumbnail of an image file?
  - id: postV0OpenehrDossierBackChannelUnauthorizedMultimediaFiles
    intent: Upload a multimedia file via the back channel
    question: How do I upload a file through the back-channel endpoint?
  - id: getV0OpenehrDossierBackChannelUnauthorizedMultimediaFilesById
    intent: Look up back-channel multimedia file metadata
    question: What metadata does the back channel store for a multimedia file?
  - id: getV0OpenehrDossierBackChannelUnauthorizedMultimediaFilesByIdDownload
    intent: Download a back-channel multimedia file
    question: How do I download a file uploaded through the back channel?
  - id: getV0OpenehrDossierBackChannelUnauthorizedMultimediaFilesByIdThumbnail
    intent: Get a back-channel thumbnail
    question: Can I get a scaled thumbnail of a back-channel file?
  phrasing_ops: 8
  slug: nedap-openehr-multimediafile-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.AccountEntry API from Nedap — 14 operation(s) for payroll.accountentry.
  name: Nedap Payroll.Account Entry API
  phrasing_intents:
  - id: payroll.AccountEntryAPI.byId
    intent: Get one payroll account entry
    question: Can I fetch a single payroll account entry by its id?
  - id: payroll.AccountEntryAPI.byEmployeeAndAccountTypeInPeriod
    intent: Get an employee's account entries for a period
    question: How do I pull all payroll entries for one employee in a date range?
  - id: payroll.AccountEntryAPI.byEmployeeIdAndAccountTypeIdTillDate
    intent: Get an employee's account entries up to a date
    question: Can I get an employee's account entries up to a specific date?
  - id: payroll.AccountEntryAPI.byEmployeeAndAccountType
    intent: Get an employee's account entries for an account type
    question: Which entries make up one employee's pay for a given account type?
  - id: payroll.AccountEntryAPI.byEmployeeInPeriod
    intent: List a month's payroll entries for an employee
    question: Can I see all the payroll account entries earned by an employee in a given pay period?
  - id: payroll.AccountEntryAPI.byEmployeeIdTillDate
    intent: List a single employee's payroll entries up to a date
    question: Can I pull every payroll entry for one employee up to a date?
  - id: payroll.AccountEntryAPI.byEmployee
    intent: Get all account entries for an employee
    question: How do I list every account entry for one employee?
  - id: getV0AdministrationAccountEntriesById
    intent: Get an administration account entry
    question: Can an administrator fetch one account entry by id?
  phrasing_ops: 14
  slug: nedap-payroll-accountentry-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.AccountType API from Nedap — 4 operation(s) for payroll.accounttype.
  name: Nedap Payroll.Account Type API
  phrasing_intents:
  - id: payroll.AccountTypeAPI.all
    intent: List payroll account types
    question: Which account types can I use for payroll?
  - id: payroll.AccountTypeAPI.byId
    intent: Get one payroll account type
    question: What are the details of a specific payroll account type?
  - id: getV0AdministrationAccountTypes
    intent: List payroll account types (v0)
    question: Can I list payroll account types using the v0 administration endpoint?
  - id: getV0AdministrationAccountTypesById
    intent: Retrieve a single payroll account type by ID
    question: What does the account type with a particular ID contain in the administration API?
  phrasing_ops: 4
  slug: nedap-payroll-accounttype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.AccountTypeExpireStatistic API from Nedap — 2 operation(s) for payroll.accounttypeexpirestatistic.
  name: Nedap Payroll.Account Type Expire Statistic API
  phrasing_intents:
  - id: payroll.AccountTypeExpireStatisticAPI.byEmployeeAtDate
    intent: Get an employee's account expiry statistics
    question: How many of an employee's account types expire on a given date?
  - id: getV0AdministrationAccountTypeExpireStatisticsByEmployeeAtDateByEmployeeId
    intent: Get admin account expiry stats for an employee
    question: Can an administrator pull account expiry statistics for an employee?
  phrasing_ops: 2
  slug: nedap-payroll-accounttypeexpirestatistic-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.CollectiveAgreement API from Nedap — 4 operation(s) for payroll.collectiveagreement.
  name: Nedap Payroll.Collective Agreement API
  phrasing_intents:
  - id: payroll.CollectiveAgreementAPI.all
    intent: List all collective agreements
    question: Which collective agreements are available for payroll?
  - id: payroll.CollectiveAgreementAPI.byId
    intent: Get a collective agreement
    question: What does a specific collective agreement contain?
  - id: getV0AdministrationCollectiveAgreements
    intent: List collective agreements (v0 admin)
    question: Which collective agreements exist in the v0 administration endpoint?
  - id: getV0AdministrationCollectiveAgreementsById
    intent: Get a collective agreement via the v0 admin path
    question: What rates and terms does a collective agreement contain?
  phrasing_ops: 4
  slug: nedap-payroll-collectiveagreement-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.CollectiveAgreementAssignment API from Nedap — 6 operation(s) for payroll.collectiveagreementassignment.
  name: Nedap Payroll.Collective Agreement Assignment API
  phrasing_intents:
  - id: payroll.CollectiveAgreementAssignmentAPI.create
    intent: Assign a collective agreement to an employee
    question: How do I assign a collective agreement to an employee?
  - id: payroll.CollectiveAgreementAssignmentAPI.byId
    intent: Get a collective agreement assignment
    question: How is a specific employee assigned to a collective agreement?
  - id: payroll.CollectiveAgreementAssignmentAPI.updateById
    intent: Update a collective agreement assignment
    question: How do I change the end date of an existing collective agreement assignment?
  - id: payroll.CollectiveAgreementAssignmentAPI.removeById
    intent: Delete a collective agreement assignment
    question: How do I remove a collective agreement assignment by its id?
  - id: payroll.CollectiveAgreementAssignmentAPI.byEmployeeId
    intent: List an employee's collective agreement assignments
    question: Which collective agreements are assigned to an employee?
  - id: payroll.CollectiveAgreementAssignmentAPI.removeByEmployeeId
    intent: Remove all collective agreements from an employee
    question: How do I remove every collective agreement assignment from an employee?
  - id: postV0AdministrationCollectiveAgreementAssignments
    intent: Assign a collective agreement to an employee (v0)
    question: How do I assign a collective agreement to an employee through the v0 administration endpoint?
  - id: getV0AdministrationCollectiveAgreementAssignmentsById
    intent: Get a legacy collective agreement assignment
    question: How do I fetch an older version of a collective agreement assignment?
  phrasing_ops: 12
  slug: nedap-payroll-collectiveagreementassignment-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.CollectiveAgreementRule API from Nedap — 4 operation(s) for payroll.collectiveagreementrule.
  name: Nedap Payroll.Collective Agreement Rule API
  phrasing_intents:
  - id: payroll.CollectiveAgreementRuleAPI.byId
    intent: Get a collective agreement rule
    question: How do I look up one collective agreement rule by id?
  - id: payroll.CollectiveAgreementRuleAPI.byCollectiveAgreementId
    intent: List rules for a collective agreement
    question: Which collective agreement rules apply to a given collective agreement?
  - id: getV0AdministrationCollectiveAgreementRulesById
    intent: Get a collective agreement rule (v0 admin)
    question: Can I fetch a collective agreement rule through the v0 administration endpoint?
  - id: getV0AdministrationCollectiveAgreementRulesByCollectiveAgreementIdByCollectiveAgreementId
    intent: List rules for a collective agreement (v0 admin)
    question: Can the v0 administration endpoint list collective agreement rules for a collective agreement?
  phrasing_ops: 4
  slug: nedap-payroll-collectiveagreementrule-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.Contract API from Nedap — 10 operation(s) for payroll.contract.
  name: Nedap Payroll.Contract API
  phrasing_intents:
  - id: payroll.ContractAPI.create
    intent: Create an employee payroll contract
    question: How do I set up a new payroll contract for an employee?
  - id: payroll.ContractAPI.byId
    intent: Get a payroll contract
    question: What are the details of one employee contract?
  - id: payroll.ContractAPI.update
    intent: Update an employee payroll contract
    question: How do I change the end date of an existing contract?
  - id: payroll.ContractAPI.byEmployeeId
    intent: List an employee's contracts
    question: Which contracts exist for a given employee?
  - id: payroll.ContractAPI.streamAll
    intent: Stream all payroll contracts
    question: Can I get every contract in one stream?
  - id: payroll.ContractAPI.streamUpdates
    intent: Stream payroll contract changes since a date
    question: How do I get only the contracts changed since a certain date?
  - id: postV0AdministrationContracts
    intent: Create a payroll contract (v0 admin)
    question: Can I create a contract through the v0 administration endpoint?
  - id: getV0AdministrationContractsById
    intent: Get a payroll contract (v0 admin)
    question: Can I fetch a contract by id using the v0 administration endpoint?
  phrasing_ops: 12
  slug: nedap-payroll-contract-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.ContractType API from Nedap — 4 operation(s) for payroll.contracttype.
  name: Nedap Payroll.Contract Type API
  phrasing_intents:
  - id: payroll.ContractTypeAPI.byId
    intent: Get a payroll contract type
    question: What does a single contract type record contain?
  - id: payroll.ContractTypeAPI.streamAll
    intent: Stream all payroll contract types
    question: Can I stream every contract type at once?
  - id: getV0AdministrationContractTypesById
    intent: Get a contract type (v0)
    question: Can I fetch a contract type through the v0 administration endpoint?
  - id: getV0XstreamContractTypesData
    intent: Stream all contract types (v0)
    question: Can I stream all contract types through the v0 xstream endpoint?
  phrasing_ops: 4
  slug: nedap-payroll-contracttype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.holiday.Holiday API from Nedap — 4 operation(s) for payroll.holiday.holiday.
  name: Nedap Payroll.holiday.Holiday API
  phrasing_intents:
  - id: payroll.holiday.HolidayAPI.all
    intent: List all holidays
    question: What holidays are available in the payroll holiday API?
  - id: payroll.holiday.HolidayAPI.between
    intent: List holidays between two dates
    question: Which holidays fall between two specific dates?
  - id: getV0AdministrationHolidays
    intent: List all holidays (v0)
    question: What holidays does the v0 administration holidays endpoint return?
  - id: getV0AdministrationHolidaysBetween
    intent: List holidays between dates (v0)
    question: Which holidays are valid between two dates on the v0 administration endpoint?
  phrasing_ops: 4
  slug: nedap-payroll-holiday-holiday-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.HourlyWage API from Nedap — 8 operation(s) for payroll.hourlywage.
  name: Nedap Payroll.Hourly Wage API
  phrasing_intents:
  - id: payroll.HourlyWageAPI.byId
    intent: Get one hourly wage rate
    question: What hourly wage is set for a specific rate?
  - id: payroll.HourlyWageAPI.byEmployee
    intent: List hourly wages for an employee
    question: What hourly wage rates does an employee have?
  - id: payroll.HourlyWageAPI.streamAll
    intent: Stream all hourly wage rates
    question: Can I stream every hourly wage rate at once?
  - id: payroll.HourlyWageAPI.streamUpdates
    intent: Stream hourly wage changes since a date
    question: Which hourly wage rates changed since a given date?
  - id: getV0AdministrationHourlyWagesById
    intent: Get an hourly wage (v0 admin)
    question: Can I fetch one hourly wage through the v0 administration endpoint?
  - id: getV0AdministrationHourlyWagesByEmployeeByEmployeeObjectId
    intent: List an employee's hourly wages (v0 admin)
    question: How do I list hourly wages for an employee using the v0 admin endpoint?
  - id: getV0XstreamHourlyWagesData
    intent: Stream all hourly wages (v0 xstream)
    question: Can I stream every hourly wage model through the v0 xstream endpoint?
  - id: getV0XstreamHourlyWagesUpdates
    intent: Stream hourly wage changes (v0 xstream)
    question: Which hourly wage rates changed since a date, via the v0 xstream endpoint?
  phrasing_ops: 8
  slug: nedap-payroll-hourlywage-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.PayableHoursAverage API from Nedap — 8 operation(s) for payroll.payablehoursaverage.
  name: Nedap Payroll.Payable Hours Average API
  phrasing_intents:
  - id: payroll.PayableHoursAverageAPI.onDayOfWeekInPeriod
    intent: Get average payable hours for one day of the week
    question: How many payable hours does an employee average on a Tuesday?
  - id: payroll.PayableHoursAverageAPI.onDaysOfWeekInPeriod
    intent: Average payable hours per day of the week
    question: How many hours does an employee average each weekday?
  - id: payroll.PayableHoursAverageAPI.perDayInPeriod
    intent: Get average payable hours per day
    question: What is the average number of payable hours an employee works each day?
  - id: payroll.PayableHoursAverageAPI.perWeekInPeriod
    intent: Get average payable hours per week
    question: How many payable hours does an employee average per week?
  - id: getV0AdministrationPayableHoursAveragesOnDayOfWeekInPeriodByEmployeeId
    intent: Get one-day-of-week averages (v0 admin)
    question: Can the v0 admin endpoint return payable hours for a single day of the week?
  - id: getV0AdministrationPayableHoursAveragesOnDaysOfWeekInPeriodByEmployeeId
    intent: Average payable hours per day in the period
    question: What is the average payable hours per day for an employee over a period?
  - id: getV0AdministrationPayableHoursAveragesPerDayInPeriodByEmployeeId
    intent: Average payable hours per day in period
    question: How many hours does an employee spend per day on average?
  - id: getV0AdministrationPayableHoursAveragesPerWeekInPeriodByEmployeeId
    intent: Average payable hours per week
    question: What's an employee's average payable hours per week?
  phrasing_ops: 8
  slug: nedap-payroll-payablehoursaverage-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.WorkHoursBalance API from Nedap — 8 operation(s) for payroll.workhoursbalance.
  name: Nedap Payroll.Work Hours Balance API
  phrasing_intents:
  - id: payroll.WorkHoursBalanceAPI.byEmployeeAtDate
    intent: Get an employee's workhour balances on a date
    question: What does an employee owe or have in work hours on a specific date?
  - id: payroll.WorkHoursBalanceAPI.byEmployeeAndAccountTypeAtDate
    intent: Get an employee's work hour balance at a date
    question: What is an employee's accumulated work hours balance for a specific date and account type?
  - id: payroll.WorkHoursBalanceAPI.byEmployeeAndAccountType
    intent: Get an employee's workhour balance for an account type
    question: What is an employee's balance in a specific workhour account type?
  - id: payroll.WorkHoursBalanceAPI.byEmployee
    intent: Get all workhour balances for an employee
    question: What are all the workhour balances an employee has?
  - id: getV0AdministrationWorkHoursBalancesByEmployeeAtDateByEmployeeObjectId
    intent: Get an employee's workhour balances on a date (v0)
    question: What does an employee owe or have in work hours on a specific date, via the v0 admin endpoint?
  - id: getV0AdministrationWorkHoursBalancesByEmployeeWithTypeAtDateByEmployeeObjectId
    intent: Get an employee's work hour balance at a date (v0)
    question: Under the v0 administration endpoint, how do I get a work hour balance for an employee on a date?
  - id: getV0AdministrationWorkHoursBalancesByEmployeeWithTypeByEmployeeObjectId
    intent: Get an employee's work hour balance across account types
    question: Can I get the work hour balance for an employee across all work hours accounts?
  - id: getV0AdministrationWorkHoursBalancesByEmployeeByEmployeeObjectId
    intent: Get all workhour balances for an employee (v0)
    question: What are all the workhour balances an employee has, via the v0 admin endpoint?
  phrasing_ops: 8
  slug: nedap-payroll-workhoursbalance-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The payroll.WorkLoad API from Nedap — 2 operation(s) for payroll.workload.
  name: Nedap Payroll.Work Load API
  phrasing_intents:
  - id: payroll.WorkLoadAPI.byEmployeeInYear
    intent: Get an employee's workload for a year
    question: How many hours did an employee work in a given year?
  - id: getV0AdministrationWorkLoadByEmployeeInYearByEmployeeObjectId
    intent: Get an employee's workload via the v0 admin endpoint
    question: Can the v0 administration endpoint return an employee's workload for a year?
  phrasing_ops: 2
  slug: nedap-payroll-workload-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The PersonalRelationType API from Nedap — 4 operation(s) for personalrelationtype.
  name: Nedap Personal Relation Type API
  phrasing_intents:
  - id: PersonalRelationTypeAPI.all
    intent: List personal relation types (t API)
    question: What personal relation types are available in the t API?
  - id: PersonalRelationTypeAPI.byId
    intent: Get a personal relation type (t API)
    question: How do I look up one personal relation type by id in the t API?
  - id: getV0AdministrationPersonalRelationTypes
    intent: List personal relation types (v0 API)
    question: Which personal relation types exist in the v0 administration API?
  - id: getV0AdministrationPersonalRelationTypesById
    intent: Get a personal relation type (v0 API)
    question: How do I fetch one personal relation type by id in the v0 administration API?
  phrasing_ops: 4
  slug: nedap-personalrelationtype-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The portal.EmployeePortalProfile API from Nedap — 2 operation(s) for portal.employeeportalprofile.
  name: Nedap Portal.Employee Portal Profile API
  phrasing_intents:
  - id: portal.EmployeePortalProfileAPI.byEmployeeId
    intent: Get an employee's portal profile (legacy)
    question: How do I get an employee's portal profile with the legacy endpoint?
  - id: getV0MedewerkerportaalEmployeesByEmployeeIdEmployeePortalProfile
    intent: Get an employee's portal profile (v0)
    question: How do I read an employee's portal profile through the v0 endpoint?
  phrasing_ops: 2
  slug: nedap-portal-employeeportalprofile-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Practitioner API from Nedap — 6 operation(s) for practitioner.
  name: Nedap Practitioner API
  phrasing_intents:
  - id: PractitionerAPI.byAgb
    intent: Look up a practitioner by AGB code
    question: How do I find a practitioner's record from their AGB code?
  - id: PractitionerAPI.byEmployee
    intent: Look up a practitioner by employee ID
    question: How do I find a practitioner from their employee ID?
  - id: PractitionerAPI.search
    intent: Search practitioners by last name
    question: How do I search practitioners by last name?
  - id: getV0AdministrationPractitionersByAgbByAgbcode
    intent: Look up a practitioner by AGB code (v0)
    question: How do I find a practitioner by AGB code using the v0 administration endpoint?
  - id: getV0AdministrationPractitionersByEmployeeByEmployeeId
    intent: Look up a practitioner by employee ID (v0)
    question: How do I find a practitioner by employee ID using the v0 administration endpoint?
  - id: getV0AdministrationPractitionersSearch
    intent: Search practitioners by last name (v0)
    question: How do I search practitioners by last name using the v0 administration endpoint?
  phrasing_ops: 6
  slug: nedap-practitioner-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The PractitionerAgbCode API from Nedap — 4 operation(s) for practitioneragbcode.
  name: Nedap Practitioner Agb Code API
  phrasing_intents:
  - id: PractitionerAgbCodeAPI.byEmployeeId
    intent: List an employee's AGB codes (legacy)
    question: Which AGB codes are assigned to a legacy employee?
  - id: PractitionerAgbCodeAPI.createForEmployeeId
    intent: Assign an AGB code to a staff member
    question: How do I add an AGB code to a doctor's record?
  - id: PractitionerAgbCodeAPI.byEmployeeIdAndAgbId
    intent: Look up a practitioner's AGB code
    question: What AGB code is assigned to a specific employee?
  - id: PractitionerAgbCodeAPI.updateForEmployeeId
    intent: Update an AGB code assigned to an employee (legacy)
    question: How do I change an AGB code already assigned to an employee with the legacy endpoint?
  - id: PractitionerAgbCodeAPI.deleteForEmployeeId
    intent: Remove an AGB code from an employee (legacy)
    question: How do I remove an AGB code from an employee with the legacy endpoint?
  - id: getV0AdministrationEmployeesByEmployeeIdAgbCodes
    intent: List an employee's AGB codes (v0)
    question: Which AGB codes are assigned to an employee in the v0 API?
  - id: postV0AdministrationEmployeesByEmployeeIdAgbCodes
    intent: Assign an AGB code to an employee (v0)
    question: How do I assign an AGB code to an employee in the v0 API?
  - id: getV0AdministrationEmployeesByEmployeeIdAgbCodesByAgbCodeId
    intent: Get a practitioner AGB code (admin v0)
    question: Can I fetch one of a staff member's AGB codes through the admin v0 API?
  phrasing_ops: 10
  slug: nedap-practitioneragbcode-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The PractitionerBigCode API from Nedap — 4 operation(s) for practitionerbigcode.
  name: Nedap Practitioner Big Code API
  phrasing_intents:
  - id: PractitionerBigCodeAPI.byEmployeeId
    intent: List an employee's BIG codes (legacy)
    question: Which BIG codes are assigned to a practitioner in the legacy API?
  - id: PractitionerBigCodeAPI.createForEmployeeId
    intent: Assign a BIG code to an employee (legacy)
    question: How do I assign a new BIG code to a practitioner with the legacy API?
  - id: PractitionerBigCodeAPI.byEmployeeIdAndBigId
    intent: Get one BIG code for an employee (legacy)
    question: What does a specific BIG code assigned to a practitioner contain?
  - id: PractitionerBigCodeAPI.updateForEmployeeId
    intent: Update an employee's BIG code (legacy)
    question: How do I change a BIG code already assigned to a practitioner?
  - id: PractitionerBigCodeAPI.deleteForEmployeeId
    intent: Remove a BIG code from an employee (legacy)
    question: How do I remove a BIG code from a practitioner?
  - id: getV0AdministrationEmployeesByEmployeeIdBigCodes
    intent: List an employee's BIG codes
    question: Which BIG codes are assigned to an employee?
  - id: postV0AdministrationEmployeesByEmployeeIdBigCodes
    intent: Assign a new BIG code to an employee
    question: How do I give an employee a new BIG code?
  - id: getV0AdministrationEmployeesByEmployeeIdBigCodesByBigCodeId
    intent: Get one employee BIG code
    question: What does a specific BIG code assigned to an employee contain?
  phrasing_ops: 10
  slug: nedap-practitionerbigcode-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The PractitionerProfession API from Nedap — 4 operation(s) for practitionerprofession.
  name: Nedap Practitioner Profession API
  phrasing_intents:
  - id: PractitionerProfessionAPI.byEmployeeId
    intent: List an employee's professions (legacy)
    question: Which professions are assigned to an employee in the legacy endpoint?
  - id: PractitionerProfessionAPI.createForEmployeeId
    intent: Add a profession to an employee (legacy)
    question: How do I add a new profession to an employee with the legacy endpoint?
  - id: PractitionerProfessionAPI.byEmployeeIdAndProfessionId
    intent: Get one profession of an employee (legacy)
    question: Can I fetch a single profession assigned to an employee with the legacy endpoint?
  - id: PractitionerProfessionAPI.updateForEmployeeId
    intent: Update an employee's profession (legacy)
    question: How do I change an existing profession on an employee with the legacy endpoint?
  - id: PractitionerProfessionAPI.deleteForEmployeeId
    intent: Remove an employee's profession (legacy)
    question: How do I remove a profession from an employee with the legacy endpoint?
  - id: getV0AdministrationEmployeesByEmployeeIdProfessions
    intent: List an employee's professions (v0)
    question: Which professions are assigned to an employee in the v0 API?
  - id: postV0AdministrationEmployeesByEmployeeIdProfessions
    intent: Give an employee a new profession
    question: How do I add a new profession to an employee?
  - id: getV0AdministrationEmployeesByEmployeeIdProfessionsByProfessionId
    intent: Get one profession of an employee (v0)
    question: Can I fetch a single profession assigned to an employee with the v0 API?
  phrasing_ops: 10
  slug: nedap-practitionerprofession-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The PresenceLog API from Nedap — 13 operation(s) for presencelog.
  name: Nedap Presence Log API
  phrasing_intents:
  - id: PresenceLogAPI.byClientId
    intent: List a client's presence logs
    question: How do I see the presence logs for a client?
  - id: PresenceLogAPI.byEmployeeId
    intent: List an employee's presence logs
    question: How do I pull an employee's presence logs for a date range?
  - id: PresenceLogAPI.byCareOrderId
    intent: List presence logs for a care order
    question: How do I page through the presence logs for a care order?
  - id: PresenceLogAPI.byCareOrderId2
    intent: List presence logs for a care order (deprecated)
    question: Is there an older paginated endpoint for care order presence logs?
  - id: PresenceLogAPI.byId
    intent: Get a presence log
    question: How do I look up one presence log by its id?
  - id: PresenceLogAPI.withCareOrder
    intent: Find a presence log by care order
    question: How do I find a presence log that belongs to a care order?
  - id: PresenceLogAPI.byAgendaOccurrenceId
    intent: List presence logs for an agenda occurrence
    question: How do I see who was present at an agenda occurrence?
  - id: getV0AdministrationClientsByClientIdPresenceLogs
    intent: List a client's presence logs
    question: What presence logs exist for a care client?
  phrasing_ops: 13
  slug: nedap-presencelog-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The ProfileActivityAssignment API from Nedap — 14 operation(s) for profileactivityassignment.
  name: Nedap Profile Activity Assignment API
  slug: nedap-profileactivityassignment-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Referral API from Nedap — 8 operation(s) for referral.
  name: Nedap Referral API
  phrasing_intents:
  - id: ReferralAPI.create
    intent: Create a referral
    question: How do I create a referral for a client?
  - id: ReferralAPI.byId
    intent: Get a referral
    question: Can I look up a referral by its id?
  - id: ReferralAPI.byClient
    intent: List a client's referrals
    question: Which referrals have been made for a client?
  - id: ReferralAPI.getAllReferrerCategories
    intent: List referral referrer categories
    question: What referrer categories and types can I choose from?
  - id: postV0AdministrationReferrals
    intent: Create a referral (v0)
    question: How do I create a referral through the v0 administration endpoint?
  - id: getV0AdministrationReferralsById
    intent: Get a referral (v0)
    question: Can I fetch a referral by id through the v0 administration endpoint?
  - id: getV0AdministrationReferralsByClientByClientId
    intent: List referrals of a client via v0 administration
    question: Which referrals does a client have in the v0 administration endpoint?
  - id: getV0AdministrationReferralsCategories
    intent: List referral categories
    question: What referral categories are available for referring clients?
  phrasing_ops: 8
  slug: nedap-referral-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Skn API from Nedap — 2 operation(s) for skn.
  name: Nedap Skn API
  phrasing_intents:
  - id: SknAPI.byId
    intent: Get a student number (Skn)
    question: How do I look up a student number by its id?
  - id: getV0AdministrationSknsById
    intent: Get a student number via the v0 administration path
    question: Can I fetch a student number through the v0 administration endpoint?
  phrasing_ops: 2
  slug: nedap-skn-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The status.ApplicationStatus API from Nedap — 2 operation(s) for status.applicationstatus.
  name: Nedap Status.Application Status API
  phrasing_intents:
  - id: status.ApplicationStatusAPI.get
    intent: Get the application status
    question: Is the application up and running right now?
  - id: getV0AdministrationStatusApplication
    intent: Get the v0 application status
    question: Can I read the v0 administration application status?
  phrasing_ops: 2
  slug: nedap-status-applicationstatus-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The survey.Answer API from Nedap — 2 operation(s) for survey.answer.
  name: Nedap Survey.Answer API
  phrasing_intents:
  - id: survey.AnswerAPI.delete
    intent: Delete a survey answer
    question: How do I delete a survey answer by its ID?
  - id: deleteV0AdministrationSurveyAnswerById
    intent: Delete a survey answer (v0 admin)
    question: Can I delete a survey answer through the v0 administration endpoint?
  phrasing_ops: 2
  slug: nedap-survey-answer-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The survey.AnswerDefinitionGroup API from Nedap — 4 operation(s) for survey.answerdefinitiongroup.
  name: Nedap Survey.Answer Definition Group API
  phrasing_intents:
  - id: survey.AnswerDefinitionGroupAPI.all
    intent: List answer definition groups (legacy)
    question: What answer definition groups exist in the legacy survey answer definition group API?
  - id: survey.AnswerDefinitionGroupAPI.create
    intent: Create an answer definition group (legacy)
    question: How do I create a new answer definition group through the legacy API?
  - id: survey.AnswerDefinitionGroupAPI.byId
    intent: Get an answer definition group (legacy)
    question: How do I fetch one answer definition group by id on the legacy API?
  - id: survey.AnswerDefinitionGroupAPI.update
    intent: Update an answer definition group (legacy)
    question: How do I change the questions on an existing answer definition group?
  - id: getV0AdministrationSurveyAnswerDefinitionGroups
    intent: List answer definition groups (v0 admin)
    question: Which answer definition groups are available in the v0 administration API?
  - id: postV0AdministrationSurveyAnswerDefinitionGroups
    intent: Create an answer definition group
    question: How do I group related answer options in a survey?
  - id: getV0AdministrationSurveyAnswerDefinitionGroupsById
    intent: Get an answer definition group
    question: What answer definitions are in a survey answer definition group?
  - id: putV0AdministrationSurveyAnswerDefinitionGroupsById
    intent: Update an answer definition group (v0 admin)
    question: How do I change the answer definitions on an existing answer definition group?
  phrasing_ops: 8
  slug: nedap-survey-answerdefinitiongroup-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The survey.GroupAnswer API from Nedap — 2 operation(s) for survey.groupanswer.
  name: Nedap Survey.Group Answer API
  phrasing_intents:
  - id: survey.GroupAnswerAPI.byId
    intent: Get a survey group answer
    question: Can I fetch one survey group answer by its id?
  - id: getV0AdministrationSurveyGroupAnswersById
    intent: Get an administration survey group answer
    question: Can I fetch an administration survey group answer by id?
  phrasing_ops: 2
  slug: nedap-survey-groupanswer-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The survey.Survey API from Nedap — 6 operation(s) for survey.survey.
  name: Nedap Survey.Survey API
  phrasing_intents:
  - id: survey.SurveyAPI.all
    intent: List surveys (legacy path)
    question: How do I list all surveys using the legacy /t/survey path?
  - id: survey.SurveyAPI.create
    intent: Create a survey (legacy path)
    question: How do I create a new survey on the legacy /t/survey path?
  - id: survey.SurveyAPI.byId
    intent: Get a survey (legacy path)
    question: How do I fetch one survey by id on the legacy /t/survey path?
  - id: survey.SurveyAPI.update
    intent: Update a survey (legacy path)
    question: How do I update an existing survey on the legacy /t/survey path?
  - id: survey.SurveyAPI.delete
    intent: Delete a survey (legacy path)
    question: How do I delete a survey on the legacy /t/survey path?
  - id: survey.SurveyAPI.creatableSurveysByEmployee
    intent: List surveys a user can create (legacy path)
    question: Which surveys can a given employee create on the legacy /t/survey path?
  - id: getV0AdministrationSurveySurveys
    intent: List surveys (v0 path)
    question: How do I list all surveys using the v0 administration path?
  - id: postV0AdministrationSurveySurveys
    intent: Create a survey
    question: How do I create a new employee survey?
  phrasing_ops: 12
  slug: nedap-survey-survey-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The survey.SurveyResult API from Nedap — 10 operation(s) for survey.surveyresult.
  name: Nedap Survey.Survey Result API
  phrasing_intents:
  - id: survey.SurveyResultAPI.create
    intent: Submit a completed survey result
    question: How do I record a completed survey result for an employee?
  - id: survey.SurveyResultAPI.byId
    intent: Get a survey result
    question: What answers were given in a particular survey result?
  - id: survey.SurveyResultAPI.update
    intent: Update a survey result
    question: Can I change the answers in a survey result after it's submitted?
  - id: survey.SurveyResultAPI.delete
    intent: Delete a survey result
    question: Can I delete a survey result I submitted by mistake?
  - id: survey.SurveyResultAPI.duplicate
    intent: Duplicate a survey result
    question: How do I make a copy of an employee's survey result?
  - id: survey.SurveyResultAPI.bySurveyId
    intent: List survey results for a survey
    question: Which employees completed a particular survey?
  - id: survey.SurveyResultAPI.byClientId
    intent: List survey results for a client
    question: Which survey results belong to a client?
  - id: postV0AdministrationSurveyResult
    intent: Submit a survey result (v0 admin)
    question: How do I submit a survey result through the v0 administration API?
  phrasing_ops: 14
  slug: nedap-survey-surveyresult-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The tasque.CareTaskGroup API from Nedap — 4 operation(s) for tasque.caretaskgroup.
  name: Nedap Tasque.Care Task Group API
  phrasing_intents:
  - id: tasque.CareTaskGroupAPI.create
    intent: Create a care task group
    question: How do I create a care task group for a care pathway?
  - id: tasque.CareTaskGroupAPI.byId
    intent: Get a care task group
    question: What rights and active status does a care task group have?
  - id: tasque.CareTaskGroupAPI.update
    intent: Update a care task group
    question: How do I rename an existing care task group?
  - id: tasque.CareTaskGroupAPI.delete
    intent: Delete a care task group
    question: How do I delete a care task group?
  - id: postV0TakenCareTaskGroups
    intent: Create a care task group (v0)
    question: How do I create a care task group through the v0 endpoint?
  - id: getV0TakenCareTaskGroupsById
    intent: Get a care task group (v0)
    question: What does the v0 endpoint return for a care task group?
  - id: putV0TakenCareTaskGroupsById
    intent: Update a care task group via v0
    question: How do I change the name or hierarchy path of an existing care task group in the v0 taken API?
  - id: deleteV0TakenCareTaskGroupsById
    intent: Delete a care task group (v0)
    question: How do I delete a care task group through the v0 endpoint?
  phrasing_ops: 8
  slug: nedap-tasque-caretaskgroup-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The tasque.CareTaskGroupStatus API from Nedap — 2 operation(s) for tasque.caretaskgroupstatus.
  name: Nedap Tasque.Care Task Group Status API
  phrasing_intents:
  - id: tasque.CareTaskGroupStatusAPI.all
    intent: List care task group statuses
    question: Which care task group statuses exist in the care task group status API?
  - id: getV0TakenCareTaskGroupStatuses
    intent: List taken care task group statuses
    question: What care task group statuses have been taken?
  phrasing_ops: 2
  slug: nedap-tasque-caretaskgroupstatus-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The tasque.CareTaskOccurrence API from Nedap — 38 operation(s) for tasque.caretaskoccurrence.
  name: Nedap Tasque.Care Task Occurrence API
  phrasing_intents:
  - id: tasque.CareTaskOccurrenceAPI.byId
    intent: Get a Tasque care task occurrence
    question: What are the details of one care task occurrence in the Tasque service?
  - id: tasque.CareTaskOccurrenceAPI.destroyFollowing
    intent: Delete a care task occurrence and all later ones
    question: How do I delete a care task occurrence and every occurrence after it?
  - id: tasque.CareTaskOccurrenceAPI.destroyIncidentally
    intent: Delete a care task occurrence
    question: How do I delete one care task occurrence?
  - id: tasque.CareTaskOccurrenceAPI.finish
    intent: Mark a care task occurrence as finished
    question: How do I mark a care task occurrence as finished?
  - id: tasque.CareTaskOccurrenceAPI.nextById
    intent: Find the next date of a care task occurrence
    question: When is the next occurrence of a care task?
  - id: tasque.CareTaskOccurrenceAPI.destroyNextFollowing
    intent: Delete the next care task occurrence and all later ones
    question: How do I delete the next occurrence of a care task and everything after it?
  - id: tasque.CareTaskOccurrenceAPI.destroyNextIncidentally
    intent: Delete a care task occurrence
    question: How do I delete a care task occurrence that was scheduled by mistake?
  - id: tasque.CareTaskOccurrenceAPI.updateNextFollowing
    intent: Update a care task occurrence and all following ones
    question: How do I change a recurring care task occurrence and every occurrence after it?
  phrasing_ops: 38
  slug: nedap-tasque-caretaskoccurrence-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The tasque.CareTaskSeries API from Nedap — 2 operation(s) for tasque.caretaskseries.
  name: Nedap Tasque.Care Task Series API
  phrasing_intents:
  - id: tasque.CareTaskSeriesAPI.create
    intent: Create a recurring care task series
    question: How do I schedule a recurring care task for a client?
  - id: postV0TakenCareTaskSeries
    intent: Create a care task series via the taken endpoint
    question: Is there a v0 endpoint for creating care task series?
  phrasing_ops: 2
  slug: nedap-tasque-caretaskseries-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The Team API from Nedap — 22 operation(s) for team.
  name: Nedap Team API
  phrasing_intents:
  - id: TeamAPI.byEmployeeId
    intent: List teams an employee belongs to
    question: Which teams is a given employee a member of?
  - id: TeamAPI.all
    intent: List all teams
    question: What teams exist in the organization?
  - id: TeamAPI.byId
    intent: Get a team by id
    question: How do I look up one team's details by its id?
  - id: TeamAPI.byCode
    intent: Look up a team by its code
    question: How do I find a team when I only have its code?
  - id: TeamAPI.multiple
    intent: Get several teams by id
    question: Can I fetch multiple teams at once by their ids?
  - id: TeamAPI.lastVisitedByUserId
    intent: List a user's most recently visited teams
    question: Which teams has a particular user visited most recently?
  - id: TeamAPI.scopedByUserId
    intent: List a user's scoped teams
    question: Which teams can a user see based on their access scope?
  - id: TeamAPI.agendaEnabled
    intent: List teams with agendas enabled
    question: Which teams have team agendas turned on?
  phrasing_ops: 22
  slug: nedap-team-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The TeamAddress API from Nedap — 4 operation(s) for teamaddress.
  name: Nedap Team Address API
  phrasing_intents:
  - id: TeamAddressAPI.create
    intent: Create a team address
    question: How do I add a home address for a team member?
  - id: TeamAddressAPI.byId
    intent: Get a team address
    question: What is the postal address on file for a team member?
  - id: TeamAddressAPI.updateById
    intent: Update a team address
    question: How do I change the phone number on a team address?
  - id: TeamAddressAPI.delete
    intent: Delete a team address
    question: How do I remove a team address?
  - id: postV0AdministrationTeamAddresses
    intent: Create a team address (v0)
    question: How do I create a team address through the v0 administration endpoint?
  - id: getV0AdministrationTeamAddressesById
    intent: Get a team address (v0)
    question: What does the v0 API return for a team address?
  - id: putV0AdministrationTeamAddressesById
    intent: Update a TeamAddress
    question: How do I change a person's postal address in TeamAddress?
  - id: deleteV0AdministrationTeamAddressesById
    intent: Delete a team address (v0)
    question: How do I delete a team address through the v0 administration endpoint?
  phrasing_ops: 8
  slug: nedap-teamaddress-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The TeamAssignment API from Nedap — 12 operation(s) for teamassignment.
  name: Nedap Team Assignment API
  phrasing_intents:
  - id: TeamAssignmentAPI.byEmployeeId
    intent: List an employee's team assignments
    question: Which teams has a given employee been assigned to?
  - id: TeamAssignmentAPI.createForEmployeeId
    intent: Assign a team to an employee
    question: How do I assign a new team to an employee?
  - id: TeamAssignmentAPI.byEmployeeIdAndAssignmentId
    intent: Get one employee team assignment
    question: What team and dates does one specific team assignment for an employee cover?
  - id: TeamAssignmentAPI.updateForEmployeeId
    intent: Change an employee team assignment
    question: How do I change the dates of an existing team assignment for an employee?
  - id: TeamAssignmentAPI.removeForEmployeeId
    intent: Remove an employee team assignment
    question: How do I remove a team assignment from an employee?
  - id: TeamAssignmentAPI.byId
    intent: Get a team assignment by id
    question: What team and dates does a team assignment cover?
  - id: TeamAssignmentAPI.streamAll
    intent: Stream all team assignments
    question: How do I get every team assignment in the system as a stream?
  - id: TeamAssignmentAPI.streamDeletes
    intent: Stream deleted team assignments
    question: How do I get team assignments that were deleted since a certain date?
  phrasing_ops: 18
  slug: nedap-teamassignment-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The toezicht.Audit API from Nedap — 2 operation(s) for toezicht.audit.
  name: Nedap Toezicht.Audit API
  phrasing_intents:
  - id: toezicht.AuditAPI.streamExport
    intent: Export auditing activity for a period
    question: How do I export audit logs for a date range?
  - id: getV0AuditingExport
    intent: Export audits as JSON for a time period
    question: How do I get a JSON export of Nedap Toezicht audits between two dates?
  phrasing_ops: 2
  slug: nedap-toezicht-audit-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The transport.ClientTransport API from Nedap — 2 operation(s) for transport.clienttransport.
  name: Nedap Transport.Client Transport API
  phrasing_intents:
  - id: transport.ClientTransportAPI.byClientIdAtDate
    intent: Get a client's transport client transport for a date
    question: What transport client transport did a client have on a given date?
  - id: getV0AdministrationTransportClientTransportByClientByClientId
    intent: Get a client's transport client transport via v0 admin
    question: Can I fetch a client's transport client transport through the v0 administration endpoint?
  phrasing_ops: 2
  slug: nedap-transport-clienttransport-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The TreatmentLocation API from Nedap — 2 operation(s) for treatmentlocation.
  name: Nedap Treatment Location API
  phrasing_intents:
  - id: TreatmentLocationAPI.byId
    intent: Get a treatment location
    question: What details are stored for a treatment location?
  - id: getV0AdministrationTreatmentLocationsById
    intent: Get a treatment location (v0 admin)
    question: Can I fetch a treatment location through the v0 administration endpoint?
  phrasing_ops: 2
  slug: nedap-treatmentlocation-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The User API from Nedap — 28 operation(s) for user.
  name: Nedap User API
  phrasing_intents:
  - id: UserAPI.create
    intent: Create a user from an employee record
    question: How do I create a user account from an employee's record in Shield?
  - id: UserAPI.byId
    intent: Get a user by ID
    question: What team and mobile number does a user have?
  - id: UserAPI.update
    intent: Update a user's record
    question: How do I change a user's dashboard profile?
  - id: UserAPI.delete
    intent: Delete a user
    question: How do I delete a user account?
  - id: UserAPI.lastVisitedLocations
    intent: List a user's last visited locations
    question: Which locations has a user visited most recently?
  - id: UserAPI.changePassword
    intent: Change a user's password
    question: How do I reset a user's password?
  - id: UserAPI.getUserStatus
    intent: Check a user's login status
    question: Is a user allowed to log in?
  - id: UserAPI.viewableLocations
    intent: List a user's viewable locations
    question: Which locations can a user view?
  phrasing_ops: 32
  slug: nedap-user-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The VehicleAssignmentModel API from Nedap — 4 operation(s) for vehicleassignmentmodel.
  name: Nedap Vehicle Assignment Model API
  phrasing_intents:
  - id: VehicleAssignmentModelAPI.byEmployeeId
    intent: Get an employee's vehicle assignment
    question: Which company car is assigned to a particular employee?
  - id: VehicleAssignmentModelAPI.createOrUpdateVehicleAssignments
    intent: Assign a vehicle to an employee
    question: How do I assign a company car to an employee?
  - id: VehicleAssignmentModelAPI.removeVehicleAssignment
    intent: Remove an employee's vehicle assignment
    question: How do I take away a company car from an employee?
  - id: getV0AdministrationAuthorizedEmployeesByEmployeeIdVehicle
    intent: Get an employee's vehicle assignment (admin)
    question: As an admin, how do I see an employee's vehicle assignment?
  - id: putV0AdministrationAuthorizedEmployeesByEmployeeIdVehicle
    intent: Assign a vehicle to an employee (admin)
    question: As an admin, how do I assign a company car to an employee?
  - id: deleteV0AdministrationAuthorizedEmployeesByEmployeeIdVehicleByVehicleAssignmentId
    intent: Remove an employee's vehicle assignment (admin)
    question: As an admin, how do I take away a company car from an employee?
  phrasing_ops: 6
  slug: nedap-vehicleassignmentmodel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The WeeksheetProfile API from Nedap — 6 operation(s) for weeksheetprofile.
  name: Nedap Weeksheet Profile API
  phrasing_intents:
  - id: WeeksheetProfileAPI.byEmployeeId
    intent: Get a staff member's weeksheet profile
    question: What weeksheet profile is set for a particular employee?
  - id: WeeksheetProfileAPI.deleteByEmployeeId
    intent: Delete a staff member's weeksheet profile
    question: How do I remove a staff member's weeksheet profile?
  - id: WeeksheetProfileAPI.updateByEmployeeIdAndWeeksheetProfileId
    intent: Update a staff member's weeksheet profile
    question: Can I change the weeksheet profile for one employee?
  - id: WeeksheetProfileAPI.getAllWeeksheetProfiles
    intent: List all weeksheet profiles
    question: Which weeksheet profiles are defined in the system?
  - id: getV0AdministrationEmployeesByEmployeeIdWeeksheetProfile
    intent: Get a person's weeksheet profile
    question: Which weeksheet profile is set for a given employee?
  - id: deleteV0AdministrationEmployeesByEmployeeIdWeeksheetProfile
    intent: Remove a person's weeksheet profile
    question: How do I clear a team member's weeksheet profile?
  - id: putV0AdministrationEmployeesByEmployeeIdWeeksheetProfileByWeeksheetProfileId
    intent: Update a staff member's weeksheet profile (v0)
    question: Can I change a staff member's weeksheet profile in the v0 administration path?
  - id: getV0AdministrationWeeksheetProfiles
    intent: List all weeksheet profiles (v0)
    question: Which weeksheet profiles are defined in the v0 administration path?
  phrasing_ops: 8
  slug: nedap-weeksheetprofile-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The whismur.CareProviderSetting API from Nedap — 2 operation(s) for whismur.careprovidersetting.
  name: Nedap Whismur.Care Provider Setting API
  phrasing_intents:
  - id: whismur.CareProviderSettingAPI.all
    intent: Get Whismur speech-to-text settings
    question: What Whismur speech-to-text settings does my care organization have?
  - id: getV0WhismurSettings
    intent: Get whismur speech settings
    question: Which speech-to-text settings does whismur use?
  phrasing_ops: 2
  slug: nedap-whismur-careprovidersetting-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The wlz.WlzZorglegitimatie API from Nedap — 4 operation(s) for wlz.wlzzorglegitimatie.
  name: Nedap Wlz.Wlz Zorglegitimatie API
  phrasing_intents:
  - id: wlz.WlzZorglegitimatieAPI.create
    intent: Create a Wlz Zorglegitimatie
    question: How do I create a Wlz Zorglegitimatie for a client?
  - id: wlz.WlzZorglegitimatieAPI.byId
    intent: Get a Wlz Zorglegitimatie
    question: What does a Wlz Zorglegitimatie contain?
  - id: wlz.WlzZorglegitimatieAPI.delete
    intent: Delete a Wlz Zorglegitimatie
    question: Can I delete a Wlz Zorglegitimatie?
  - id: postV0AdministrationWlzZorglegitimaties
    intent: Create a Wlz Zorglegitimatie (v0)
    question: Can I create a Wlz Zorglegitimatie through the v0 administration endpoint?
  - id: getV0AdministrationWlzZorglegitimatiesById
    intent: Get a Wlz Zorglegitimatie (v0)
    question: Can I fetch a Wlz Zorglegitimatie through the v0 administration endpoint?
  - id: deleteV0AdministrationWlzZorglegitimatiesById
    intent: Delete a WLZ medical care legitimacy
    question: Can I delete a WLZZorglegitimatie record?
  phrasing_ops: 6
  slug: nedap-wlz-wlzzorglegitimatie-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The wmo.WmoZorglegitimatie API from Nedap — 4 operation(s) for wmo.wmozorglegitimatie.
  name: Nedap Wmo.Wmo Zorglegitimatie API
  phrasing_intents:
  - id: wmo.WmoZorglegitimatieAPI.create
    intent: Create a Wmo Zorglegitimatie
    question: How do I create a Wmo Zorglegitimatie for a client?
  - id: wmo.WmoZorglegitimatieAPI.byId
    intent: Get a Wmo Zorglegitimatie
    question: What does a specific Wmo Zorglegitimatie contain?
  - id: wmo.WmoZorglegitimatieAPI.delete
    intent: Delete a Wmo Zorglegitimatie
    question: How do I delete a Wmo Zorglegitimatie?
  - id: postV0AdministrationWmoZorglegitimaties
    intent: Create a Wmo Zorglegitimatie (v0)
    question: Can I create a Wmo Zorglegitimatie through the v0 administration endpoint?
  - id: getV0AdministrationWmoZorglegitimatiesById
    intent: Get a Wmo Zorglegitimatie (v0)
    question: Can I fetch a Wmo Zorglegitimatie through the v0 administration endpoint?
  - id: deleteV0AdministrationWmoZorglegitimatiesById
    intent: Delete a Wmo zorglegitimatie by id
    question: Can I permanently erase a Wmo zorglegitimatie that was registered by mistake?
  phrasing_ops: 6
  slug: nedap-wmo-wmozorglegitimatie-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The worksheet.Worksheet API from Nedap — 2 operation(s) for worksheet.worksheet.
  name: Nedap Worksheet.Worksheet API
  phrasing_intents:
  - id: worksheet.WorksheetAPI.generate
    intent: Get an employee's worksheet as PDF
    question: Can I download an employee's timesheet worksheet as a PDF?
  - id: getV0AdministrationWorksheetsByEmployeeId
    intent: Get an employee's worksheet as PDF
    question: Can I export an employee's worksheet for a given pay period?
  phrasing_ops: 2
  slug: nedap-worksheet-worksheet-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The zorgdomein_module.BundleWrapper API from Nedap — 2 operation(s) for zorgdomein_module.bundlewrapper.
  name: Nedap Zorgdomein Module.Bundle Wrapper API
  phrasing_intents:
  - id: zorgdomein_module.BundleWrapperAPI.createByWrapper
    intent: Create a bundle wrapper from a FHIR R3 bundle
    question: How do I wrap an existing FHIR R3 bundle in a JSON object?
  - id: postV0ZorgdomeinModuleCupidoFhirR3BundleWrapper
    intent: Create a bundle wrapper via the v0 endpoint
    question: Can I create a bundle wrapper using the v0 path?
  phrasing_ops: 2
  slug: nedap-zorgdomein-module-bundlewrapper-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The zorgmail_module.DiagnosticProcedure API from Nedap — 2 operation(s) for zorgmail_module.diagnosticprocedure.
  name: Nedap Zorgmail Module.Diagnostic Procedure API
  phrasing_intents:
  - id: zorgmail_module.DiagnosticProcedureAPI.search
    intent: List lab results for a client
    question: Where can I see a patient's lab results in Zorgmail?
  - id: getV0ZorgmailConnectorClientsByClientIdDiagnosticProcedures
    intent: List lab results via the v0 connector
    question: Is there an older v0 connector path for lab results?
  phrasing_ops: 2
  slug: nedap-zorgmail-module-diagnosticprocedure-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The zorgmail_module.ZorgmailMailboxDto API from Nedap — 2 operation(s) for zorgmail_module.zorgmailmailboxdto.
  name: Nedap Zorgmail Module.Zorgmail Mailbox Dto API
  phrasing_intents:
  - id: zorgmail_module.ZorgmailMailboxDtoAPI.validate
    intent: Validate Zorgmail mailbox credentials
    question: Are the Zorgmail credentials I entered valid?
  - id: postV0ZorgmailModuleCupidoZorgmailCredentialsValidate
    intent: Validate Zorgmail mailbox credentials (v0)
    question: Is there a v0 endpoint for validating Zorgmail credentials?
  phrasing_ops: 2
  slug: nedap-zorgmail-module-zorgmailmailboxdto-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The zpm.CareOrderZpmDetails API from Nedap — 4 operation(s) for zpm.careorderzpmdetails.
  name: Nedap Zpm.Care Order Zpm Details API
  phrasing_intents:
  - id: zpm.CareOrderZpmDetailsAPI.create
    intent: Create ZPM detail records for a care order
    question: How do I create ZPM detail records for a care order in the old endpoint?
  - id: zpm.CareOrderZpmDetailsAPI.byCareOrderId
    intent: Get ZPM detail records for a care order
    question: What ZPM detail records exist for a care order?
  - id: postV0AdministrationZpmCareOrders
    intent: Create ZPM detail records for a care order (v0)
    question: How do I create ZPM detail records for a care order using the v0 administration endpoint?
  - id: getV0AdministrationZpmCareOrdersByCareOrderId
    intent: Get ZPM detail records for a care order (v0)
    question: What ZPM detail records exist for a care order in the v0 administration API?
  phrasing_ops: 4
  slug: nedap-zpm-careorderzpmdetails-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The zpm.ZpmGbggzProfiel API from Nedap — 2 operation(s) for zpm.zpmgbggzprofiel.
  name: Nedap Zpm.Zpm Gbggz Profiel API
  phrasing_intents:
  - id: zpm.ZpmGbggzProfielAPI.getAll
    intent: List ZPM GB-ggz profiles
    question: What GB-ggz profiles are available for ZPM?
  - id: getV0AdministrationZpmGbggzProfielen
    intent: List ZPM GB-ggz profiles (v0 admin)
    question: Which ZPM GB-ggz profiles does the v0 administration endpoint return?
  phrasing_ops: 2
  slug: nedap-zpm-zpmgbggzprofiel-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The zpm.ZpmSetting API from Nedap — 2 operation(s) for zpm.zpmsetting.
  name: Nedap Zpm.Zpm Setting API
  phrasing_intents:
  - id: zpm.ZpmSettingAPI.getAll
    intent: List all ZPM settings (v1)
    question: What ZPM settings are configured in the v1 API?
  - id: getV0AdministrationZpmSettings
    intent: List all ZPM settings (v0)
    question: Which ZPM settings does the v0 administration endpoint return?
  phrasing_ops: 2
  slug: nedap-zpm-zpmsetting-api
- baseURL: https://api.ons.io
  baseurl_source: declared
  description: The zpm.ZpmZorglabel API from Nedap — 2 operation(s) for zpm.zpmzorglabel.
  name: Nedap Zpm.Zpm Zorglabel API
  phrasing_intents:
  - id: zpm.ZpmZorglabelAPI.getAll
    intent: List ZPM zorglabels (legacy)
    question: What zorglabels are available in the legacy zpm endpoint?
  - id: getV0AdministrationZpmZorglabels
    intent: List ZPM zorglabels (v0 admin)
    question: Which zorglabels exist in the v0 administration API?
  phrasing_ops: 2
  slug: nedap-zpm-zpmzorglabel-api
- baseURL: https://api.nedapretail.com
  baseurl_source: declared
  description: The Bank Account API from Nedap — 6 operation(s) for bank account.
  name: Nedap Bank Account API
  phrasing_intents:
  - id: BankAccountAPI.byClientId
    intent: Get a client's bank account
    question: What bank account is on file for a client?
  - id: BankAccountAPI.streamAll
    intent: Stream all bank accounts
    question: Can I stream every bank account in the system?
  - id: BankAccountAPI.streamUpdates
    intent: Stream bank account updates since a date
    question: Which bank accounts were updated since a given date?
  - id: getV0AdministrationClientsByClientIdBankAccount
    intent: Get a client's bank account (v0)
    question: What bank account is on file for a client in the v0 administration API?
  - id: getV0XstreamBankAccountsData
    intent: Stream all bank account records
    question: Can I stream every bank account record on Xstream as it comes in?
  - id: getV0XstreamBankAccountsUpdates
    intent: Stream bank accounts updated since a date
    question: Can I fetch only the bank accounts that changed since a certain time?
  phrasing_ops: 6
  slug: nedap-bank-account-api
- baseURL: https://api.nedapretail.com
  baseurl_source: declared
  description: The Hour Type API from Nedap — 8 operation(s) for hour type.
  name: Nedap Hour Type API
  phrasing_intents:
  - id: HourTypeAPI.byExpertiseProfileId
    intent: List hour types for an expertise profile
    question: Which hour types are available for a given expertise profile?
  - id: HourTypeAPI.all
    intent: List all hour types
    question: What hour types are available across the system?
  - id: HourTypeAPI.byId
    intent: Get one hour type by id
    question: How do I look up a single hour type by its id?
  - id: HourTypeAPI.multiple
    intent: Get several hour types by id
    question: Can I fetch multiple hour types at once by their ids?
  - id: getV0AdministrationExpertiseProfilesByExpertiseProfilesIdHourTypes
    intent: Get the hour types in a profile
    question: Which hour types belong to an expertise profile?
  - id: getV0AdministrationHourTypes
    intent: List all hour types (v0)
    question: What hour types are available in the v0 admin API?
  - id: getV0AdministrationHourTypesById
    intent: Get one hour type by id (v0)
    question: How do I look up a single hour type by id in the v0 admin API?
  - id: getV0AdministrationHourTypesMultiple
    intent: Get several hour types by id
    question: How do I fetch a list of hour types from their ids?
  phrasing_ops: 8
  slug: nedap-hour-type-api
artifact_total: 281
asyncapis:
- description: ''
  name: Nedap Ons Webhooks
  slug: nedap-ons-webhooks
common:
- group: other
  href: https://artifacts.apis.io/nedap/capabilities/nedap-capability-edges.yml
  title: Nedap Business Capability Map
  type: CapabilityMap
  url: capabilities/nedap-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/nedap/security/nedap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nedap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nedap/security/nedap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nedap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nedap.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ons-api.nl/english/english.html
- group: docs
  title: ''
  type: Documentation
  url: https://ons-api.nl/english/technical/technical.html
- group: docs
  title: ''
  type: APIReference
  url: https://ons-api.nl/english/technical/APIS.html
- group: start
  title: ''
  type: GettingStarted
  url: https://ons-api.nl/english/integration_process/Integration_process.html
- group: start
  title: ''
  type: SignUp
  url: https://api-dashboard.ons.io/intake
- group: operate
  title: ''
  type: Support
  url: https://support.nedap-ons.nl/
- group: operate
  title: ''
  type: Roadmap
  url: https://portal.productboard.com/za1bhxsuikno2tvic9kvcryd
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nedap
- group: company
  title: ''
  type: Blog
  url: https://www.nedap.com/en/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nedap.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nedap.com/en/privacy-statement-disclaimer
- group: auth
  title: ''
  type: Security
  url: https://www.nedap.com/en/coordinated-vulnerability-disclosure-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://support.nedap-ons.nl/
- group: operate
  title: ''
  type: Deprecation
  url: https://ons-api.nl/english/technical/APIS-deprecated.html
- group: build
  href: https://artifacts.apis.io/nedap/packages/nedap-packages.yml
  title: ''
  type: Packages
  url: packages/nedap-packages.yml
- group: build
  href: https://artifacts.apis.io/nedap/packages/nedap-packages.yml
  title: ''
  type: SDKs
  url: packages/nedap-packages.yml
- group: agent
  href: https://artifacts.apis.io/nedap/well-known/nedap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nedap-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nedap/well-known/nedap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nedap-security.txt
- group: agent
  href: https://artifacts.apis.io/nedap/llms/nedap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nedap-llms.txt
- group: other
  href: https://artifacts.apis.io/nedap/overlays/nedap-ons-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nedap-ons-overlay.yaml
- group: design
  href: https://artifacts.apis.io/nedap/conformance/nedap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nedap-conformance.yml
- group: design
  href: https://artifacts.apis.io/nedap/errors/nedap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nedap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nedap/lifecycle/nedap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nedap-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nedap/changelog/nedap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nedap-changelog.yml
- group: auth
  href: https://artifacts.apis.io/nedap/authentication/nedap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nedap-authentication.yml
- group: design
  href: https://artifacts.apis.io/nedap/conventions/nedap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nedap-conventions.yml
- group: start
  href: https://artifacts.apis.io/nedap/sandbox/nedap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nedap-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nedap/data-model/nedap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nedap-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/nedap/plans/nedap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nedap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nedap/rate-limits/nedap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nedap-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/nedap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nedap/asyncapi/nedap-ons-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nedap-ons-webhooks.yml
- group: other
  href: https://artifacts.apis.io/nedap/privacy/nedap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nedap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nedap/eligibility/nedap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nedap-eligibility.yml
created: '2026-09-02'
description: Nedap N.V. is a Dutch technology company founded in 1929 and listed on Euronext Amsterdam, headquartered in Groenlo, the Netherlands, with roughly 1,000 employees. It builds what it calls Digital Twin Technology across four markets — Healthcare (the Ons electronic health record suite and MediKIT for general practitioners), Livestock (cow monitoring), Retail (the iD Cloud RFID inventory platform and iSenseOS loss prevention) and Security (Nedap Access physical identity management and long-range vehicle/driver identification readers). Its most openly documented API surface is Ons API at ons-api.nl, a 926-operation OpenAPI 3.0.3 REST contract for the Ons care platform covering client dossiers, care planning, scheduling, rostering, payroll and finance, together with a 31-path openEHR composition and archetype surface, a webhook event service described in OpenAPI 3.1 webhooks, and a small scopes-and-clearances authorization API. A FHIR read/search surface built on the Dutch ZIB information
  models is documented but is not in the public specification — those endpoints sit behind the Ons API Dashboard. Access is gated on a client TLS certificate signed by Nedap's own CA and issued through the Ons API Dashboard, so the specifications are public while the runtime is not.
finops:
- has_sources: true
  method: derived
  name: Nedap Finops
  primary_unit: ''
  service_category: ''
  slug: nedap-finops
  template: true
image: https://stream.nedap.com/57pq0bsyu489/w_1200,ex_0,ey_247,ew_1200,eh_628/nedap-logo-avatar-blue-at-2x.jpg
layout: provider
modified: '2026-09-02'
name: Nedap
nav: Providers
network: true
overview: 'Nedap publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 269 APIs, including Address API, Admin.Background Image API, Admin.License API, and 266 more. Tagged areas include Company, Healthcare, Electronic Health Records, Interoperability, and FHIR.


  The Nedap catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nedap''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, changelog, and 31 more developer resources.'
plans:
- name: Nedap Plans Pricing
  plan_count: 0
  slug: nedap-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Nedap Rate Limits
  slug: nedap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Nedap API Rules
  rule_count: 49
  severity_counts:
    error: 30
    hint: 0
    info: 3
    warn: 16
  slug: nedap-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 12.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 55.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.49
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 53.9
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 63.5
  provenance:
    conformance: first-party
    contracts:
      callable: 99.3
      derived: 0
      marker_coverage: 0.0
      total: 269
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/nedap/nedap-2026-10-11T111450.png
security:
- kind: authentication
  name: Nedap Authentication
  slug: nedap-authentication
  summary_line: mutualTLS · 1 scheme
- kind: domain-security
  name: Nedap Domain Security
  slug: nedap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nedap Vulnerability Disclosure
  slug: nedap-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Check authorization before reading a client record
  slug: nedap-authorize-before-reading-a-client
  url: https://artifacts.apis.io/nedap/skills/nedap-authorize-before-reading-a-client.md
- name: Connect to Nedap Ons API and verify the certificate
  slug: nedap-connect-and-verify
  url: https://artifacts.apis.io/nedap/skills/nedap-connect-and-verify.md
- name: Keep a dataset in sync with Ons API webhooks
  slug: nedap-sync-with-webhooks
  url: https://artifacts.apis.io/nedap/skills/nedap-sync-with-webhooks.md
- name: Write to a client care plan safely
  slug: nedap-write-to-a-care-plan
  url: https://artifacts.apis.io/nedap/skills/nedap-write-to-a-care-plan.md
slug: nedap
tags:
- Company
- Healthcare
- Electronic Health Records
- Interoperability
- FHIR
- openEHR
- RFID
- Retail
- Physical Security
- Livestock
- Netherlands
- Webhook
website: https://www.nedap.com/en
---
