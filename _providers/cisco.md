---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 659
  human_in_the_loop: 122
  name: Cisco Agentic Access
  operation_count: 1243
  slug: cisco-agentic-access
  summary_line: 1243 operations · 659 acting · 122 human-in-the-loop
api_count: 1
apis:
- description: RESTful API for managing Cisco Meraki cloud-managed networking devices including wireless access points, switches, security appliances, and cameras. Supports network configuration, monitoring, and aut
  name: Cisco Meraki Dashboard API
  slug: meraki-api
- description: REST API for Webex collaboration platform enabling messaging, meeting management, device control, and administration. Supports bots, integrations, and embedded apps for extending Webex functionality.
  name: Cisco Webex API
  slug: webex-api
- description: 'REST API for Cisco Catalyst Center (formerly DNA Center), providing intent-based networking capabilities including network design, provisioning, assurance, and policy management for enterprise campus '
  name: Cisco Catalyst Center API
  slug: catalyst-center-api
- description: REST API for Cisco Application Centric Infrastructure (ACI) providing programmable access to data center network fabric configuration, policy management, and monitoring through the APIC controller.
  name: Cisco ACI API
  slug: aci-api
- description: REST API for Cisco Identity Services Engine (ISE) enabling network access policy management, guest services, BYOD onboarding, and security group administration for zero-trust network access.
  name: Cisco ISE API
  slug: ise-api
- description: REST API for Cisco Intersight cloud operations platform providing infrastructure management, workload optimization, and lifecycle automation for Cisco UCS, HyperFlex, and third-party infrastructure.
  name: Cisco Intersight API
  slug: intersight-api
- description: REST API for Cisco SD-WAN (formerly Viptela) providing programmatic access to WAN edge device management, policy configuration, monitoring, and analytics through the vManage controller.
  name: Cisco SD-WAN API
  slug: sdwan-api
- description: REST API for Cisco ThousandEyes digital experience monitoring platform, providing access to network, application, and internet visibility data for monitoring end-to-end digital experiences.
  name: Cisco ThousandEyes API
  slug: thousandeyes-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Messages API from Cisco — 1 operation(s) for messages.
  name: Cisco Messages API
  phrasing_intents:
  - id: get_v1_messages_Y2lzY29zcGFyazovL3VzL01FU1NBR0UvMzIzZWUyZjAtOWFhZC0xMWU1LTg1YmYt
    intent: Get a message by ID
    question: How do I look up one message by its ID?
  phrasing_ops: 1
  slug: cisco-messages-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: APIs for retrieving AI Receptionist sessions and conversational transcripts. Restricted to organization Full Administrators (CI role `id_full_admin`).
  name: Cisco AI Receptionist API
  phrasing_intents:
  - id: listAiReceptionists
    intent: List AI receptionists
    question: Which AI receptionists are set up in my organization?
  - id: validateAiReceptionistCountry
    intent: Check if a country supports AI receptionists
    question: Can I set up an AI receptionist in a given country?
  - id: listAiReceptionistTemplates
    intent: List AI receptionist templates
    question: What AI receptionist templates are available for greetings and routing?
  - id: getAiReceptionistTemplate
    intent: Get an AI receptionist template
    question: What goals and messages does a specific AI receptionist template define?
  - id: validateAiReceptionist
    intent: Check an AI receptionist name is available
    question: Is an AI receptionist name already taken at this location?
  - id: listAiReceptionistAvailableNumbers
    intent: List numbers available for an AI receptionist
    question: Which phone numbers can I assign to an AI receptionist?
  - id: createAiReceptionist
    intent: Create an AI receptionist
    question: How do I set up an AI receptionist that answers calls with a greeting?
  - id: getAiReceptionist
    intent: Get an AI receptionist's details
    question: What phone number and agent does a specific AI receptionist use?
  phrasing_ops: 28
  slug: cisco-ai-receptionist-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: APIs for managing AI Receptionists in Webex Calling.
  name: Cisco AI Receptionist for Webex Calling API
  phrasing_intents:
  - id: listAiReceptionists
    intent: List AI receptionists
    question: Which AI receptionists are set up in my Webex Calling location?
  - id: validateAiReceptionistCountry
    intent: Check if a country supports AI receptionists
    question: Can I set up an AI receptionist in a given country?
  - id: listAiReceptionistTemplates
    intent: List AI receptionist templates
    question: What AI receptionist templates are available to standardize greetings?
  - id: getAiReceptionistTemplate
    intent: Get an AI receptionist template
    question: What goals and guidelines does a particular AI receptionist template define?
  - id: validateAiReceptionist
    intent: Check an AI receptionist name is available
    question: Is an AI receptionist name already taken at a location?
  - id: listAiReceptionistAvailableNumbers
    intent: List numbers available for an AI receptionist
    question: Which phone numbers can I assign to an AI receptionist?
  - id: createAiReceptionist
    intent: Create an AI receptionist
    question: How do I set up an AI receptionist that answers calls and routes them?
  - id: getAiReceptionist
    intent: Get an AI receptionist's details
    question: What phone number and agent does a specific AI receptionist use?
  phrasing_ops: 28
  slug: cisco-ai-receptionist-for-webex-calling-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Beta Call Settings For Me With Userhub Phase1 API from Cisco — 9 operation(s) for beta call settings for me with userhub phase1.
  name: Cisco Beta Call Settings For Me With Userhub Phase1 API
  phrasing_intents:
  - id: getMyCallPoliciesSettings
    intent: Get my call privacy settings
    question: How do I see the privacy settings for my connected line ID on redirected calls?
  - id: updateMyCallPoliciesSettings
    intent: Change my call privacy settings
    question: Can I stop showing my real number when a call is redirected?
  - id: getMyExecutiveScreeningSettings
    intent: Get my executive screening settings
    question: How is my executive screening configured, and what alert types are enabled?
  - id: updateMyExecutiveScreeningSettings
    intent: Change my executive screening settings
    question: Can I turn off executive screening alerts on my mobility location?
  - id: getMyExecutiveCallFilteringSettings
    intent: Get my executive call filtering settings
    question: Is executive call filtering enabled for me, and what filter type is set?
  - id: updateMyExecutiveCallFilteringSettings
    intent: Change my executive call filtering settings
    question: Can I change which calls reach my executive assistant?
  - id: getMyExecutiveCallFilteringCriteria
    intent: Get one executive call filtering rule
    question: How is a specific executive call filtering rule configured?
  - id: updateMyExecutiveCallFilteringCriteria
    intent: Change an executive call filtering rule
    question: Can I change the schedule or phone numbers a filtering rule applies to?
  phrasing_ops: 16
  slug: cisco-beta-call-settings-for-me-with-userhub-phase1-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Beta Device Call Settings With Dynamic Device Settings API from Cisco — 1 operation(s) for beta device call settings with dynamic device settings.
  name: Cisco Beta Device Call Settings With Dynamic Device Settings API
  phrasing_intents:
  - id: getValidationSchema
    intent: Get the device call setting validation schema
    question: What tags are valid for a device family or model in Webex Calling?
  phrasing_ops: 1
  slug: cisco-beta-device-call-settings-with-dynamic-device-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Beta Settings Features For Barge-In API from Cisco — 1 operation(s) for beta settings features for barge-in.
  name: Cisco Beta Settings Features For Barge-In API
  phrasing_intents:
  - id: getBargeInSettings
    intent: Get my Barge-In settings
    question: Is Barge-In enabled for my account?
  - id: configureBargeInSettings
    intent: Turn Barge-In on or off
    question: How do I turn on Barge-In so I can answer calls for others?
  phrasing_ops: 2
  slug: cisco-beta-settings-features-for-barge-in-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Controls API from Cisco — 73 operation(s) for call controls.
  name: Cisco Call Controls API
  phrasing_intents:
  - id: dial
    intent: Dial a number from a user's device
    question: How do I make a click-to-call from a user's device?
  - id: answer
    intent: Answer an incoming call
    question: How do I answer an incoming call on a specific device?
  - id: reject
    intent: Reject an unanswered incoming call
    question: How do I send an unanswered call straight to busy?
  - id: hangup
    intent: Hang up a call
    question: How do I hang up a call from a user's device?
  - id: hold
    intent: Put a connected call on hold
    question: How do I hold a call that is already connected?
  - id: resume
    intent: Resume a held call
    question: How do I bring a held call back to the line?
  - id: mute
    intent: Mute a call
    question: How do I mute a call that is currently in progress?
  - id: unmute
    intent: Unmute a call
    question: How do I unmute a call that is muted?
  phrasing_ops: 73
  slug: cisco-call-controls-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Controls Members API from Cisco — 1 operation(s) for call controls members.
  name: Cisco Call Controls Members API
  phrasing_intents:
  - id: setWrapupReasonsByMemberId
    intent: Set wrap-up reasons on a member's last call
    question: How do I tag the agent's last completed call with wrap-up reasons?
  phrasing_ops: 1
  slug: cisco-call-controls-members-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Controls Members Me API from Cisco — 1 operation(s) for call controls members me.
  name: Cisco Call Controls Members Me API
  phrasing_intents:
  - id: setWrapupReasons
    intent: Set wrap-up reasons for my last call
    question: How do I tag the reason I hung up my last call?
  phrasing_ops: 1
  slug: cisco-call-controls-members-me-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Queue Settings with Playlist Settings API from Cisco — 1 operation(s) for call queue settings with playlist settings.
  name: Cisco Call Queue Settings with Playlist Settings API
  phrasing_intents:
  - id: getPlaylistUsage
    intent: Get where a playlist is used
    question: Which call queues and announcements use a given playlist?
  phrasing_ops: 1
  slug: cisco-call-queue-settings-with-playlist-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Routing API from Cisco — 29 operation(s) for call routing.
  name: Cisco Call Routing API
  phrasing_intents:
  - id: TestCallRouting
    intent: Test whether an incoming call routes correctly
    question: Can I test a call routing rule before it goes live?
  - id: GetLocalGatewayDialPlanUsageForATrunk
    intent: See which dial plan a trunk uses
    question: Which dial plan is a trunk routing calls through?
  - id: GetLocationsUsingTheLocalGatewayAsPSTNConnectionRouting
    intent: List locations using a trunk as PSTN connection
    question: Which locations route PSTN calls through a trunk?
  - id: GetRouteGroupsUsingTheLocalGateway
    intent: List route groups a trunk belongs to
    question: Which route groups does a trunk belong to?
  - id: GetLocalGatewayUsageCount
    intent: Count calls routed through a trunk
    question: How many calls has a trunk routed?
  - id: ModifyDialPatterns
    intent: Add or remove dial patterns on a dial plan
    question: Can I add new dial patterns to a dial plan?
  - id: ValidateADialPattern
    intent: Validate dial patterns against a dial plan
    question: Can I check that new dial patterns will route calls correctly?
  - id: ReadTheListOfDialPlans
    intent: List dial plans for an organization
    question: Which dial plans exist in my organization?
  phrasing_ops: 47
  slug: cisco-call-routing-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings Configurable Storage Region API from Cisco — 3 operation(s) for call settings configurable storage region.
  name: Cisco Call Settings Configurable Storage Region API
  phrasing_intents:
  - id: ReadDataPolicySettings
    intent: Get the organization's data storage policy
    question: Which storage region is set for my organization's data?
  - id: ModifyDataPolicySettings
    intent: Set the organization's data storage region
    question: How do I change where my organization's data is stored?
  - id: GetAvailableDataPolicyRegions
    intent: List storage regions available for data policy
    question: Which countries can I choose for my organization's data region?
  - id: GetLocationDataPolicySettings
    intent: Get a location's data storage policy
    question: Which storage region is set for a specific location?
  - id: ModifyLocationDataPolicySettings
    intent: Set a location's data storage region
    question: How do I store a location's data in a different country?
  phrasing_ops: 5
  slug: cisco-call-settings-configurable-storage-region-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me API from Cisco — 45 operation(s) for call settings for me.
  name: Cisco Call Settings For Me API
  phrasing_intents:
  - id: getListAvailablePreferredAnswerEndpoints
    intent: List preferred answer endpoints available to me
    question: Which of my endpoints can I set as my preferred answer device?
  - id: getSecondaryLinesAvailablePreferredAnswerEndpointList
    intent: List preferred answer endpoints for a secondary line
    question: What endpoints can I choose for answering calls on a secondary line?
  - id: getMyPreferredAnswerEndpoint
    intent: Get my preferred answer endpoint
    question: Which endpoint do I currently prefer for answering calls?
  - id: modifyMyPreferredAnswerEndpoint
    intent: Set my preferred answer endpoint
    question: How do I make my desk phone my preferred answer device?
  - id: getMySecondaryLinesPreferredAnswerEndpoint
    intent: Get a secondary line's preferred answer endpoint
    question: Which endpoint does a secondary line owner prefer for answering calls?
  - id: modifyMySecondaryLinesPreferredAnswerEndpoint
    intent: Set a secondary line's preferred answer endpoint
    question: How do I change the preferred answer endpoint for a secondary line?
  - id: getMyWebexGoOverrideSettings
    intent: Get my Do Not Disturb mobile override
    question: Does my mobile device still ring when Do Not Disturb is on?
  - id: modifyMyWebexGoOverrideSettings
    intent: Set my Do Not Disturb mobile override
    question: How do I make my mobile ring even when Do Not Disturb is on?
  phrasing_ops: 65
  slug: cisco-call-settings-for-me-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me Phase 4 API from Cisco — 6 operation(s) for call settings for me phase 4.
  name: Cisco Call Settings For Me Phase 4 API
  phrasing_intents:
  - id: uploadVoicemailBusyGreeting
    intent: Upload a busy greeting for my voicemail
    question: How do I set a custom busy greeting for my voicemail?
  - id: uploadVoicemailNoAnswerGreeting
    intent: Upload a no-answer greeting for my voicemail
    question: Can I record a different greeting for when I don't answer a call?
  - id: getMySimultaneousRingSettings
    intent: Get my simultaneous ring settings
    question: Which phones ring at the same time when I'm busy?
  - id: updateMySimultaneousRingSettings
    intent: Change my simultaneous ring settings
    question: How do I make my office phone and mobile ring at the same time?
  - id: getMySimultaneousRingCriteria
    intent: Get a simultaneous ring schedule
    question: When does a particular simultaneous ring schedule apply?
  - id: updateMySimultaneousRingCriteria
    intent: Change a simultaneous ring schedule
    question: How do I make my phones ring together only during business hours?
  - id: deleteMySimultaneousRingCriteria
    intent: Delete a simultaneous ring schedule
    question: How do I remove a simultaneous ring schedule I no longer need?
  - id: createMySimultaneousRingCriteria
    intent: Create a simultaneous ring schedule
    question: How do I set up phones to ring together during business hours?
  phrasing_ops: 9
  slug: cisco-call-settings-for-me-phase-4-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me Phase 5 API from Cisco — 5 operation(s) for call settings for me phase 5.
  name: Cisco Call Settings For Me Phase 5 API
  phrasing_intents:
  - id: getPersonalAssistantSettings
    intent: Get my personal assistant settings
    question: How do I see the personal assistant settings on my phone?
  - id: updatePersonalAssistantSettings
    intent: Turn on or off my personal assistant
    question: How do I turn on personal assistant so calls go to my assistant when I'm away?
  - id: getUserVoicemailRules
    intent: Get the voicemail passcode rules
    question: What passcode rules apply to my voicemail PIN?
  - id: updateVoicemailPin
    intent: Set my voicemail PIN
    question: How do I set a new PIN to access my voicemail?
  - id: getHotelingGuestSettings
    intent: Get my hoteling guest settings
    question: How do I see whether I'm set up to use a hoteling guest device?
  - id: updateHotelingGuestSettings
    intent: Turn on or off hoteling guest access
    question: How do I allow myself to use a hoteling guest device?
  - id: getAvailableHotelingHosts
    intent: Find hoteling hosts I can guest with
    question: Which hoteling hosts are available for me to guest with?
  phrasing_ops: 7
  slug: cisco-call-settings-for-me-phase-5-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me With UserHub Phase2 API from Cisco — 18 operation(s) for call settings for me with userhub phase2.
  name: Cisco Call Settings For Me With UserHub Phase2 API
  phrasing_intents:
  - id: getMyPriorityAlertSettings
    intent: Get my priority alert settings
    question: Is priority alerting turned on for me?
  - id: updateMyPriorityAlertSettings
    intent: Turn priority alert on or off
    question: How do I turn on priority alert for my calls?
  - id: createMyPriorityAlertCriteria
    intent: Add a priority alert rule for callers
    question: How do I get a special ringtone when a particular number calls?
  - id: getMyPriorityAlertCriteriaSettings
    intent: Get a priority alert rule
    question: What does one priority alert rule look like?
  - id: updateMyPriorityAlertCriteriaSettings
    intent: Change a priority alert rule
    question: How do I change the phone numbers on a priority alert rule?
  - id: deleteMyPriorityAlertCriteria
    intent: Delete a priority alert rule
    question: How do I remove a priority alert rule?
  - id: getMySchedules
    intent: List my call schedules
    question: What business hours and holiday schedules do I have?
  - id: createMySchedule
    intent: Create a call schedule
    question: How do I create a business hours schedule?
  phrasing_ops: 35
  slug: cisco-call-settings-for-me-with-userhub-phase2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me With UserHub Phase3 API from Cisco — 8 operation(s) for call settings for me with userhub phase3.
  name: Cisco Call Settings For Me With UserHub Phase3 API
  phrasing_intents:
  - id: getMySelectiveRejectSettings
    intent: Get selective call reject settings
    question: Is selective call rejection turned on for me?
  - id: updateMySelectiveRejectSettings
    intent: Turn selective call rejection on or off
    question: How do I turn selective call rejection on for myself?
  - id: createMySelectiveRejectCriteria
    intent: Add a selective call reject rule
    question: How do I reject calls from private or anonymous callers?
  - id: getMyAnonymousCallRejectSettings
    intent: Get anonymous call rejection settings
    question: Is anonymous call rejection enabled for me?
  - id: updateMyAnonymousCallRejectSettings
    intent: Turn anonymous call rejection on or off
    question: How do I block calls from anonymous callers?
  - id: getMySelectiveRejectCriteriaSettings
    intent: Get a selective call reject rule
    question: What are the details of one selective reject rule?
  - id: updateMySelectiveCallRejectCriteriaSettings
    intent: Modify a selective call reject rule
    question: How do I change the phone numbers a selective reject rule applies to?
  - id: deleteMySelectiveCallRejectCriteria
    intent: Delete a selective call reject rule
    question: How do I remove a selective reject rule?
  phrasing_ops: 16
  slug: cisco-call-settings-for-me-with-userhub-phase3-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Caller Reputation Provider API from Cisco — 4 operation(s) for caller reputation provider.
  name: Cisco Caller Reputation Provider API
  phrasing_intents:
  - id: getCallerReputationProviderSettings
    intent: Get caller reputation provider settings
    question: Is caller reputation blocking enabled for my organization?
  - id: updateCallerReputationProviderSettings
    intent: Update caller reputation provider settings
    question: How do I turn on caller reputation blocking?
  - id: getCallerReputationProviderStatus
    intent: Check caller reputation provider status
    question: Is the caller reputation provider currently unlocked?
  - id: unlockCallerReputationProvider
    intent: Unlock the caller reputation provider
    question: How do I unlock the caller reputation provider?
  - id: getCallerReputationProviderProviders
    intent: List caller reputation providers
    question: Which caller reputation providers are available and in which regions?
  phrasing_ops: 5
  slug: cisco-caller-reputation-provider-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Webex Calling call and media-quality metrics.
  name: Cisco Calling Metrics API
  phrasing_intents:
  - id: getCallQualityStats
    intent: Get Webex Calling call quality statistics
    question: How good is the audio and video quality of my Webex Calling calls?
  phrasing_ops: 1
  slug: cisco-calling-metrics-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Calling Service Settings API from Cisco — 6 operation(s) for calling service settings.
  name: Cisco Calling Service Settings API
  phrasing_intents:
  - id: ReadTheListOfAnnouncementLanguages
    intent: List languages for voice prompts
    question: Which languages does Webex Calling support for announcement audio?
  - id: GetVoicemailSettings
    intent: Get organization voicemail settings
    question: What voicemail settings are configured for my organization?
  - id: UpdateVoicemailSettings
    intent: Update organization voicemail settings
    question: Can I change how long voicemail messages are kept before they expire?
  - id: GetVoicemailRules
    intent: View organization voicemail passcode rules
    question: What passcode rules apply to new people added to my organization?
  - id: UpdateVoicemailRules
    intent: Set default voicemail passcode rules
    question: Can I set a default passcode for new people added to the organization?
  - id: GetTheOrganizationMusicOnHoldConfiguration
    intent: Get Music on Hold settings
    question: What music on hold is configured for our organization?
  - id: UpdateTheOrganizationMusicOnHoldConfiguration
    intent: Update Music on Hold settings
    question: Can I change the organization's music on hold?
  - id: getLargeOrganizationStatus
    intent: Check large organization status
    question: Is my organization categorized as a large organization?
  phrasing_ops: 10
  slug: cisco-calling-service-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Client Call Settings API from Cisco — 1 operation(s) for client call settings.
  name: Cisco Client Call Settings API
  phrasing_intents:
  - id: GetAnOrganization'sMSTeamsSettings
    intent: Get an organization's MS Teams settings
    question: Can I see whether presence sync is on for my organization?
  - id: UpdateAnOrganization'sMSTeamsSetting
    intent: Update an organization's MS Teams setting
    question: Can I turn off presence sync for the whole organization?
  phrasing_ops: 2
  slug: cisco-client-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Conference Controls API from Cisco — 30 operation(s) for conference controls.
  name: Cisco Conference Controls API
  phrasing_intents:
  - id: StartConference
    intent: Join calls into a conference
    question: How do I put several ongoing calls into one conference?
  - id: ReleaseConference
    intent: End the conference
    question: How do I end a conference and hang up everyone?
  - id: GetConferenceDetails
    intent: Get the conference details for the calling user
    question: What are the details of the conference my user is in?
  - id: AddParticipant
    intent: Add a participant to a conference
    question: Can I bring in another participant who is already on a call into an ongoing conference?
  - id: Mute
    intent: Mute the conference host or a participant
    question: How do I mute the host of a conference?
  - id: Unmute
    intent: Unmute the conference host or a participant
    question: How do I unmute the host of a conference?
  - id: DeafenParticipant
    intent: Deafen a conference participant
    question: Can I stop a participant from hearing the conference without removing them?
  - id: UndeafenParticipant
    intent: Undeafen a conference participant
    question: How can a deafened caller start hearing the conference again?
  phrasing_ops: 36
  slug: cisco-conference-controls-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Converged Recordings API from Cisco — 8 operation(s) for converged recordings.
  name: Cisco Converged Recordings API
  phrasing_intents:
  - id: list_recordings
    intent: List recordings by date range
    question: How do I pull all recordings from a date range?
  - id: list_recordings_for_admin_or_compliance_officer
    intent: List recordings for an admin or compliance officer
    question: Can a compliance officer list recordings for any user?
  - id: get_recording_details
    intent: Get a recording's details
    question: What details are available for one of my recordings?
  - id: delete_a_recording
    intent: Permanently delete a recording
    question: Can a compliance officer permanently delete another user's recording?
  - id: get_recording_metadata
    intent: Get a recording's metadata
    question: What metadata is stored for a recording?
  - id: reassign_recordings
    intent: Reassign recordings to another user
    question: Can an admin reassign recordings from one user to another?
  - id: move_recordings_into_the_recycle_bin
    intent: Move recordings to the recycle bin
    question: Can a user move their own recordings to the recycle bin?
  - id: restore_recordings_from_recycle_bin
    intent: Restore recordings from the recycle bin
    question: Can a user restore recordings from their recycle bin?
  phrasing_ops: 9
  slug: cisco-converged-recordings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The DECT Devices Settings API from Cisco — 15 operation(s) for dect devices settings.
  name: Cisco DECT Devices Settings API
  phrasing_intents:
  - id: CreateADECTNetwork
    intent: Create a DECT network
    question: How do I set up a multi-cell DECT network for wireless handsets?
  - id: GetTheListOfDECTNetworksForAnOrganization
    intent: List DECT networks in an organization
    question: Which DECT networks exist across my organization?
  - id: GetDECTNetworkDetails
    intent: Get a DECT network's details
    question: What model and access code settings does a DECT network have?
  - id: UpdateDECTNetwork
    intent: Update a DECT network
    question: Can I change the default access code on an existing DECT network?
  - id: DeleteDECTNetwork
    intent: Delete a DECT network
    question: How do I remove a DECT network from a location?
  - id: UpdateDECTNetworkDebugLevel
    intent: Change a DECT network's debug level
    question: Can I turn on detailed DECT network logging for troubleshooting?
  - id: CreateMultipleBaseStations
    intent: Add base stations to a DECT network
    question: How do I extend DECT coverage by adding several base stations at once?
  - id: GetAListOfDECTNetworkBaseStations
    intent: List base stations in a DECT network
    question: Which base stations are in a DECT network?
  phrasing_ops: 24
  slug: cisco-dect-devices-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Device Call Settings API from Cisco — 33 operation(s) for device call settings.
  name: Cisco Device Call Settings API
  phrasing_intents:
  - id: getDeviceMembers
    intent: List the users and workspaces on a device
    question: Who are the primary and secondary users assigned to a device?
  - id: updateMembersOnDevice
    intent: Replace the members on a device
    question: How do I change who owns a device?
  - id: searchMembers
    intent: Find users or workspaces assignable to a device
    question: Which users can I assign to a device?
  - id: getCountOfMembers
    intent: Count members assignable to a device
    question: How many users can be assigned to a device?
  - id: getCountOfAvailableMembers
    intent: Count all assignable members in an organization
    question: How many users and workspaces can be assigned to devices in my org?
  - id: applyChangesForASpecificDevice
    intent: Apply pending device configuration changes
    question: How do I make a device download its pending configuration changes?
  - id: getDeviceSettings
    intent: Get a device's override settings
    question: What override settings are configured on a device?
  - id: updateDeviceSettings
    intent: Update a device's override settings
    question: How do I change a device's override settings?
  phrasing_ops: 47
  slug: cisco-device-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Device Call Settings With Device Dynamic Settings API from Cisco — 9 operation(s) for device call settings with device dynamic settings.
  name: Cisco Device Call Settings With Device Dynamic Settings API
  phrasing_intents:
  - id: readTheListOfSupportedDevices
    intent: List devices supported for telephony
    question: Which phone models does Webex Cloud Calling support for my organization?
  - id: getSettingsGroups
    intent: List device dynamic settings groups
    question: What settings groups organize device dynamic settings tags?
  - id: getCustomerDeviceDynamicSettings
    intent: Get customer-level device dynamic settings
    question: What are the dynamic settings for a device tag at the customer level?
  - id: getLocationDeviceDynamicSettings
    intent: Get device dynamic settings for a location
    question: What device dynamic settings apply to a family or model at my location?
  - id: getDeviceDynamicSettings
    intent: Get a device's dynamic settings
    question: What dynamic settings does a specific phone have?
  - id: updateSpecifiedSettingsForTheDevice
    intent: Update a device's dynamic settings
    question: How do I change the dynamic settings on a single phone?
  - id: updatesDynamicDeviceSettingsAcrossOrganizationOrLocation
    intent: Update device settings across an org or location
    question: How do I change a dynamic setting on every phone in a location at once?
  - id: listDynamicDeviceSettingsJobs
    intent: List device dynamic settings jobs
    question: Which bulk device dynamic settings jobs are running in my organization?
  phrasing_ops: 10
  slug: cisco-device-call-settings-with-device-dynamic-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Devices API from Cisco — 3 operation(s) for devices.
  name: Cisco Devices API
  phrasing_intents:
  - id: ListDevices
    intent: List Webex Calling devices
    question: Which phones are activated on my account?
  - id: CreateADeviceByMACAddress
    intent: Create a device from its MAC address
    question: How do I add a new desk phone to a workspace by its MAC address?
  - id: getDeviceDetails
    intent: Get a device's details
    question: What software version and upgrade channel does a device run?
  - id: DeleteADevice
    intent: Delete a device
    question: Can I remove a device from a person's account?
  - id: ModifyDeviceTags
    intent: Add, remove or replace a device's tags
    question: Can I tag a device so I can find it later?
  - id: CreateADeviceActivationCode
    intent: Generate a device activation code
    question: How do I generate an activation code for a phone in a workspace?
  phrasing_ops: 6
  slug: cisco-devices-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Emergency Services Settings API from Cisco — 17 operation(s) for emergency services settings.
  name: Cisco Emergency Services Settings API
  phrasing_intents:
  - id: UpdateRedSkyServiceSettings
    intent: Enable or disable the RedSky E911 service
    question: How do I turn on enhanced 911 for my Webex Calling organization?
  - id: CreateAnAccountAndAdminInRedSky
    intent: Create a RedSky emergency calling account
    question: How do I create a new RedSky account for emergency calling?
  - id: RetrieveRedSkyAccountDetailsForAnOrganization
    intent: Get the RedSky emergency calling account
    question: Which RedSky company ID and secret does my organization use for emergency calling?
  - id: UpdateTheOrganizationRedSkyAccount'sComplianceStatus
    intent: Set the organization's E911 compliance status
    question: How do I mark my organization as compliant with enhanced 911?
  - id: GetTheOrganizationComplianceStatusForARedSkyAccount
    intent: Check the organization's E911 compliance status
    question: Is my organization compliant with enhanced 911 calling?
  - id: GetTheOrganizationComplianceStatusAndTheLocationStatusList
    intent: List E911 compliance for all locations
    question: Which of my locations are still setting up enhanced 911?
  - id: LoginToARedSkyAdminAccount
    intent: Log in to an existing RedSky admin account
    question: How do I log in to an existing RedSky account to get its company ID?
  - id: GetALocation'sRedSkyEmergencyCallingParameters
    intent: Get emergency calling parameters for a location
    question: What emergency calling parameters are set for a specific location?
  phrasing_ops: 26
  slug: cisco-emergency-services-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Operations related to external voicemail Message Waiting Indicator (MWI) status.
  name: Cisco External Voicemail API
  phrasing_intents:
  - id: dial
    intent: Dial a number from a user's device
    question: How do I make an outbound call from a user's device?
  - id: answer
    intent: Answer an incoming call
    question: How do I answer an incoming call on a specific device?
  - id: reject
    intent: Reject an unanswered incoming call
    question: How do I reject an unanswered incoming call?
  - id: hangup
    intent: Hang up a call
    question: How do I hang up a call?
  - id: hold
    intent: Put a connected call on hold
    question: How do I put a connected call on hold?
  - id: resume
    intent: Resume a held call
    question: How do I bring a held call back?
  - id: mute
    intent: Mute a call
    question: How do I mute a call?
  - id: unmute
    intent: Unmute a call
    question: How do I unmute a call?
  phrasing_ops: 27
  slug: cisco-external-voicemail-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Announcement Playlist API from Cisco — 3 operation(s) for features: announcement playlist.'
  name: 'Cisco Features: Announcement Playlist API'
  phrasing_intents:
  - id: listAnnouncementPlaylists
    intent: List announcement playlists
    question: Which announcement playlists are configured in my organization?
  - id: createAnnouncementPlaylist
    intent: Create an announcement playlist
    question: How do I combine several announcement files into one playlist?
  - id: getAnnouncementPlaylist
    intent: Get an announcement playlist
    question: What files are in a particular announcement playlist?
  - id: updateAnnouncementPlaylist
    intent: Update an announcement playlist
    question: Can I change the files in an existing announcement playlist?
  - id: deleteAnnouncementPlaylist
    intent: Delete an announcement playlist
    question: How do I remove an announcement playlist?
  - id: listPlaylistLocations
    intent: List locations assigned to a playlist
    question: Which locations have a given announcement playlist assigned?
  - id: updatePlaylistLocations
    intent: Assign a playlist to locations
    question: How do I make an announcement playlist play on hold at certain locations?
  phrasing_ops: 7
  slug: cisco-features-announcement-playlist-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Announcement Repository API from Cisco — 14 operation(s) for features: announcement repository.'
  name: 'Cisco Features: Announcement Repository API'
  phrasing_intents:
  - id: FetchListOfAnnouncementGreetingsOnLocationAndOrganizationLevel
    intent: List announcement greetings at org and location level
    question: Which announcement greetings are uploaded at the organization level?
  - id: UploadABinaryAnnouncementGreetingAtOrganizationLevel
    intent: Upload an announcement greeting at the organization level
    question: How do I upload a custom announcement greeting to the organization announcement repository?
  - id: FetchRepositoryUsageForAnnouncementsForAnOrganization
    intent: Check announcement repository usage for an organization
    question: How much of the announcement repository is used by my organization?
  - id: DeleteAnAnnouncementGreetingOfTheOrganization
    intent: Delete an org-level announcement greeting
    question: How do I remove an announcement greeting from the organization announcement repository?
  - id: FetchDetailsOfABinaryAnnouncementGreetingAtTheOrganizationLevel
    intent: Get an org-level announcement greeting
    question: What file type and size is a particular organization announcement greeting?
  - id: ModifyABinaryAnnouncementGreetingAtOrganizationLevel
    intent: Replace an org-level announcement greeting
    question: How do I replace an existing organization announcement greeting?
  - id: getAnnouncementFileUri
    intent: Get the file URI of an org-level announcement
    question: Where is the media file for an organization announcement stored?
  - id: generateUploadUrl
    intent: Generate an upload URL for an announcement
    question: How do I upload an announcement media file to the announcement repository?
  phrasing_ops: 19
  slug: cisco-features-announcement-repository-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Auto Attendant API from Cisco — 12 operation(s) for features: auto attendant.'
  name: 'Cisco Features:  Auto Attendant API'
  phrasing_intents:
  - id: listAutoAttendants
    intent: List auto attendants
    question: Which auto attendants are set up in my organization?
  - id: getAutoAttendant
    intent: Get an auto attendant
    question: What are the settings of one auto attendant?
  - id: updateAutoAttendant
    intent: Update an auto attendant
    question: How do I change the business hours menu of an auto attendant?
  - id: deleteAutoAttendant
    intent: Delete an auto attendant
    question: How do I remove an auto attendant I no longer need?
  - id: createAutoAttendant
    intent: Create an auto attendant
    question: How do I set up a new auto attendant with a phone number?
  - id: getAutoAttendantCallForwardingSettings
    intent: Get an auto attendant's call forwarding
    question: Which call forwarding rules does an auto attendant have?
  - id: updateAutoAttendantCallForwardingSettings
    intent: Update an auto attendant's call forwarding
    question: How do I change the call forwarding rules of an auto attendant?
  - id: createAutoAttendantSelectiveCallForwardingRule
    intent: Create a selective call forwarding rule
    question: How do I forward calls from certain callers to a number only during business hours?
  phrasing_ops: 17
  slug: cisco-features-auto-attendant-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Call Park API from Cisco — 8 operation(s) for features: call park.'
  name: 'Cisco Features:  Call Park API'
  phrasing_intents:
  - id: ReadTheListOfCallParks
    intent: List call parks in a location
    question: Which call parks exist in my location?
  - id: CreateACallPark
    intent: Create a call park
    question: How do I set up a call park so colleagues can retrieve parked calls?
  - id: DeleteACallPark
    intent: Delete a call park
    question: How do I remove a call park I no longer use?
  - id: GetDetailsForACallPark
    intent: Get a call park's details
    question: What are the settings of a specific call park?
  - id: UpdateACallPark
    intent: Update a call park
    question: How do I change the recall number on an existing call park?
  - id: GetAvailableAgentsFromCallParks
    intent: Find agents available to answer parked calls
    question: Which users can answer calls parked in a call park?
  - id: GetAvailableRecallHuntGroupsFromCallParks
    intent: Find hunt groups available for parked call recall
    question: Which hunt groups can receive calls parked in a call park?
  - id: GetCallParkSettings
    intent: Get call park settings for a location
    question: What call park settings are configured for my location?
  phrasing_ops: 14
  slug: cisco-features-call-park-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Call Pickup API from Cisco — 3 operation(s) for features: call pickup.'
  name: 'Cisco Features:  Call Pickup API'
  phrasing_intents:
  - id: ReadTheListOfCallPickups
    intent: List call pickup groups
    question: Which call pickup groups exist in my location?
  - id: CreateACallPickup
    intent: Create a call pickup group
    question: How do I let agents pick up ringing lines in a group?
  - id: DeleteACallPickup
    intent: Delete a call pickup group
    question: How do I remove a call pickup group?
  - id: GetDetailsForACallPickup
    intent: Get a call pickup group
    question: What agents are in a particular call pickup group?
  - id: UpdateACallPickup
    intent: Update a call pickup group
    question: Can I change the name of an existing call pickup group?
  - id: GetAvailableAgentsFromCallPickups
    intent: Find agents available to answer pickup lines
    question: Which agents can pick up ringing lines in a location?
  phrasing_ops: 6
  slug: cisco-features-call-pickup-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Call Queue API from Cisco — 30 operation(s) for features: call queue.'
  name: 'Cisco Features:  Call Queue API'
  phrasing_intents:
  - id: listCallQueues
    intent: List call queues in an organization
    question: Which call queues exist in my organization?
  - id: getCallQueueSettings
    intent: Get organization-wide call queue settings
    question: What tone notifications and simultaneous-ring handling are set for call queues?
  - id: updateCallQueueSettings
    intent: Update organization-wide call queue settings
    question: Can I change the simultaneous-ring handling for all call queues?
  - id: createCallQueue
    intent: Create a call queue
    question: How do I create a call queue for a location?
  - id: deleteCallQueue
    intent: Delete a call queue
    question: How do I delete a call queue?
  - id: getCallQueueWithCustomerAssist
    intent: Get a call queue's details
    question: What are the details of a specific call queue?
  - id: updateCallQueue
    intent: Update a call queue
    question: How do I change the agents on an existing call queue?
  - id: listCallQueueAnnouncementFiles
    intent: List announcement files for a call queue
    question: Which music and message files are attached to a call queue?
  phrasing_ops: 50
  slug: cisco-features-call-queue-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Webex Calling Call Recording settings, including organization- and location-level vendor configuration, terms of service, compliance announcements, and custom call recording announcements.
  name: 'Cisco Features: Call Recording API'
  phrasing_intents:
  - id: getCallRecordingSettings
    intent: Get the organization's call recording settings
    question: Is call recording enabled for my organization?
  - id: updateCallRecordingSettings
    intent: Enable or disable call recording for the organization
    question: How do I turn on call recording for my entire organization?
  - id: getCallRecordingTermsOfServiceSettings
    intent: Get call recording terms of service for a vendor
    question: What terms of service does a specific call recording vendor require?
  - id: updateCallRecordingTermsOfServiceSettings
    intent: Enable call recording terms of service for a vendor
    question: How do I require agents to accept the call recording terms of service for a vendor?
  - id: getDetailsForTheOrganizationComplianceAnnouncementSetting
    intent: Get the call recording compliance announcement
    question: Is the compliance announcement on for inbound calls?
  - id: updateTheOrganizationComplianceAnnouncement
    intent: Change the call recording compliance announcement
    question: How do I stop the compliance announcement playing on inbound PSTN calls?
  - id: getDetailsOfCallRecordingComplianceAnnouncementForTheLocation
    intent: Get a location's call recording compliance announcement
    question: What compliance announcement does a specific location use?
  - id: updateCallRecordingComplianceAnnouncementForTheLocation
    intent: Update a location's call recording compliance announcement
    question: How do I set a custom compliance announcement for one location?
  phrasing_ops: 22
  slug: cisco-features-call-recording-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Customer Assist API from Cisco — 8 operation(s) for features: customer assist.'
  name: 'Cisco Features: Customer Assist API'
  phrasing_intents:
  - id: ListWrapUpReasons
    intent: List wrap-up reasons for call queues
    question: What wrap-up reasons are configured for my call queues?
  - id: CreateWrapUpReason
    intent: Create a wrap-up reason
    question: How do I add a new wrap-up reason for agents to select after a call?
  - id: ReadWrapUpReason
    intent: Get a wrap-up reason by ID
    question: What name and description does a specific wrap-up reason have?
  - id: UpdateWrapUpReason
    intent: Update a wrap-up reason
    question: How do I rename an existing wrap-up reason?
  - id: DeleteWrapUpReason
    intent: Delete a wrap-up reason
    question: How do I remove a wrap-up reason I no longer use?
  - id: ValidateWrapUpReason
    intent: Check a wrap-up reason name is valid
    question: Is a wrap-up reason name already taken before I create it?
  - id: ReadAvailableQueues
    intent: List queues a wrap-up reason can be assigned to
    question: Which queues can I assign a wrap-up reason to?
  - id: ReadWrapUpReasonSettings
    intent: Get a queue's wrap-up settings
    question: What wrap-up reason and timer does a queue use?
  phrasing_ops: 13
  slug: cisco-features-customer-assist-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Hot Desking Members API from Cisco — 2 operation(s) for features: hot desking members.'
  name: 'Cisco Features: Hot Desking Members API'
  phrasing_intents:
  - id: searchAvailableHotDeskingMembers
    intent: Find members available for hot desking
    question: Which people, workspaces or virtual lines can be added to a hot desking profile?
  - id: getHotDeskingMembers
    intent: Get a person's hot desking members
    question: Who is currently assigned to a person's hot desking profile?
  - id: updateHotDeskingMembers
    intent: Replace a person's hot desking members
    question: How do I change who shares a hot desking profile?
  phrasing_ops: 3
  slug: cisco-features-hot-desking-members-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Hot Desking Sign-in via Voice Portal API from Cisco — 2 operation(s) for features: hot desking sign-in via voice portal.'
  name: 'Cisco Features: Hot Desking Sign-in via Voice Portal API'
  phrasing_intents:
  - id: VoicePortalHotDeskingSignInDetailsForALocation
    intent: Get hot desking sign-in settings for a location
    question: Is hot desking via the voice portal enabled for a location?
  - id: UpdateVoicePortalHotDeskingSignInDetailsForALocation
    intent: Enable hot desking sign-in for a location
    question: How do I turn on hot desking sign-in for a location?
  - id: VoicePortalHotDeskingSignInDetailsForAUser
    intent: Get hot desking sign-in settings for a user
    question: Can a specific user sign in to a desk phone via the voice portal?
  - id: UpdateVoicePortalHotDeskingSignInDetailsForAUser
    intent: Enable hot desking sign-in for a user
    question: How do I let a user sign in to a desk phone by voice?
  phrasing_ops: 4
  slug: cisco-features-hot-desking-sign-in-via-voice-portal-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Hunt Group API from Cisco — 10 operation(s) for features: hunt group.'
  name: 'Cisco Features:  Hunt Group API'
  phrasing_intents:
  - id: listHuntGroups
    intent: List hunt groups in a location
    question: Which hunt groups exist to route calls to a team?
  - id: createHuntGroup
    intent: Create a hunt group
    question: How do I set up a hunt group that routes calls to several agents?
  - id: deleteHuntGroup
    intent: Delete a hunt group
    question: How do I remove a hunt group?
  - id: getHuntGroup
    intent: Get a hunt group's details
    question: What agents and call policies does a hunt group have?
  - id: updateHuntGroup
    intent: Update a hunt group
    question: Can I change which agents answer a hunt group?
  - id: getHuntGroupCallForwardingSettings
    intent: Get a hunt group's call forwarding rules
    question: Which call forwarding rules apply to a hunt group?
  - id: updateHuntGroupCallForwardingSettings
    intent: Update a hunt group's call forwarding
    question: How do I make a hunt group forward calls when it is busy or nobody answers?
  - id: createHuntGroupSelectiveCallForwardingRule
    intent: Add a selective call forwarding rule to a hunt group
    question: Can I forward calls from certain callers to a number only on holidays?
  phrasing_ops: 15
  slug: cisco-features-hunt-group-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Operating Modes API from Cisco — 7 operation(s) for features: operating modes.'
  name: 'Cisco Features: Operating Modes API'
  phrasing_intents:
  - id: ReadTheListOfOperatingModes
    intent: List operating modes at a location
    question: What operating modes are defined for a location?
  - id: GetDetailsForAnOperatingMode
    intent: Get an operating mode
    question: What hours and holidays does an operating mode use?
  - id: ModifyAnOperatingMode
    intent: Change an operating mode's hours or holidays
    question: Can I change the hours or holidays on an operating mode?
  - id: DeleteAnOperatingMode
    intent: Delete an operating mode
    question: Can I delete an operating mode?
  - id: CreateAnOperatingMode
    intent: Create an operating mode
    question: How do I create a new operating mode for business hours?
  - id: GetDetailsForAnOperatingModeHoliday
    intent: Get one holiday on an operating mode
    question: When does a specific holiday on an operating mode fall?
  - id: ModifyAnOperatingModeHoliday
    intent: Change a holiday on an operating mode
    question: Can I change the dates or hours of a holiday on an operating mode?
  - id: DeleteAnOperatingModeHoliday
    intent: Delete a holiday from an operating mode
    question: Can I remove a holiday from an operating mode?
  phrasing_ops: 11
  slug: cisco-features-operating-modes-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Paging Group API from Cisco — 4 operation(s) for features: paging group.'
  name: 'Cisco Features:  Paging Group API'
  phrasing_intents:
  - id: ReadTheListOfPagingGroups
    intent: List paging groups
    question: Which paging groups exist in my organization?
  - id: CreateANewPagingGroup
    intent: Create a paging group
    question: How do I set up a paging group for a location?
  - id: DeleteAPagingGroup
    intent: Delete a paging group
    question: How do I remove a paging group?
  - id: GetDetailsForAPagingGroup
    intent: Get a paging group's details
    question: What targets and originators does a paging group have?
  - id: UpdateAPagingGroup
    intent: Update a paging group
    question: How do I change the targets on an existing paging group?
  - id: GetPagingGroupPrimaryAvailablePhoneNumbers
    intent: List numbers available for a paging group
    question: Which phone numbers can I assign to a paging group?
  phrasing_ops: 6
  slug: cisco-features-paging-group-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Single Number Reach API from Cisco — 4 operation(s) for features: single number reach.'
  name: 'Cisco Features: Single Number Reach API'
  phrasing_intents:
  - id: GetSingleNumberReachPrimaryAvailablePhoneNumbers
    intent: List numbers available for single number reach
    question: Which PSTN numbers can I assign as a single number reach primary number?
  - id: CreateSingleNumberReachForAPerson
    intent: Set up single number reach for a person
    question: How do I make a person's work calls ring their mobile phone?
  - id: GetSingleNumberReachSettingsForAPerson
    intent: Get a person's single number reach settings
    question: Which phones ring when a person's single number reach is enabled?
  - id: UpdateSingleNumberReachSettingsForAPerson
    intent: Update a person's single number reach settings
    question: Can I make a person's single number reach alert all numbers for click-to-dial calls?
  - id: UpdateSingleNumberReachSettingsForANumber
    intent: Update a single number reach number
    question: Can I change the phone number or name of one single number reach number?
  - id: DeleteASingleNumberReachNumber
    intent: Delete a single number reach number
    question: How do I stop a person's work calls ringing a specific phone number?
  phrasing_ops: 6
  slug: cisco-features-single-number-reach-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Virtual Extensions API from Cisco — 7 operation(s) for features: virtual extensions.'
  name: 'Cisco Features: Virtual Extensions API'
  phrasing_intents:
  - id: CreateAVirtualExtension
    intent: Create a virtual extension
    question: How do I set up an extension that routes to a remote worker's phone number?
  - id: ReadTheListOfVirtualExtensions
    intent: List virtual extensions
    question: Which virtual extensions are configured in my organization?
  - id: GetAVirtualExtension
    intent: Get a virtual extension
    question: What phone number does a particular virtual extension route to?
  - id: UpdateAVirtualExtension
    intent: Update a virtual extension
    question: How do I change the phone number a virtual extension routes to?
  - id: DeleteAVirtualExtension
    intent: Delete a virtual extension
    question: How do I stop an extension from routing calls to a remote worker?
  - id: GetVirtualExtensionSettings
    intent: Get virtual extension settings
    question: Which virtual extension mode is my organization using?
  - id: ModifyVirtualExtensionSettings
    intent: Change virtual extension mode
    question: How do I switch virtual extensions to enhanced mode?
  - id: ValidateAnExternalPhoneNumber
    intent: Validate an external phone number for virtual extensions
    question: Can I check that a phone number is valid before making it a virtual extension?
  phrasing_ops: 14
  slug: cisco-features-virtual-extensions-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Hot Desk API from Cisco — 2 operation(s) for hot desk.
  name: Cisco Hot Desk API
  phrasing_intents:
  - id: ListSessions
    intent: List hot desk sessions
    question: Which hot desk sessions are currently active?
  - id: DeleteSession
    intent: Delete a hot desk session
    question: How do I end a hot desk session?
  phrasing_ops: 2
  slug: cisco-hot-desk-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Location Call Settings API from Cisco — 28 operation(s) for location call settings.
  name: Cisco Location Call Settings API
  phrasing_intents:
  - id: ReadTheListOfDialPatterns
    intent: List dial patterns for a dial plan
    question: Which dial patterns route calls to on-premises trunks or route groups?
  - id: ListLocationsWebexCallingDetails
    intent: List Webex Calling locations
    question: Which locations have Webex Calling enabled?
  - id: EnableALocationForWebexCalling
    intent: Enable a location for Webex Calling
    question: How do I add a location to Webex Calling?
  - id: GetLocationWebexCallingDetails
    intent: Get Webex Calling details for a location
    question: What calling settings does a location have?
  - id: UpdateLocationWebexCallingDetails
    intent: Update Webex Calling settings for a location
    question: How do I change the calling line ID or emergency callback number for a location?
  - id: GetAListOfUpdateRoutingPrefixJobs
    intent: List routing prefix update jobs
    question: Which routing prefix update jobs are running in my organization?
  - id: GetTheJobStatusOfUpdateRoutingPrefixJob
    intent: Check an update routing prefix job
    question: Did the update routing prefix job succeed?
  - id: GetJobErrorsForUpdateRoutingPrefixJob
    intent: Get errors from a routing prefix job
    question: Which numbers failed when I updated the routing prefix?
  phrasing_ops: 38
  slug: cisco-location-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Location Call Settings: Call Handling API from Cisco — 8 operation(s) for location call settings: call handling.'
  name: 'Cisco Location Call Settings: Call Handling API'
  phrasing_intents:
  - id: GenerateExamplePasswordForLocation
    intent: Generate a SIP password example for a location
    question: Can I generate a sample SIP password for a location's trunk?
  - id: ReadTheInternalDialingConfigurationForALocation
    intent: Read a location's internal dialing settings
    question: How do I find out whether unknown extensions route to the PBX at a location?
  - id: ModifyTheInternalDialingConfigurationForALocation
    intent: Change a location's internal dialing settings
    question: Can I route unknown extensions to the PBX trunk at a location?
  - id: GetLocationIntercept
    intent: Get a location's call intercept settings
    question: Is call intercept enabled for a location?
  - id: PutLocationIntercept
    intent: Set a location's call intercept settings
    question: How do I turn on call intercept for a location?
  - id: GetLocationOutgoingPermission
    intent: Get a location's outgoing call settings
    question: What outgoing call types are allowed at a location?
  - id: UpdateLocationOutgoingPermission
    intent: Update a location's outgoing call settings
    question: How do I change the outgoing call permissions for a location?
  - id: GetOutgoingPermissionAutoTransferNumber
    intent: Get a location's outbound auto transfer numbers
    question: Which numbers do outbound calls transfer to at a location?
  phrasing_ops: 19
  slug: cisco-location-call-settings-call-handling-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Location Call Settings: Schedules API from Cisco — 4 operation(s) for location call settings: schedules.'
  name: 'Cisco Location Call Settings:  Schedules API'
  phrasing_intents:
  - id: ReadTheListOfSchedules
    intent: List a location's schedules
    question: What business hours and holiday schedules exist for a location?
  - id: CreateASchedule
    intent: Create a business hours or holiday schedule
    question: How do I set up business hours for a location?
  - id: GetDetailsForASchedule
    intent: Get a schedule's details
    question: When does a particular business hours schedule start and end?
  - id: UpdateASchedule
    intent: Rename or change a schedule
    question: Can I rename a business hours schedule?
  - id: DeleteASchedule
    intent: Delete a schedule
    question: How do I remove a holiday schedule?
  - id: GetDetailsForAScheduleEvent
    intent: Get a schedule event's details
    question: When does a specific holiday event run?
  - id: UpdateAScheduleEvent
    intent: Edit a schedule event
    question: How do I extend a holiday event?
  - id: DeleteAScheduleEvent
    intent: Delete a schedule event
    question: How do I remove a single holiday event?
  phrasing_ops: 9
  slug: cisco-location-call-settings-schedules-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Location Call Settings: Voicemail API from Cisco — 9 operation(s) for location call settings: voicemail.'
  name: 'Cisco Location Call Settings:  Voicemail API'
  phrasing_intents:
  - id: GetLocationVoicemail
    intent: Get a location's voicemail settings
    question: Is voicemail transcription enabled for a location?
  - id: UpdateLocationVoicemail
    intent: Turn voicemail transcription on or off for a location
    question: How do I enable voicemail transcription for a location?
  - id: GetVoicePortal
    intent: Get a location's voice portal settings
    question: What are the settings of a location's voice portal?
  - id: UpdateVoicePortal
    intent: Update a location's voice portal settings
    question: How do I change the voice portal passcode for a location?
  - id: GetVoicePortalPasscodeRule
    intent: Get a location's voice portal passcode rule
    question: What passcode rule does a location's voice portal use?
  - id: ListVoicemailGroup
    intent: List voicemail groups in an organization
    question: Which voicemail groups exist in my organization?
  - id: GetLocationVoicemailGroup
    intent: Get a location's voicemail group
    question: What are the settings of a voicemail group at a location?
  - id: ModifyLocationVoicemailGroup
    intent: Update a location's voicemail group
    question: How do I change the passcode of a voicemail group at a location?
  phrasing_ops: 13
  slug: cisco-location-call-settings-voicemail-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Locations API from Cisco — 4 operation(s) for locations.
  name: Cisco Locations API
  phrasing_intents:
  - id: listLocations
    intent: List locations in an organization
    question: Which locations exist in my organization?
  - id: createLocation
    intent: Create a location
    question: How do I add a new location for my organization?
  - id: getLocationDetails
    intent: Get a calling location's details
    question: What does a Webex Calling location include, like phone number and admins?
  - id: updateLocation
    intent: Update a location's details
    question: How do I change a location's time zone or address?
  - id: deleteLocation
    intent: Delete a location
    question: How do I delete a location?
  - id: listLocationFloors
    intent: List the floors of a location
    question: Which floors are in a location?
  - id: createLocationFloor
    intent: Add a floor to a location
    question: How do I add a new floor to a location?
  - id: getLocationFloorDetails
    intent: Get a floor's details
    question: What are the details of a specific floor?
  phrasing_ops: 10
  slug: cisco-locations-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Mode Management API from Cisco — 9 operation(s) for mode management.
  name: Cisco Mode Management API
  phrasing_intents:
  - id: getModeManagementFeatures
    intent: List mode management features I manage
    question: Which Auto Attendants, Call Queues and Hunt Groups am I a mode manager for?
  - id: getCommonModes
    intent: Find common operating modes across features
    question: Which operating modes exist in common across several features?
  - id: switchModeMultipleFeatures
    intent: Switch several features to the same mode
    question: How do I switch multiple Auto Attendants and Call Queues to Holiday mode at once?
  - id: getModeManagementFeature
    intent: Get a mode management feature's current mode
    question: What operating mode is a particular Auto Attendant or Call Queue in right now?
  - id: getNormalOperationMode
    intent: Get a feature's scheduled operating mode
    question: What operating mode is a call management feature scheduled to be in, ignoring manual overrides?
  - id: getOperatingMode
    intent: Get an operating mode's details
    question: What are the details of one specific operating mode for a feature?
  - id: switchToNormalOperation
    intent: Return a feature to its scheduled mode
    question: How do I undo a manual mode change and restore a feature to its schedule?
  - id: switchModeForFeature
    intent: Switch a single feature to a mode
    question: How do I put one Auto Attendant into Holiday mode?
  phrasing_ops: 9
  slug: cisco-mode-management-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Numbers API from Cisco — 8 operation(s) for numbers.
  name: Cisco Numbers API
  phrasing_intents:
  - id: AddPhoneNumbersToALocation
    intent: Add phone numbers to a location
    question: How do I add new DID or toll-free numbers to a location?
  - id: ManageNumberStateInALocation
    intent: Activate or deactivate numbers in a location
    question: How do I activate a set of phone numbers in a location?
  - id: RemovePhoneNumbersFromALocation
    intent: Remove phone numbers from a location
    question: How do I remove phone numbers from a location?
  - id: ValidatePhoneNumbers
    intent: Check phone number availability
    question: Are these phone numbers still available to assign?
  - id: GetPhoneNumbersForAnOrganizationWithGivenCriteria
    intent: List phone numbers in an organization
    question: Which phone numbers in my organization are assigned to people?
  - id: ListManageNumbersJobs
    intent: List number move and usage-change jobs
    question: What number management jobs are running in my organization?
  - id: InitiateNumberJobs
    intent: Move or change usage of numbers
    question: How do I move unassigned numbers between locations?
  - id: GetManageNumbersJobStatus
    intent: Check a number management job's status
    question: Has my number move job finished?
  phrasing_ops: 11
  slug: cisco-numbers-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Partner Reports/Templates API from Cisco — 3 operation(s) for partner reports/templates.
  name: Cisco Partner Reports/Templates API
  phrasing_intents:
  - id: listReports
    intent: List previously generated partner reports
    question: Which Webex Cloud Calling reports have been generated in a region?
  - id: createAReport
    intent: Generate a partner report from a template
    question: How do I generate a partner usage report for a date range?
  - id: getReportDetails
    intent: Get details of a partner report
    question: What are the details of a partner report I generated?
  - id: deleteAReport
    intent: Delete a partner report
    question: How do I remove a partner report I no longer need?
  - id: listReportTemplates
    intent: List partner report templates
    question: What report templates are available for partner reports?
  phrasing_ops: 5
  slug: cisco-partner-reports-templates-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The People API from Cisco — 3 operation(s) for people.
  name: Cisco People API
  phrasing_intents:
  - id: ListPeople
    intent: List users in the organization
    question: How do I find the people in my organization by email?
  - id: CreateAPerson
    intent: Create a new user account
    question: How do I add a new employee to the organization?
  - id: GetPersonDetails
    intent: Get a user's profile details
    question: What are the details of a specific user?
  - id: UpdateAPerson
    intent: Update a user's profile
    question: How do I change an existing user's title or department?
  - id: DeleteAPerson
    intent: Delete a user from the organization
    question: How do I remove a departing employee from the organization?
  - id: GetMyOwnDetails
    intent: Get my own profile
    question: What are my own profile details?
  phrasing_ops: 6
  slug: cisco-people-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Person Call Settings API from Cisco — 1 operation(s) for person call settings.
  name: Cisco Person Call Settings API
  phrasing_intents:
  - id: getMonitoringSettingsPerson
    intent: Get a person's call monitoring settings
    question: Which people, places or call park extensions is a user being monitored for?
  - id: modifyMonitoringSettingsPerson
    intent: Change a person's call monitoring settings
    question: How do I start monitoring a colleague's line status?
  phrasing_ops: 2
  slug: cisco-person-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The PSTN API from Cisco — 8 operation(s) for pstn.
  name: Cisco PSTN API
  phrasing_intents:
  - id: RetrievePSTNConnectionOptionsForALocation
    intent: List PSTN connection options for a location
    question: Which PSTN providers can I choose for a location?
  - id: SetupPSTNConnectionForALocation
    intent: Set up or change a location's PSTN connection
    question: How do I change the PSTN provider for a location?
  - id: RetrievePSTNConnectionForALocation
    intent: Get the PSTN connection configured for a location
    question: What PSTN provider is currently configured for a location?
  - id: updateEmergencyAddressForPhoneNumber
    intent: Update a phone number's emergency address
    question: How do I change the emergency address on a phone number?
  - id: emergencyAddressLookup
    intent: Look up emergency address validity
    question: Is the address I'm setting for a PSTN location valid?
  - id: getModifiableNumbers
    intent: List phone numbers eligible for a usage change
    question: Which numbers at a location can be changed to service or emergency numbers?
  - id: performNumbersAction
    intent: Change the usage type of several numbers
    question: How do I convert a batch of numbers to service or emergency numbers?
  - id: addEmergencyAddressToLocation
    intent: Add an emergency address to a location
    question: How do I add a new emergency address to a location?
  phrasing_ops: 9
  slug: cisco-pstn-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Recording Report API from Cisco — 4 operation(s) for recording report.
  name: Cisco Recording Report API
  phrasing_intents:
  - id: ListOfRecordingAuditReportSummaries
    intent: List meeting recording audit summaries
    question: Which meetings did my team record this month?
  - id: GetRecordingAuditReportDetails
    intent: Get details of a recording audit report
    question: Who accessed a specific recording and when?
  - id: ListMeetingArchiveSummaries
    intent: List meeting archive summaries
    question: Which meeting archives exist for my site?
  - id: GetMeetingArchiveDetails
    intent: Get details of a meeting archive
    question: What metadata is stored in a meeting archive?
  phrasing_ops: 4
  slug: cisco-recording-report-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Reports API from Cisco — 2 operation(s) for reports.
  name: Cisco Reports API
  phrasing_intents:
  - id: listReports
    intent: List generated reports
    question: Which reports have been generated in my organization?
  - id: createaReport
    intent: Generate a report from a template
    question: How do I generate a usage report for a date range?
  - id: getReportDetails
    intent: Get a generated report
    question: How do I check the status of a report I requested?
  - id: deleteAReport
    intent: Delete a generated report
    question: Can I remove a report I no longer need?
  phrasing_ops: 4
  slug: cisco-reports-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Reports: Detailed Call History API from Cisco — 2 operation(s) for reports: detailed call history.'
  name: 'Cisco Reports: Detailed Call History API'
  phrasing_intents:
  - id: getDetailedCallHistory
    intent: Get detailed call history for a time range
    question: How do I pull detailed call history for my organization between two times?
  - id: getLiveStreamDetailedCallHistory
    intent: Stream live detailed call history
    question: How do I stream detailed call history as it is inserted into the cloud?
  phrasing_ops: 2
  slug: cisco-reports-detailed-call-history-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Telephony API from Cisco — 1 operation(s) for telephony.
  name: Cisco Telephony API
  phrasing_intents:
  - id: ReadTheContactCenterExtensions
    intent: Get my contact center phone numbers and extensions
    question: What contact center phone number and extensions are assigned to me?
  phrasing_ops: 1
  slug: cisco-telephony-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings (1/2) API from Cisco — 26 operation(s) for user call settings (1/2).
  name: Cisco User Call Settings (1/2) API
  phrasing_intents:
  - id: ModifyApplicationServicesSettingsOfAPerson
    intent: Configure how a person's devices ring for calls
    question: How do I make a person's devices ring for Click to Dial calls?
  - id: ReadBargeInSettingsForAPerson
    intent: Read a person's Barge In settings
    question: Can a person use a Feature Access Code to answer another's call?
  - id: ConfigureBargeInSettingsForAPerson
    intent: Configure a person's Barge In settings
    question: How do I turn on Barge In for a person?
  - id: ReadForwardingSettingsForAPerson
    intent: Read a person's call forwarding settings
    question: Where are a person's calls forwarded when they're busy?
  - id: ConfigureCallForwardingSettingsForAPerson
    intent: Configure a person's call forwarding settings
    question: How do I forward a person's calls when they're busy?
  - id: ReadCallInterceptSettingsForAPerson
    intent: Read a person's call intercept settings
    question: Is a person's phone on call intercept?
  - id: ConfigureCallInterceptSettingsForAPerson
    intent: Configure a person's call intercept settings
    question: How do I put a person on call intercept?
  - id: ConfigureCallInterceptGreetingForAPerson
    intent: Upload a call intercept greeting
    question: How do I record a custom greeting for when a person is on call intercept?
  phrasing_ops: 47
  slug: cisco-user-call-settings-1-2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: APIs for managing user call settings including music on hold, access codes, transfer numbers, digit patterns, and more.
  name: Cisco User Call Settings (2/2) API
  phrasing_intents:
  - id: getPersonsAppServicesSettingsNew
    intent: Get a user's mobile and PC app settings
    question: How do I see which devices a user can download the calling app on?
  - id: validateOrInitiateMoveUsersJob
    intent: Validate or move users between locations
    question: Can I check whether moving a batch of users to a new location would succeed?
  - id: listMoveUsersJobs
    intent: List user move jobs
    question: Which user move jobs have run in my organization?
  - id: getMoveUsersJobStatus
    intent: Get a user move job's status
    question: Has my user move job finished?
  - id: pauseMoveUsersJob
    intent: Pause a user move job
    question: Can I pause a user move job that is running?
  - id: resumeMoveUsersJob
    intent: Resume a paused user move job
    question: Can I restart a user move job I paused?
  - id: listMoveUsersJobErrors
    intent: List errors from a user move job
    question: Which users failed to move in my job?
  - id: retrieveMusicOnHoldSettingsForPerson
    intent: Get a user's music on hold settings
    question: What music on hold is a person hearing when callers are put on hold?
  phrasing_ops: 94
  slug: cisco-user-call-settings-2-2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings (3/3) API from Cisco — 11 operation(s) for user call settings (3/3).
  name: Cisco User Call Settings (3/3) API
  phrasing_intents:
  - id: getPersonAnonymousCallRejectSettings
    intent: Get a person's anonymous call rejection setting
    question: Is a given person's anonymous call rejection setting enabled?
  - id: updatePersonAnonymousCallRejectSettings
    intent: Enable or disable anonymous call rejection
    question: How do I stop a person from automatically rejecting calls from blocked caller ID?
  - id: getPersonCallingServices
    intent: List a person's enabled calling services
    question: Which calling services are enabled for a person?
  - id: getPersonSimultaneousRingSettings
    intent: Get a person's simultaneous ring settings
    question: Which phones ring at the same time for a person?
  - id: updatePersonSimultaneousRingSettings
    intent: Set simultaneous ring for a person
    question: How do I make a person's phones ring at the same time?
  - id: createPersonSimultaneousRingCriteria
    intent: Create a simultaneous ring schedule
    question: How do I ring a person's phones only during business hours?
  - id: getPersonSimultaneousRingCriteria
    intent: Get a simultaneous ring schedule
    question: What does a particular simultaneous ring schedule do?
  - id: updatePersonSimultaneousRingCriteria
    intent: Modify a simultaneous ring schedule
    question: How do I change the phones a schedule rings?
  phrasing_ops: 18
  slug: cisco-user-call-settings-3-3-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings API from Cisco — 2 operation(s) for user call settings.
  name: Cisco User Call Settings API
  phrasing_intents:
  - id: getAvailableSpeedDialsForPersonMonitoring
    intent: List members who can be speed dials for monitoring
    question: Who can I add as a speed dial for someone I'm monitoring?
  - id: getAvailableMembersForPersonMonitoring
    intent: List members who can be on a person's monitoring list
    question: Which members can I put on a person's monitoring list?
  phrasing_ops: 2
  slug: cisco-user-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings Members API from Cisco — 6 operation(s) for user call settings members.
  name: Cisco User Call Settings Members API
  phrasing_intents:
  - id: getMessageSummaryByMemberId
    intent: Get a user's voicemail summary
    question: How many voicemail messages does a user have?
  - id: listMessagesByMemberId
    intent: List a user's voicemail messages
    question: What are all the voicemail messages for a user?
  - id: deleteMessageByMemberId
    intent: Delete a voicemail message
    question: How do I delete one specific voicemail message?
  - id: markAsReadByMemberId
    intent: Mark a user's voicemail messages as read
    question: How do I mark a user's voicemail messages as read?
  - id: markAsUnreadByMemberId
    intent: Mark a user's voicemail messages as unread
    question: How do I mark a user's voicemail messages as unread?
  - id: listVoiceMessageMembershipsByMemberId
    intent: List shared voicemail memberships
    question: Which call queues, hunt groups or auto attendants share voicemail with a user?
  phrasing_ops: 6
  slug: cisco-user-call-settings-members-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings Members Me API from Cisco — 6 operation(s) for user call settings members me.
  name: Cisco User Call Settings Members Me API
  phrasing_intents:
  - id: getMessageSummary
    intent: Summarize my voicemail messages
    question: How many voicemail messages do I have waiting?
  - id: listMessages
    intent: List my voicemail messages
    question: What voicemail messages have I received?
  - id: deleteMessage
    intent: Delete a voicemail message
    question: How do I delete a single voicemail message?
  - id: markAsRead
    intent: Mark my voicemail messages as read
    question: How do I mark all my voicemail messages as read?
  - id: markAsUnread
    intent: Mark my voicemail messages as unread
    question: How do I mark a voicemail message back as unread?
  - id: listVoiceMessageMemberships
    intent: List shared voicemail memberships
    question: Which call queues, hunt groups and auto attendants share a voicemail box with me?
  phrasing_ops: 6
  slug: cisco-user-call-settings-members-me-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Webex Calling settings for a specific virtual line.
  name: Cisco Virtual Line Call Settings API
  phrasing_intents:
  - id: ReadTheListOfVirtualLines
    intent: List virtual lines in an organization
    question: Which virtual lines exist in my Webex Calling organization?
  - id: CreateAVirtualLine
    intent: Create a virtual line
    question: How do I add a virtual line for a user at a location?
  - id: ReadCallRecordingSettingsForAVirtualLine
    intent: Read a virtual line's call recording settings
    question: Is call recording enabled for a virtual line?
  - id: ConfigureCallRecordingSettingsForAVirtualLine
    intent: Configure a virtual line's call recording
    question: How do I turn on call recording for a virtual line?
  - id: DeleteAVirtualLine
    intent: Delete a virtual line
    question: How do I remove a virtual line from a user?
  - id: GetDetailsForAVirtualLine
    intent: Get a virtual line's details
    question: What are the settings of a specific virtual line?
  - id: UpdateAVirtualLine
    intent: Update a virtual line's settings
    question: How do I change the phone number on an existing virtual line?
  - id: GetPhoneNumberAssignedForAVirtualLine
    intent: Get a virtual line's phone number and extension
    question: Which phone number and extension is assigned to a virtual line?
  phrasing_ops: 68
  slug: cisco-virtual-line-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Operations for managing client registrations that enable organization-wide emission of Webex Calling webhook events that are not emitted by default.
  name: Cisco Webhook Interest Registrations API
  phrasing_intents:
  - id: createWebhookInterestRegistration
    intent: Register webhook interests
    question: How do I register for webhook events?
  - id: getWebhookInterestRegistration
    intent: Get my webhook interest registration
    question: Which webhook interests have I registered for?
  - id: deleteWebhookInterestRegistration
    intent: Delete my webhook interest registration
    question: How do I stop receiving webhook events?
  phrasing_ops: 3
  slug: cisco-webhook-interest-registrations-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Workspace Call Settings (1/2) API from Cisco — 9 operation(s) for workspace call settings (1/2).
  name: Cisco Workspace Call Settings (1/2) API
  phrasing_intents:
  - id: RetrieveCallForwardingSettingsForAWorkspace
    intent: Get a workspace's call forwarding settings
    question: How do I see where a workspace forwards calls when busy or unanswered?
  - id: ModifyCallForwardingSettingsForAWorkspace
    intent: Change a workspace's call forwarding
    question: How do I forward all calls to an auto-attendant number?
  - id: RetrieveCallWaitingSettingsForAWorkspace
    intent: Get a workspace's call waiting settings
    question: Is call waiting enabled on a workspace?
  - id: ModifyCallWaitingSettingsForAWorkspace
    intent: Turn call waiting on or off for a workspace
    question: How do I turn off call waiting for a workspace?
  - id: ReadCallerIDSettingsForAWorkspace
    intent: Get a workspace's Caller ID settings
    question: What Caller ID number and name does a workspace show on outgoing calls?
  - id: ConfigureCallerIDSettingsForAWorkspace
    intent: Set a workspace's Caller ID
    question: How do I make a workspace show a custom Caller ID number?
  - id: ListNumbersAssociatedWithASpecificWorkspace
    intent: List PSTN numbers for a workspace
    question: Which PSTN phone numbers are assigned to a workspace?
  - id: RetrieveIncomingPermissionSettingsForAWorkspace
    intent: Get a workspace's incoming call permissions
    question: Which incoming call types can a workspace receive?
  phrasing_ops: 19
  slug: cisco-workspace-call-settings-1-2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Webex Calling settings for a specific workspace.
  name: Cisco Workspace Call Settings (2/2) API
  phrasing_intents:
  - id: RetrieveMusicOnHoldSettingsForAWorkspace
    intent: Get a workspace's music on hold settings
    question: What music on hold is played when callers are put on hold?
  - id: ModifyMusicOnHoldSettingsForAWorkspace
    intent: Change a workspace's music on hold settings
    question: How do I change the music on hold for a workspace?
  - id: DeleteASpecificAccessCodeForAWorkspace
    intent: Delete a workspace access code
    question: How do I remove an access code from a workspace?
  - id: RetrieveAllDigitPatternsForAWorkspace
    intent: List a workspace's digit patterns
    question: Which digit patterns bypass permissions for a workspace?
  - id: CreateDigitPatternForAWorkspace
    intent: Create a digit pattern for a workspace
    question: How do I create a digit pattern that blocks or allows certain numbers?
  - id: ModifyTheDigitPatternCategoryControlSettingsForTheWorkspace
    intent: Turn custom digit patterns on or off for a workspace
    question: How do I make a workspace use its own digit patterns instead of the location's?
  - id: DeleteAllDigitPatternsForAWorkspace
    intent: Delete all digit patterns for a workspace
    question: How do I remove every digit pattern from a workspace?
  - id: RetrieveADigitPatternDetailsForTheWorkspace
    intent: Get a workspace digit pattern
    question: What does a specific digit pattern on a workspace do?
  phrasing_ops: 80
  slug: cisco-workspace-call-settings-2-2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Workspace Call Settings API from Cisco — 3 operation(s) for workspace call settings.
  name: Cisco Workspace Call Settings API
  phrasing_intents:
  - id: getMonitoringSettingsWorkspace
    intent: Get a workspace's call monitoring settings
    question: Which people, places and virtual lines are being monitored in my workspace?
  - id: modifyMonitoringSettingsWorkspace
    intent: Change a workspace's call monitoring settings
    question: How do I turn on call park notifications for a workspace?
  - id: getAvailableSpeedDialsForWorkspaceMonitoring
    intent: List speed dials available for workspace monitoring
    question: Which speed dials can I add to workspace monitoring?
  - id: getAvailableMembersForWorkspaceMonitoring
    intent: List members available for workspace monitoring
    question: Who can I add to the monitoring list for a workspace?
  phrasing_ops: 4
  slug: cisco-workspace-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Workspaces API from Cisco — 3 operation(s) for workspaces.
  name: Cisco Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List meeting room workspaces
    question: Which meeting room workspaces exist in my organization?
  - id: createWorkspace
    intent: Create a meeting room workspace
    question: How do I create a new meeting room workspace?
  - id: getWorkspaceDetails
    intent: Get a workspace's details
    question: What are the details of a specific workspace?
  - id: updateWorkspace
    intent: Update a workspace's details
    question: How do I change the capacity or type of an existing workspace?
  - id: deleteWorkspace
    intent: Delete a workspace
    question: How do I delete a meeting room workspace?
  - id: getWorkspaceCapabilities
    intent: Check a workspace's capabilities
    question: Which capabilities does a workspace support?
  phrasing_ops: 6
  slug: cisco-workspaces-api
arazzos:
- description: Drill from organization to network to devices to connected clients in a single audited pass.
  name: Cisco Meraki Network Inventory Snapshot
  slug: cisco-meraki-network-inventory-workflow
- description: Verify organization access, guard against a duplicate network name, create the network, and read it back.
  name: Cisco Meraki Provision an Organization Network
  slug: cisco-provision-meraki-network-workflow
artifact_total: 130
asyncapis:
- description: ''
  name: Cisco Webhooks
  slug: cisco-webhooks
collections:
- collection_type: postman
  name: Cisco Meraki Dashboard Clients API
  slug: postman-cisco-clients-api
- collection_type: postman
  name: Cisco Meraki Dashboard Clients Devices API
  slug: postman-cisco-devices-api
- collection_type: postman
  name: Cisco Meraki Dashboard Clients Networks API
  slug: postman-cisco-networks-api
- collection_type: postman
  name: Cisco Meraki Dashboard Clients Organizations API
  slug: postman-cisco-organizations-api
common:
- group: commercial
  href: https://artifacts.apis.io/cisco/finops/cisco-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-finops.yml
- group: operate
  href: https://artifacts.apis.io/cisco/rate-limits/cisco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco/plans/cisco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cisco/rules/cisco-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco/rules/cisco-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco/rules/cisco-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco/json-ld/cisco-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco/vocabulary/cisco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco/asyncapi/cisco-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-webhooks.yml
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.cisco.com/meraki/api-v1/deprecation/
- group: build
  href: https://artifacts.apis.io/cisco/mcp/cisco-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/cisco/hosts/cisco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco/vendors/cisco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-vendors.yml
- group: build
  href: https://artifacts.apis.io/cisco/packages/cisco-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cisco/overview
- group: design
  href: https://artifacts.apis.io/cisco/arazzo/cisco-meraki-network-inventory-workflow.yml
  title: Cisco Meraki Network Inventory Snapshot
  type: Arazzo
  url: arazzo/cisco-meraki-network-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco/arazzo/cisco-provision-meraki-network-workflow.yml
  title: Cisco Meraki Provision an Organization Network
  type: Arazzo
  url: arazzo/cisco-provision-meraki-network-workflow.yml
- group: agent
  href: https://artifacts.apis.io/cisco/agentic-access/_scaffold/cisco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/_scaffold/cisco-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/cisco/packages/cisco-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-packages.yml
- group: agent
  href: https://artifacts.apis.io/cisco/well-known/cisco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco/well-known/cisco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco/mcp/cisco-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-mcp.yml
- group: design
  href: https://artifacts.apis.io/cisco/conformance/cisco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco/lifecycle/cisco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cisco/changelog/cisco-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-changelog.yml
- group: design
  href: https://artifacts.apis.io/cisco/conventions/cisco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco/components/cisco-components.yml
  title: ''
  type: Components
  url: components/cisco-components.yml
- group: auth
  href: https://artifacts.apis.io/cisco/security/cisco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco/security/cisco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco/authentication/cisco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cisco
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/learning/
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/developer
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: operate
  title: ''
  type: Support
  url: https://developer.cisco.com/site/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: start
  title: ''
  type: Sandbox
  url: https://developer.cisco.com/site/sandbox/
- group: start
  href: https://artifacts.apis.io/cisco/sandbox/cisco-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-sandbox.yml
- group: learn
  title: ''
  type: Training
  url: https://developer.cisco.com/certification/
- group: other
  title: ''
  type: X
  url: https://twitter.com/CiscoDevNet
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/cisco
- group: other
  title: Acacia Communications
  type: Subsidiary
  url: https://apis.io/providers/acacia/
- group: other
  title: AGNTCY
  type: Subsidiary
  url: https://apis.io/providers/agntcy/
- group: other
  title: AppDynamics
  type: Subsidiary
  url: https://apis.io/providers/appdynamics/
- group: other
  title: BroadSoft
  type: Subsidiary
  url: https://apis.io/providers/broadsoft/
- group: other
  title: Cisco ACI
  type: Subsidiary
  url: https://apis.io/providers/cisco-aci/
- group: other
  title: Cisco Catalyst Center
  type: Subsidiary
  url: https://apis.io/providers/cisco-catalyst-center/
- group: other
  title: Cisco Catalyst SD-WAN
  type: Subsidiary
  url: https://apis.io/providers/cisco-catalyst-sdwan/
- group: other
  title: Cisco Crosswork
  type: Subsidiary
  url: https://apis.io/providers/cisco-crosswork/
- group: other
  title: Cisco Hardware
  type: Subsidiary
  url: https://apis.io/providers/cisco-hardware/
- group: other
  title: Cisco Identity Services Engine
  type: Subsidiary
  url: https://apis.io/providers/cisco-ise/
- group: other
  title: Cisco Meraki
  type: Subsidiary
  url: https://apis.io/providers/cisco-meraki/
- group: other
  title: Cisco Nexus Dashboard
  type: Subsidiary
  url: https://apis.io/providers/cisco-nexus/
- group: other
  title: Cisco PSIRT openVuln
  type: Subsidiary
  url: https://apis.io/providers/cisco-psirt/
- group: other
  title: Cisco Secure Client
  type: Subsidiary
  url: https://apis.io/providers/cisco-secure-client/
- group: other
  title: Cisco Secure Firewall
  type: Subsidiary
  url: https://apis.io/providers/cisco-secure-firewall/
- group: other
  title: Cisco Support APIs
  type: Subsidiary
  url: https://apis.io/providers/cisco-support-apis/
- group: other
  title: Cisco Umbrella
  type: Subsidiary
  url: https://apis.io/providers/cisco-umbrella/
- group: other
  title: Cisco Voice Portal
  type: Subsidiary
  url: https://apis.io/providers/cisco-voice-portal/
- group: other
  title: Cisco XDR
  type: Subsidiary
  url: https://apis.io/providers/cisco-xdr/
- group: other
  title: Duo Security
  type: Subsidiary
  url: https://apis.io/providers/duo-security/
- group: other
  title: Epsagon
  type: Subsidiary
  url: https://apis.io/providers/epsagon/
- group: other
  title: Cisco Intersight
  type: Subsidiary
  url: https://apis.io/providers/intersight/
- group: other
  title: Isovalent
  type: Subsidiary
  url: https://apis.io/providers/isovalent/
- group: other
  title: Kenna Security
  type: Subsidiary
  url: https://apis.io/providers/kenna-security/
- group: other
  title: Splunk
  type: Subsidiary
  url: https://apis.io/providers/splunk/
- group: other
  title: ThousandEyes
  type: Subsidiary
  url: https://apis.io/providers/thousandeyes/
- group: other
  title: Valtix
  type: Subsidiary
  url: https://apis.io/providers/valtix/
- group: other
  title: Webex
  type: Subsidiary
  url: https://apis.io/providers/webex/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/CiscoAandI/flowlint/blob/301e9ee861aa9f488c83e9cf0f5a55945404e2af/flowlint/rulesets/securex_ruleset.yaml
- group: other
  href: https://artifacts.apis.io/cisco/privacy/cisco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/cisco/deprecation/cisco-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cisco-deprecation-policy.yml
created: '2024-01-01'
description: Cisco provides a comprehensive suite of APIs across its networking, security, collaboration, and cloud infrastructure platforms. Through Cisco DevNet, developers can access REST APIs, SDKs, and developer tools for Meraki, Webex, Catalyst Center, ACI, ISE, Intersight, ThousandEyes, SD-WAN, and other Cisco products to automate network operations, build integrations, and extend platform capabilities.
examples:
- key_count: 7
  name: Cisco Meraki Api Device Example
  slug: cisco-meraki-api-device-example
- key_count: 6
  name: Cisco Meraki Api Network Example
  slug: cisco-meraki-api-network-example
- key_count: 3
  name: Cisco Meraki Api Organization Example
  slug: cisco-meraki-api-organization-example
features:
- 'Cisco (Networking + Security + Collaboration): hundreds of services across Networking + Security'
- 'Detailed pricing: see https://www.cisco.com/c/en/us/products/index.html'
- 'Service: Meraki Dashboard API'
- 'Service: Catalyst Center API'
- 'Service: DNA Center API'
- 'Service: Webex API'
- 'Service: Webex Calling'
- 'Service: Cisco Secure Endpoint API'
- 'Service: Umbrella API'
- 'Service: AppDynamics API'
- 'Service: ThousandEyes API'
- 'Service: Cisco Intersight API'
finops:
- has_sources: true
  method: generated
  name: Cisco Finops
  primary_unit: ''
  service_category: Networking + Security
  slug: cisco-finops
  template: false
image: /assets/icons/cisco.png
integrations:
- description: Network automation modules for Cisco platforms including IOS, NX-OS, ACI, and Meraki.
  name: Ansible
- description: Terraform providers for Cisco ACI, Intersight, Meraki, and other platforms for infrastructure as code.
  name: Terraform
- description: ITSM integration for automated incident management and change control with Cisco platforms.
  name: ServiceNow
- description: Security and network analytics integration for log aggregation and threat detection.
  name: Splunk
- description: Python SDKs and libraries for all major Cisco platforms including Meraki, Webex, and ACI.
  name: Python
json_schemas:
- name: GetV1MessagesY2Lzy29Zcgfyazovl3Vzl01Fu1Nbr0Uvmzizzwuyzjatowf
  property_count: 6
  slug: cisco-get-v1-messages-y2-lzy29-zcgfyazovl3-vzl01-fu1-nbr0-uvmzizzwuyzjatowf
- name: Device
  property_count: 7
  slug: cisco-meraki-api-device
- name: Network
  property_count: 6
  slug: cisco-meraki-api-network
- name: Organization
  property_count: 3
  slug: cisco-meraki-api-organization
jsonld:
- class_count: 4
  name: Cisco Context
  property_count: 14
  slug: cisco-context
layout: provider
mcp_servers:
- description: Remote MCP server at devnet.cisco.com.
  name: Cisco MCP Server
  slug: cisco-mcp-yml
modified: '2026-08-19'
name: Cisco
nav: Providers
network: true
overview: 'Cisco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 80 APIs, including Messages API, AI Receptionist API, AI Receptionist for Webex Calling API, and 77 more. Tagged areas include Fortune 100, Collaboration, Enterprise, Networking, and Security.


  The Cisco catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Cisco''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, engineering blog, support, and 70 more developer resources.'
plans:
- name: Cisco Plans Pricing
  plan_count: 3
  slug: cisco-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Cisco Rate Limits
  slug: cisco-rate-limits
rules:
- authorship: provider
  effective_rule_count: 22
  extends:
  - atomic_action_ruleset.yaml
  - workflow_ruleset.yaml
  name: Cisco — flowlint rules
  rule_count: 22
  severity_counts:
    error: 9
    hint: 2
    info: 2
    warn: 9
  slug: cisco-flowlint-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cisco — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cisco-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Cisco API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: cisco-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Cisco API Rules
  rule_count: 18
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 10
  slug: cisco-spectral-rules
scopes:
- name: Cisco Scopes
  scope_count: 0
  slug: cisco-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.85
  coverage:
    artifact_dirs: 48
    catalog_earned: 77.9
    catalog_earned_first_party: 18.0
    catalog_gap: 37.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 86.4
    contract_quality: 66.0
    developer_ergonomics: 74.0
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 65.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 2.8
      derived: 2
      marker_coverage: 100.0
      total: 73
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cisco/cisco-2026-07-25T205421.png
security:
- kind: authentication
  name: Cisco Authentication
  slug: cisco-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cisco Domain Security
  slug: cisco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Vulnerability Disclosure
  slug: cisco-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cisco
tags:
- Fortune 100
- Collaboration
- Enterprise
- Networking
- Security
- SD-WAN
use_cases:
- description: Automate network device configuration changes across thousands of devices using APIs and templates.
  name: Network Configuration Management
- description: Programmatically manage access control policies, security groups, and compliance enforcement.
  name: Security Policy Automation
- description: Build bots, integrations, and custom applications on the Webex platform for team collaboration.
  name: Collaboration Integration
- description: Manage hybrid cloud infrastructure with Intersight APIs for lifecycle management and workload optimization.
  name: Cloud Infrastructure Management
- description: Collect and analyze network telemetry data for performance monitoring and troubleshooting.
  name: Network Monitoring and Analytics
website: https://www.cisco.com/
---
