---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 770
  human_in_the_loop: 19
  name: Cisco Identity Services Engine Agentic Access
  operation_count: 1457
  slug: cisco-ise-agentic-access
  summary_line: 1457 operations · 770 acting · 19 human-in-the-loop
api_count: 104
apis:
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The AcctStatus API from Cisco Identity Services Engine — 1 operation(s) for acctstatus.
  name: Cisco Identity Services Engine Acct Status API
  phrasing_intents:
  - id: getAcctStatus
    intent: Get accounting status for a MAC address
    question: How do I see accounting status for a device by MAC address?
  phrasing_ops: 1
  slug: cisco-ise-acctstatus-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The AcctStatusTT API from Cisco Identity Services Engine — 1 operation(s) for acctstatustt.
  name: Cisco Identity Services Engine Acct Status TT API
  phrasing_intents:
  - id: getAcctStatusTT
    intent: Get accounting status for a MAC address
    question: Has a device with a given MAC address been accounting for a set duration?
  phrasing_ops: 1
  slug: cisco-ise-acctstatustt-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The ACI Connection API from Cisco Identity Services Engine — 13 operation(s) for aci connection.
  name: Cisco Identity Services Engine ACI Connection API
  phrasing_intents:
  - id: getACIConnections
    intent: List all ACI connections
    question: Which ACI connections are configured in TrustSec?
  - id: saveACIConnection
    intent: Save an ACI connection
    question: How do I add a new ACI connection with a template and selected EPGs?
  - id: actionAciConnector
    intent: Connect, suspend or delete ACI connections
    question: Can I connect several ACI connections in one request?
  - id: saveAndConnectToACI
    intent: Save and connect to ACI
    question: How do I save an ACI connection and connect to it in one step?
  - id: getContracts
    intent: Fetch ACI contracts for SGT rules
    question: Which contracts does ACI have for my outbound SGT domain rules?
  - id: getAuthDomains
    intent: Fetch authentication domains from ACI
    question: What authentication domains exist in my ACI fabric?
  - id: validateACIReadiness
    intent: Check ISE readiness for ACI connection
    question: Is Identity Services Engine ready to connect to ACI?
  - id: getReservedSgtRanges
    intent: List reserved SGT ranges for ACI
    question: Which SGT ranges are reserved for my ACI connections?
  phrasing_ops: 16
  slug: cisco-ise-aci-connection-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The ACI Data API from Cisco Identity Services Engine — 10 operation(s) for aci data.
  name: Cisco Identity Services Engine ACI Data API
  phrasing_intents:
  - id: getApplicationProfilesPrefetch
    intent: Fetch application profiles from an ACI connection
    question: How do I get the application profile list from an ACI connection?
  - id: getEpgsPrefetch
    intent: Fetch EPGs from an ACI connection
    question: How do I get the EPG list from an ACI connection?
  - id: getApplicationProfilesFilter
    intent: Get application profiles from selected EPGs
    question: Which application profiles are used by a particular EPG?
  - id: getEpgsFilter
    intent: Get EPGs from selected EPGs
    question: Which EPGs are mapped to a given application profile?
  - id: getSecurityGroupsFilter
    intent: Get security groups from selected EPGs
    question: Which security groups are mapped to a given EPG?
  - id: getTenantsFilter
    intent: Get tenants from selected EPGs
    question: Which tenants contain a given EPG?
  - id: getVirtualNetworksFilter
    intent: Get virtual networks from selected EPGs
    question: Which virtual networks contain a given EPG?
  - id: getTenantsPrefetch
    intent: Fetch tenants from an ACI connection
    question: How do I get the tenant list from an ACI connection?
  phrasing_ops: 10
  slug: cisco-ise-aci-data-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The acibindings API from Cisco Identity Services Engine — 3 operation(s) for acibindings.
  name: Cisco Identity Services Engine Acibindings API
  phrasing_intents:
  - id: getAcibindingsGetall
    intent: List bindings from the older endpoint
    question: Can I list all bindings from the legacy acibindings endpoint?
  - id: getErsConfigAcibindingsGetall
    intent: Get all ACI bindings sent to or received from ISE
    question: Which ACI security group bindings did ISE send to or receive from a fabric?
  - id: getErsConfigAcibindingsVersioninfo
    intent: Get the ACI bindings version
    question: What version of the ACI bindings is this ISE running?
  phrasing_ops: 3
  slug: cisco-ise-acibindings-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The acisettings API from Cisco Identity Services Engine — 7 operation(s) for acisettings.
  name: Cisco Identity Services Engine Acisettings API
  phrasing_intents:
  - id: getAcisettings
    intent: Get ACI settings (legacy)
    question: What ACI settings does the older ERS API return?
  - id: putAcisettingsTestACIConnectivity
    intent: Test ACI connectivity (legacy)
    question: How do I test connectivity to the ACI Domain Manager with the legacy API?
  - id: putAcisettingsById
    intent: Update ACI settings
    question: Can I change the settings for an ACI integration profile?
  - id: getErsConfigAcisettings
    intent: Get ACI settings (ERS config)
    question: What ACI settings does the ERS config API return?
  - id: putErsConfigAcisettingsTestACIConnectivity
    intent: Test ACI connection (ERS config)
    question: How do I test the ACI Domain Manager connection through ERS config?
  - id: putErsConfigAcisettingsById
    intent: Update ACI settings via the ERS config endpoint
    question: How do I update ACI settings using the config endpoint?
  - id: getErsConfigAcisettingsVersioninfo
    intent: Get ACI settings version info
    question: Which version of the ACI settings are in use?
  phrasing_ops: 7
  slug: cisco-ise-acisettings-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The ActiveDirectories API from Cisco Identity Services Engine — 1 operation(s) for activedirectories.
  name: Cisco Identity Services Engine Active Directories API
  phrasing_intents:
  - id: getActiveDirectories
    intent: List configured Active Directory syncs
    question: Which Active Directory sync configurations are set up in Duo IdentitySync?
  phrasing_ops: 1
  slug: cisco-ise-activedirectories-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Admin Groups API from Cisco Identity Services Engine — 4 operation(s) for admin groups.
  name: Cisco Identity Services Engine Admin Groups API
  phrasing_intents:
  - id: listAllAdminGroups
    intent: List admin groups
    question: Which admin groups exist in my Cisco ISE network?
  - id: createAdminGroup
    intent: Create an admin group
    question: How do I create a new admin group for my network admins?
  - id: resetAdminGroups
    intent: Reset external admin groups
    question: How do I reset external admin groups in ISE?
  - id: getAdminGroupByName
    intent: Get an admin group
    question: What users and external groups belong to an admin group?
  - id: updateAdminGroup
    intent: Update an admin group
    question: How do I rename an admin group?
  - id: deleteAdminGroup
    intent: Delete an admin group
    question: How do I delete an admin group?
  - id: listAllExternalGroups
    intent: List external groups
    question: Which external groups are available in ISE?
  phrasing_ops: 7
  slug: cisco-ise-admin-groups-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Admin Users API from Cisco Identity Services Engine — 4 operation(s) for admin users.
  name: Cisco Identity Services Engine Admin Users API
  phrasing_intents:
  - id: listAllAdminUsers
    intent: List administrators in ISE
    question: Which administrators have been created in my ISE deployment?
  - id: createAdminUser
    intent: Create an administrator
    question: How do I create a new administrator in ISE?
  - id: createBulkAdminUsers
    intent: Create many administrators at once
    question: Can I bulk add several administrators in one request?
  - id: getAdminUserByName
    intent: Get an administrator's details
    question: What groups and status does a particular admin user have?
  - id: updateAdminUser
    intent: Update an administrator
    question: How do I deactivate an admin user?
  - id: deleteAdminUser
    intent: Delete an administrator
    question: How do I remove an administrator from ISE?
  - id: listAllNetworkUsers
    intent: List external network users
    question: Which external network users are configured in ISE?
  phrasing_ops: 7
  slug: cisco-ise-admin-users-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The adresourcereservation API from Cisco Identity Services Engine — 8 operation(s) for adresourcereservation.
  name: Cisco Identity Services Engine Adresourcereservation API
  phrasing_intents:
  - id: getAdresourcereservation
    intent: List AD resource reservations (ERS)
    question: Which Active Directory resource reservations are configured in ISE?
  - id: getAdresourcereservationNameByName
    intent: Look up an AD resource reservation by name (ERS)
    question: How do I find an AD resource reservation by its name using ERS?
  - id: getAdresourcereservationById
    intent: Get an address resource reservation
    question: How do I look up one IP address reservation by ID?
  - id: putAdresourcereservationById
    intent: Update an AD resource reservation (ERS)
    question: How do I change the settings of an AD resource reservation with ERS?
  - id: getErsConfigAdresourcereservationById
    intent: Get an AD resource reservation by ID (Config)
    question: Can I fetch an AD resource reservation by ID from the config API?
  - id: putErsConfigAdresourcereservationById
    intent: Update an AD resource reservation (Config)
    question: How do I update an AD resource reservation through the config API?
  - id: getErsConfigAdresourcereservation
    intent: List AD resource reservations (Config)
    question: Which AD resource reservations exist in ISE's config?
  - id: getErsConfigAdresourcereservationNameByName
    intent: Get an AD resource reservation by name (Config)
    question: Can I look up an AD resource reservation by name in the config API?
  phrasing_ops: 9
  slug: cisco-ise-adresourcereservation-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Alarm details API from Cisco Identity Services Engine — 2 operation(s) for alarm details.
  name: Cisco Identity Services Engine Alarm details API
  phrasing_intents:
  - id: getReportDefinitions
    intent: List alarm report definitions
    question: Which alarm reports and sections are available for alarm details?
  - id: getReportStoreData
    intent: Get alarm details report data
    question: How do I pull alarm data for one section of a report?
  phrasing_ops: 2
  slug: cisco-ise-alarm-details-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Alarm Instances Services API from Cisco Identity Services Engine — 6 operation(s) for alarm instances services.
  name: Cisco Identity Services Engine Alarm Instances Services API
  phrasing_intents:
  - id: acknowledgeAlarmInstancesByAlarmIds
    intent: Acknowledge all instances of several alarms
    question: How do I clear every instance of a set of alarm IDs at once?
  - id: acknowledgeAlarmInstances
    intent: Acknowledge specific alarm instances
    question: How do I acknowledge a list of alarm instances by their instance IDs?
  - id: getAlarmInstancesById
    intent: Retrieve one alarm instance
    question: What details are recorded for a single alarm instance?
  - id: getAllAlarmInstances
    intent: List all alarm instances across the system
    question: What alarms are currently active in my ISE deployment?
  - id: getAlarmInstancesSummary
    intent: Summarize alarm instances by alarm ID
    question: How many instances of each alarm ID are there?
  - id: getAlarmInstancesByType
    intent: List instances of one alarm
    question: How do I see every occurrence of a particular alarm?
  phrasing_ops: 6
  slug: cisco-ise-alarm-instances-services-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The AlarmConfigurations Services API from Cisco Identity Services Engine — 3 operation(s) for alarmconfigurations services.
  name: Cisco Identity Services Engine AlarmConfigurations Services API
  phrasing_intents:
  - id: getAllAlarms
    intent: List all alarm rules
    question: Which alarm rules are configured in ISE?
  - id: updateAlarmRules
    intent: Update alarm rules in bulk
    question: Can I change the suppression or notification settings of many alarms at once?
  - id: createAlarms
    intent: Create an alarm rule
    question: How do I create a new alarm rule for a specific severity?
  - id: removeAlarms
    intent: Delete several alarm rules
    question: Can I remove multiple alarm rules by their IDs?
  - id: fetchAlarmRuleTemplate
    intent: Get the alarm rule priming data
    question: What priming data is needed to create an alarm rule?
  - id: getAlarmById
    intent: Get one alarm rule
    question: How do I view a single alarm rule by its ID?
  - id: updateAlarm
    intent: Update one alarm rule
    question: Can I change the severity or suggested action of a single alarm rule?
  - id: removeAlarm
    intent: Delete one alarm rule
    question: How do I delete a single alarm rule by ID?
  phrasing_ops: 8
  slug: cisco-ise-alarmconfigurations-services-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The allowedprotocols API from Cisco Identity Services Engine — 3 operation(s) for allowedprotocols.
  name: Cisco Identity Services Engine Allowedprotocols API
  phrasing_intents:
  - id: getAllowedprotocols
    intent: List allowed protocols (ERS)
    question: Which protocols are allowed in ISE's ERS policy?
  - id: postAllowedprotocols
    intent: Create an allowed protocol (ERS)
    question: How do I add a new protocol to the allowed list in ERS?
  - id: getAllowedprotocolsNameByName
    intent: Get an allowed protocol by name (ERS)
    question: How do I look up an allowed protocol by its name in ERS?
  - id: getAllowedprotocolsById
    intent: Get an allowed protocol from the legacy ERS API
    question: How do I read an allowed protocol by ID in the legacy ERS API?
  - id: putAllowedprotocolsById
    intent: Replace an allowed protocol (ERS)
    question: How do I fully replace an allowed protocol in ERS?
  - id: deleteAllowedprotocolsById
    intent: Delete an allowed protocol (ERS)
    question: How do I remove an allowed protocol from ERS?
  - id: patchAllowedprotocolsById
    intent: Patch an allowed protocol (ERS)
    question: Can I change just one field of an allowed protocol in ERS?
  - id: getErsConfigAllowedprotocolsNameByName
    intent: Get an allowed protocol by name (ERS config)
    question: How do I fetch an allowed protocol by name from the ERS config API?
  phrasing_ops: 15
  slug: cisco-ise-allowedprotocols-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The ancendpoint API from Cisco Identity Services Engine — 11 operation(s) for ancendpoint.
  name: Cisco Identity Services Engine Ancendpoint API
  phrasing_intents:
  - id: getAncendpoint
    intent: List all ANC endpoints
    question: Which endpoints have an active ANC policy?
  - id: putAncendpointApply
    intent: Apply ANC endpoint changes
    question: How do I apply pending ANC endpoint changes?
  - id: putAncendpointClear
    intent: Clear ANC endpoint configuration
    question: Can I clear the required ANC configuration?
  - id: getAncendpointById
    intent: Get an ANC endpoint by ID
    question: What policy is applied to one ANC endpoint?
  - id: getErsConfigAncendpointById
    intent: Get an ANC endpoint by ID (ERS config)
    question: Can I fetch an ANC endpoint by ID using the ERS config API?
  - id: putErsConfigAncendpointClear
    intent: Clear required ANC config (ERS config)
    question: How do I clear required ANC configuration through the ERS config API?
  - id: getErsConfigAncendpoint
    intent: List all ANC endpoints
    question: Which ANC endpoints exist in my Cisco ISE deployment?
  - id: putErsConfigAncendpointApply
    intent: Apply required ANC config (ERS config)
    question: How do I apply required ANC configuration through the ERS config API?
  phrasing_ops: 11
  slug: cisco-ise-ancendpoint-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The ancpolicy API from Cisco Identity Services Engine — 9 operation(s) for ancpolicy.
  name: Cisco Identity Services Engine Ancpolicy API
  phrasing_intents:
  - id: getAncpolicy
    intent: List all AN/CL policies
    question: Which AN/CL policies are configured in ISE?
  - id: postAncpolicy
    intent: Create an AN/CL policy
    question: How do I create a new AN/CL policy?
  - id: getAncpolicyNameByName
    intent: Look up an AN/CL policy by name
    question: How do I find an AN/CL policy by its name?
  - id: getAncpolicyById
    intent: Get an ISE AnyConnect policy by ID (ERS)
    question: How do I read one AnyConnect network access policy from ISE using the ERS API?
  - id: putAncpolicyById
    intent: Update an AN/CL policy
    question: How do I change an existing AN/CL policy?
  - id: deleteAncpolicyById
    intent: Delete an AN/CL policy
    question: How do I delete an AN/CL policy?
  - id: getErsConfigAncpolicyNameByName
    intent: Get an AN/CL policy by name (ERS config)
    question: Can I fetch an AN/CL policy by name using the ERS config API?
  - id: getErsConfigAncpolicyById
    intent: Get an ISE AnyConnect policy by ID (legacy ERS)
    question: How do I fetch an ANC client policy from the legacy ERS API by its ID?
  phrasing_ops: 15
  slug: cisco-ise-ancpolicy-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The authorizationprofile API from Cisco Identity Services Engine — 3 operation(s) for authorizationprofile.
  name: Cisco Identity Services Engine Authorizationprofile API
  phrasing_intents:
  - id: getAuthorizationprofile
    intent: List authorization profiles (ERS)
    question: Which authorization profiles exist in the ERS configuration?
  - id: postAuthorizationprofile
    intent: Create an authorization profile (ERS)
    question: How do I create an authorization profile in the ERS configuration?
  - id: getAuthorizationprofileNameByName
    intent: Get an authorization profile by name (ERS)
    question: Can I look up an authorization profile by its name in ERS?
  - id: getAuthorizationprofileById
    intent: Look up an authorization profile by ID
    question: What settings does one authorization profile contain?
  - id: putAuthorizationprofileById
    intent: Replace an authorization profile (ERS)
    question: How do I overwrite an entire authorization profile in ERS?
  - id: deleteAuthorizationprofileById
    intent: Delete an authorization profile (ERS)
    question: How do I delete an authorization profile from ERS?
  - id: patchAuthorizationprofileById
    intent: Patch an authorization profile (ERS)
    question: Can I change just one attribute of an authorization profile in ERS?
  - id: getErsConfigAuthorizationprofileNameByName
    intent: Look up an authorization profile by name
    question: Can I fetch an authorization profile using its name instead of its ID?
  phrasing_ops: 15
  slug: cisco-ise-authorizationprofile-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The AuthStatus API from Cisco Identity Services Engine — 1 operation(s) for authstatus.
  name: Cisco Identity Services Engine Auth Status API
  phrasing_intents:
  - id: getAuthStatus
    intent: Get a device's authentication status by MAC
    question: Has a specific device been authenticated in ISE recently?
  phrasing_ops: 1
  slug: cisco-ise-authstatus-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Backup And Restore API from Cisco Identity Services Engine — 5 operation(s) for backup and restore.
  name: Cisco Identity Services Engine Backup And Restore API
  phrasing_intents:
  - id: configBackup
    intent: Take an on-demand configuration backup
    question: How do I take a manual backup of the Identity Services Engine configuration database?
  - id: cancelBackup
    intent: Cancel the running configuration backup
    question: How do I stop a configuration backup that is still running?
  - id: getLastConfigBackupStatus
    intent: Check the last configuration backup status
    question: When was the last configuration backup taken, and did it succeed?
  - id: restoreConfigBackup
    intent: Restore a configuration backup
    question: How do I restore the Identity Services Engine configuration from a backup file?
  - id: updateScheduledConfigBackup
    intent: Edit a scheduled configuration backup
    question: How do I change the schedule of an existing configuration backup?
  - id: createScheduledConfigBackup
    intent: Schedule a configuration backup
    question: How do I schedule a recurring backup of the Identity Services Engine configuration?
  phrasing_ops: 6
  slug: cisco-ise-backup-and-restore-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The byodportal API from Cisco Identity Services Engine — 2 operation(s) for byodportal.
  name: Cisco Identity Services Engine Byodportal API
  phrasing_intents:
  - id: getByodportal
    intent: List BYOD portals (legacy)
    question: Which BYOD portals exist in ISE?
  - id: postByodportal
    intent: Create a BYOD portal (legacy)
    question: How do I create a Bring-Your-Own-Device portal with the legacy API?
  - id: getByodportalByPortalId
    intent: Get a BYOD portal (legacy)
    question: Can I read one BYOD portal by ID with the legacy API?
  - id: putByodportalByPortalId
    intent: Update a BYOD portal (legacy)
    question: How do I update a BYOD portal with the legacy API?
  - id: deleteByodportalByPortalId
    intent: Delete a BYOD portal (legacy)
    question: Can I delete a BYOD portal through the legacy API?
  - id: getErsConfigByodportalByPortalId
    intent: Get a BYOD portal (ERS config)
    question: Can I fetch a BYOD portal by ID from the ERS config API?
  - id: putErsConfigByodportalByPortalId
    intent: Update a BYOD portal (ERS config)
    question: How do I update a BYOD portal through the ERS config API?
  - id: deleteErsConfigByodportalByPortalId
    intent: Delete a BYOD portal (ERS config)
    question: Can I delete a BYOD portal through the ERS config API?
  phrasing_ops: 11
  slug: cisco-ise-byodportal-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The certificateprofile API from Cisco Identity Services Engine — 7 operation(s) for certificateprofile.
  name: Cisco Identity Services Engine Certificateprofile API
  phrasing_intents:
  - id: getCertificateprofile
    intent: List certificate profiles (ERS)
    question: Which certificate profiles are configured in ISE?
  - id: postCertificateprofile
    intent: Create a certificate profile
    question: How do I add a new certificate profile for EAP authentication in ISE?
  - id: getCertificateprofileNameByName
    intent: Get a certificate profile by name
    question: How do I look up a certificate profile by name?
  - id: getCertificateprofileById
    intent: Get a certificate profile by its ID
    question: Can I fetch a certificate profile using its object ID?
  - id: putCertificateprofileById
    intent: Replace a certificate profile (ERS)
    question: How do I overwrite a certificate profile's full definition?
  - id: deleteCertificateprofileById
    intent: Delete a certificate profile (ERS)
    question: How do I delete a certificate profile by ID?
  - id: patchCertificateprofileById
    intent: Patch a certificate profile (ERS)
    question: Can I change just one field of a certificate profile?
  - id: getErsConfigCertificateprofileByName
    intent: Get an ERS config certificate profile
    question: Can I fetch an ERS config certificate profile by name?
  phrasing_ops: 15
  slug: cisco-ise-certificateprofile-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Certificates API from Cisco Identity Services Engine — 16 operation(s) for certificates.
  name: Cisco Identity Services Engine Certificates API
  phrasing_intents:
  - id: getCSRs
    intent: List certificate signing requests
    question: Which certificate signing requests have I generated in Cisco ISE?
  - id: generateCSR
    intent: Generate a certificate signing request
    question: How do I generate a CSR for a new certificate?
  - id: exportCSR
    intent: Export a certificate signing request
    question: How do I download a CSR I generated earlier?
  - id: generateIntermediateCACsr
    intent: Generate an intermediate CA certificate signing request
    question: How do I generate a CSR for an intermediate certificate authority?
  - id: getCSRById
    intent: Get a certificate signing request
    question: What details are stored on a CSR I generated?
  - id: deleteCSR
    intent: Delete a certificate signing request
    question: How do I remove a certificate signing request I no longer need?
  - id: regenerateISERootCA
    intent: Regenerate the internal root CA certificate chain
    question: How do I regenerate the internal root CA certificate chain?
  - id: renewCerts
    intent: Renew the OCSP responder and messaging service certificates
    question: How do I renew the OCSP responder and messaging service certificates?
  phrasing_ops: 22
  slug: cisco-ise-certificates-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The certificatetemplate API from Cisco Identity Services Engine — 7 operation(s) for certificatetemplate.
  name: Cisco Identity Services Engine Certificatetemplate API
  phrasing_intents:
  - id: getCertificatetemplate
    intent: List certificate templates (ERS)
    question: How do I list all certificate templates through the ERS API?
  - id: getCertificatetemplateNameByName
    intent: Get a certificate template by name (ERS)
    question: Can I look up an ERS certificate template by its name?
  - id: getCertificatetemplateById
    intent: Get an ERS certificate template by ID
    question: Can I read an ERS certificate template from the ERS config path?
  - id: getErsConfigCertificatetemplateByName
    intent: Get a certificate template by name (config)
    question: How do I fetch a certificate template by name through the config API?
  - id: getErsConfigCertificatetemplateById
    intent: Get a certificate template by its ID
    question: How do I get the details of one certificate template when I know its ID?
  - id: getErsConfigCertificatetemplate
    intent: List certificate templates (config)
    question: How do I list all certificate templates through the config API?
  - id: getErsConfigCertificatetemplateVersioninfo
    intent: Get certificate template version info
    question: What version information is available for certificate templates?
  phrasing_ops: 7
  slug: cisco-ise-certificatetemplate-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Classification rule API from Cisco Identity Services Engine — 4 operation(s) for classification rule.
  name: Cisco Identity Services Engine Classification rule API
  phrasing_intents:
  - id: getClassificationRuleList
    intent: List TrustSec classification rules
    question: Which classification rules are configured for TrustSec?
  - id: createClassificationRuleConfiguration
    intent: Create a classification rule for TrustSec
    question: How do I classify traffic by destination security group in TrustSec?
  - id: getClassificationRuleFilterPreview
    intent: Preview a classification rule's result
    question: What would happen to a packet that matches a classification rule I'm about to create?
  - id: reRankClassificationRules
    intent: Re-order TrustSec classification rules
    question: How do I change the order in which classification rules are evaluated?
  - id: getClassificationRuleById
    intent: Get a TrustSec classification rule
    question: What conditions and SGTs does one classification rule use?
  - id: updateClassificationRuleById
    intent: Update a TrustSec classification rule
    question: How do I change the primary SGT of an existing classification rule?
  - id: deleteClassificationRuleById
    intent: Delete a TrustSec classification rule
    question: How do I remove a classification rule from the TrustSec policy?
  phrasing_ops: 7
  slug: cisco-ise-classification-rule-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The clearthreatsandvulneribilities API from Cisco Identity Services Engine — 2 operation(s) for clearthreatsandvulneribilities.
  name: Cisco Identity Services Engine Clearthreatsandvulneribilities API
  phrasing_intents:
  - id: putErsConfigThreatClearThreatsAndVulneribilities
    intent: Clear threat events for a MAC address
    question: How do I clear the threat context and threat events for a device by its MAC address?
  - id: getErsConfigThreatVersioninfo
    intent: Get the clear threats and vulnerabilities version
    question: Which version of the clear threats and vulnerabilities API is available?
  phrasing_ops: 2
  slug: cisco-ise-clearthreatsandvulneribilities-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The CoA API from Cisco Identity Services Engine — 2 operation(s) for coa.
  name: Cisco Identity Services Engine Co A API
  phrasing_intents:
  - id: getCoAReauthStatus
    intent: Check a CoA reauthentication status
    question: Has the reauthentication I sent to a device gone through?
  - id: getCoADisconnectStatus
    intent: Check a CoA disconnect status
    question: Has the disconnect I sent to a device gone through?
  phrasing_ops: 2
  slug: cisco-ise-coa-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Configuration API from Cisco Identity Services Engine — 1 operation(s) for configuration.
  name: Cisco Identity Services Engine Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Get LSD settings
    question: Is endpoint ownership enabled in my LSD settings?
  - id: updateConfiguration
    intent: Enable or disable LSD settings
    question: How do I turn on endpoint ownership in LSD?
  phrasing_ops: 2
  slug: cisco-ise-configuration-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The ctsenvdata API from Cisco Identity Services Engine — 3 operation(s) for ctsenvdata.
  name: Cisco Identity Services Engine Ctsenvdata API
  phrasing_intents:
  - id: postCtsenvdata
    intent: Query CTS environment data (legacy)
    question: What does the legacy CTS environment data endpoint return?
  - id: postCtsapiV2Ctsenvdata
    intent: Query CTS environment data (v2)
    question: Where do I query TrustSec environment data against the v2 path?
  - id: postCtsapiV3Ctsenvdata
    intent: Query CTS environment data (v3)
    question: Can I query environment data through the v3 CTS endpoint?
  phrasing_ops: 3
  slug: cisco-ise-ctsenvdata-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The ctsmatrix API from Cisco Identity Services Engine — 3 operation(s) for ctsmatrix.
  name: Cisco Identity Services Engine Ctsmatrix API
  phrasing_intents:
  - id: postCtsmatrix
    intent: Query TrustSec matrix (v1)
    question: How do I query the TrustSec matrix with the v1 API?
  - id: postCtsapiV2Ctsmatrix
    intent: Query TrustSec matrix (v2)
    question: Can I query the TrustSec matrix using the v2 API?
  - id: postCtsapiV3Ctsmatrix
    intent: Query TrustSec matrix (v3)
    question: How do I query the TrustSec matrix with the v3 API?
  phrasing_ops: 3
  slug: cisco-ise-ctsmatrix-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Data Access API from Cisco Identity Services Engine — 2 operation(s) for data access.
  name: Cisco Identity Services Engine Data Access API
  phrasing_intents:
  - id: listAllDataAccess
    intent: List all data access in ISE
    question: Which data access entries are defined in my ISE deployment?
  - id: updateDataAccess
    intent: Update an existing data access entry
    question: How do I change the privileges of a data access entry I already created?
  - id: createDataAccess
    intent: Create a new data access entry
    question: How do I define a new data access entry with specific privileges?
  - id: getDataAccessByName
    intent: Get a data access entry
    question: Which tabs does a particular data access entry grant access to?
  - id: deleteDataAccess
    intent: Delete a data access entry
    question: How do I remove a data access entry I no longer need?
  phrasing_ops: 5
  slug: cisco-ise-data-access-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Dataconnect Services API from Cisco Identity Services Engine — 5 operation(s) for dataconnect services.
  name: Cisco Identity Services Engine Dataconnect Services API
  phrasing_intents:
  - id: getOdbcDetail
    intent: Get Data Connect ODBC details
    question: What ODBC connection details does Data Connect use?
  - id: getDataconnectService
    intent: Get the Data Connect feature status
    question: Is the Data Connect feature turned on?
  - id: updateDataconnectPassword
    intent: Change the Data Connect user password
    question: How do I reset the password for the Data Connect user?
  - id: updateDataconnectPasswordExpiry
    intent: Set how many days the Data Connect password stays valid
    question: How long can a Data Connect user keep their password before it expires?
  - id: setDataConnectService
    intent: Turn the Data Connect feature on or off
    question: How do I enable or disable the Data Connect feature?
  phrasing_ops: 5
  slug: cisco-ise-dataconnect-services-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Admin - MFA Rules API from Cisco Identity Services Engine — 3 operation(s) for device admin - mfa rules.
  name: Cisco Identity Services Engine Device Admin - MFA Rules API
  phrasing_intents:
  - id: getDeviceAdminPolicyByIdMfaRuleList
    intent: List MFA rules in a device admin policy
    question: Which multi-factor authentication rules apply to a device admin policy?
  - id: createDeviceAdminPolicyByIdMfaRule
    intent: Add an MFA rule to a device admin policy
    question: How do I require multi-factor authentication for certain device admin conditions?
  - id: resetHitCountsDeviceAdminPolicyByIdMfaRules
    intent: Reset MFA rule hit counts
    question: Can I reset the hit counts of MFA rules in a policy?
  - id: getDeviceAdminPolicyByIdMfaRuleById
    intent: Get one MFA rule in a device admin policy
    question: What condition and action does a specific MFA rule use?
  - id: updateDeviceAdminPolicyByIdMfaRuleById
    intent: Update an MFA rule in a device admin policy
    question: Can I change the MFA connection or fail action on an existing rule?
  - id: deleteDeviceAdminPolicyByIdMfaRuleById
    intent: Delete an MFA rule from a device admin policy
    question: How do I remove a multi-factor authentication rule from a policy?
  phrasing_ops: 6
  slug: cisco-ise-device-admin-mfa-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Authentication Rules API from Cisco Identity Services Engine — 3 operation(s) for device administration - authentication rules.
  name: Cisco Identity Services Engine Device Administration - Authentication Rules API
  phrasing_intents:
  - id: getDeviceAdminPolicyByIdAuthenticationRuleList
    intent: List device admin authentication rules
    question: What authentication rules are configured in a device admin policy set?
  - id: createDeviceAdminPolicyByIdAuthenticationRule
    intent: Add an authentication rule to a device admin policy
    question: How do I require a specific identity source for device admin authentication?
  - id: resetHitCountsDeviceAdminPolicyByIdAuthenticationRules
    intent: Reset hit counts for device admin rules
    question: Can I reset the hit counts on device admin authentication rules?
  - id: getDeviceAdminPolicyByIdAuthenticationRuleById
    intent: Get a device admin authentication rule
    question: What condition and action does one device admin authentication rule use?
  - id: updateDeviceAdminPolicyByIdAuthenticationRuleById
    intent: Update a device admin authentication rule
    question: How do I change the identity source on an existing device admin rule?
  - id: deleteDeviceAdminPolicyByIdAuthenticationRuleById
    intent: Delete a device admin authentication rule
    question: How do I remove an authentication rule from a device admin policy?
  phrasing_ops: 6
  slug: cisco-ise-device-administration-authentication-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Authorization Exception Rules API from Cisco Identity Services Engine — 3 operation(s) for device administration - authorization exception rules.
  name: Cisco Identity Services Engine Device Administration - Authorization Exception Rules API
  phrasing_intents:
  - id: getDeviceAdminPolicyByIdLocalExceptionRuleList
    intent: List local exception rules in a device admin policy
    question: Which local exception rules are defined in a device admin policy?
  - id: createDeviceAdminPolicyByIdLocalExceptionRule
    intent: Add a local exception rule to a device admin policy
    question: How do I let a specific user bypass device admin authorization?
  - id: resetHitCountsDeviceAdminPolicyByIdLocalExceptions
    intent: Reset hit counts of local exception rules
    question: How do I clear the hit counts on device admin exception rules?
  - id: getDeviceAdminPolicyByIdLocalExceptionRuleById
    intent: Get a local exception rule in a device admin policy
    question: What conditions does a specific device admin exception rule use?
  - id: updateDeviceAdminPolicyByIdLocalExceptionRuleById
    intent: Update a local exception rule in a device admin policy
    question: How do I change the conditions of an existing device admin exception rule?
  - id: deleteDeviceAdminPolicyByIdLocalExceptionRuleById
    intent: Delete a local exception rule from a device admin policy
    question: How do I remove a local exception rule from a device admin policy?
  phrasing_ops: 6
  slug: cisco-ise-device-administration-authorization-exception-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Authorization Global Exception Rules API from Cisco Identity Services Engine — 3 operation(s) for device administration - authorization global exception rules.
  name: Cisco Identity Services Engine Device Administration - Authorization Global Exception Rules API
  phrasing_intents:
  - id: getDeviceAdminPolicySetGlobalExceptionRuleList
    intent: List global device admin exception rules
    question: Which global exception rules are configured for device admin?
  - id: createDeviceAdminPolicySetGlobalException
    intent: Create a global device admin exception rule
    question: How do I allow certain commands for device administrators with a global exception rule?
  - id: resetHitCountsDeviceAdminGlobalExceptions
    intent: Reset hit counts of global exception rules
    question: How do I reset the hit counts of device admin global exception rules?
  - id: getDeviceAdminPolicySetGlobalExceptionByRuleId
    intent: Get a global device admin exception rule
    question: What commands and conditions does a specific device admin global exception rule have?
  - id: putDeviceAdminPolicySetGlobalExceptionByRuleId
    intent: Update a global device admin exception rule
    question: How do I change the commands allowed by an existing device admin global exception rule?
  - id: deleteDeviceAdminPolicysetGlobalExceptionByRuleId
    intent: Delete a global device admin exception rule
    question: How do I remove a device admin global exception rule?
  phrasing_ops: 6
  slug: cisco-ise-device-administration-authorization-global-exception-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Authorization Rules API from Cisco Identity Services Engine — 3 operation(s) for device administration - authorization rules.
  name: Cisco Identity Services Engine Device Administration - Authorization Rules API
  phrasing_intents:
  - id: getDeviceAdminPolicyByIdAuthorizationRuleList
    intent: List device admin authorization rules
    question: Which authorization rules are configured for a device admin policy?
  - id: createDeviceAdminPolicyByIdAuthorizationRule
    intent: Create a device admin authorization rule
    question: How do I allow certain commands for a device admin user?
  - id: resetHitCountsDeviceAdminPolicyByIdAuthorizationRules
    intent: Reset hit counts for device admin rules
    question: Can I reset the hit counts of device admin authorization rules?
  - id: getDeviceAdminPolicyByIdAuthorizationRuleById
    intent: Get a device admin authorization rule
    question: What conditions and commands does one device admin authorization rule have?
  - id: updateDeviceAdminPolicyByIdAuthorizationRuleById
    intent: Update a device admin authorization rule
    question: How do I change the commands allowed by a device admin rule?
  - id: deleteDeviceAdminPolicyByIdAuthorizationRuleById
    intent: Delete a device admin authorization rule
    question: How do I remove an authorization rule from a device admin policy?
  phrasing_ops: 6
  slug: cisco-ise-device-administration-authorization-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Command Sets API from Cisco Identity Services Engine — 1 operation(s) for device administration - command sets.
  name: Cisco Identity Services Engine Device Administration - Command Sets API
  phrasing_intents:
  - id: getDeviceAdminCommandSets
    intent: List device administration command sets
    question: Which command sets are available for device administration?
  phrasing_ops: 1
  slug: cisco-ise-device-administration-command-sets-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Conditions API from Cisco Identity Services Engine — 6 operation(s) for device administration - conditions.
  name: Cisco Identity Services Engine Device Administration - Conditions API
  phrasing_intents:
  - id: getDeviceAdminConditions
    intent: List device admin library conditions
    question: What conditions are available for device admin rules?
  - id: postDeviceAdminCondition
    intent: Create a device admin library condition
    question: How do I create a new condition for device admin rules?
  - id: getDeviceAdminConditionsForAuthenticationRule
    intent: List conditions for device admin authentication
    question: Which conditions can be used in device admin authentication rules?
  - id: getDeviceAdminConditionsForAuthorizationRule
    intent: List conditions for device admin authorization
    question: Which conditions can be used in device admin authorization rules?
  - id: getDeviceAdminConditionByConditionName
    intent: Get a device admin condition by name
    question: How do I look up a device admin condition by its name?
  - id: putDeviceAdminConditionByConditionName
    intent: Update a device admin condition by name
    question: How do I change an existing device admin condition?
  - id: deleteDeviceAdminConditionByConditionName
    intent: Delete a device admin condition by name
    question: How do I delete a device admin condition?
  - id: getDeviceAdminConditionsForPolicySet
    intent: List conditions for device admin policy sets
    question: Which conditions can be used in device admin policy sets?
  phrasing_ops: 11
  slug: cisco-ise-device-administration-conditions-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Dictionary Attributes List API from Cisco Identity Services Engine — 3 operation(s) for device administration - dictionary attributes list.
  name: Cisco Identity Services Engine Device Administration - Dictionary Attributes List API
  phrasing_intents:
  - id: getDeviceAdminDictionariesAuthentication
    intent: List authentication dictionary attributes
    question: Which attributes can I use in device admin authentication dictionaries?
  - id: getDeviceAdminDictionariesAuthorization
    intent: List authorization dictionary attributes
    question: Which attributes can I use in device admin authorization dictionaries?
  - id: getDeviceAdminDictionariesPolicyset
    intent: List policyset dictionary attributes
    question: Which attributes can I use in device admin policyset dictionaries?
  phrasing_ops: 3
  slug: cisco-ise-device-administration-dictionary-attributes-list-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Identity Stores API from Cisco Identity Services Engine — 1 operation(s) for device administration - identity stores.
  name: Cisco Identity Services Engine Device Administration - Identity Stores API
  phrasing_intents:
  - id: getDeviceAdminIdentityStores
    intent: List identity stores for device admin
    question: Which identity stores are configured for device administration authentication?
  phrasing_ops: 1
  slug: cisco-ise-device-administration-identity-stores-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Network Conditions API from Cisco Identity Services Engine — 2 operation(s) for device administration - network conditions.
  name: Cisco Identity Services Engine Device Administration - Network Conditions API
  phrasing_intents:
  - id: getDeviceAdminNetworkConditions
    intent: List device admin network conditions
    question: What network conditions are configured for device administration?
  - id: postDeviceAdminNetworkCondition
    intent: Create a device admin network condition
    question: How do I create a network condition for device administration?
  - id: getDeviceAdminNetworkConditionByConditionId
    intent: Get a device admin network condition
    question: What type and conditions does a device admin network condition have?
  - id: putDeviceAdminNetworkConditionByConditionId
    intent: Update a device admin network condition
    question: How do I change an existing device admin network condition?
  - id: deleteDeviceAdminNetworkConditionByConditionId
    intent: Delete a device admin network condition
    question: How do I remove a device admin network condition?
  phrasing_ops: 5
  slug: cisco-ise-device-administration-network-conditions-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Policy Sets API from Cisco Identity Services Engine — 3 operation(s) for device administration - policy sets.
  name: Cisco Identity Services Engine Device Administration - Policy Sets API
  phrasing_intents:
  - id: getDeviceAdminPolicySetList
    intent: List device admin policy sets
    question: What device admin policy sets are configured in ISE?
  - id: createDeviceAdminPolicySet
    intent: Create a device admin policy set
    question: How do I create a policy set that matches devices based on a condition?
  - id: resetHitCountsDeviceAdminPolicySets
    intent: Reset hit counts for device admin policy sets
    question: How do I reset the match hit counts across all device admin policy sets?
  - id: getDeviceAdminPolicySetById
    intent: Get a device admin policy set
    question: What condition and rank does a specific device admin policy set have?
  - id: updateDeviceAdminPolicySetById
    intent: Update a device admin policy set
    question: How do I change the condition on an existing device admin policy set?
  - id: deleteDeviceAdminPolicySetById
    intent: Delete a device admin policy set
    question: How do I remove a device admin policy set?
  phrasing_ops: 6
  slug: cisco-ise-device-administration-policy-sets-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Service Names API from Cisco Identity Services Engine — 1 operation(s) for device administration - service names.
  name: Cisco Identity Services Engine Device Administration - Service Names API
  phrasing_intents:
  - id: getDeviceAdminServiceNames
    intent: List device admin service names
    question: Which protocols and server sequences can be used in device admin policies?
  phrasing_ops: 1
  slug: cisco-ise-device-administration-service-names-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Shell Profiles API from Cisco Identity Services Engine — 1 operation(s) for device administration - shell profiles.
  name: Cisco Identity Services Engine Device Administration - Shell Profiles API
  phrasing_intents:
  - id: getDeviceAdminProfiles
    intent: List shell profiles for device admin
    question: Which shell profiles are configured for device administration?
  phrasing_ops: 1
  slug: cisco-ise-device-administration-shell-profiles-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Device Administration - Time/Date Conditions API from Cisco Identity Services Engine — 2 operation(s) for device administration - time/date conditions.
  name: Cisco Identity Services Engine Device Administration - Time/Date Conditions API
  phrasing_intents:
  - id: getDeviceAdminTimeConditions
    intent: List time and date conditions
    question: Which time and date conditions are defined for device admin policies?
  - id: postDeviceAdminTimeCondition
    intent: Create a time and date condition
    question: How do I allow access only during certain hours of the day?
  - id: getDeviceAdminTimeConditionByConditionId
    intent: Get a time and date condition
    question: What hours and days does a particular time condition cover?
  - id: putDeviceAdminTimeConditionByConditionId
    intent: Update a time and date condition
    question: How do I change the hours a time condition applies?
  - id: deleteDeviceAdminTimeConditionByConditionId
    intent: Delete a time and date condition
    question: How do I remove a time condition from device admin policies?
  phrasing_ops: 5
  slug: cisco-ise-device-administration-time-date-conditions-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The downloadableacl API from Cisco Identity Services Engine — 2 operation(s) for downloadableacl.
  name: Cisco Identity Services Engine Downloadableacl API
  phrasing_intents:
  - id: getDownloadableacl
    intent: List downloadable ACLs (ERS)
    question: Which downloadable ACLs are configured in ISE?
  - id: postDownloadableacl
    intent: Create a downloadable ACL (ERS)
    question: How do I create a downloadable ACL through the ERS API?
  - id: getDownloadableaclById
    intent: Get a downloadable ACL (ERS)
    question: What does one downloadable ACL contain?
  - id: putDownloadableaclById
    intent: Replace a downloadable ACL (ERS)
    question: How do I overwrite a downloadable ACL completely?
  - id: deleteDownloadableaclById
    intent: Delete a downloadable ACL (ERS)
    question: How do I delete a downloadable ACL?
  - id: patchDownloadableaclById
    intent: Update fields of a downloadable ACL (ERS)
    question: Can I change only some fields of a downloadable ACL?
  - id: getErsConfigDownloadableaclById
    intent: Get a downloadable ACL (ERS config)
    question: Can I fetch a downloadable ACL by ID from the config endpoint?
  - id: patchErsConfigDownloadableaclById
    intent: Update a downloadable ACL
    question: How do I change a downloadable ACL that I already created?
  phrasing_ops: 13
  slug: cisco-ise-downloadableacl-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Duo-IdentitySync API from Cisco Identity Services Engine — 5 operation(s) for duo-identitysync.
  name: Cisco Identity Services Engine Duo Identity Sync API
  phrasing_intents:
  - id: getIdentitysync
    intent: List Duo IdentitySync configurations
    question: Which Duo IdentitySync configurations are set up in ISE?
  - id: createIdentitysync
    intent: Create a Duo IdentitySync configuration
    question: How do I set up a new sync between Active Directory and Duo?
  - id: updateStatus
    intent: Update an IdentitySync status
    question: Can I pause or resume an IdentitySync sync by changing its status?
  - id: cancelSync
    intent: Cancel an IdentitySync sync
    question: How do I stop a directory sync that is in progress?
  - id: sync
    intent: Start an IdentitySync sync
    question: How do I kick off a directory sync now?
  - id: getIdentitysyncBySyncName
    intent: Get one IdentitySync configuration
    question: What are the settings of one IdentitySync configuration?
  - id: updateIdentitysyncBySyncName
    intent: Update an IdentitySync configuration
    question: How do I change the settings of an existing IdentitySync configuration?
  - id: deleteIdentitySyncBySyncName
    intent: Delete an IdentitySync configuration
    question: How do I remove an IdentitySync configuration?
  phrasing_ops: 8
  slug: cisco-ise-duo-identitysync-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Duo-Mfa API from Cisco Identity Services Engine — 3 operation(s) for duo-mfa.
  name: Cisco Identity Services Engine Duo Mfa API
  phrasing_intents:
  - id: getMfa
    intent: List Duo MFA configurations
    question: Which Duo MFA configurations are configured in ISE?
  - id: createMfa
    intent: Create a Duo MFA configuration
    question: How do I add a new Duo MFA configuration for two-factor authentication?
  - id: testConnection
    intent: Test a Duo MFA configuration's keys
    question: How do I verify the Auth and Admin API keys of a Duo MFA configuration?
  - id: getMfaByconnectionName
    intent: Get a Duo MFA configuration
    question: What are the settings of one Duo MFA configuration?
  - id: updateMFaByConnectionName
    intent: Update a Duo MFA configuration
    question: How do I change the settings of an existing Duo MFA configuration?
  - id: deleteMfaByConnectionName
    intent: Delete a Duo MFA configuration
    question: How do I remove a Duo MFA configuration?
  phrasing_ops: 6
  slug: cisco-ise-duo-mfa-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The egressmatrixcell API from Cisco Identity Services Engine — 13 operation(s) for egressmatrixcell.
  name: Cisco Identity Services Engine Egressmatrixcell API
  phrasing_intents:
  - id: getEgressmatrixcell
    intent: List egress matrix cells (ERS)
    question: Which SGT egress matrix cells are enabled in my TrustSec deployment?
  - id: postEgressmatrixcell
    intent: Create an egress matrix cell (ERS)
    question: How do I add an egress matrix cell through the ERS API?
  - id: putEgressmatrixcellStatusByStatus
    intent: Set status of all egress matrix cells (ERS)
    question: Can I disable every egress matrix cell at once?
  - id: putEgressmatrixcellClonecellByIdSrcSgtBySrcSgtIdDstSgtByDstSgtId
    intent: Clone an egress matrix cell (ERS)
    question: How do I copy an existing egress matrix cell to a new source and destination SGT?
  - id: putEgressmatrixcellClearallmatrixcells
    intent: Clear all egress matrix cells (ERS)
    question: How do I wipe every egress matrix cell from the TrustSec deployment?
  - id: getEgressmatrixcellById
    intent: Get an egress matrix cell (ERS)
    question: What source and destination SGTs does a specific legacy egress matrix cell have?
  - id: putEgressmatrixcellById
    intent: Update an egress matrix cell (ERS)
    question: How do I change the source or destination SGT of an existing egress matrix cell?
  - id: deleteEgressmatrixcellById
    intent: Delete an egress matrix cell (ERS)
    question: How do I remove an egress matrix cell from the TrustSec deployment?
  phrasing_ops: 19
  slug: cisco-ise-egressmatrixcell-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The enable-MFA API from Cisco Identity Services Engine — 1 operation(s) for enable-mfa.
  name: Cisco Identity Services Engine Enable MFA API
  phrasing_intents:
  - id: enableMFA
    intent: Enable or disable Duo MFA
    question: How do I turn on Duo Multi-Factor Authentication for my network?
  phrasing_ops: 1
  slug: cisco-ise-enable-mfa-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The endpoint API from Cisco Identity Services Engine — 7 operation(s) for endpoint.
  name: Cisco Identity Services Engine Endpoint API
  phrasing_intents:
  - id: getEndpoint
    intent: List endpoints in the ERS database
    question: Which endpoints are registered in the ERS database?
  - id: postEndpoint
    intent: Register an endpoint in the ERS database
    question: How do I register a new endpoint with the ERS database?
  - id: putEndpointByIdDeregister
    intent: De-register an endpoint from ERS
    question: How do I de-register an endpoint from the ERS database?
  - id: putEndpointByIdReleaserejectedendpoint
    intent: Release a rejected endpoint
    question: How do I release an endpoint that was rejected during registration?
  - id: getEndpointGetrejectedendpoints
    intent: List rejected endpoints in the ERS database
    question: Which endpoints were rejected during registration in ERS?
  - id: getEndpointNameByName
    intent: Get an endpoint by name
    question: How do I look up an endpoint by its name in ERS?
  - id: getEndpointById
    intent: Get an endpoint by ID
    question: How do I fetch an endpoint's details from ERS by its ID?
  - id: putEndpointById
    intent: Update an endpoint's profile
    question: How do I change an endpoint's profile in the ERS database?
  phrasing_ops: 25
  slug: cisco-ise-endpoint-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Endpoint Stop Replication Service API from Cisco Identity Services Engine — 1 operation(s) for endpoint stop replication service.
  name: Cisco Identity Services Engine Endpoint Stop Replication Service API
  phrasing_intents:
  - id: getStopReplicationStatus
    intent: Check the endpoint stop replication status
    question: Is the endpoint stop replication service currently enabled?
  - id: setStopReplicationService
    intent: Enable or disable endpoint stop replication
    question: How do I turn off endpoint stop replication?
  phrasing_ops: 2
  slug: cisco-ise-endpoint-stop-replication-service-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The endpointcert API from Cisco Identity Services Engine — 1 operation(s) for endpointcert.
  name: Cisco Identity Services Engine Endpointcert API
  phrasing_intents:
  - id: putEndpointcertCertRequest
    intent: Request a certificate for an endpoint
    question: How do I request a certificate for an endpoint in ISE?
  phrasing_ops: 1
  slug: cisco-ise-endpointcert-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The endpointcertificate API from Cisco Identity Services Engine — 2 operation(s) for endpointcertificate.
  name: Cisco Identity Services Engine Endpointcertificate API
  phrasing_intents:
  - id: putErsConfigEndpointcertCertRequest
    intent: Create an endpoint certificate from Internal CA
    question: How do I get an endpoint certificate signed by the Cisco ISE Internal CA?
  - id: getErsConfigEndpointcertVersioninfo
    intent: Get endpoint certificate version info
    question: Which version of the endpoint certificate service is running?
  phrasing_ops: 2
  slug: cisco-ise-endpointcertificate-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The endpoints API from Cisco Identity Services Engine — 5 operation(s) for endpoints.
  name: Cisco Identity Services Engine Endpoints API
  phrasing_intents:
  - id: list_1
    intent: List endpoints
    question: Which endpoints are registered in ISE?
  - id: createEndPoint
    intent: Register a new endpoint
    question: How do I register a new device as an endpoint?
  - id: updateBulkEndPoints
    intent: Update endpoints in bulk
    question: Can I update many endpoints at once?
  - id: createBulkEndPoints
    intent: Register endpoints in bulk
    question: Can I register many endpoints at once?
  - id: deleteBulkEndPoints
    intent: Delete endpoints in bulk
    question: Can I remove many endpoints at once?
  - id: getDeviceTypeSummary
    intent: Summarize endpoint device types
    question: What device types are registered in ISE?
  - id: get_1
    intent: Get an endpoint by ID or MAC
    question: How do I look up an endpoint by its MAC address?
  - id: updateEndpoint
    intent: Update an endpoint
    question: How do I change an endpoint's group or profile?
  phrasing_ops: 10
  slug: cisco-ise-endpoints-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Export-Posture API from Cisco Identity Services Engine — 6 operation(s) for export-posture.
  name: Cisco Identity Services Engine Export Posture API
  phrasing_intents:
  - id: postureCancelExport
    intent: Cancel an ongoing posture policy export
    question: How do I stop a posture policy export that is still running?
  - id: exportAndDownloadPosturePolicies
    intent: Export posture policies synchronously
    question: Can I export posture policies and download the file right away?
  - id: exportCurrentStatus
    intent: Check the posture policy export status
    question: Is my posture policy export finished yet?
  - id: postureDiscardExport
    intent: Discard exported posture policy files
    question: How do I clean up the exported posture policy files?
  - id: postureDownloadPolicy
    intent: Download the posture policy export file
    question: How do I download the posture export zip file?
  - id: exportPoliciesBySelectedIds
    intent: Export posture policies
    question: Can I download the posture policies I selected?
  phrasing_ops: 6
  slug: cisco-ise-export-posture-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The External Connection API from Cisco Identity Services Engine — 1 operation(s) for external connection.
  name: Cisco Identity Services Engine External Connection API
  phrasing_intents:
  - id: getExternalConnections
    intent: List TrustSec external connections
    question: Which ACI and workload connections are configured for TrustSec integration?
  phrasing_ops: 1
  slug: cisco-ise-external-connection-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The externalradiusserver API from Cisco Identity Services Engine — 3 operation(s) for externalradiusserver.
  name: Cisco Identity Services Engine Externalradiusserver API
  phrasing_intents:
  - id: getExternalradiusserver
    intent: List external RADIUS servers (ERS)
    question: Which external RADIUS servers are configured in ISE?
  - id: postExternalradiusserver
    intent: Create an external RADIUS server (ERS)
    question: How do I add an external RADIUS server to ISE?
  - id: getExternalradiusserverNameByName
    intent: Get an external RADIUS server by name (ERS)
    question: How do I look up an external RADIUS server by its name?
  - id: getExternalradiusserverById
    intent: Retrieve an external RADIUS server by its ID
    question: How do I pull up the details of one external RADIUS server when I already have its ID?
  - id: putExternalradiusserverById
    intent: Replace an external RADIUS server (ERS)
    question: How do I overwrite an external RADIUS server's configuration?
  - id: deleteExternalradiusserverById
    intent: Delete an external RADIUS server (ERS)
    question: How do I remove an external RADIUS server?
  - id: patchExternalradiusserverById
    intent: Update attributes of an external RADIUS server (ERS)
    question: Can I change just the IP or port of an external RADIUS server?
  - id: getErsConfigExternalradiusserver
    intent: List external RADIUS servers (ERS config)
    question: How do I get all external RADIUS servers from the ERS config API?
  phrasing_ops: 10
  slug: cisco-ise-externalradiusserver-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The FailureReasons API from Cisco Identity Services Engine — 1 operation(s) for failurereasons.
  name: Cisco Identity Services Engine Failure Reasons API
  phrasing_intents:
  - id: getFailureReasons
    intent: List authentication failure reasons
    question: What reasons can an authentication attempt fail with?
  phrasing_ops: 1
  slug: cisco-ise-failurereasons-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The filterpolicy API from Cisco Identity Services Engine — 2 operation(s) for filterpolicy.
  name: Cisco Identity Services Engine Filterpolicy API
  phrasing_intents:
  - id: getFilterpolicy
    intent: List filter policies (ERS)
    question: Which filter policies are configured in the ERS database?
  - id: postFilterpolicy
    intent: Create a filter policy (ERS)
    question: How do I create a new filter policy with ERS?
  - id: getFilterpolicyById
    intent: Get a filter policy (ERS)
    question: What does one ERS filter policy contain?
  - id: putFilterpolicyById
    intent: Replace a filter policy (ERS)
    question: How do I overwrite a filter policy completely with ERS?
  - id: deleteFilterpolicyById
    intent: Delete a filter policy (ERS)
    question: How do I delete a filter policy with ERS?
  - id: patchFilterpolicyById
    intent: Patch a filter policy (ERS)
    question: Can I change just one field of a filter policy with ERS?
  - id: getErsConfigFilterpolicyById
    intent: Get a filter policy by ID (config)
    question: Can I fetch a filter policy by ID through the config API?
  - id: patchErsConfigFilterpolicyById
    intent: Patch a filter policy (config)
    question: Can I partially update a filter policy through the config API?
  phrasing_ops: 13
  slug: cisco-ise-filterpolicy-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The guestlocation API from Cisco Identity Services Engine — 5 operation(s) for guestlocation.
  name: Cisco Identity Services Engine Guestlocation API
  phrasing_intents:
  - id: getGuestlocation
    intent: List guest locations (legacy)
    question: What guest locations are configured in ISE?
  - id: getGuestlocationById
    intent: Get a guest location (legacy)
    question: How do I read one guest location from the legacy endpoint?
  - id: getErsConfigGuestlocationById
    intent: Get a guest location (ERS config)
    question: Can I fetch one guest location by ID from the ERS config API?
  - id: getErsConfigGuestlocation
    intent: List all guest locations
    question: Which guest locations exist in my ISE deployment?
  - id: getErsConfigGuestlocationVersioninfo
    intent: Get guest location version info
    question: What version information is available for guest locations?
  phrasing_ops: 5
  slug: cisco-ise-guestlocation-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The guestsmtpnotificationsettings API from Cisco Identity Services Engine — 2 operation(s) for guestsmtpnotificationsettings.
  name: Cisco Identity Services Engine Guestsmtpnotificationsettings API
  phrasing_intents:
  - id: getGuestsmtpnotificationsettings
    intent: List guest SMTP notification settings
    question: Which guest email notification settings are configured?
  - id: postGuestsmtpnotificationsettings
    intent: Create guest SMTP notification settings
    question: How do I configure email notifications for guest users?
  - id: getGuestsmtpnotificationsettingsById
    intent: Get a guest SMTP notification setting
    question: What are the details of one guest SMTP notification setting?
  - id: putGuestsmtpnotificationsettingsById
    intent: Replace guest SMTP notification settings
    question: How do I overwrite a guest SMTP notification setting?
  - id: patchGuestsmtpnotificationsettingsById
    intent: Update fields of guest SMTP settings
    question: Can I change just the sender address of a guest SMTP setting?
  phrasing_ops: 5
  slug: cisco-ise-guestsmtpnotificationsettings-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The guestssid API from Cisco Identity Services Engine — 2 operation(s) for guestssid.
  name: Cisco Identity Services Engine Guestssid API
  phrasing_intents:
  - id: getGuestssid
    intent: List guest SSIDs (legacy ERS)
    question: How do I list all the guest SSIDs through the legacy ERS API?
  - id: postGuestssid
    intent: Create a guest SSID (legacy ERS)
    question: How do I create a guest SSID with the legacy ERS API?
  - id: getGuestssidById
    intent: Get a guest SSID (legacy ERS)
    question: How do I fetch one guest SSID by ID with the legacy ERS API?
  - id: putGuestssidById
    intent: Replace a guest SSID (legacy ERS)
    question: How do I fully replace a guest SSID with the legacy ERS API?
  - id: deleteGuestssidById
    intent: Delete a guest SSID (legacy ERS)
    question: How do I delete a guest SSID with the legacy ERS API?
  - id: patchGuestssidById
    intent: Patch a guest SSID (legacy ERS)
    question: How do I change just one field of a guest SSID with the legacy ERS API?
  - id: getErsConfigGuestssidById
    intent: Get a guest SSID (ERS config)
    question: How do I read a guest SSID by ID from the ERS config API?
  - id: patchErsConfigGuestssidById
    intent: Edit part of a guest SSID
    question: Can I change just the name or description of a guest SSID without resending everything?
  phrasing_ops: 13
  slug: cisco-ise-guestssid-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The guesttype API from Cisco Identity Services Engine — 4 operation(s) for guesttype.
  name: Cisco Identity Services Engine Guesttype API
  phrasing_intents:
  - id: getGuesttype
    intent: List guest types (legacy ERS)
    question: Which guest types are configured in the legacy ERS guest type API?
  - id: postGuesttype
    intent: Create a guest type (legacy ERS)
    question: How do I create a new guest type through the legacy ERS API?
  - id: putGuesttypeEmailById
    intent: Update a guest type's email settings (legacy ERS)
    question: How do I change the email settings of a guest type in the legacy ERS API?
  - id: putGuesttypeSmsById
    intent: Update the SMS configuration of a guest type
    question: How do I change the SMS settings for a guest type?
  - id: getGuesttypeById
    intent: Get a guest type (legacy ERS)
    question: How do I look up one guest type by ID in the legacy ERS API?
  - id: putGuesttypeById
    intent: Update a guest type (legacy ERS)
    question: How do I update an existing guest type through the legacy ERS API?
  - id: deleteGuesttypeById
    intent: Delete a guest type (legacy ERS)
    question: How do I delete a guest type through the legacy ERS API?
  - id: putErsConfigErsConfigGuesttypeEmailById
    intent: Update a guest type email (ERS Config)
    question: How do I update the email address on a guest type in the ERS Config API?
  phrasing_ops: 15
  slug: cisco-ise-guesttype-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The hotspotportal API from Cisco Identity Services Engine — 2 operation(s) for hotspotportal.
  name: Cisco Identity Services Engine Hotspotportal API
  phrasing_intents:
  - id: getHotspotportal
    intent: List hotspot portals (legacy ERS)
    question: Which legacy ERS hotspot portals are configured?
  - id: postHotspotportal
    intent: Create a hotspot portal (legacy ERS)
    question: How do I create a hotspot portal with the legacy ERS API?
  - id: getHotspotportalByPortalId
    intent: Get a hotspot portal (legacy ERS)
    question: What are the settings of one legacy ERS hotspot portal?
  - id: putHotspotportalByPortalId
    intent: Replace a hotspot portal (legacy ERS)
    question: How do I fully replace a legacy ERS hotspot portal?
  - id: deleteHotspotportalByPortalId
    intent: Delete a hotspot portal (legacy ERS)
    question: How do I remove a legacy ERS hotspot portal?
  - id: patchHotspotportalByPortalId
    intent: Patch a hotspot portal (legacy ERS)
    question: Can I change just the name of a legacy ERS hotspot portal?
  - id: getErsConfigHotspotportalByPortalId
    intent: Get a hotspot portal (ERS config)
    question: What does the ERS config API return for one hotspot portal?
  - id: patchErsConfigHotspotportalByPortalId
    intent: Patch a hotspot portal (ERS config)
    question: Can I partially update a hotspot portal through the ERS config API?
  phrasing_ops: 13
  slug: cisco-ise-hotspotportal-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The identitygroup API from Cisco Identity Services Engine — 3 operation(s) for identitygroup.
  name: Cisco Identity Services Engine Identitygroup API
  phrasing_intents:
  - id: getIdentitygroup
    intent: List identity groups
    question: Which identity groups are configured in ISE?
  - id: postIdentitygroup
    intent: Create an identity group
    question: How do I create a new identity group?
  - id: getIdentitygroupNameByName
    intent: Look up an identity group by name
    question: How do I find an identity group by its name?
  - id: getIdentitygroupById
    intent: Retrieve an identity group by its ID
    question: What are the settings of an ISE identity group when I already know its ID?
  - id: putIdentitygroupById
    intent: Replace an identity group
    question: How do I overwrite an identity group's full definition?
  - id: deleteIdentitygroupById
    intent: Delete an identity group
    question: How do I delete an identity group?
  - id: patchIdentitygroupById
    intent: Update attributes of an identity group
    question: Can I change just the description of an identity group?
  phrasing_ops: 7
  slug: cisco-ise-identitygroup-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The identitygroups API from Cisco Identity Services Engine — 4 operation(s) for identitygroups.
  name: Cisco Identity Services Engine Identitygroups API
  phrasing_intents:
  - id: getErsConfigIdentitygroupNameByName
    intent: Look up an identity group by name
    question: How do I find an identity group by its name?
  - id: getErsConfigIdentitygroupById
    intent: Look up an identity group by ID
    question: How do I fetch an identity group when I only have its ID?
  - id: deleteErsConfigIdentitygroupById
    intent: Delete an identity group
    question: How do I delete an identity group?
  - id: patchErsConfigIdentitygroupById
    intent: Update part of an identity group
    question: How do I change just one field of an identity group?
  - id: putErsConfigIdentitygroupById
    intent: Replace an identity group
    question: How do I fully replace an identity group's settings?
  - id: getErsConfigIdentitygroup
    intent: List all identity groups
    question: What identity groups exist in ISE?
  - id: postErsConfigIdentitygroup
    intent: Create an identity group
    question: How do I create a new identity group?
  - id: getErsConfigIdentitygroupVersioninfo
    intent: Get identity group version info
    question: Which version of the identity group schema is ISE on?
  phrasing_ops: 8
  slug: cisco-ise-identitygroups-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The idstoresequence API from Cisco Identity Services Engine — 3 operation(s) for idstoresequence.
  name: Cisco Identity Services Engine Idstoresequence API
  phrasing_intents:
  - id: getIdstoresequence
    intent: List identity store sequences (ERS)
    question: Which identity store sequences are configured in ISE?
  - id: postIdstoresequence
    intent: Create an identity store sequence (ERS)
    question: How do I create a new identity store sequence in ISE?
  - id: getIdstoresequenceNameByName
    intent: Get an identity store sequence by name (ERS)
    question: How do I look up an identity store sequence by its name?
  - id: getIdstoresequenceById
    intent: Look up an identity sequence by ID
    question: How do I read one identity store sequence by its ID?
  - id: putIdstoresequenceById
    intent: Replace an identity store sequence (ERS)
    question: How do I fully replace an identity store sequence?
  - id: deleteIdstoresequenceById
    intent: Delete an identity store sequence (ERS)
    question: How do I delete an identity store sequence?
  - id: patchIdstoresequenceById
    intent: Update fields of an identity store sequence (ERS)
    question: How do I change just some fields of an identity store sequence?
  - id: getErsConfigIdstoresequenceNameByName
    intent: Get an identity store sequence by name
    question: How do I fetch an identity store sequence by name using the ERS config API?
  phrasing_ops: 15
  slug: cisco-ise-idstoresequence-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Import-Posture API from Cisco Identity Services Engine — 16 operation(s) for import-posture.
  name: Cisco Identity Services Engine Import Posture API
  phrasing_intents:
  - id: executeImport
    intent: Execute the final posture import
    question: How do I finalize a posture import once all conflicts are resolved?
  - id: executeCompleteImportWithFile
    intent: Import posture from a repository
    question: How do I import posture from a file in a repository?
  - id: getConditionConflicts
    intent: List conflicting conditions in a posture import
    question: Which posture conditions conflict and need resolving?
  - id: resolveConditionConflicts
    intent: Resolve posture condition conflicts
    question: How do I submit resolutions for conflicting posture conditions?
  - id: getImportDetails
    intent: Get the posture import configuration
    question: What import method and encryption key are configured for my posture import?
  - id: configureImportDetails
    intent: Configure a posture import
    question: How do I set up a posture import from a local file?
  - id: getOtherConditions
    intent: List condition mappings for posture import
    question: What condition mappings are set for my posture import?
  - id: saveOtherConditions
    intent: Save posture condition mappings
    question: How do I import custom posture condition mappings?
  phrasing_ops: 23
  slug: cisco-ise-import-posture-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Inbound Rule API from Cisco Identity Services Engine — 5 operation(s) for inbound rule.
  name: Cisco Identity Services Engine Inbound Rule API
  phrasing_intents:
  - id: getIngressFilterList
    intent: List inbound TrustSec rules
    question: Which inbound rules are configured for TrustSec SXP domains?
  - id: createIngressFilterConfiguration
    intent: Create an inbound TrustSec rule
    question: How do I create an inbound rule that sends traffic to specific SXP domains?
  - id: getInboundRuleFilterPreview
    intent: Preview an inbound rule against bindings
    question: Can I preview how an inbound rule would match against my bindings data?
  - id: getInboundRuleFilterPreviewById
    intent: Preview an inbound rule's effect
    question: If I apply this inbound rule, which bindings would it match?
  - id: getIngressSxpDomains
    intent: List SXP domains for SGT data
    question: Which SXP domains carry SGT data for an application profile?
  - id: getIngressFilterById
    intent: Get an inbound TrustSec rule
    question: What conditions and SXP domains does a specific inbound rule have?
  - id: updateIngressFilterById
    intent: Update an inbound TrustSec rule
    question: How do I change the SXP domains an inbound rule sends to?
  - id: deleteIngressFilterById
    intent: Delete an inbound TrustSec rule
    question: How do I remove an inbound rule I no longer need?
  phrasing_ops: 8
  slug: cisco-ise-inbound-rule-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The internaluser API from Cisco Identity Services Engine — 7 operation(s) for internaluser.
  name: Cisco Identity Services Engine Internaluser API
  phrasing_intents:
  - id: getInternaluser
    intent: List internal users (ERS config)
    question: How do I list all internal users in ISE with the ERS config API?
  - id: postInternaluser
    intent: Create an internal user
    question: How do I create an internal user for an identity group?
  - id: getInternaluserNameByName
    intent: Get an internal user by name (ERS config)
    question: How do I look up an internal user by name with the ERS config API?
  - id: putInternaluserNameByName
    intent: Replace an internal user by name (ERS config)
    question: How do I fully replace an internal user by name with the ERS config API?
  - id: deleteInternaluserNameByName
    intent: Delete an internal user by name (ERS config)
    question: How do I delete an internal user by name with the ERS config API?
  - id: patchInternaluserNameByName
    intent: Patch an internal user by name (ERS config)
    question: How do I change just the email of an internal user by name with the ERS config API?
  - id: getInternaluserById
    intent: Get an internal user by ID
    question: How do I look up an internal user by its ID?
  - id: putInternaluserById
    intent: Replace an internal user by ID
    question: Can I overwrite an internal user's entire profile with a PUT by ID?
  phrasing_ops: 21
  slug: cisco-ise-internaluser-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The is-MFA-Enabled API from Cisco Identity Services Engine — 1 operation(s) for is-mfa-enabled.
  name: Cisco Identity Services Engine Is MFA Enabled API
  phrasing_intents:
  - id: isMfaEnabled
    intent: Check whether Duo MFA is enabled
    question: Is Duo Multi-Factor Authentication enabled in ISE?
  phrasing_ops: 1
  slug: cisco-ise-is-mfa-enabled-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The ldap API from Cisco Identity Services Engine — 8 operation(s) for ldap.
  name: Cisco Identity Services Engine Ldap API
  phrasing_intents:
  - id: getLdapRootcacertificates
    intent: Get LDAP root CA certificates
    question: Where can I download the root CA certificates used by LDAP?
  - id: getLdap
    intent: List LDAP servers
    question: Which LDAP servers are configured in ISE?
  - id: postLdap
    intent: Create an LDAP server
    question: How do I add a new LDAP server to ISE?
  - id: getLdapHosts
    intent: List LDAP server hosts
    question: Which hosts are configured for LDAP servers?
  - id: getLdapIssuercacertificates
    intent: Get LDAP issuer CA certificates
    question: Where can I download the issuer CA certificates for LDAP?
  - id: putLdapByIdTestbindprimary
    intent: Test binding to an LDAP server's primary host
    question: Can I test binding to the primary host of an LDAP server?
  - id: getLdapNameByName
    intent: Get an LDAP server by name
    question: How do I look up an LDAP server by its name?
  - id: putLdapByIdTestbindsecondary
    intent: Test binding to an LDAP server's secondary host
    question: Can I test binding to the secondary host of an LDAP server?
  phrasing_ops: 11
  slug: cisco-ise-ldap-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Licensing API from Cisco Identity Services Engine — 7 operation(s) for licensing.
  name: Cisco Identity Services Engine Licensing API
  phrasing_intents:
  - id: getConnectionType
    intent: Get the license connection type
    question: Which connection type is ISE using for its licenses?
  - id: getEvalLicenseInfo
    intent: Get evaluation license information
    question: What is the status of my evaluation license?
  - id: getFeatureToTierMapping
    intent: Map features to license tiers
    question: Which features come with each license tier?
  - id: getMiscLicenseState
    intent: Get miscellaneous license state
    question: Is the miscellaneous license enabled?
  - id: handleLicenseOperation
    intent: Enable or disable a miscellaneous license
    question: How do I disable the miscellaneous license?
  - id: getRegistrationInfo
    intent: Get license registration information
    question: What registration information is stored for my license?
  - id: createRegistrationInfo
    intent: Register a license with connection details
    question: How do I register a license using a token?
  - id: getSmartState
    intent: Get smart license information
    question: What is the current smart license state?
  phrasing_ops: 11
  slug: cisco-ise-licensing-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The mdm-action API from Cisco Identity Services Engine — 2 operation(s) for mdm-action.
  name: Cisco Identity Services Engine Mdm Action API
  phrasing_intents:
  - id: post<mdmServer>ByApiPathActionActionType=<action type>
    intent: Send an action command to an MDM server
    question: How do I send a full wipe or corporate wipe command to an MDM server?
  - id: post<mdmServerIp>ByApiPathActionActionType=<action type>
    intent: Send an action command to an MDM server by IP
    question: Can I send an MDM wipe command to a server by its IP address?
  phrasing_ops: 2
  slug: cisco-ise-mdm-action-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The mdm-device-attributes API from Cisco Identity Services Engine — 3 operation(s) for mdm-device-attributes.
  name: Cisco Identity Services Engine Mdm Device Attributes API
  phrasing_intents:
  - id: get<mdmServer>ByApiPathDevices
    intent: Query device attributes from an MDM server
    question: How do I look up a device's attributes by GUID on an MDM server?
  - id: get<mdmServerIp>ByApiPathDevices
    intent: Query device attributes by IP
    question: Can I query device attributes by MAC address using the IP path?
  - id: post<mdmServerIp>ByApiPathBatchdevices
    intent: Batch query device attributes
    question: Can I pass a list of MAC addresses to query device attributes in one request?
  phrasing_ops: 3
  slug: cisco-ise-mdm-device-attributes-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The mdm-messaging API from Cisco Identity Services Engine — 2 operation(s) for mdm-messaging.
  name: Cisco Identity Services Engine Mdm Messaging API
  phrasing_intents:
  - id: put<mdmServer>ByApiPathSendmessage
    intent: Send a message to a mobile device through MDM
    question: How does ISE push a message to a user's mobile device through the MDM server?
  - id: put<mdmServerIp>ByApiPathSendmessage
    intent: Send a message to a mobile device via MDM
    question: How does ISE send a message to a user's mobile device through their MDM server?
  phrasing_ops: 2
  slug: cisco-ise-mdm-messaging-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The mdm-server-info API from Cisco Identity Services Engine — 2 operation(s) for mdm-server-info.
  name: Cisco Identity Services Engine Mdm Server Info API
  phrasing_intents:
  - id: get<mdmServer>CiscoiseMdminfo
    intent: Get MDM server info with ISE API version
    question: Which vendor and product details does my MDM server report back to Cisco ISE?
  - id: get<mdmServerIp>CiscoiseMdminfo
    intent: Get MDM server info from an IP-based URL
    question: Can I fetch MDM server information when the server is addressed by IP rather than hostname?
  phrasing_ops: 2
  slug: cisco-ise-mdm-server-info-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Menu Access API from Cisco Identity Services Engine — 2 operation(s) for menu access.
  name: Cisco Identity Services Engine Menu Access API
  phrasing_intents:
  - id: listAllMenuAccess
    intent: List RBAC menu access
    question: Which menu access entries exist in ISE for role-based access?
  - id: updateMenuAccess
    intent: Update a menu access entry
    question: How do I change the privileges of an existing menu access entry?
  - id: createMenuAccess
    intent: Create a menu access entry
    question: How do I create a new menu access entry for a role?
  - id: getMenuAccessByName
    intent: Get a menu access entry
    question: What tabs does a given menu access entry cover?
  - id: deleteMenuAccess
    intent: Delete a menu access entry
    question: How do I remove a menu access entry I no longer need?
  phrasing_ops: 5
  slug: cisco-ise-menu-access-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The mydeviceportal API from Cisco Identity Services Engine — 2 operation(s) for mydeviceportal.
  name: Cisco Identity Services Engine Mydeviceportal API
  phrasing_intents:
  - id: getMydeviceportal
    intent: List my device portals (legacy)
    question: How do I list the legacy my device portals?
  - id: postMydeviceportal
    intent: Create a my device portal (legacy)
    question: How do I create a my device portal with the legacy endpoint?
  - id: getMydeviceportalByPortalId
    intent: Get a my device portal (legacy)
    question: How do I read one my device portal by ID with the legacy endpoint?
  - id: putMydeviceportalByPortalId
    intent: Update a my device portal (legacy)
    question: How do I update an existing my device portal with the legacy endpoint?
  - id: deleteMydeviceportalByPortalId
    intent: Delete a my device portal (legacy)
    question: How do I delete a my device portal with the legacy endpoint?
  - id: getErsConfigMydeviceportalByPortalId
    intent: Get a my device portal (ERS config)
    question: How do I fetch one my device portal from the ERS config API?
  - id: putErsConfigMydeviceportalByPortalId
    intent: Update a my device portal (ERS config)
    question: How do I update a my device portal through the ERS config API?
  - id: deleteErsConfigMydeviceportalByPortalId
    intent: Delete a my device portal (ERS config)
    question: How do I delete a my device portal through the ERS config API?
  phrasing_ops: 11
  slug: cisco-ise-mydeviceportal-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Native IPsec API from Cisco Identity Services Engine — 6 operation(s) for native ipsec.
  name: Cisco Identity Services Engine Native IPsec API
  phrasing_intents:
  - id: getIpsecEnabledNodes
    intent: List IPsec enabled nodes
    question: Which nodes have IPsec enabled and what are their configurations?
  - id: updateIpsecConnectionConfig
    intent: Update an existing IPsec connection
    question: How do I change the pre-shared key on an IPsec connection that already exists?
  - id: createIpsecConnection
    intent: Create an IPsec connection on a node
    question: How do I set up IPsec between ISE and a network access device?
  - id: bulkIPSecOperation
    intent: Create, update or remove IPsec connections in bulk
    question: Can I enable several IPsec connections in one request?
  - id: getIPSecCertificates
    intent: List IPsec certificates
    question: Which certificates are used for IPsec connections?
  - id: disableIpsecConnection
    intent: Disable an IPsec connection
    question: How do I disable an IPsec connection on a node for a specific NAD IP?
  - id: enableIpsecConnection
    intent: Enable an IPsec connection
    question: How do I re-enable an IPsec connection I previously disabled?
  - id: getIpsecNode
    intent: Get an IPsec connection's configuration
    question: What are the phase one and two settings of an IPsec connection?
  phrasing_ops: 9
  slug: cisco-ise-native-ipsec-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The NBAR Application Management API from Cisco Identity Services Engine — 2 operation(s) for nbar application management.
  name: Cisco Identity Services Engine NBAR Application Management API
  phrasing_intents:
  - id: getNBARAppList
    intent: List NBAR applications
    question: Which applications are defined for Network-Based Application Recognition in TrustSec?
  - id: createNBARApp
    intent: Create an NBAR application
    question: How do I add a new application for TrustSec classification?
  - id: getNBARAppById
    intent: Get an NBAR application
    question: What identities does a particular NBAR application cover?
  - id: updateNBARApp
    intent: Update an NBAR application
    question: Can I change the identities of an existing NBAR application?
  - id: deleteNBARApp
    intent: Delete an NBAR application
    question: How do I remove an application from TrustSec classification?
  phrasing_ops: 5
  slug: cisco-ise-nbar-application-management-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Authentication Rules API from Cisco Identity Services Engine — 3 operation(s) for network access - authentication rules.
  name: Cisco Identity Services Engine Network Access - Authentication Rules API
  phrasing_intents:
  - id: getNetworkAccessPolicyByIdAuthenticationRuleList
    intent: List authentication rules in a network access policy
    question: What authentication rules are in a network access policy set?
  - id: createNetworkAccessPolicyByIdAuthenticationRule
    intent: Add an authentication rule to a policy
    question: How do I add an authentication rule to a network access policy?
  - id: resetHitCountsNetworkAccessPolicyByIdAuthenticationRules
    intent: Reset hit counts for authentication rules
    question: How do I reset the hit counts on authentication rules?
  - id: getNetworkAccessPolicyByIdAuthenticationRuleById
    intent: Get one authentication rule
    question: What condition and action does a single authentication rule use?
  - id: updateNetworkAccessPolicyByIdAuthenticationRuleById
    intent: Update an authentication rule
    question: How do I change the condition of an existing authentication rule?
  - id: deleteNetworkAccessPolicyByIdAuthenticationRuleById
    intent: Delete an authentication rule
    question: How do I remove an authentication rule from a policy?
  phrasing_ops: 6
  slug: cisco-ise-network-access-authentication-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Authorization Exception Rules API from Cisco Identity Services Engine — 3 operation(s) for network access - authorization exception rules.
  name: Cisco Identity Services Engine Network Access - Authorization Exception Rules API
  phrasing_intents:
  - id: getNetworkAccessPolicyByIdLocalExceptionRuleList
    intent: List local exception rules in a policy
    question: Which local exception rules are defined in a network access policy?
  - id: createNetworkAccessPolicyByIdLocalExceptionRule
    intent: Create a local exception rule in a policy
    question: How do I add an exception rule that skips authentication for certain users?
  - id: resetHitCountsNetworkAccessPolicyByIdLocalExceptions
    intent: Reset hit counts of local exception rules
    question: Can I reset the hit counts of all local exception rules in a policy?
  - id: getNetworkAccessPolicyByIdLocalExceptionRuleById
    intent: Get a local exception rule
    question: What conditions and profile does a specific local exception rule use?
  - id: updateNetworkAccessPolicyByIdLocalExceptionRuleById
    intent: Update a local exception rule
    question: Can I change the conditions of an existing local exception rule?
  - id: deleteNetworkAccessPolicyByIdLocalExceptionRuleById
    intent: Delete a local exception rule
    question: How do I remove an exception rule from a policy?
  phrasing_ops: 6
  slug: cisco-ise-network-access-authorization-exception-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Authorization Global Exception Rules API from Cisco Identity Services Engine — 3 operation(s) for network access - authorization global exception rules.
  name: Cisco Identity Services Engine Network Access - Authorization Global Exception Rules API
  phrasing_intents:
  - id: getNetworkAccessPolicySetGlobalExceptionRuleList
    intent: List global exception rules
    question: Which global exception rules are configured for network access?
  - id: createNetworkAccessPolicySetGlobalExceptionRule
    intent: Add a global exception rule to network access policy
    question: How do I add a rule that lets a user bypass network access policy on a global exception basis?
  - id: resetHitCountsNetworkAccessGlobalExceptions
    intent: Reset hit counts of global exceptions
    question: Can I reset the hit counts of global exception rules?
  - id: getNetworkAccessPolicySetGlobalExceptionRuleById
    intent: Get a global exception rule
    question: What condition and profile does one global exception rule have?
  - id: updateNetworkAccessPolicySetGlobalExceptionRuleById
    intent: Update a global exception rule
    question: How do I change the condition of an existing global exception rule?
  - id: deleteNetworkAccessPolicySetGlobalExceptionRuleById
    intent: Delete a global exception rule
    question: How do I remove a global exception rule?
  phrasing_ops: 6
  slug: cisco-ise-network-access-authorization-global-exception-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Authorization Profiles API from Cisco Identity Services Engine — 1 operation(s) for network access - authorization profiles.
  name: Cisco Identity Services Engine Network Access - Authorization Profiles API
  phrasing_intents:
  - id: getNetworkAccessProfiles
    intent: List network access authorization profiles
    question: Which authorization profiles are configured for network access?
  phrasing_ops: 1
  slug: cisco-ise-network-access-authorization-profiles-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Authorization Rules API from Cisco Identity Services Engine — 3 operation(s) for network access - authorization rules.
  name: Cisco Identity Services Engine Network Access - Authorization Rules API
  phrasing_intents:
  - id: getNetworkAccessPolicyByIdAuthorizationRuleList
    intent: List authorization rules in a network access policy
    question: Which authorization rules are in a network access policy set?
  - id: createNetworkAccessPolicyByIdAuthorizationRule
    intent: Create an authorization rule in a network access policy
    question: How do I add a rule that authorizes a device type on my network access policy?
  - id: resetHitCountsNetworkAccessPolicyByIdAuthorizationRules
    intent: Reset hit counts of authorization rules
    question: How do I reset how many times each network access authorization rule has been matched?
  - id: getNetworkAccessPolicyByIdAuthorizationRuleById
    intent: Get one authorization rule
    question: What does a specific network access authorization rule contain?
  - id: updateNetworkAccessPolicyByIdAuthorizationRuleById
    intent: Update an authorization rule in a network access policy
    question: Can I change the condition of an existing network access authorization rule?
  - id: deleteNetworkAccessPolicyByIdAuthorizationRuleById
    intent: Delete an authorization rule
    question: How do I remove an authorization rule from a network access policy?
  phrasing_ops: 6
  slug: cisco-ise-network-access-authorization-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Conditions API from Cisco Identity Services Engine — 6 operation(s) for network access - conditions.
  name: Cisco Identity Services Engine Network Access - Conditions API
  phrasing_intents:
  - id: getNetworkAccessConditions
    intent: List network access library conditions
    question: What conditions are available for network access policy rules?
  - id: postNetworkAccessCondition
    intent: Create a network access library condition
    question: How do I define a condition like an IP or identity check that policy rules match?
  - id: getNetworkAccessConditionsForAuthenticationRule
    intent: List conditions for authentication rules
    question: Which conditions can I use in authentication rules?
  - id: getNetworkAccessConditionsForAuthorizationRule
    intent: List conditions for authorization rules
    question: Which conditions can I use in authorization rules?
  - id: getNetworkAccessConditionByConditionName
    intent: Get a network access condition by name
    question: How do I look up a network access condition by its name?
  - id: putNetworkAccessConditionByConditionName
    intent: Update a network access condition by name
    question: How do I change an existing network access condition?
  - id: deleteNetworkAccessConditionByConditionName
    intent: Delete a network access condition by name
    question: How do I delete a network access condition?
  - id: getNetworkAccessConditionsForPolicySet
    intent: List conditions for policy set scope
    question: Which conditions can I use in a policy set?
  phrasing_ops: 11
  slug: cisco-ise-network-access-conditions-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Dictionaries API from Cisco Identity Services Engine — 2 operation(s) for network access - dictionaries.
  name: Cisco Identity Services Engine Network Access - Dictionaries API
  phrasing_intents:
  - id: getNetworkAccessDictionaries
    intent: List network access dictionaries
    question: Which dictionaries are defined for network access policy?
  - id: postNetworkAccessDictionaries
    intent: Create a network access dictionary
    question: How do I add a new dictionary to network access policy?
  - id: getNetworkAccessDictionary
    intent: Get a network access dictionary
    question: What attributes does a particular network access dictionary define?
  - id: putNetworkAccessDictionariesByName
    intent: Update a network access dictionary
    question: How do I change the attributes of an existing network access dictionary?
  - id: deleteNetworkAccessDictionariesByName
    intent: Delete a network access dictionary
    question: How do I remove a dictionary from network access policy?
  phrasing_ops: 5
  slug: cisco-ise-network-access-dictionaries-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Dictionary Attributes API from Cisco Identity Services Engine — 2 operation(s) for network access - dictionary attributes.
  name: Cisco Identity Services Engine Network Access - Dictionary Attributes API
  phrasing_intents:
  - id: getNetworkAccessDictionaryAttributesByDictionaryName
    intent: List attributes of a network access dictionary
    question: What attributes are defined in a network access dictionary?
  - id: postNetworkAccessDictionariesByDictionaryNameAttribute
    intent: Add an attribute to a network access dictionary
    question: How do I add a new attribute to a network access dictionary?
  - id: getNetworkAccessDictionariesByDictionaryNameAttributeByAttributeName
    intent: Get one network access dictionary attribute
    question: What data type and allowed values does one dictionary attribute have?
  - id: putNetworkAccessDictionariesByDictionaryNameAttributeByAttributeName
    intent: Update a network access dictionary attribute
    question: How do I change the allowed values of an existing dictionary attribute?
  - id: deleteNetworkAccessDictionariesByDictionaryNameAttributeByAttributeName
    intent: Delete a network access dictionary attribute
    question: How do I remove an attribute from a network access dictionary?
  phrasing_ops: 5
  slug: cisco-ise-network-access-dictionary-attributes-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Dictionary Attributes List API from Cisco Identity Services Engine — 3 operation(s) for network access - dictionary attributes list.
  name: Cisco Identity Services Engine Network Access - Dictionary Attributes List API
  phrasing_intents:
  - id: getNetworkAccessDictionariesAuthentication
    intent: List authentication dictionary attributes
    question: What attributes are available for network access authentication?
  - id: getNetworkAccessDictionariesAuthorization
    intent: List authorization dictionary attributes
    question: What attributes can I use for authorization in network access policies?
  - id: getNetworkAccessDictionariesPolicyset
    intent: List policy set dictionary attributes
    question: What attributes are defined for network access policy sets?
  phrasing_ops: 3
  slug: cisco-ise-network-access-dictionary-attributes-list-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Identity Stores API from Cisco Identity Services Engine — 1 operation(s) for network access - identity stores.
  name: Cisco Identity Services Engine Network Access - Identity Stores API
  phrasing_intents:
  - id: getNetworkAccessIdentityStores
    intent: List identity stores for network access
    question: Which identity stores are configured for network access authentication?
  phrasing_ops: 1
  slug: cisco-ise-network-access-identity-stores-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - MFA Rules API from Cisco Identity Services Engine — 3 operation(s) for network access - mfa rules.
  name: Cisco Identity Services Engine Network Access - MFA Rules API
  phrasing_intents:
  - id: getNetworkAccessPolicyByIdMfaRuleList
    intent: List MFA rules in a network access policy
    question: Which multi-factor authentication rules are configured in a network access policy?
  - id: createNetworkAccessPolicyByIdMfaRule
    intent: Add an MFA rule to a network access policy
    question: How do I require multi-factor authentication for certain users in a network policy?
  - id: resetHitCountsNetworkAccessPolicyByIdMfaRules
    intent: Reset hit counts for MFA rules
    question: Can I reset the hit counts on all MFA rules in a policy?
  - id: getNetworkAccessPolicyByIdMfaRuleById
    intent: Get an MFA rule in a network access policy
    question: What condition and action does one MFA rule in a policy set use?
  - id: updateNetworkAccessPolicyByIdMfaRuleById
    intent: Update an MFA rule in a network access policy
    question: How do I change the MFA connection on an existing rule?
  - id: deleteNetworkAccessPolicyByIdMfaRuleById
    intent: Delete an MFA rule from a network access policy
    question: How do I remove a multi-factor authentication rule from a policy?
  phrasing_ops: 6
  slug: cisco-ise-network-access-mfa-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Network Conditions API from Cisco Identity Services Engine — 2 operation(s) for network access - network conditions.
  name: Cisco Identity Services Engine Network Access - Network Conditions API
  phrasing_intents:
  - id: getNetworkAccessNetworkConditions
    intent: List network access conditions
    question: What network access conditions are configured in ISE?
  - id: postNetworkAccessNetworkCondition
    intent: Create a network access condition
    question: How do I create a new network condition for network access?
  - id: getNetworkAccessNetworkConditionByConditionId
    intent: Get a network access condition
    question: What type and conditions does a specific network condition have?
  - id: putNetworkAccessNetworkConditionByConditionId
    intent: Update a network access condition
    question: How do I change the type or conditions of an existing network condition?
  - id: deleteNetworkAccessNetworkConditionByConditionId
    intent: Delete a network access condition
    question: How do I remove a network condition I no longer use?
  phrasing_ops: 5
  slug: cisco-ise-network-access-network-conditions-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Policy Sets API from Cisco Identity Services Engine — 3 operation(s) for network access - policy sets.
  name: Cisco Identity Services Engine Network Access - Policy Sets API
  phrasing_intents:
  - id: getNetworkAccessPolicySetList
    intent: List network access policy sets
    question: Which policy sets exist for network access?
  - id: createNetworkAccessPolicySet
    intent: Create a network access policy set
    question: How do I create a policy set for network access?
  - id: resetHitCountsNetworkAccessPolicySets
    intent: Reset hit counts for policy sets
    question: Can I reset the hit counts of network access policy sets?
  - id: getNetworkAccessPolicySetById
    intent: Get a network access policy set
    question: What conditions and rank does one network access policy set have?
  - id: updateNetworkAccessPolicySetById
    intent: Update a network access policy set
    question: How do I change the rank of an existing network access policy set?
  - id: deleteNetworkAccessPolicySetById
    intent: Delete a network access policy set
    question: How do I remove a network access policy set?
  phrasing_ops: 6
  slug: cisco-ise-network-access-policy-sets-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Security Groups API from Cisco Identity Services Engine — 1 operation(s) for network access - security groups.
  name: Cisco Identity Services Engine Network Access - Security Groups API
  phrasing_intents:
  - id: getNetworkAccessSecurityGroups
    intent: List security groups for network access
    question: Which security groups can I assign to network access authorization rules?
  phrasing_ops: 1
  slug: cisco-ise-network-access-security-groups-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Service Names API from Cisco Identity Services Engine — 1 operation(s) for network access - service names.
  name: Cisco Identity Services Engine Network Access - Service Names API
  phrasing_intents:
  - id: getNetworkAccessServiceNames
    intent: List allowed protocols and server sequences
    question: Which protocols and server sequences can I use in network access policy?
  phrasing_ops: 1
  slug: cisco-ise-network-access-service-names-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Network Access - Time/Date Conditions API from Cisco Identity Services Engine — 2 operation(s) for network access - time/date conditions.
  name: Cisco Identity Services Engine Network Access - Time/Date Conditions API
  phrasing_intents:
  - id: getNetworkAccessTimeConditions
    intent: List time and date conditions
    question: Which time and date conditions are configured for network access?
  - id: postNetworkAccessTimeCondition
    intent: Create a time and date condition
    question: How do I allow access only during certain hours of the day?
  - id: getNetworkAccessTimeConditionByConditionId
    intent: Get a time and date condition
    question: What hours and days does one time condition cover?
  - id: putNetworkAccessTimeConditionByConditionId
    intent: Update a time and date condition
    question: How do I change the hours a time condition applies to?
  - id: deleteNetworkAccessTimeConditionByConditionId
    intent: Delete a time and date condition
    question: How do I remove a time and date condition?
  phrasing_ops: 5
  slug: cisco-ise-network-access-time-date-conditions-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The networkdevice API from Cisco Identity Services Engine — 9 operation(s) for networkdevice.
  name: Cisco Identity Services Engine Networkdevice API
  phrasing_intents:
  - id: getNetworkdevice
    intent: List network devices (legacy ERS)
    question: Which legacy ERS API lists all network devices?
  - id: postNetworkdevice
    intent: Create a network device (legacy ERS)
    question: How do I add a network device through the legacy ERS API?
  - id: getNetworkdeviceNameByName
    intent: Get a network device by name (legacy ERS)
    question: Can I look up a network device by name with the legacy ERS API?
  - id: putNetworkdeviceNameByName
    intent: Replace a network device by name (legacy ERS)
    question: How do I fully replace a network device by name with the legacy ERS API?
  - id: deleteNetworkdeviceNameByName
    intent: Delete a network device by name (legacy ERS)
    question: Can I delete a network device by name using the legacy ERS API?
  - id: patchNetworkdeviceNameByName
    intent: Patch a network device by name (legacy ERS)
    question: Can I change just the IP address of a network device by name with the legacy ERS API?
  - id: getNetworkdeviceById
    intent: Get one network device by ID
    question: How do I look up a single network device by its ID?
  - id: putNetworkdeviceById
    intent: Update a network device
    question: How do I change the settings of a network device?
  phrasing_ops: 23
  slug: cisco-ise-networkdevice-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The networkdevicegroup API from Cisco Identity Services Engine — 3 operation(s) for networkdevicegroup.
  name: Cisco Identity Services Engine Networkdevicegroup API
  phrasing_intents:
  - id: getNetworkdevicegroup
    intent: List network device groups (ERS)
    question: Which network device groups exist in ISE?
  - id: postNetworkdevicegroup
    intent: Create a network device group (ERS)
    question: How do I create a network device group through the ERS API?
  - id: getNetworkdevicegroupNameByName
    intent: Look up a network device group by name (ERS)
    question: How do I find a network device group by its name in ERS?
  - id: getNetworkdevicegroupById
    intent: Get a network device group by ID (ERS)
    question: How do I fetch a network device group by its ID in ERS?
  - id: putNetworkdevicegroupById
    intent: Replace a network device group (ERS)
    question: How do I overwrite a network device group's full configuration in ERS?
  - id: deleteNetworkdevicegroupById
    intent: Delete a network device group (ERS)
    question: How do I delete a network device group in ERS?
  - id: patchNetworkdevicegroupById
    intent: Patch a network device group (ERS)
    question: How do I change just one field of a network device group in ERS?
  - id: getErsConfigNetworkdevicegroupNameByName
    intent: Get a network device group by name
    question: Can I fetch a network device group by its name?
  phrasing_ops: 15
  slug: cisco-ise-networkdevicegroup-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The node API from Cisco Identity Services Engine — 7 operation(s) for node.
  name: Cisco Identity Services Engine Node API
  phrasing_intents:
  - id: getNode
    intent: List ISE nodes
    question: Which nodes are registered in my Identity Services Engine deployment?
  - id: getNodeNameByName
    intent: Look up an ISE node by name
    question: How do I find the node ID for a node by its name?
  - id: getNodeById
    intent: Get an ISE node by ID
    question: Can I fetch a single node's details using its ID?
  - id: getErsConfigNodeNameByName
    intent: Get node details by name (ERS)
    question: How do I get the full configuration details of a node by name using the ERS API?
  - id: getErsConfigNodeById
    intent: Get ERS node configuration by node ID
    question: What does the ERS config record look like for a node when I know its ID?
  - id: getErsConfigNode
    intent: List all node details (ERS)
    question: How do I get the full configuration of every node in ISE through ERS?
  - id: getErsConfigNodeVersioninfo
    intent: Get node details version info
    question: Which version of the node details schema is the ERS API on?
  phrasing_ops: 7
  slug: cisco-ise-node-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Node Deployment API from Cisco Identity Services Engine — 6 operation(s) for node deployment.
  name: Cisco Identity Services Engine Node Deployment API
  phrasing_intents:
  - id: makePrimary
    intent: Promote a standalone node to primary PAN
    question: How do I make a standalone ISE node the primary Policy Administration node?
  - id: makeStandalone
    intent: Convert a primary PAN back to standalone
    question: How do I turn a single-node cluster back into a standalone ISE node?
  - id: getDeploymentNodes
    intent: List nodes deployed in the cluster
    question: Which nodes are deployed in my ISE cluster?
  - id: registerNode
    intent: Register a standalone node into the cluster
    question: How do I add a new standalone ISE node to my cluster?
  - id: getNodeDetails
    intent: Get details of a deployed node
    question: What roles and services does a specific deployed node have?
  - id: updateDeploymentNode
    intent: Replace a node's configuration
    question: How do I change the roles and services of an existing node?
  - id: deleteDeploymentNode
    intent: Remove a node from the cluster
    question: How do I remove a node from the cluster?
  - id: syncNode
    intent: Trigger manual sync of a node
    question: How do I force a node to reload its configuration?
  phrasing_ops: 9
  slug: cisco-ise-node-deployment-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Node Group API from Cisco Identity Services Engine — 5 operation(s) for node group.
  name: Cisco Identity Services Engine Node Group API
  phrasing_intents:
  - id: getNodeGroups
    intent: List node groups in the cluster
    question: Which node groups exist in my ISE cluster?
  - id: createNodeGroup
    intent: Create a node group
    question: How do I group PSNs together so they can fail over posture sessions?
  - id: getNodeGroup
    intent: Get a node group's details
    question: What MAR cache settings does a specific node group use?
  - id: updateNodeGroup
    intent: Rename or update a node group
    question: Can I rename an existing node group?
  - id: deleteNodeGroup
    intent: Delete a node group
    question: What happens to failover when I delete a node group?
  - id: addNode
    intent: Add a node to a node group
    question: How do I add a PSN to an existing node group?
  - id: removeNode
    intent: Remove a node from a node group
    question: How do I take a PSN out of its node group without deleting it?
  - id: getNodes
    intent: List nodes in a node group
    question: Which nodes belong to a given node group?
  phrasing_ops: 8
  slug: cisco-ise-node-group-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Node Services API from Cisco Identity Services Engine — 3 operation(s) for node services.
  name: Cisco Identity Services Engine Node Services API
  phrasing_intents:
  - id: getInterfaces
    intent: List a cluster node's interfaces
    question: Which interfaces are configured on a cluster node?
  - id: getSxpInterface
    intent: Get a node's SXP interface
    question: Which interface is configured for SXP on a node?
  - id: setSxpInterface
    intent: Configure a node's SXP interface
    question: How do I set the interface a node uses for SXP?
  - id: getProfilerProbeConfig
    intent: Get a PSN's profiler probe config
    question: What profiler probes are enabled on a Policy Service Node?
  - id: setProfilerProbeConfig
    intent: Update a PSN's profiler probe config
    question: How do I turn on NetFlow or DHCP profiling on a PSN?
  phrasing_ops: 5
  slug: cisco-ise-node-services-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The nspprofile API from Cisco Identity Services Engine — 2 operation(s) for nspprofile.
  name: Cisco Identity Services Engine Nspprofile API
  phrasing_intents:
  - id: getNspprofile
    intent: List native supplicant profiles (ERS)
    question: Which native supplicant profiles exist in the ERS database?
  - id: getNspprofileById
    intent: Get an ERS native supplicant profile
    question: How do I read one native supplicant profile from ERS by ID?
  - id: putNspprofileById
    intent: Replace an ERS native supplicant profile
    question: Can I overwrite a native supplicant profile in ERS by ID?
  - id: deleteNspprofileById
    intent: Delete an ERS native supplicant profile
    question: How do I delete a native supplicant profile from ERS by ID?
  - id: getErsConfigNspprofileById
    intent: Get a native supplicant profile (ERS config)
    question: How do I fetch a native supplicant profile from the ERS config endpoint by ID?
  - id: patchErsConfigNspprofileById
    intent: Patch part of a native supplicant profile (ERS config)
    question: Can I change just one field of a native supplicant profile in ERS config?
  - id: putErsConfigNspprofileById
    intent: Update a native supplicant profile (ERS config)
    question: Can I update a native supplicant profile through the ERS config endpoint?
  - id: deleteErsConfigNspprofileById
    intent: Delete a native supplicant profile (ERS config)
    question: How do I delete a native supplicant profile from the ERS config endpoint?
  phrasing_ops: 10
  slug: cisco-ise-nspprofile-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The OIDC API from Cisco Identity Services Engine — 6 operation(s) for oidc.
  name: Cisco Identity Services Engine OIDC API
  phrasing_intents:
  - id: getOidcList
    intent: List OIDC configurations
    question: Which OIDC configurations are set up for identity federation?
  - id: createOidc
    intent: Create an OIDC configuration
    question: How do I add a new OpenID Connect configuration for federated login?
  - id: fetchOidcMetadata
    intent: Fetch OIDC provider metadata from an issuer URL
    question: Can I pull the OpenID provider metadata from an issuer URL automatically?
  - id: getOidcByName
    intent: Get an OIDC configuration
    question: What issuer and client does a specific OIDC configuration use?
  - id: updateOidcByName
    intent: Update an OIDC configuration
    question: How do I rotate the client secret on an existing OIDC configuration?
  - id: deleteOidcByName
    intent: Delete an OIDC configuration
    question: How do I remove an OpenID Connect configuration?
  - id: fetchAttributesListFromIdP
    intent: List attributes an OIDC provider sends
    question: Which attributes does the identity provider include in ID tokens?
  - id: fetchGroupsFromIdp
    intent: List groups from an OIDC identity provider
    question: Which directory groups can I sync from an Azure Entra OIDC provider?
  phrasing_ops: 9
  slug: cisco-ise-oidc-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Outbound Rule API from Cisco Identity Services Engine — 4 operation(s) for outbound rule.
  name: Cisco Identity Services Engine Outbound Rule API
  phrasing_intents:
  - id: getEgressFilterList
    intent: List outbound TrustSec rules
    question: Which outbound rules are configured for TrustSec?
  - id: createEgressFilter
    intent: Create an outbound TrustSec rule
    question: How do I allow traffic to a destination through TrustSec?
  - id: batchConfigureEgressFilter
    intent: Create, update or delete TrustSec rules in bulk
    question: Can I create or delete several TrustSec outbound rules in one request?
  - id: getEgressFilterPreview
    intent: Preview an outbound rule before saving
    question: Can I preview what an outbound rule would match before creating it?
  - id: getEgressFilterById
    intent: Get an outbound TrustSec rule
    question: How do I view one TrustSec outbound rule?
  - id: updateEgressFilterById
    intent: Update an outbound TrustSec rule
    question: Can I change the destinations of an existing TrustSec outbound rule?
  - id: deleteEgressFilterById
    intent: Delete an outbound TrustSec rule
    question: How do I remove a TrustSec outbound rule?
  phrasing_ops: 7
  slug: cisco-ise-outbound-rule-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The PAN HA API from Cisco Identity Services Engine — 1 operation(s) for pan ha.
  name: Cisco Identity Services Engine PAN HA API
  phrasing_intents:
  - id: getPANHaStatus
    intent: Get the PAN high availability status
    question: Is PAN high availability enabled on my cluster?
  - id: updatePanHA
    intent: Enable or update PAN failover
    question: How do I turn on PAN auto-failover?
  phrasing_ops: 2
  slug: cisco-ise-pan-ha-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Patch API from Cisco Identity Services Engine — 11 operation(s) for patch.
  name: Cisco Identity Services Engine Patch API
  phrasing_intents:
  - id: runPatchPreChecks
    intent: Run prechecks before a patch install
    question: Can I check whether a patch bundle is safe to install before I start?
  - id: getPatchPrecheckStatus
    intent: Check a patch precheck report's status
    question: Has the precheck report for my patch install finished?
  - id: installPatch
    intent: Install a patch across ISE nodes
    question: How do I install a new patch on my Identity Services Engine nodes?
  - id: patchInstallStatus
    intent: Check patch installation progress
    question: Is the patch install still running on my nodes?
  - id: getInstalledPatches
    intent: List installed patches
    question: Which patches are installed on my ISE nodes and when?
  - id: patchRollbackInfo
    intent: Get current and previous patch versions
    question: What patch version is installed right now, and what was the previous one?
  - id: rollbackPatch
    intent: Roll back a patch bundle
    question: Can I roll back a patch bundle that was just installed?
  - id: runRollbackPreChecks
    intent: Run prechecks before rolling back a patch
    question: Can I check whether rolling back a patch is safe before I proceed?
  phrasing_ops: 12
  slug: cisco-ise-patch-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Patching API from Cisco Identity Services Engine — 6 operation(s) for patching.
  name: Cisco Identity Services Engine Patching API
  phrasing_intents:
  - id: listInstalledHotpatches
    intent: List installed hot patches
    question: Which hot patches are installed on my ISE nodes?
  - id: installHotpatch
    intent: Install a hot patch
    question: How do I install a hot patch on an ISE node?
  - id: rollbackHotpatch
    intent: Roll back a hot patch
    question: Can I roll back a hot patch I installed?
  - id: listInstalledPatches
    intent: List installed patches and rollback numbers
    question: Which patches are installed on my Identity Services Engine nodes?
  - id: installPatch
    intent: Install a patch on the Identity Services Engine node
    question: How do I apply a new patch to my Identity Services Engine node?
  - id: rollbackPatch
    intent: Roll back a patch on the Identity Services Engine node
    question: How do I remove a patch from my network node?
  phrasing_ops: 6
  slug: cisco-ise-patching-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The portal API from Cisco Identity Services Engine — 5 operation(s) for portal.
  name: Cisco Identity Services Engine Portal API
  phrasing_intents:
  - id: getPortal
    intent: List login portals
    question: Which login portals are configured on ISE?
  - id: getPortalById
    intent: Get a login portal
    question: What are the settings of one login portal?
  - id: getErsConfigPortalById
    intent: Get a portal by ID (ERS config)
    question: Can I fetch a portal through the ERS config API by ID?
  - id: getErsConfigPortal
    intent: List all configured portals
    question: What portals exist in my ISE deployment, across all portal types?
  - id: getErsConfigPortalVersioninfo
    intent: Get portal version info
    question: What version information is available for the portal?
  phrasing_ops: 5
  slug: cisco-ise-portal-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The portalglobalsetting API from Cisco Identity Services Engine — 5 operation(s) for portalglobalsetting.
  name: Cisco Identity Services Engine Portalglobalsetting API
  phrasing_intents:
  - id: getPortalglobalsetting
    intent: List portal global settings
    question: What global portal settings are configured?
  - id: getPortalglobalsettingById
    intent: Get a portal global setting
    question: How do I read one portal global setting by ID?
  - id: putPortalglobalsettingById
    intent: Update a portal global setting
    question: How do I change the global settings of the portal?
  - id: getErsConfigPortalglobalsettingById
    intent: Get portal global settings (ERS config)
    question: How do I read portal global settings through the ERS config API?
  - id: putErsConfigPortalglobalsettingById
    intent: Update portal global settings (ERS config)
    question: How do I update portal global settings through the ERS config API?
  - id: getErsConfigPortalglobalsetting
    intent: Get portal global settings
    question: What portal-wide settings are configured on ISE?
  - id: getErsConfigPortalglobalsettingVersioninfo
    intent: Get portal global setting version info
    question: Which version of the portal global settings is deployed?
  phrasing_ops: 7
  slug: cisco-ise-portalglobalsetting-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The portaltheme API from Cisco Identity Services Engine — 2 operation(s) for portaltheme.
  name: Cisco Identity Services Engine Portaltheme API
  phrasing_intents:
  - id: getPortaltheme
    intent: List portal themes (ERS config)
    question: Which portal themes are configured in ISE?
  - id: postPortaltheme
    intent: Create a portal theme (ERS config)
    question: How do I create a new portal theme through the ERS config API?
  - id: getPortalthemeById
    intent: Get a portal theme (ERS config)
    question: Can I fetch one portal theme by ID through ERS config?
  - id: putPortalthemeById
    intent: Replace a portal theme (ERS config)
    question: How do I overwrite a portal theme completely through ERS config?
  - id: deletePortalthemeById
    intent: Delete a portal theme (ERS config)
    question: How do I delete a portal theme through ERS config?
  - id: patchPortalthemeById
    intent: Patch a portal theme (ERS config)
    question: Can I change just the logo of a portal theme through ERS config?
  - id: getErsConfigPortalthemeById
    intent: Get one portal theme
    question: How do I fetch a single guest portal theme by ID?
  - id: patchErsConfigPortalthemeById
    intent: Update part of a portal theme (ERS config)
    question: Can I change only the name of a portal theme through ERS config?
  phrasing_ops: 13
  slug: cisco-ise-portaltheme-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Profiler Policy Management (Custom/Direct/ML -Rules) API from Cisco Identity Services Engine — 7 operation(s) for profiler policy management (custom/direct/ml -rules).
  name: Cisco Identity Services Engine Profiler Policy Management (Custom/Direct/ML -Rules) API
  phrasing_intents:
  - id: fetchEndpointDictionary
    intent: Get the endpoint custom dictionary
    question: What custom attributes are defined for endpoint profiling?
  - id: fetchDictionaryAllConnectorConfigInfo
    intent: Get the endpoint direct dictionary
    question: What direct attributes are in the endpoint dictionary?
  - id: listPolicy
    intent: List profiler policies
    question: Which profiling policies exist?
  - id: updatePolicies
    intent: Update existing profiler policies
    question: How do I change the settings of profiler policies I already have?
  - id: createPolicy
    intent: Create a Profiler policy
    question: How do I create a policy for Profiler to identify unknown devices?
  - id: deletePolicyByIds
    intent: Delete profiler policies by ID
    question: How do I remove profiler policies I no longer use?
  - id: exportPolicy
    intent: Export profiler policies as JSON
    question: Can I download the profiler policies as a JSON file?
  - id: updatePolicyStatusById
    intent: Enable or disable a profiler policy
    question: How do I turn a profiler policy on or off?
  phrasing_ops: 10
  slug: cisco-ise-profiler-policy-management-custom-direct-ml-rules-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The profilerprofile API from Cisco Identity Services Engine — 5 operation(s) for profilerprofile.
  name: Cisco Identity Services Engine Profilerprofile API
  phrasing_intents:
  - id: getProfilerprofile
    intent: List profiler profiles
    question: Which profiler profiles are configured on ISE?
  - id: getProfilerprofileById
    intent: Get a profiler profile
    question: How do I view one profiler profile by ID?
  - id: getErsConfigProfilerprofileById
    intent: Get a profiler profile (ERS config)
    question: Can I fetch a profiler profile through the ERS config endpoint?
  - id: getErsConfigProfilerprofile
    intent: List all profiler profiles in ISE
    question: What profiler profiles exist in my Cisco ISE deployment?
  - id: getErsConfigProfilerprofileVersioninfo
    intent: Get profiler profile version info
    question: What version information is available for profiler profiles?
  phrasing_ops: 5
  slug: cisco-ise-profilerprofile-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Prometheus Alertmanager API from Cisco Identity Services Engine — 7 operation(s) for prometheus alertmanager.
  name: Cisco Identity Services Engine Prometheus Alertmanager API
  phrasing_intents:
  - id: alertTrigger
    intent: Handle a Prometheus resiliency alert
    question: How does ISE send resiliency alerts to Prometheus?
  - id: getReceiverConfigurations
    intent: List Alertmanager receivers
    question: Which Alertmanager receivers are configured?
  - id: saveReceiverConfiguration
    intent: Create an Alertmanager receiver
    question: How do I add a new webhook receiver to Alertmanager?
  - id: getReceiverConfigurationByID
    intent: Get an Alertmanager receiver
    question: What URL does a particular Alertmanager receiver send to?
  - id: updateReceiverConfiguration
    intent: Update an Alertmanager receiver
    question: How do I change the URL of an existing Alertmanager receiver?
  - id: deleteReceiverConfigurationByID
    intent: Delete an Alertmanager receiver
    question: How do I remove a webhook receiver from Alertmanager?
  - id: getRoutes
    intent: List Alertmanager routes
    question: Which Alertmanager routes are configured?
  - id: saveRouteConfiguration
    intent: Create an Alertmanager route
    question: How do I route alerts matching a label to a receiver?
  phrasing_ops: 16
  slug: cisco-ise-prometheus-alertmanager-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The proxy API from Cisco Identity Services Engine — 1 operation(s) for proxy.
  name: Cisco Identity Services Engine Proxy API
  phrasing_intents:
  - id: getProxyConnection
    intent: Get the ISE proxy settings
    question: What proxy is ISE configured to use for its connections?
  - id: updateProxyConnection
    intent: Configure the ISE proxy settings
    question: How do I set ISE to go through a proxy for its connections?
  phrasing_ops: 2
  slug: cisco-ise-proxy-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The pulldeploymentinfo API from Cisco Identity Services Engine — 2 operation(s) for pulldeploymentinfo.
  name: Cisco Identity Services Engine Pulldeploymentinfo API
  phrasing_intents:
  - id: getErsConfigDeploymentinfoGetAllInfo
    intent: Pull the full deployment information
    question: How do I get the complete configuration deployment information from ISE?
  - id: getErsConfigDeploymentinfoVersioninfo
    intent: Get the deployment info version
    question: Which version of the deployment info API is available?
  phrasing_ops: 2
  slug: cisco-ise-pulldeploymentinfo-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The pxGrid Cloud API from Cisco Identity Services Engine — 5 operation(s) for pxgrid cloud.
  name: Cisco Identity Services Engine pxGrid Cloud API
  phrasing_intents:
  - id: getActivationUrl
    intent: Get the pxGrid Cloud activation URL
    question: Where do I get the activation URL to enroll my ISE with pxGrid Cloud?
  - id: unenrollIse
    intent: Unenroll ISE from pxGrid Cloud
    question: How do I remove my ISE deployment from pxGrid Cloud?
  - id: enrollIse
    intent: Enroll ISE with pxGrid Cloud
    question: How do I enroll my ISE node with pxGrid Cloud?
  - id: getEnrolledDeviceInfo
    intent: Get pxGrid Cloud enrollment info
    question: Which cloud account is my ISE enrolled in?
  - id: getRegions
    intent: List pxGrid Cloud regions
    question: Which regions can I enroll ISE in?
  phrasing_ops: 5
  slug: cisco-ise-pxgrid-cloud-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The pxGrid Direct API from Cisco Identity Services Engine — 6 operation(s) for pxgrid direct.
  name: Cisco Identity Services Engine pxGrid Direct API
  phrasing_intents:
  - id: getConnectorConfig
    intent: Get all pxGrid Direct connector configurations
    question: What connector configurations are set up for pxGrid Direct?
  - id: createConnectorConfig
    intent: Configure a new pxGrid Direct connector
    question: How do I add a new connector to pxGrid Direct?
  - id: getConnectorConfigByConnectorName
    intent: Get a pxGrid Direct connector configuration
    question: How do I see the configuration of a pxGrid Direct connector?
  - id: updateConnectorConfigByConnectorName
    intent: Update a pxGrid Direct connector configuration
    question: How do I change an existing pxGrid Direct connector config?
  - id: deleteConnectorConfigByConnectorName
    intent: Delete a pxGrid Direct connector configuration
    question: How do I remove a pxGrid Direct connector config?
  - id: getpxgridDirectDictionaryReferences
    intent: List references to pxGrid Direct dictionaries
    question: Which dictionaries does pxGrid Direct reference?
  - id: getConnectorConfigSyncNowStatus
    intent: Check a connector's sync now status
    question: Is a pxGrid Direct connector currently syncing?
  - id: syncNowConnector
    intent: Trigger a sync now on a connector
    question: How do I force a pxGrid Direct connector to sync now?
  phrasing_ops: 9
  slug: cisco-ise-pxgrid-direct-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The pxGrid Direct Push APIs API from Cisco Identity Services Engine — 3 operation(s) for pxgrid direct push apis.
  name: Cisco Identity Services Engine pxGrid Direct Push APIs API
  phrasing_intents:
  - id: getAllPushConnectorName
    intent: Get endpoint attributes for a connector
    question: How do I fetch endpoint attribute data for a pxGrid Direct connector?
  - id: bulkOperationPushConnectors
    intent: Bulk create, update or delete connector endpoints
    question: How do I create many endpoints on a connector in one request?
  - id: getPushConnectorByUniqueId
    intent: Get an endpoint attribute by unique ID
    question: How do I look up one endpoint attribute by its unique ID?
  - id: updatePushConnectorByUniqueId
    intent: Update an endpoint attribute by unique ID
    question: How do I change the attributes of one endpoint on a connector?
  - id: deletePushConnectorByUniqueId
    intent: Delete an endpoint attribute by unique ID
    question: How do I remove one endpoint attribute from a connector?
  phrasing_ops: 5
  slug: cisco-ise-pxgrid-direct-push-apis-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The pxgridnode API from Cisco Identity Services Engine — 4 operation(s) for pxgridnode.
  name: Cisco Identity Services Engine Pxgridnode API
  phrasing_intents:
  - id: getPxgridnode
    intent: List PXGrid nodes
    question: Which PXGrid nodes are registered in ISE?
  - id: getPxgridnodeNameByName
    intent: Get a PXGrid node by name
    question: What is the status of a PXGrid node with a given name?
  - id: deletePxgridnodeNameByName
    intent: Unregister a PXGrid node
    question: How do I unregister a PXGrid node?
  - id: putPxgridnodeNameByNameApprove
    intent: Approve a PXGrid node
    question: How do I approve a PXGrid node that is waiting for approval?
  - id: getPxgridnodeById
    intent: Get a PxGrid node by its ID
    question: How do I look up an ISE PxGrid node using its unique ID?
  phrasing_ops: 5
  slug: cisco-ise-pxgridnode-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The pxgridsettings API from Cisco Identity Services Engine — 3 operation(s) for pxgridsettings.
  name: Cisco Identity Services Engine Pxgridsettings API
  phrasing_intents:
  - id: putPxgridsettingsAutoapprove
    intent: Set auto-approval for pxGrid settings
    question: Can I auto-approve pxGrid settings for all my nodes?
  - id: putErsConfigPxgridsettingsAutoapprove
    intent: Auto-approve pxGrid settings via ERS
    question: Can I auto-approve pxGrid settings through the ERS config endpoint?
  - id: getErsConfigPxgridsettingsVersioninfo
    intent: Get pxGrid settings version info
    question: Which version of pxGrid settings is my ISE running?
  phrasing_ops: 3
  slug: cisco-ise-pxgridsettings-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The radiusserversequence API from Cisco Identity Services Engine — 2 operation(s) for radiusserversequence.
  name: Cisco Identity Services Engine Radiusserversequence API
  phrasing_intents:
  - id: getRadiusserversequence
    intent: List RADIUS server sequences (ERS)
    question: How do I list all RADIUS server sequences through the ERS API?
  - id: postRadiusserversequence
    intent: Create a RADIUS server sequence (ERS)
    question: How do I create a new RADIUS server sequence with the ERS API?
  - id: getRadiusserversequenceById
    intent: Get a RADIUS server sequence (ERS)
    question: How do I read one RADIUS server sequence by ID through ERS?
  - id: putRadiusserversequenceById
    intent: Replace a RADIUS server sequence (ERS)
    question: How do I fully replace a RADIUS server sequence with ERS?
  - id: deleteRadiusserversequenceById
    intent: Delete a RADIUS server sequence (ERS)
    question: How do I delete a RADIUS server sequence with the ERS API?
  - id: patchRadiusserversequenceById
    intent: Patch a RADIUS server sequence (ERS)
    question: How do I change just the servers in a RADIUS server sequence with ERS?
  - id: getErsConfigRadiusserversequenceById
    intent: Get a RADIUS server sequence (config)
    question: How do I fetch a RADIUS server sequence by ID from the config API?
  - id: patchErsConfigRadiusserversequenceById
    intent: Patch a RADIUS server sequence (config)
    question: How do I partially update a RADIUS server sequence in the config API?
  phrasing_ops: 13
  slug: cisco-ise-radiusserversequence-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The RBAC Policy API from Cisco Identity Services Engine — 2 operation(s) for rbac policy.
  name: Cisco Identity Services Engine RBAC Policy API
  phrasing_intents:
  - id: listAllRbacPolicy
    intent: List all RBAC policies
    question: Which role-based access control policies exist in ISE?
  - id: createRbacPolicy
    intent: Create an RBAC policy
    question: How do I create a new role-based access policy?
  - id: updateRbacPolicy
    intent: Update an RBAC policy
    question: How do I change the admin groups on an existing RBAC policy?
  - id: deleteRbacPolicy
    intent: Delete an RBAC policy
    question: How do I delete a role-based access policy?
  phrasing_ops: 4
  slug: cisco-ise-rbac-policy-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The reportconfig API from Cisco Identity Services Engine — 3 operation(s) for reportconfig.
  name: Cisco Identity Services Engine Reportconfig API
  phrasing_intents:
  - id: postReportconfig
    intent: Run a TrustSec report query (v1)
    question: How do I run a TrustSec query against the older v1 API?
  - id: postCtsapiV2Reportconfig
    intent: Run a TrustSec report query (v2)
    question: Can I run a TrustSec report query against the v2 API?
  - id: postCtsapiV3Reportconfig
    intent: Run a TrustSec report query (v3)
    question: How do I run a TrustSec report query against the v3 API?
  phrasing_ops: 3
  slug: cisco-ise-reportconfig-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Repository API from Cisco Identity Services Engine — 3 operation(s) for repository.
  name: Cisco Identity Services Engine Repository API
  phrasing_intents:
  - id: getRepositories
    intent: List software repositories
    question: Which software repositories are configured on my ISE node?
  - id: createRepository
    intent: Create a software repository
    question: How do I add a new repository for storing software images?
  - id: getRepository
    intent: Get a software repository
    question: What protocol and settings does one repository use?
  - id: updateRepository
    intent: Update a software repository
    question: How do I change the protocol of an existing repository?
  - id: deleteRepository
    intent: Delete a software repository
    question: How do I remove a repository I no longer need?
  - id: getRepositoryFiles
    intent: List files in a repository
    question: Which files are stored in a given repository?
  phrasing_ops: 6
  slug: cisco-ise-repository-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The restidstore API from Cisco Identity Services Engine — 7 operation(s) for restidstore.
  name: Cisco Identity Services Engine Restidstore API
  phrasing_intents:
  - id: getRestidstore
    intent: List REST ID stores (legacy path)
    question: How do I list the REST ID stores through the legacy /restidstore path?
  - id: postRestidstore
    intent: Create a REST ID store (legacy path)
    question: How do I create a new REST ID store through the legacy /restidstore path?
  - id: getRestidstoreNameByName
    intent: Get a REST ID store by name (legacy path)
    question: How do I look up a REST ID store by name on the legacy path?
  - id: putRestidstoreNameByName
    intent: Replace a REST ID store by name (legacy path)
    question: How do I overwrite a REST ID store by name on the legacy path?
  - id: deleteRestidstoreNameByName
    intent: Delete a REST ID store by name
    question: Can I delete a REST ID store using its name?
  - id: patchRestidstoreNameByName
    intent: Patch a REST ID store by name (legacy path)
    question: How do I partially update a REST ID store by name on the legacy path?
  - id: getRestidstoreById
    intent: Get a REST ID store by ID
    question: How do I read a REST ID store by its ID?
  - id: putRestidstoreById
    intent: Update a REST ID store by name (legacy)
    question: Can I update an identity store by name with the older ERS endpoint?
  phrasing_ops: 21
  slug: cisco-ise-restidstore-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The restidstoreattribute API from Cisco Identity Services Engine — 2 operation(s) for restidstoreattribute.
  name: Cisco Identity Services Engine Restidstoreattribute API
  phrasing_intents:
  - id: getRestidstoreattributeFetchAttributes
    intent: Fetch REST ID store attributes (legacy)
    question: How do I fetch the attributes stored in the legacy REST ID store?
  - id: getErsConfigRestidstoreattributeFetchAttributes
    intent: Fetch REST ID store user attributes
    question: What user attributes are defined in the REST ID store?
  phrasing_ops: 2
  slug: cisco-ise-restidstoreattribute-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The restidstoredeviceattribute API from Cisco Identity Services Engine — 2 operation(s) for restidstoredeviceattribute.
  name: Cisco Identity Services Engine Restidstoredeviceattribute API
  phrasing_intents:
  - id: getRestidstoredeviceattributeFetchDeviceAttributes
    intent: Fetch device attributes from the ID store (legacy path)
    question: Can I read the device attributes stored in the legacy ID store path?
  - id: getErsConfigRestidstoredeviceattributeFetchDeviceAttributes
    intent: Fetch device attributes from the ERS config ID store
    question: Where do I get the device attributes stored in the ERS config ID store?
  phrasing_ops: 2
  slug: cisco-ise-restidstoredeviceattribute-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The restidstoregroup API from Cisco Identity Services Engine — 2 operation(s) for restidstoregroup.
  name: Cisco Identity Services Engine Restidstoregroup API
  phrasing_intents:
  - id: postRestidstoregroupFetchGroups
    intent: Fetch groups from a REST ID store
    question: How do I pull all groups from a REST ID store in one call?
  - id: postErsConfigRestidstoregroupFetchGroups
    intent: Fetch groups from a REST ID store (config API)
    question: Can I fetch groups from a REST ID store through the config API?
  phrasing_ops: 2
  slug: cisco-ise-restidstoregroup-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The restidstorepredefinedregex API from Cisco Identity Services Engine — 3 operation(s) for restidstorepredefinedregex.
  name: Cisco Identity Services Engine Restidstorepredefinedregex API
  phrasing_intents:
  - id: getRestidstorepredefinedregexFetchSanPredefinedregexs
    intent: List SAN predefined regexes
    question: What predefined regular expressions are used for SAN matching?
  - id: getRestidstorepredefinedregexFetchSnfPredefinedregexs
    intent: List SNF predefined regexes
    question: What predefined regular expressions are used for SNF matching?
  - id: getErsConfigRestidstorepredefinedregexFetchPredefinedregexs
    intent: List REST ID store predefined regexes
    question: Which regular expressions are predefined in the REST ID store?
  phrasing_ops: 3
  slug: cisco-ise-restidstorepredefinedregex-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The restidstoresettings API from Cisco Identity Services Engine — 4 operation(s) for restidstoresettings.
  name: Cisco Identity Services Engine Restidstoresettings API
  phrasing_intents:
  - id: getRestidstoresettings
    intent: Get REST ID store settings (legacy)
    question: What are the legacy REST ID store settings?
  - id: putRestidstoresettingsById
    intent: Update a legacy REST ID store setting
    question: How do I change one legacy REST ID store setting?
  - id: getErsConfigRestidstoresettings
    intent: Get REST ID store settings (ERS config)
    question: What REST ID store settings does the ERS config use?
  - id: putErsConfigRestidstoresettingsById
    intent: Update a REST ID store setting (ERS config)
    question: How do I update a REST ID store setting in the ERS config?
  phrasing_ops: 4
  slug: cisco-ise-restidstoresettings-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Rule Flow API from Cisco Identity Services Engine — 1 operation(s) for rule flow.
  name: Cisco Identity Services Engine Rule Flow API
  phrasing_intents:
  - id: getFilterFlow
    intent: Get TrustSec rule flow data
    question: Which TrustSec rule flows exist between two SGTs?
  phrasing_ops: 1
  slug: cisco-ise-rule-flow-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Rule Summary API from Cisco Identity Services Engine — 1 operation(s) for rule summary.
  name: Cisco Identity Services Engine Rule Summary API
  phrasing_intents:
  - id: getFilterSummary
    intent: Summarize TrustSec rules
    question: Can I get a summary of TrustSec rules for a tenant?
  phrasing_ops: 1
  slug: cisco-ise-rule-summary-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Security Group Management API from Cisco Identity Services Engine — 1 operation(s) for security group management.
  name: Cisco Identity Services Engine Security Group Management API
  phrasing_intents:
  - id: getSecurityGroups
    intent: List TrustSec security groups
    question: Which security groups are defined in TrustSec?
  phrasing_ops: 1
  slug: cisco-ise-security-group-management-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The selfregportal API from Cisco Identity Services Engine — 2 operation(s) for selfregportal.
  name: Cisco Identity Services Engine Selfregportal API
  phrasing_intents:
  - id: getSelfregportal
    intent: List self-registration portals
    question: Which self-registration portals are configured?
  - id: postSelfregportal
    intent: Create a self-registration portal
    question: How do I create a self-registration portal?
  - id: getSelfregportalByPortalId
    intent: Get a self-registration portal
    question: What are the settings of one self-reg portal?
  - id: putSelfregportalByPortalId
    intent: Replace a self-registration portal
    question: How do I overwrite a self-reg portal's settings?
  - id: deleteSelfregportalByPortalId
    intent: Delete a self-registration portal
    question: How do I delete a self-reg portal?
  - id: patchSelfregportalByPortalId
    intent: Patch a self-registration portal
    question: Can I change just the logo of a self-reg portal?
  - id: getErsConfigSelfregportalByPortalId
    intent: Get a self-reg portal via ERS config
    question: Can I read a self-reg portal's configuration by its ID?
  - id: patchErsConfigSelfregportalByPortalId
    intent: Patch a self-reg portal via ERS config
    question: Can I partially update a self-reg portal through ERS config?
  phrasing_ops: 13
  slug: cisco-ise-selfregportal-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The service API from Cisco Identity Services Engine — 2 operation(s) for service.
  name: Cisco Identity Services Engine Service API
  phrasing_intents:
  - id: getService
    intent: List identity services
    question: Which identity services are configured in ISE?
  - id: getServiceByName
    intent: Get an identity service
    question: What is configured for a specific identity service?
  phrasing_ops: 2
  slug: cisco-ise-service-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Session API from Cisco Identity Services Engine — 13 operation(s) for session.
  name: Cisco Identity Services Engine Session API
  phrasing_intents:
  - id: getActiveSessionCount
    intent: Count active sessions
    question: How many active sessions are currently running?
  - id: getPostureCount
    intent: Count posture sessions
    question: How many posture sessions are active?
  - id: getProfilerCount
    intent: Count profiler sessions
    question: How many profiler sessions are active?
  - id: getActiveSessionList
    intent: List active sessions
    question: Which devices are actively connected to the network right now?
  - id: getAuthSessionList
    intent: List authentication sessions between times
    question: Who logged in over a given time period?
  - id: getFullSDMacInfo
    intent: Get session info for a MAC address
    question: Which user and IP is a given device MAC address logged in as?
  - id: getFullSDUsernameInfo
    intent: Get session info for a username
    question: What IP address and session is a particular user on right now?
  - id: getFullSDIPAddressInfo
    intent: Get session info for an IP address
    question: Which username and session details are tied to a particular client IP address?
  phrasing_ops: 13
  slug: cisco-ise-session-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sessionservicenode API from Cisco Identity Services Engine — 7 operation(s) for sessionservicenode.
  name: Cisco Identity Services Engine Sessionservicenode API
  phrasing_intents:
  - id: getSessionservicenode
    intent: List session service nodes
    question: Which policy service nodes are configured in ISE?
  - id: getSessionservicenodeNameByName
    intent: Get a session service node by name
    question: How do I look up one policy service node by its name?
  - id: getSessionservicenodeById
    intent: Get a session service node by ID
    question: Can I fetch a session service node using its ID?
  - id: getErsConfigSessionservicenodeNameByName
    intent: Get PSN node details by name
    question: How do I get the configuration details of a policy service node by name?
  - id: getErsConfigSessionservicenodeById
    intent: Get a PSN node by ID
    question: How do I look up a single PSN node from the session service?
  - id: getErsConfigSessionservicenode
    intent: List all PSN nodes
    question: Which policy service nodes exist in my session service?
  - id: getErsConfigSessionservicenodeVersioninfo
    intent: Get PSN node version information
    question: What version of the policy service node software is running?
  phrasing_ops: 7
  slug: cisco-ise-sessionservicenode-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sgacl API from Cisco Identity Services Engine — 7 operation(s) for sgacl.
  name: Cisco Identity Services Engine Sgacl API
  phrasing_intents:
  - id: getSgacl
    intent: List security group ACLs (legacy)
    question: What security group ACLs are configured in TrustSec?
  - id: postSgacl
    intent: Create a security group ACL (legacy)
    question: How do I create a new security group ACL through the legacy API?
  - id: getSgaclById
    intent: Get a legacy security group ACL
    question: How do I look up one legacy security group ACL by ID?
  - id: putSgaclById
    intent: Update a legacy security group ACL
    question: Can I change an existing legacy security group ACL?
  - id: deleteSgaclById
    intent: Delete a legacy security group ACL
    question: How do I remove a legacy security group ACL?
  - id: getErsConfigSgaclById
    intent: Get a security group ACL (ERS config)
    question: How do I fetch a security group ACL from the ERS config API?
  - id: putErsConfigSgaclById
    intent: Update a security group ACL (ERS config)
    question: How do I update a security group ACL in the ERS config API?
  - id: deleteErsConfigSgaclById
    intent: Delete a security group ACL
    question: How do I remove a security group access control list?
  phrasing_ops: 13
  slug: cisco-ise-sgacl-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sgacls API from Cisco Identity Services Engine — 3 operation(s) for sgacls.
  name: Cisco Identity Services Engine Sgacls API
  phrasing_intents:
  - id: postSgacls
    intent: Query TrustSec SGA CLS via v1
    question: Can I run a TrustSec query against the v1 SGA CLS endpoint?
  - id: postCtsapiV2Sgacls
    intent: Query TrustSec SGA CLS via v2
    question: Is there a v2 path to TrustSec SGACLs?
  - id: postCtsapiV3Sgacls
    intent: Query TrustSec SGA CLS via v3
    question: Can I use the v3 API to query TrustSec SGACLs?
  phrasing_ops: 3
  slug: cisco-ise-sgacls-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sgmapping API from Cisco Identity Services Engine — 13 operation(s) for sgmapping.
  name: Cisco Identity Services Engine Sgmapping API
  phrasing_intents:
  - id: getSgmapping
    intent: List IP-to-SGT mappings
    question: Which IP addresses are mapped to which security group tags?
  - id: postSgmapping
    intent: Create an IP-to-SGT mapping
    question: How do I map an IP address range to a security group tag?
  - id: getSgmappingDeployStatus
    intent: Check IP-to-SGT mapping deployment status
    question: Has my IP-to-SGT mapping deployment finished?
  - id: putSgmappingByIdDeploy
    intent: Deploy an IP-to-SGT mapping by ID
    question: How do I deploy a single IP-to-SGT mapping to the network?
  - id: putSgmappingDeployall
    intent: Deploy all IP-to-SGT mappings
    question: How do I deploy every IP-to-SGT mapping at once?
  - id: getSgmappingById
    intent: Get an IP-to-SGT mapping
    question: What IP address and security group tag does a given mapping ID refer to?
  - id: putSgmappingById
    intent: Update an IP-to-SGT mapping
    question: How do I change the host name or group in an existing IP-to-SGT mapping?
  - id: deleteSgmappingById
    intent: Delete an IP-to-SGT mapping
    question: How do I remove an IP-to-SGT mapping?
  phrasing_ops: 19
  slug: cisco-ise-sgmapping-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sgmappinggroup API from Cisco Identity Services Engine — 13 operation(s) for sgmappinggroup.
  name: Cisco Identity Services Engine Sgmappinggroup API
  phrasing_intents:
  - id: getSgmappinggroup
    intent: List IP-to-SGT mapping groups (ERS)
    question: Which IP-to-SGT mapping groups exist in the ERS configuration?
  - id: postSgmappinggroup
    intent: Create an IP-to-SGT mapping group (ERS)
    question: How do I create a new IP-to-SGT mapping group in the ERS configuration?
  - id: getSgmappinggroupDeployStatus
    intent: Check IP-to-SGT mapping group deployment status
    question: Has the IP-to-SGT mapping group deployment finished?
  - id: putSgmappinggroupByIdDeploy
    intent: Deploy an IP-to-SGT mapping group by ID
    question: How do I deploy one IP-to-SGT mapping group to the network?
  - id: putSgmappinggroupDeployall
    intent: Deploy all IP-to-SGT mapping groups
    question: How do I deploy every IP-to-SGT mapping group at once?
  - id: getSgmappinggroupById
    intent: Get an IP-to-SGT mapping group (ERS)
    question: What does one ERS IP-to-SGT mapping group contain?
  - id: putSgmappinggroupById
    intent: Update an IP-to-SGT mapping group (ERS)
    question: How do I change an existing IP-to-SGT mapping group in ERS?
  - id: deleteSgmappinggroupById
    intent: Delete an IP-to-SGT mapping group (ERS)
    question: How do I remove an IP-to-SGT mapping group from ERS?
  phrasing_ops: 19
  slug: cisco-ise-sgmappinggroup-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sgt API from Cisco Identity Services Engine — 3 operation(s) for sgt.
  name: Cisco Identity Services Engine Sgt API
  phrasing_intents:
  - id: getSgt
    intent: List security group tags
    question: What security group tags are defined in TrustSec?
  - id: postSgt
    intent: Create a security group tag
    question: How do I create a new security group tag?
  - id: getSgtById
    intent: Get a security group tag
    question: What is the value and description of a security group tag?
  - id: putSgtById
    intent: Update a security group tag
    question: How do I change the value of an existing security group tag?
  - id: deleteSgtById
    intent: Delete a security group tag
    question: How do I remove a security group tag?
  - id: getFiltersForSgt
    intent: List inbound and outbound rules for SGTs
    question: Which inbound and outbound rules reference a given security group tag?
  phrasing_ops: 6
  slug: cisco-ise-sgt-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The SgtRangeReservation API from Cisco Identity Services Engine — 3 operation(s) for sgtrangereservation.
  name: Cisco Identity Services Engine Sgt Range Reservation API
  phrasing_intents:
  - id: getSgtReservedRanges
    intent: List reserved SGT ranges
    question: Which security group tag ranges are reserved in ISE?
  - id: reserveSgtRange
    intent: Reserve a range of SGTs for a client
    question: How do I reserve a block of security group tags for a client?
  - id: getSgtReservedRange
    intent: Get a client's reserved SGT range
    question: What SGT range is reserved for a particular client?
  - id: updateReservedRange
    intent: Change a client's reserved SGT range
    question: Can I change the start and end of an existing SGT reservation?
  - id: deleteSgtReserveRange
    intent: Delete a client's reserved SGT range
    question: How do I release a client's reserved security group tag range?
  phrasing_ops: 5
  slug: cisco-ise-sgtrangereservation-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sgtvnvlan API from Cisco Identity Services Engine — 7 operation(s) for sgtvnvlan.
  name: Cisco Identity Services Engine Sgtvnvlan API
  phrasing_intents:
  - id: getSgtvnvlan
    intent: List security group to VLAN mappings
    question: Which security groups are mapped to which VLANs in TrustSec?
  - id: postSgtvnvlan
    intent: Create a security group to VLAN mapping
    question: How do I map a security group to a VLAN?
  - id: getSgtvnvlanById
    intent: Get a security group to VLAN mapping
    question: What VLAN does a specific security group tag map to?
  - id: putSgtvnvlanById
    intent: Update a security group to VLAN mapping
    question: How do I change the VLAN a security group tag maps to?
  - id: deleteSgtvnvlanById
    intent: Delete a security group to VLAN mapping
    question: How do I remove a security group to VLAN mapping?
  - id: getErsConfigSgtvnvlanById
    intent: Get a security group to VLAN mapping (ERS config)
    question: Can I fetch one security group to VLAN mapping from the ERS config?
  - id: putErsConfigSgtvnvlanById
    intent: Update a security group to VLAN mapping (ERS config)
    question: How do I update a security group to VLAN mapping in the ERS config?
  - id: deleteErsConfigSgtvnvlanById
    intent: Delete a security group to VLAN mapping (ERS config)
    question: How do I delete a security group to VLAN mapping from the ERS config?
  phrasing_ops: 13
  slug: cisco-ise-sgtvnvlan-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Shared Mappings API from Cisco Identity Services Engine — 1 operation(s) for shared mappings.
  name: Cisco Identity Services Engine Shared Mappings API
  phrasing_intents:
  - id: getAllSharedMappings
    intent: Count TrustSec shared mappings per connection
    question: How many TrustSec shared mappings exist for each connection?
  phrasing_ops: 1
  slug: cisco-ise-shared-mappings-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The smsprovider API from Cisco Identity Services Engine — 4 operation(s) for smsprovider.
  name: Cisco Identity Services Engine Smsprovider API
  phrasing_intents:
  - id: getSmsprovider
    intent: List SMS providers
    question: Which SMS providers are configured for sending text messages?
  - id: getSmsproviderById
    intent: Get an SMS provider
    question: What details are stored for one SMS provider?
  - id: getErsConfigSmsprovider
    intent: List all configured SMS providers
    question: Which SMS providers are set up in Cisco ISE for guest messaging?
  - id: getErsConfigSmsproviderVersioninfo
    intent: Get SMS provider version info
    question: Which version of the SMS provider schema is in use?
  phrasing_ops: 4
  slug: cisco-ise-smsprovider-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sponsoredguestportal API from Cisco Identity Services Engine — 2 operation(s) for sponsoredguestportal.
  name: Cisco Identity Services Engine Sponsoredguestportal API
  phrasing_intents:
  - id: getSponsoredguestportal
    intent: List sponsored guest portals (legacy)
    question: What sponsored guest portals are configured in ISE?
  - id: postSponsoredguestportal
    intent: Create a sponsored guest portal (legacy)
    question: How do I create a sponsored guest portal through the legacy API?
  - id: getSponsoredguestportalByPortalId
    intent: Get a sponsored guest portal (legacy)
    question: How do I view one sponsored guest portal by ID on the legacy API?
  - id: putSponsoredguestportalByPortalId
    intent: Update a sponsored guest portal (legacy)
    question: How do I rename or change a legacy sponsored guest portal?
  - id: deleteSponsoredguestportalByPortalId
    intent: Delete a sponsored guest portal (legacy)
    question: How do I delete a sponsored guest portal with the legacy API?
  - id: getErsConfigSponsoredguestportalByPortalId
    intent: Get a sponsored guest portal (ERS config)
    question: How do I fetch one sponsored guest portal by ID from the ERS config API?
  - id: putErsConfigSponsoredguestportalByPortalId
    intent: Update a sponsored guest portal (ERS config)
    question: How do I change a sponsored guest portal through the ERS config API?
  - id: deleteErsConfigSponsoredguestportalByPortalId
    intent: Delete a sponsored guest portal (ERS config)
    question: How do I delete a sponsored guest portal from the ERS config database?
  phrasing_ops: 11
  slug: cisco-ise-sponsoredguestportal-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sponsorgroup API from Cisco Identity Services Engine — 2 operation(s) for sponsorgroup.
  name: Cisco Identity Services Engine Sponsorgroup API
  phrasing_intents:
  - id: getSponsorgroup
    intent: List sponsor groups (legacy)
    question: What sponsor groups exist in ISE?
  - id: postSponsorgroup
    intent: Create a sponsor group (legacy)
    question: How do I create a new sponsor group with the legacy API?
  - id: getSponsorgroupById
    intent: Get a legacy sponsor group
    question: What are the details of one legacy sponsor group?
  - id: putSponsorgroupById
    intent: Update a legacy sponsor group
    question: Can I change the description of an existing sponsor group?
  - id: deleteSponsorgroupById
    intent: Delete a legacy sponsor group
    question: How do I delete a sponsor group through the legacy API?
  - id: getErsConfigSponsorgroupById
    intent: Get a sponsor group (ERS config)
    question: Can I fetch a sponsor group by ID through the ERS config API?
  - id: putErsConfigSponsorgroupById
    intent: Update a sponsor group (ERS config)
    question: How do I update a sponsor group through the ERS config API?
  - id: deleteErsConfigSponsorgroupById
    intent: Delete a sponsor group (ERS config)
    question: Can I delete a sponsor group through the ERS config API?
  phrasing_ops: 11
  slug: cisco-ise-sponsorgroup-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sponsorgroupmember API from Cisco Identity Services Engine — 4 operation(s) for sponsorgroupmember.
  name: Cisco Identity Services Engine Sponsorgroupmember API
  phrasing_intents:
  - id: getSponsorgroupmember
    intent: List sponsor group members
    question: Which sponsor groups exist in ISE?
  - id: getSponsorgroupmemberById
    intent: Get a sponsor group member
    question: What are the details of one sponsor group member?
  - id: getErsConfigSponsorgroupmember
    intent: List sponsor group member records in ISE
    question: Which sponsor group member records are configured in Cisco ISE?
  - id: getErsConfigSponsorgroupmemberVersioninfo
    intent: Get sponsor group member version info
    question: What version is the sponsor group member object on?
  phrasing_ops: 4
  slug: cisco-ise-sponsorgroupmember-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sponsorportal API from Cisco Identity Services Engine — 2 operation(s) for sponsorportal.
  name: Cisco Identity Services Engine Sponsorportal API
  phrasing_intents:
  - id: getSponsorportal
    intent: List sponsor portals (legacy)
    question: What sponsor portals are configured in ISE?
  - id: postSponsorportal
    intent: Create a sponsor portal (legacy)
    question: How do I create a new sponsor portal through the legacy API?
  - id: getSponsorportalByPortalId
    intent: Get a sponsor portal (legacy)
    question: What are the settings of one legacy sponsor portal?
  - id: putSponsorportalByPortalId
    intent: Update a sponsor portal (legacy)
    question: How do I rename an existing sponsor portal through the legacy API?
  - id: deleteSponsorportalByPortalId
    intent: Delete a sponsor portal (legacy)
    question: How do I remove a sponsor portal through the legacy API?
  - id: getErsConfigSponsorportalByPortalId
    intent: Get a sponsor portal (ERS config)
    question: What does a sponsor portal look like in the ERS config?
  - id: putErsConfigSponsorportalByPortalId
    intent: Update a sponsor portal (ERS config)
    question: How do I change a sponsor portal's settings in the ERS config?
  - id: deleteErsConfigSponsorportalByPortalId
    intent: Delete a sponsor portal (ERS config)
    question: How do I delete a sponsor portal from the ERS config?
  phrasing_ops: 11
  slug: cisco-ise-sponsorportal-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Subscriber API from Cisco Identity Services Engine — 4 operation(s) for subscriber.
  name: Cisco Identity Services Engine Subscriber API
  phrasing_intents:
  - id: getAllSubscribers
    intent: List 5G subscriber profiles
    question: Which 5G subscribers are profiled in ISE?
  - id: createSubscriber
    intent: Create a 5G subscriber with IMSI and keys
    question: How do I add a new 5G subscriber with its IMSI and keys?
  - id: getSubscriberById
    intent: Get a 5G subscriber by ID
    question: How do I look up one 5G subscriber profile by its ID?
  - id: updateSubscriber
    intent: Configure a 5G subscriber
    question: What do I send to change a 5G subscriber's settings?
  - id: deleteSubscriber
    intent: Delete a 5G subscriber
    question: How do I remove a 5G subscriber from ISE?
  - id: getSubscriberByIMSI
    intent: Find a 5G subscriber by IMSI
    question: Which 5G subscriber has a given IMSI?
  - id: bulkSubscriberOperation
    intent: Create, update or delete 5G subscribers in bulk
    question: Can I add, update or delete many 5G subscribers at once?
  phrasing_ops: 7
  slug: cisco-ise-subscriber-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The supportbundledownload API from Cisco Identity Services Engine — 3 operation(s) for supportbundledownload.
  name: Cisco Identity Services Engine Supportbundledownload API
  phrasing_intents:
  - id: putSupportbundledownload
    intent: Download a support bundle
    question: How do I download a support bundle from ISE?
  - id: putErsConfigSupportbundledownload
    intent: Upload a support bundle
    question: How do I upload a support bundle to ISE?
  - id: getErsConfigSupportbundledownloadVersioninfo
    intent: Get support bundle download version info
    question: Which version of the support bundle download is available?
  phrasing_ops: 3
  slug: cisco-ise-supportbundledownload-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The supportbundlestatus API from Cisco Identity Services Engine — 2 operation(s) for supportbundlestatus.
  name: Cisco Identity Services Engine Supportbundlestatus API
  phrasing_intents:
  - id: getSupportbundlestatus
    intent: List support bundle status records
    question: Which support bundles have been created in ISE?
  - id: getSupportbundlestatusById
    intent: Get a support bundle status record
    question: What is the status of a specific support bundle?
  phrasing_ops: 2
  slug: cisco-ise-supportbundlestatus-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The supportbundletriggerconfiguration API from Cisco Identity Services Engine — 2 operation(s) for supportbundletriggerconfiguration.
  name: Cisco Identity Services Engine Supportbundletriggerconfiguration API
  phrasing_intents:
  - id: postErsConfigSupportbundle
    intent: Create a support bundle trigger
    question: How do I trigger a support bundle with a specific log setting?
  - id: getErsConfigSupportbundleVersioninfo
    intent: Get support bundle trigger version info
    question: Which version of the support bundle trigger is installed?
  phrasing_ops: 2
  slug: cisco-ise-supportbundletriggerconfiguration-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The SXP API from Cisco Identity Services Engine — 3 operation(s) for sxp.
  name: Cisco Identity Services Engine SXP API
  phrasing_intents:
  - id: getFiltersForAllSxp
    intent: List all SXP domains used in rules
    question: Which SXP domains are referenced in TrustSec rules?
  - id: getFiltersForSxp
    intent: List rules using an SXP domain
    question: Which TrustSec rules use a particular SXP domain?
  - id: getSxpDomains
    intent: List all SXP domains
    question: What SXP domains are configured?
  phrasing_ops: 3
  slug: cisco-ise-sxp-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The SXP Domains with mapping and devices counts API from Cisco Identity Services Engine — 1 operation(s) for sxp domains with mapping and devices counts.
  name: Cisco Identity Services Engine SXP Domains with mapping and devices counts API
  phrasing_intents:
  - id: getSxpDomainsAggregation
    intent: List SXP domains with mapping and device counts
    question: How many devices are mapped to each SXP domain?
  phrasing_ops: 1
  slug: cisco-ise-sxp-domains-with-mapping-and-devices-counts-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sxpconnections API from Cisco Identity Services Engine — 7 operation(s) for sxpconnections.
  name: Cisco Identity Services Engine Sxpconnections API
  phrasing_intents:
  - id: getSxpconnections
    intent: List SXP connections (legacy)
    question: Which SXP connections exist in ISE?
  - id: postSxpconnections
    intent: Create an SXP connection (legacy)
    question: How do I add a new SXP connection with the legacy API?
  - id: getSxpconnectionsById
    intent: Get an SXP connection (legacy)
    question: What are the settings of one SXP connection?
  - id: putSxpconnectionsById
    intent: Update an SXP connection (legacy)
    question: How do I change an existing SXP connection with the legacy API?
  - id: deleteSxpconnectionsById
    intent: Delete an SXP connection (legacy)
    question: How do I remove an SXP connection with the legacy API?
  - id: getErsConfigSxpconnectionsById
    intent: Get an SXP connection (ERS config)
    question: Can I read one SXP connection through the ERS config API?
  - id: putErsConfigSxpconnectionsById
    intent: Update an SXP connection (ERS config)
    question: How do I update an SXP connection through the ERS config API?
  - id: deleteErsConfigSxpconnectionsById
    intent: Delete an SXP connection (ERS config)
    question: How do I delete an SXP connection through the ERS config API?
  phrasing_ops: 13
  slug: cisco-ise-sxpconnections-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sxplocalbindings API from Cisco Identity Services Engine — 7 operation(s) for sxplocalbindings.
  name: Cisco Identity Services Engine Sxplocalbindings API
  phrasing_intents:
  - id: getSxplocalbindings
    intent: List SXP local bindings (legacy)
    question: Which SXP local bindings are configured on the legacy ERS API?
  - id: postSxplocalbindings
    intent: Create an SXP local binding (legacy)
    question: How do I create a local binding for an SXP source on the legacy API?
  - id: getSxplocalbindingsById
    intent: Get an SXP local binding (legacy)
    question: What source and destination does a legacy SXP local binding use?
  - id: putSxplocalbindingsById
    intent: Update an SXP local binding (legacy)
    question: How do I change the source of an existing SXP local binding on the legacy API?
  - id: deleteSxplocalbindingsById
    intent: Delete an SXP local binding (legacy)
    question: How do I remove an SXP local binding from the legacy API?
  - id: getErsConfigSxplocalbindingsById
    intent: Get an SXP local binding (ERS config)
    question: What source and destination does an ERS config SXP local binding have?
  - id: putErsConfigSxplocalbindingsById
    intent: Update an SXP local binding (ERS config)
    question: How do I change an existing SXP local binding through the ERS config API?
  - id: deleteErsConfigSxplocalbindingsById
    intent: Delete an SXP local binding (ERS config)
    question: How do I remove an SXP local binding through the ERS config API?
  phrasing_ops: 13
  slug: cisco-ise-sxplocalbindings-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The sxpvpns API from Cisco Identity Services Engine — 7 operation(s) for sxpvpns.
  name: Cisco Identity Services Engine Sxpvpns API
  phrasing_intents:
  - id: getSxpvpns
    intent: List SXP VPNs (legacy ERS)
    question: Which SXP VPNs are configured in ISE?
  - id: postSxpvpns
    intent: Create an SXP VPN (legacy ERS)
    question: How do I create an SXP VPN through the legacy ERS API?
  - id: getSxpvpnsById
    intent: Get an SXP VPN (legacy ERS)
    question: What are the settings of one SXP VPN in the legacy ERS API?
  - id: deleteSxpvpnsById
    intent: Delete an SXP VPN (legacy ERS)
    question: How do I remove an SXP VPN with the legacy ERS API?
  - id: getErsConfigSxpvpnsById
    intent: Get an SXP VPN (ERS config)
    question: Can I read a SXP VPN by ID from the ERS config API?
  - id: deleteErsConfigSxpvpnsById
    intent: Delete an SXP VPN (ERS config)
    question: How do I delete an SXP VPN through the ERS config API?
  - id: getErsConfigSxpvpns
    intent: List all SXP VPN tunnels
    question: What SXP VPNs exist in my ISE deployment right now?
  - id: postErsConfigSxpvpns
    intent: Create an SXP VPN (ERS config)
    question: How do I create an SXP VPN through the ERS config API?
  phrasing_ops: 11
  slug: cisco-ise-sxpvpns-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The systemcertificate API from Cisco Identity Services Engine — 3 operation(s) for systemcertificate.
  name: Cisco Identity Services Engine Systemcertificate API
  phrasing_intents:
  - id: postSystemcertificate
    intent: Create a system certificate (ERS)
    question: How do I create a system certificate using the ERS API?
  - id: postErsConfigSystemcertificate
    intent: Create a system certificate (legacy)
    question: How do I create a system certificate through the legacy ERS config endpoint?
  - id: getErsConfigSystemcertificateVersioninfo
    intent: Get system certificate version info
    question: What version of the system certificate is installed?
  phrasing_ops: 3
  slug: cisco-ise-systemcertificate-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The tacacscommandsets API from Cisco Identity Services Engine — 3 operation(s) for tacacscommandsets.
  name: Cisco Identity Services Engine Tacacscommandsets API
  phrasing_intents:
  - id: getTacacscommandsets
    intent: List TACACS command sets (legacy)
    question: What TACACS command sets are configured in ISE?
  - id: postTacacscommandsets
    intent: Create a TACACS command set (legacy)
    question: How do I create a new TACACS command set through the legacy API?
  - id: getTacacscommandsetsNameByName
    intent: Get a TACACS command set by name (legacy)
    question: How do I look up a TACACS command set by its name using the legacy API?
  - id: getTacacscommandsetsById
    intent: Get a legacy TACACS command set by ID
    question: How do I look up a TACACS command set using its legacy ISE ID?
  - id: putTacacscommandsetsById
    intent: Replace a TACACS command set (legacy)
    question: How do I overwrite a legacy TACACS command set entirely?
  - id: deleteTacacscommandsetsById
    intent: Delete a TACACS command set (legacy)
    question: How do I delete a legacy TACACS command set?
  - id: patchTacacscommandsetsById
    intent: Patch a TACACS command set (legacy)
    question: Can I change just one attribute of a legacy TACACS command set?
  - id: getErsConfigTacacscommandsetsNameByName
    intent: Get a TACACS command set by name (ERS)
    question: How do I fetch a TACACS command set by name through the ERS API?
  phrasing_ops: 15
  slug: cisco-ise-tacacscommandsets-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The tacacsexternalservers API from Cisco Identity Services Engine — 3 operation(s) for tacacsexternalservers.
  name: Cisco Identity Services Engine Tacacsexternalservers API
  phrasing_intents:
  - id: getTacacsexternalservers
    intent: List TACACS external servers (ERS)
    question: Which TACACS external servers are configured in ISE?
  - id: postTacacsexternalservers
    intent: Create a TACACS external server (ERS)
    question: How do I add a new TACACS external server through the ERS API?
  - id: getTacacsexternalserversNameByName
    intent: Get a TACACS external server by name (ERS)
    question: How do I look up a TACACS external server by name in ERS?
  - id: getTacacsexternalserversById
    intent: Get a TACACS external server by ID (ERS)
    question: Can I fetch one ERS TACACS external server by its ID?
  - id: putTacacsexternalserversById
    intent: Replace a TACACS external server (ERS)
    question: How do I overwrite a TACACS external server's full configuration in ERS?
  - id: deleteTacacsexternalserversById
    intent: Delete a TACACS external server (ERS)
    question: How do I remove a TACACS external server from ERS?
  - id: patchTacacsexternalserversById
    intent: Patch a TACACS external server (ERS)
    question: Can I change just the IP of a TACACS external server in ERS?
  - id: getErsConfigTacacsexternalserversNameByName
    intent: Get a TACACS external server by its name
    question: How do I pull up the config of a TACACS external server when all I have is its name?
  phrasing_ops: 15
  slug: cisco-ise-tacacsexternalservers-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The tacacsprofile API from Cisco Identity Services Engine — 3 operation(s) for tacacsprofile.
  name: Cisco Identity Services Engine Tacacsprofile API
  phrasing_intents:
  - id: getTacacsprofile
    intent: List TACACS profiles (ERS)
    question: What TACACS profiles are configured in ISE's ERS?
  - id: postTacacsprofile
    intent: Create a TACACS profile (ERS)
    question: How do I create a TACACS profile through the ERS API?
  - id: getTacacsprofileNameByName
    intent: Get a TACACS profile by name (ERS)
    question: Can I look up a TACACS profile by name in ERS?
  - id: getTacacsprofileById
    intent: Get a TACACS profile by ID
    question: How do I read one TACACS profile from ISE by its ID?
  - id: putTacacsprofileById
    intent: Replace a TACACS profile (ERS)
    question: How do I overwrite a TACACS profile's full configuration in ERS?
  - id: deleteTacacsprofileById
    intent: Delete a TACACS profile (ERS)
    question: How do I delete a TACACS profile from ERS?
  - id: patchTacacsprofileById
    intent: Patch a TACACS profile (ERS)
    question: Can I change just one attribute of a TACACS profile in ERS?
  - id: getErsConfigTacacsprofileNameByName
    intent: Get a TACACS profile by its name
    question: Can I find a TACACS profile if all I have is its name?
  phrasing_ops: 15
  slug: cisco-ise-tacacsprofile-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The tacacsserversequence API from Cisco Identity Services Engine — 3 operation(s) for tacacsserversequence.
  name: Cisco Identity Services Engine Tacacsserversequence API
  phrasing_intents:
  - id: getTacacsserversequence
    intent: List TACACS server sequences (ERS)
    question: What TACACS server sequences are configured in ISE's ERS policy?
  - id: postTacacsserversequence
    intent: Create a TACACS server sequence (ERS)
    question: How do I add a TACACS server sequence through the ERS API?
  - id: getTacacsserversequenceNameByName
    intent: Look up a TACACS server sequence by name
    question: Which servers make up a TACACS server sequence named in ISE?
  - id: getTacacsserversequenceById
    intent: Get a TACACS server sequence by ID
    question: How do I look up the ID of a TACACS server sequence?
  - id: putTacacsserversequenceById
    intent: Replace a TACACS server sequence
    question: How do I overwrite a TACACS server sequence's server list?
  - id: deleteTacacsserversequenceById
    intent: Delete a TACACS server sequence
    question: How do I remove a TACACS server sequence?
  - id: patchTacacsserversequenceById
    intent: Patch a TACACS server sequence
    question: Can I change just one server in a TACACS server sequence?
  - id: getErsConfigTacacsserversequenceNameByName
    intent: Get a TACACS server sequence by name (ERS)
    question: What servers are in a TACACS server sequence named in ERS config?
  phrasing_ops: 15
  slug: cisco-ise-tacacsserversequence-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The tasks API from Cisco Identity Services Engine — 2 operation(s) for tasks.
  name: Cisco Identity Services Engine Tasks API
  phrasing_intents:
  - id: getAllTaskStatus
    intent: List all background task statuses
    question: Which background tasks have I run in ISE, and are they done?
  - id: getTaskStatus
    intent: Check the status of an ISE task
    question: Has my long-running ISE task finished?
  phrasing_ops: 2
  slug: cisco-ise-tasks-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The telemetry API from Cisco Identity Services Engine — 1 operation(s) for telemetry.
  name: Cisco Identity Services Engine Telemetry API
  phrasing_intents:
  - id: getTransportGateway
    intent: Get the Telemetry transport gateway settings
    question: Is the Telemetry transport gateway enabled on my ISE nodes?
  - id: updateTransportGateway
    intent: Configure the Telemetry transport gateway
    question: How do I turn on the Telemetry transport gateway?
  phrasing_ops: 2
  slug: cisco-ise-telemetry-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The telemetryinfo API from Cisco Identity Services Engine — 2 operation(s) for telemetryinfo.
  name: Cisco Identity Services Engine Telemetryinfo API
  phrasing_intents:
  - id: getTelemetryinfo
    intent: List telemetry info records
    question: Which telemetry info records are stored in ISE?
  - id: getTelemetryinfoById
    intent: Get a telemetry info record
    question: What does one telemetry info record contain?
  phrasing_ops: 2
  slug: cisco-ise-telemetryinfo-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The telemetryinformation API from Cisco Identity Services Engine — 3 operation(s) for telemetryinformation.
  name: Cisco Identity Services Engine Telemetryinformation API
  phrasing_intents:
  - id: getErsConfigTelemetryinfoById
    intent: Get one telemetry configuration
    question: How do I read a single telemetry configuration by ID?
  - id: getErsConfigTelemetryinfo
    intent: List telemetry configurations
    question: What telemetry configurations are set up in ISE?
  - id: getErsConfigTelemetryinfoVersioninfo
    intent: Get telemetry configuration version info
    question: Which version of telemetry information is ISE on?
  phrasing_ops: 3
  slug: cisco-ise-telemetryinformation-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The threat API from Cisco Identity Services Engine — 1 operation(s) for threat.
  name: Cisco Identity Services Engine Threat API
  phrasing_intents:
  - id: putThreatClearThreatsAndVulneribilities
    intent: Clear threats and vulnerabilities for an endpoint
    question: How do I clear the recorded threats and vulnerabilities from an endpoint in Cisco ISE?
  phrasing_ops: 1
  slug: cisco-ise-threat-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Trustsec COA Push API from Cisco Identity Services Engine — 1 operation(s) for trustsec coa push.
  name: Cisco Identity Services Engine Trustsec COA Push API
  phrasing_intents:
  - id: pushCOA
    intent: Push TrustSec Change of Authorization to devices
    question: How do I push a TrustSec change of authorization to network devices?
  phrasing_ops: 1
  slug: cisco-ise-trustsec-coa-push-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Trustsec devices report API from Cisco Identity Services Engine — 2 operation(s) for trustsec devices report.
  name: Cisco Identity Services Engine Trustsec devices report API
  phrasing_intents:
  - id: getCTSDevicesReport
    intent: Get the TrustSec policy report for all devices
    question: What does the TrustSec policy report look like across all my TrustSec devices?
  - id: getCTSDevicesReportByND
    intent: Get the TrustSec policy report for one device
    question: What does the TrustSec policy report say for a single network device?
  phrasing_ops: 2
  slug: cisco-ise-trustsec-devices-report-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Trustsec HTTPS Server API from Cisco Identity Services Engine — 2 operation(s) for trustsec https server.
  name: Cisco Identity Services Engine Trustsec HTTPS Server API
  phrasing_intents:
  - id: getCTSHttpsServers
    intent: List TrustSec HTTPS servers
    question: Which TrustSec HTTPS servers are configured in ISE?
  - id: createCTSHttpsServer
    intent: Create a TrustSec HTTPS server
    question: How do I add a TrustSec HTTPS server to ISE?
  - id: getCTSHttpsServerById
    intent: Get a TrustSec HTTPS server
    question: What host name and port does one TrustSec HTTPS server use?
  - id: updateCTSHttpsServer
    intent: Update a TrustSec HTTPS server
    question: Can I change the host name or port of an existing TrustSec HTTPS server?
  - id: deleteCTSHttpsServer
    intent: Delete a TrustSec HTTPS server
    question: How do I remove a TrustSec HTTPS server from ISE?
  phrasing_ops: 5
  slug: cisco-ise-trustsec-https-server-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Trustsec Integration Rule - Default Trustsec Integration Rule set API from Cisco Identity Services Engine — 1 operation(s) for trustsec integration rule - default trustsec integration rule set.
  name: Cisco Identity Services Engine Trustsec Integration Rule - Default Trustsec Integration Rule set API
  phrasing_intents:
  - id: getDefaultCDPolicySet
    intent: Get the default CDP policy set for a connector type
    question: What default CDP policy set does TrustSec use for a given connector type?
  phrasing_ops: 1
  slug: cisco-ise-trustsec-integration-rule-default-trustsec-integration-rule-set-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Trustsec Integration Rule - Dictionaries API from Cisco Identity Services Engine — 3 operation(s) for trustsec integration rule - dictionaries.
  name: Cisco Identity Services Engine Trustsec Integration Rule - Dictionaries API
  phrasing_intents:
  - id: getCommonPolicyClassificationDictionaries
    intent: List TrustSec classification dictionaries
    question: Which classification dictionaries are available for TrustSec policy?
  - id: getCommonPolicyIngressDictionaries
    intent: List TrustSec inbound rule dictionaries
    question: What inbound rule dictionaries exist for TrustSec?
  - id: getCommonPolicyEgressDictionaries
    intent: List TrustSec outbound rule dictionaries
    question: Which outbound rule dictionaries are available for TrustSec?
  phrasing_ops: 3
  slug: cisco-ise-trustsec-integration-rule-dictionaries-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Trustsec Integration Rule - Dictionary Attributes API from Cisco Identity Services Engine — 6 operation(s) for trustsec integration rule - dictionary attributes.
  name: Cisco Identity Services Engine Trustsec Integration Rule - Dictionary Attributes API
  phrasing_intents:
  - id: getCommonPolicyClassificationDictionaryAttributesByDictionaryName
    intent: List classification policy dictionary attributes
    question: What attributes are defined in a TrustSec classification policy dictionary?
  - id: getCommonPolicyClassificationAttributesByDictionaryNameByAttributeName
    intent: Get one classification policy attribute
    question: How do I look up a single attribute in a classification dictionary?
  - id: getCommonPolicyIngressDictionaryAttributesByDictionaryName
    intent: List inbound rule dictionary attributes
    question: Which attributes does an inbound rule dictionary contain?
  - id: getCommonPolicyIngressAttributesByDictionaryNameByAttributeName
    intent: Get one inbound rule dictionary attribute
    question: How do I read a single inbound rule attribute by name?
  - id: getCommonPolicyEgressDictionaryAttributesByDictionaryName
    intent: List outbound rule dictionary attributes
    question: What attributes are in an outbound rule dictionary?
  - id: getCommonPolicyEgressAttributesByDictionaryNameByAttributeName
    intent: Get one outbound rule dictionary attribute
    question: How do I look up a single outbound rule attribute by name?
  phrasing_ops: 6
  slug: cisco-ise-trustsec-integration-rule-dictionary-attributes-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Trustsec Matrix API from Cisco Identity Services Engine — 6 operation(s) for trustsec matrix.
  name: Cisco Identity Services Engine Trustsec Matrix API
  phrasing_intents:
  - id: getTrustsecMatrices
    intent: List TrustSec policy matrices
    question: Which TrustSec policy matrices are configured in ISE?
  - id: createTrustsecMatrix
    intent: Create a TrustSec matrix
    question: How do I create a new TrustSec policy matrix?
  - id: getTrustsecMatrix
    intent: Get a TrustSec matrix
    question: What are the details of one TrustSec matrix?
  - id: updateTrustsecMatrix
    intent: Rename a TrustSec matrix
    question: How do I rename an existing TrustSec matrix?
  - id: deleteTrustsecMatrix
    intent: Delete a TrustSec matrix
    question: How do I delete a TrustSec policy matrix?
  - id: getTrustsecMatrixCells
    intent: List policies in a TrustSec matrix
    question: What policies are configured in a TrustSec matrix?
  - id: getTrustsecMatrixCellDetail
    intent: Get a TrustSec matrix cell
    question: What does one cell in a TrustSec matrix contain?
  - id: assignNdgsToMatrix
    intent: Assign network device groups to a TrustSec matrix
    question: How do I assign network device groups to a TrustSec matrix?
  phrasing_ops: 9
  slug: cisco-ise-trustsec-matrix-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The TrustSec OpenAPI View API from Cisco Identity Services Engine — 2 operation(s) for trustsec openapi view.
  name: Cisco Identity Services Engine TrustSec OpenAPI View API
  phrasing_intents:
  - id: getDefaultTrustsecMatrixPolicyViewDetails
    intent: Get the default TrustSec matrix policy
    question: What does the default TrustSec matrix policy look like?
  - id: getTrustsecMatrixPolicyViewDetails
    intent: Get TrustSec matrix data for a view
    question: How do I get the TrustSec policy matrix data for a given view?
  phrasing_ops: 2
  slug: cisco-ise-trustsec-openapi-view-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Trustsec Settings API from Cisco Identity Services Engine — 1 operation(s) for trustsec settings.
  name: Cisco Identity Services Engine Trustsec Settings API
  phrasing_intents:
  - id: getTrustsecGeneralSettings
    intent: Get TrustSec general settings
    question: What TrustSec general settings are configured in ISE?
  - id: updateTrustsecGeneralSettings
    intent: Update TrustSec general settings
    question: How do I allow multiple security group ACLs to be downloaded to devices?
  phrasing_ops: 2
  slug: cisco-ise-trustsec-settings-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Upgrade API from Cisco Identity Services Engine — 8 operation(s) for upgrade.
  name: Cisco Identity Services Engine Upgrade API
  phrasing_intents:
  - id: runPreChecksInPPAN
    intent: Run pre-checks before upgrading Primary PAN
    question: Can I run pre-checks on the Primary PAN before upgrading?
  - id: getPrecheckStatus
    intent: Get the status of pre-checks
    question: Has the pre-check run finished?
  - id: initiateUpgradeOnPPAN
    intent: Start the upgrade on Primary PAN
    question: How do I kick off the upgrade on the Primary PAN?
  - id: initiateStagingOnPPAN
    intent: Start staging for the upgrade
    question: Can I stage the upgrade from the Primary PAN?
  - id: cancelStagingOnPPAN
    intent: Cancel staging on Primary PAN
    question: Can I cancel staging on the Primary PAN?
  - id: stageStatus
    intent: Get the status of staging
    question: Is staging still in progress?
  - id: proceedStatus
    intent: Get the status of the upgrade execution
    question: Has the upgrade execution finished?
  - id: upgradeSummary
    intent: Get the upgrade summary
    question: What is the overall result of the upgrade?
  phrasing_ops: 8
  slug: cisco-ise-upgrade-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The User Equipment API from Cisco Identity Services Engine — 6 operation(s) for user equipment.
  name: Cisco Identity Services Engine User Equipment API
  phrasing_intents:
  - id: getUserEquipments
    intent: List 5G user equipment
    question: Which 5G user equipment devices are registered?
  - id: createUserEquipment
    intent: Register a 5G user equipment device
    question: How do I register a 5G user equipment by IMEI?
  - id: getUserEquipmentById
    intent: Get a 5G user equipment device
    question: What are the details of one 5G user equipment device?
  - id: updateUserEquipment
    intent: Update a 5G user equipment device
    question: How do I change the device group of a registered user equipment?
  - id: deleteUserEquipment
    intent: Delete a 5G user equipment device
    question: How do I remove a 5G user equipment device?
  - id: getUserEquipmentsBySubscriberId
    intent: List user equipment for a subscriber
    question: Which 5G user equipment devices belong to a subscriber?
  - id: getUserEquipmentByIMEI
    intent: Get a 5G user equipment device by IMEI
    question: How do I look up a user equipment device by its IMEI?
  - id: createUserEquipmentsFromCSV
    intent: Bulk register user equipment from a CSV
    question: Can I import many 5G user equipment devices from a CSV file?
  phrasing_ops: 9
  slug: cisco-ise-user-equipment-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Version API from Cisco Identity Services Engine — 1 operation(s) for version.
  name: Cisco Identity Services Engine Version API
  phrasing_intents:
  - id: getProductVersion
    intent: Get the product version
    question: Which version of the product is running?
  phrasing_ops: 1
  slug: cisco-ise-version-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The versionandpatch API from Cisco Identity Services Engine — 1 operation(s) for versionandpatch.
  name: Cisco Identity Services Engine Versionandpatch API
  phrasing_intents:
  - id: getErsConfigOpSystemconfigIseversion
    intent: Get the ISE version and patch list
    question: Which version of ISE is my cluster running?
  phrasing_ops: 1
  slug: cisco-ise-versionandpatch-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Virtual Network Management API from Cisco Identity Services Engine — 5 operation(s) for virtual network management.
  name: Cisco Identity Services Engine Virtual Network Management API
  phrasing_intents:
  - id: getVirtualNetworkList
    intent: List TrustSec virtual networks
    question: Which TrustSec virtual networks exist in ISE?
  - id: createVirtualNetwork
    intent: Create a TrustSec virtual network
    question: How do I create a new virtual network for TrustSec?
  - id: bulkCreateVirtualNetworks
    intent: Create virtual networks in bulk
    question: Can I create several TrustSec virtual networks at once?
  - id: bulkDeleteVirtualNetworks
    intent: Delete virtual networks in bulk
    question: Can I delete several virtual networks at once?
  - id: bulkUpdateVirtualNetworks
    intent: Update virtual networks in bulk
    question: Can I update many TrustSec virtual networks in one request?
  - id: getVirtualNetworkById
    intent: Get a TrustSec virtual network
    question: What are the details of one TrustSec virtual network?
  - id: updateVirtualNetwork
    intent: Update a TrustSec virtual network
    question: How do I rename an existing TrustSec virtual network?
  - id: deleteVirtualNetwork
    intent: Delete a TrustSec virtual network
    question: How do I delete a TrustSec virtual network?
  phrasing_ops: 8
  slug: cisco-ise-virtual-network-management-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The WebhookConfigurations Services API from Cisco Identity Services Engine — 7 operation(s) for webhookconfigurations services.
  name: Cisco Identity Services Engine WebhookConfigurations Services API
  phrasing_intents:
  - id: getAllWebhooks
    intent: List all webhook configurations
    question: Which webhook configurations are set up in ISE?
  - id: setWebhookConfigStatus
    intent: Enable or disable webhook configurations
    question: How do I disable several webhooks at once?
  - id: createWebhook
    intent: Create a webhook configuration
    question: How do I create a new webhook to send events to my endpoint?
  - id: bulkDeleteWebhooks
    intent: Delete several webhook configurations
    question: How do I remove multiple webhook configurations by ID?
  - id: getAllAlarmRules
    intent: List all alarm rules
    question: What alarm rules are available for webhooks?
  - id: getAlarmRuleById
    intent: Get one alarm rule
    question: How do I look up a single alarm rule by ID?
  - id: getWebhookById
    intent: Get one webhook configuration
    question: How do I view a single webhook configuration by ID?
  - id: updateWebhook
    intent: Update a webhook configuration
    question: How do I change the URL or status of an existing webhook?
  phrasing_ops: 13
  slug: cisco-ise-webhookconfigurations-services-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Work Process Settings API from Cisco Identity Services Engine — 1 operation(s) for work process settings.
  name: Cisco Identity Services Engine Work Process Settings API
  phrasing_intents:
  - id: getTrustsecWorkProcessSettings
    intent: Get TrustSec matrix workflow settings
    question: What approval workflow is configured for TrustSec matrix workflows?
  - id: updateTrustsecWorkProcessSettings
    intent: Update TrustSec matrix workflow settings
    question: How do I change the TrustSec matrix workflow approval process?
  phrasing_ops: 2
  slug: cisco-ise-work-process-settings-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Workload Connection API from Cisco Identity Services Engine — 30 operation(s) for workload connection.
  name: Cisco Identity Services Engine Workload Connection API
  phrasing_intents:
  - id: getPreviewMappingCount
    intent: Count inbound rule mappings
    question: How many inbound rule mappings exist in TrustSec?
  - id: getCloudConnections
    intent: List workload connections
    question: Which workload connections are configured?
  - id: getAttributesForAllConnectors
    intent: List attributes for all connectors
    question: What attributes are defined for every connector type?
  - id: getAttributeValues
    intent: Get values of an attribute
    question: What values can I set for a given connector attribute?
  - id: getAttributesForConnectorsByType
    intent: List attributes for one connector type
    question: What attributes does a single connector type support?
  - id: updateAttributesByType
    intent: Update attributes for a connector type
    question: How do I change the attributes defined for a connector type?
  - id: createAWSConnection
    intent: Create an AWS workload connection
    question: How do I connect TrustSec to my AWS account?
  - id: getAttributesFromAWS
    intent: Fetch workload connection attributes from AWS
    question: How do I pull the attributes my AWS workload connection will publish?
  phrasing_ops: 35
  slug: cisco-ise-workload-connection-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The guestsmtpnotificationconfiguration API from Cisco Identity Services Engine — 3 operation(s) for guestsmtpnotificationconfiguration.
  name: Cisco Identity Services Engine Guestsmtpnotificationconfiguration API
  phrasing_intents:
  - id: getErsConfigGuestsmtpnotificationsettingsById
    intent: Get the guest SMTP notification setting
    question: What SMTP settings does the guest portal use for email notifications?
  - id: patchErsConfigGuestsmtpnotificationsettingsById
    intent: Update part of the guest SMTP notification setting
    question: Can I change just the sender email address of the guest SMTP notification setting?
  - id: putErsConfigGuestsmtpnotificationsettingsById
    intent: Replace the guest SMTP notification setting
    question: How do I overwrite the entire guest SMTP notification configuration?
  - id: getErsConfigGuestsmtpnotificationsettings
    intent: List guest SMTP notification configurations
    question: Which SMTP configurations exist for guest email notifications?
  - id: postErsConfigGuestsmtpnotificationsettings
    intent: Create a guest SMTP notification configuration
    question: How do I set up a new SMTP configuration for guest notifications?
  - id: getErsConfigGuestsmtpnotificationsettingsVersioninfo
    intent: Get the guest SMTP notification setting version
    question: What version is the guest SMTP notification configuration schema?
  phrasing_ops: 6
  slug: cisco-ise-guestsmtpnotificationconfiguration-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Active Directory API from Cisco Identity Services Engine — 29 operation(s) for active directory.
  name: Cisco Identity Services Engine Active Directory API
  phrasing_intents:
  - id: getActivedirectory
    intent: List Active Directory join points
    question: Which Active Directory domains are joined to ISE?
  - id: postActivedirectory
    intent: Join an Active Directory domain
    question: How do I connect ISE to a Windows Active Directory domain?
  - id: putActivedirectoryByIdPassiveIdSettings
    intent: Update passive ID settings for a join point
    question: Can I turn on passive ID authorization for an Active Directory join point?
  - id: putActivedirectoryByIdAddGroups
    intent: Load groups from an Active Directory domain
    question: How do I sync the groups from a Windows domain into ISE?
  - id: putActivedirectoryByIdGetUserGroups
    intent: List groups a user belongs to in a domain
    question: Which groups is a particular user a member of in an Active Directory domain?
  - id: getActivedirectoryNameByName
    intent: Look up an Active Directory join point by name
    question: How do I find an Active Directory join point by its name?
  - id: putActivedirectoryByIdGetTrustedDomains
    intent: List trusted domains of a join point
    question: Which domains trust the Active Directory join point?
  - id: putActivedirectoryByIdLeaveAllNodes
    intent: Leave a domain from all nodes
    question: How do I disconnect a domain from every node in ISE?
  phrasing_ops: 33
  slug: cisco-ise-active-directory-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Ad Groups API from Cisco Identity Services Engine — 1 operation(s) for ad groups.
  name: Cisco Identity Services Engine Ad Groups API
  phrasing_intents:
  - id: getAdgroups
    intent: List AD groups for an Active Directory
    question: Which Active Directory groups are synced for Duo IdentitySync?
  phrasing_ops: 1
  slug: cisco-ise-ad-groups-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Admin User API from Cisco Identity Services Engine — 11 operation(s) for admin user.
  name: Cisco Identity Services Engine Admin User API
  phrasing_intents:
  - id: getAdminuser
    intent: List admin users (ERS)
    question: Which admin users exist in ISE, using the ERS API?
  - id: postAdminuser
    intent: Create an admin user (ERS)
    question: How do I create a new admin user through the ERS API?
  - id: putAdminuserByIdRemove
    intent: Remove an admin user from a group (ERS)
    question: How do I remove an admin user from a group through ERS?
  - id: getAdminuserNameByName
    intent: Get an admin user by name (ERS)
    question: Can I look up an admin user by name through ERS?
  - id: putAdminuserNameByName
    intent: Update an admin user by name (ERS)
    question: How do I update an admin user's details by name with ERS?
  - id: deleteAdminuserNameByName
    intent: Delete an admin user by name (ERS)
    question: How do I delete an admin user by name with ERS?
  - id: patchAdminuserNameByName
    intent: Patch an admin user by name (ERS)
    question: Can I change just an admin user's email by name with ERS?
  - id: getAdminuserById
    intent: Get an admin user by ID (legacy ERS)
    question: How do I look up an admin user's details in the legacy ERS admin user config?
  phrasing_ops: 25
  slug: cisco-ise-admin-user-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Custom Attributes API from Cisco Identity Services Engine — 3 operation(s) for custom attributes.
  name: Cisco Identity Services Engine Custom Attributes API
  phrasing_intents:
  - id: list
    intent: List endpoint custom attributes
    question: Which custom attributes are defined for endpoint attributes?
  - id: createCustomAttribute
    intent: Create an endpoint custom attribute
    question: How do I add a new custom attribute to endpoint attributes?
  - id: rename
    intent: Rename an endpoint custom attribute
    question: Can I rename an existing endpoint custom attribute?
  - id: get
    intent: Get an endpoint custom attribute
    question: What type is a given endpoint custom attribute?
  - id: delete
    intent: Delete an endpoint custom attribute
    question: How do I remove a custom attribute from endpoint attributes?
  phrasing_ops: 5
  slug: cisco-ise-custom-attributes-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Deployment Info API from Cisco Identity Services Engine — 1 operation(s) for deployment info.
  name: Cisco Identity Services Engine Deployment Info API
  phrasing_intents:
  - id: getDeploymentinfoGetAllInfo
    intent: Get deployment information
    question: What deployment information does ISE report?
  phrasing_ops: 1
  slug: cisco-ise-deployment-info-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Endpoint Group API from Cisco Identity Services Engine — 7 operation(s) for endpoint group.
  name: Cisco Identity Services Engine Endpoint Group API
  phrasing_intents:
  - id: getEndpointgroup
    intent: List endpoint identity groups
    question: Which endpoint identity groups are defined in ISE?
  - id: postEndpointgroup
    intent: Create an endpoint identity group
    question: How do I create a new endpoint identity group?
  - id: getEndpointgroupNameByName
    intent: Get an endpoint identity group by name
    question: What is the ID of an endpoint identity group with a given name?
  - id: getEndpointgroupById
    intent: Get an endpoint identity group by ID
    question: How do I fetch one endpoint identity group by its ID?
  - id: putEndpointgroupById
    intent: Replace an endpoint identity group
    question: How do I overwrite an endpoint identity group's full definition?
  - id: deleteEndpointgroupById
    intent: Delete an endpoint identity group
    question: How do I delete an endpoint identity group?
  - id: patchEndpointgroupById
    intent: Update fields of an endpoint identity group
    question: Can I change just the description of an endpoint identity group?
  - id: getErsConfigEndpointgroupNameByName
    intent: Get an endpoint identity group by name (ERS config)
    question: How do I look up an endpoint identity group by name using the ERS config API?
  phrasing_ops: 15
  slug: cisco-ise-endpoint-group-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The Guest User API from Cisco Identity Services Engine — 29 operation(s) for guest user.
  name: Cisco Identity Services Engine Guest User API
  phrasing_intents:
  - id: getGuestuser
    intent: List guest users
    question: Which guest users have been created in ISE?
  - id: postGuestuser
    intent: Create a guest user
    question: How do I add a new guest user to ISE?
  - id: putGuestuserDenyById
    intent: Deny a guest user by ID
    question: How do I deny a guest user whose ID I have?
  - id: putGuestuserSuspendById
    intent: Suspend a guest user by ID
    question: How do I suspend a guest user account by its ID?
  - id: putGuestuserApproveById
    intent: Approve a guest user by ID
    question: How do I approve a guest user whose ID I have?
  - id: getGuestuserNameByName
    intent: Get a guest user by name
    question: Can I look up a guest user by name?
  - id: putGuestuserNameByName
    intent: Update a guest user by name
    question: How do I update a guest user's details when I know their name?
  - id: deleteGuestuserNameByName
    intent: Delete a guest user by name
    question: How do I delete a guest user whose name I know?
  phrasing_ops: 40
  slug: cisco-ise-guest-user-api
- baseURL: https://{server}:{port}/ers/config
  baseurl_source: declared
  description: The support Bundle API from Cisco Identity Services Engine — 1 operation(s) for support bundle.
  name: Cisco Identity Services Engine support Bundle API
  phrasing_intents:
  - id: postSupportbundle
    intent: Create a support bundle
    question: How do I generate a support bundle for troubleshooting?
  phrasing_ops: 1
  slug: cisco-ise-support-bundle-api
artifact_total: 382
asyncapis:
- description: ''
  name: Cisco Ise Webhooks
  slug: cisco-ise-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cisco-ise/capabilities/cisco-ise-capability-edges.yml
  title: Cisco Identity Services Engine Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-ise-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cisco-ise/security/cisco-ise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-ise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-ise/security/cisco-ise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-ise-domain-security.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/identity-services-engine/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/docs/identity-services-engine/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/identity-services-engine/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/identity-services-engine/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/identity-services-engine/latest/setting-up/
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/site/us/en/products/security/identity-services-engine/index.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/tag/cisco-ise
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoISE
- group: operate
  title: ''
  type: Support
  url: https://community.cisco.com/t5/network-access-control/bd-p/discussions-network-access-control
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cisco.com/c/en/us/products/collateral/security/identity-services-engine/guide-c07-656177.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/terms-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: other
  title: ''
  type: Terraform
  url: https://github.com/CiscoDevNet/terraform-provider-ise
- group: other
  title: CiscoISE Terraform provider
  type: Terraform
  url: https://github.com/CiscoISE/terraform-provider-ciscoise
- group: docs
  href: https://artifacts.apis.io/cisco-ise/openapi/_original/cisco-ise-openapi-index.yml
  title: Harvested OpenAPI index with provenance
  type: OpenAPI Index
  url: openapi/_original/cisco-ise-openapi-index.yml
- group: build
  href: https://artifacts.apis.io/cisco-ise/packages/cisco-ise-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-ise-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-ise/packages/cisco-ise-packages.yml
  title: Cisco ISE first-party SDKs
  type: SDKs
  url: packages/cisco-ise-packages.yml
- group: auth
  href: https://artifacts.apis.io/cisco-ise/authentication/cisco-ise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-ise-authentication.yml
- group: auth
  title: Authentication documentation
  type: Authentication
  url: https://developer.cisco.com/docs/identity-services-engine/latest/authentication/
- group: design
  href: https://artifacts.apis.io/cisco-ise/conventions/cisco-ise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-ise-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco-ise/errors/cisco-ise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-ise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-ise/lifecycle/cisco-ise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-ise-lifecycle.yml
- group: operate
  title: API deprecation and sunset policy
  type: Deprecation
  url: https://developer.cisco.com/docs/identity-services-engine/latest/versioning/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.cisco.com/docs/identity-services-engine/latest/changelog/
- group: operate
  href: https://artifacts.apis.io/cisco-ise/changelog/cisco-ise-changelog.yml
  title: Structured changelog artifact
  type: ChangeLog
  url: changelog/cisco-ise-changelog.yml
- group: operate
  href: https://artifacts.apis.io/cisco-ise/rate-limits/cisco-ise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-ise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-ise/plans/cisco-ise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-ise-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/cisco-ise/sandbox/cisco-ise-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-ise-sandbox.yml
- group: start
  title: Cisco DevNet Sandbox
  type: Sandbox
  url: https://developer.cisco.com/site/sandbox/
- group: design
  href: https://artifacts.apis.io/cisco-ise/conformance/cisco-ise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-ise-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco-ise/data-model/cisco-ise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-ise-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-ise/asyncapi/cisco-ise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-ise-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cisco-ise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cisco-ise/llms/cisco-ise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-ise-llms.txt
- group: agent
  href: https://artifacts.apis.io/cisco-ise/well-known/cisco-ise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-ise-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-ise/well-known/cisco-ise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-ise-security.txt
- group: auth
  title: Cisco security vulnerability policy
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: auth
  href: https://artifacts.apis.io/cisco-ise/security/cisco-ise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-ise-trust-center.yml
- group: auth
  title: 'Cisco ISE FIPS 140-2 validated cryptographic module (NIST CMVP certificate #4036)'
  type: Compliance
  url: https://www.cisco.com/c/en/us/td/docs/security/ise/3-5/compatibility_doc/b_ise_sdt_35.html
- group: agent
  href: https://artifacts.apis.io/cisco-ise/mcp/cisco-ise-mcp.yml
  title: Derived candidate MCP tool set — Cisco publishes no first-party MCP server for ISE
  type: MCPCandidate
  url: mcp/cisco-ise-mcp.yml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-ers-open-api-ers-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-ers-open-api-ers-apis-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-monitoring-open-api-monitoring-open-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-monitoring-open-api-monitoring-open-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-5g-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-5g-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-alarms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-alarms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-api-sgt-reservation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-api-sgt-reservation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-backuprestore-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-backuprestore-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-certificates-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-certificates-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-custom-attributes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-custom-attributes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-data-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-data-connect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-deployment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-deployment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-duo-identity-sync-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-duo-identity-sync-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-endpoint-replication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-endpoint-replication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-endpoints-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-endpoints-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-exim-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-exim-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-ipsec-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-ipsec-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-ise-profiler-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-ise-profiler-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-licensing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-licensing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-lsd-settings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-lsd-settings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-mfa-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-mfa-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-oidc-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-oidc-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-patch-hot-patch-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-patch-hot-patch-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-policy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-policy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-prometheus-alertmanager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-prometheus-alertmanager-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-pxgrid-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-pxgrid-cloud-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-pxgrid-direct-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-pxgrid-direct-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-rbac-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-rbac-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-repository-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-repository-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-system-settings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-system-settings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-task-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-task-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-trustsec-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-trustsec-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-upgrade-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-upgrade-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-ise/overlays/cisco-ise-open-api-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-ise-open-api-webhooks-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/cisco-ise/terms/cisco-ise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cisco-ise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cisco-ise/privacy/cisco-ise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-ise-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/cisco-ise/deprecation/cisco-ise-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cisco-ise-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/cisco-ise/compliance/cisco-ise-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cisco-ise-compliance.yml
- group: docs
  href: https://artifacts.apis.io/cisco-ise/ai-preferences/cisco-ise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cisco-ise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-ise/data-license/cisco-ise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cisco-ise-data-license.yml
created: '2026-08-19'
description: 'Cisco Identity Services Engine (ISE) is Cisco''s network access control and zero-trust policy platform: 802.1X and RADIUS authentication, TACACS+ device administration, guest and BYOD onboarding, endpoint profiling, posture assessment, and TrustSec security-group segmentation, all driven from a central policy service. It is deployed on-premises or in AWS, Azure and OCI, so its APIs are served by each customer''s own appliance behind the Cisco ISE API Gateway rather than a shared public host. The contracts themselves are public: Cisco publishes 103 machine-readable API descriptions covering 1,490 operations on its DevNet documentation CDN — a consolidated 395-operation ERS Open API, 30 OpenAPI 3.0.x documents for the newer Open API surface (Policy, TrustSec, Certificates, Deployment, Webhooks, Licensing, pxGrid Direct and more), a Monitoring (MnT) OpenAPI, 69 legacy per-resource Swagger 2.0 references, and an outbound Mobile Device Management contract that ISE calls on third-party
  MDM vendors. Authentication is HTTP Basic with ERS Admin and ERS Operator roles; API services are disabled by default and enabled per node.'
finops:
- has_sources: true
  method: derived
  name: Cisco Identity Services Engine Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-ise-finops
  template: true
image: https://www.cisco.com/web/fw/i/logo-open-graph.gif
json_schemas:
- name: AccountConfigurations
  property_count: 3
  slug: cisco-ise-account-configurations
- name: AcctStatusOutputList
  property_count: 1
  slug: cisco-ise-acct-status-output-list
- name: AciConnectionAccessInfo
  property_count: 7
  slug: cisco-ise-aci-connection-access-info
- name: AciConnection
  property_count: 15
  slug: cisco-ise-aci-connection
- name: AciConnectionStatusResponse
  property_count: 2
  slug: cisco-ise-aci-connection-status-response
- name: AciTenantContractListResponseEntity
  property_count: 2
  slug: cisco-ise-aci-tenant-contract-list-response-entity
- name: AciTestConnectivityEntity
  property_count: 1
  slug: cisco-ise-aci-test-connectivity-entity
- name: acibindingsArrayListResponseEntity
  property_count: 1
  slug: cisco-ise-acibindings-array-list-response-entity
- name: acisettingsResponse
  property_count: 1
  slug: cisco-ise-acisettings-response
- name: AcknowledgeAlarmsByIdsRequest
  property_count: 1
  slug: cisco-ise-acknowledge-alarms-by-ids-request
- name: AcknowledgeAlarmsByIdsResponse
  property_count: 2
  slug: cisco-ise-acknowledge-alarms-by-ids-response
- name: AcknowledgeInstancesResponse
  property_count: 2
  slug: cisco-ise-acknowledge-instances-response
- name: ActionRequest
  property_count: 2
  slug: cisco-ise-action-request
- name: ActiveDirectory
  property_count: 3
  slug: cisco-ise-active-directory
- name: AdminGroupResponse
  property_count: 3
  slug: cisco-ise-admin-group-response
- name: AdminUserDetailsResponse
  property_count: 3
  slug: cisco-ise-admin-user-details-response
- name: AdminUserResponse
  property_count: 3
  slug: cisco-ise-admin-user-response
- name: adresourcereservationListResponse
  property_count: 1
  slug: cisco-ise-adresourcereservation-list-response
- name: adresourcereservationResponse
  property_count: 1
  slug: cisco-ise-adresourcereservation-response
- name: AlarmInstancePagedResponseWrapper
  property_count: 6
  slug: cisco-ise-alarm-instance-paged-response-wrapper
- name: AlarmInstancePaginatedResponseWrapper
  property_count: 9
  slug: cisco-ise-alarm-instance-paginated-response-wrapper
- name: AlarmModificationRequest
  property_count: 30
  slug: cisco-ise-alarm-modification-request
- name: AlarmRuleListResponseWrapper
  property_count: 2
  slug: cisco-ise-alarm-rule-list-response-wrapper
- name: AlarmRuleRequest
  property_count: 30
  slug: cisco-ise-alarm-rule-request
- name: AlarmRuleTemplateWrapper
  property_count: 2
  slug: cisco-ise-alarm-rule-template-wrapper
- name: AlarmRuleUpdateRequest
  property_count: 6
  slug: cisco-ise-alarm-rule-update-request
- name: AlarmRuleUpdateResponseWrapper
  property_count: 2
  slug: cisco-ise-alarm-rule-update-response-wrapper
- name: AlarmSummary
  property_count: 8
  slug: cisco-ise-alarm-summary
- name: allowed_name
  property_count: 1
  slug: cisco-ise-allowed-name
- name: allowedprotocolsListResponse
  property_count: 1
  slug: cisco-ise-allowedprotocols-list-response
- name: allowedprotocolsResponse
  property_count: 1
  slug: cisco-ise-allowedprotocols-response
- name: anc.ancendpoint
  property_count: 1
  slug: cisco-ise-anc-ancendpoint
- name: ancendpointListResponse
  property_count: 1
  slug: cisco-ise-ancendpoint-list-response
- name: ancendpointResponse
  property_count: 1
  slug: cisco-ise-ancendpoint-response
- name: ancendpointapply
  property_count: 1
  slug: cisco-ise-ancendpointapply
- name: ancpolicyListResponse
  property_count: 1
  slug: cisco-ise-ancpolicy-list-response
- name: apic.acisettings
  property_count: 1
  slug: cisco-ise-apic-acisettings
- name: AuthStatusOutputList
  property_count: 1
  slug: cisco-ise-auth-status-output-list
- name: AuthenticationRuleListResponseEntity
  property_count: 2
  slug: cisco-ise-authentication-rule-list-response-entity
- name: authorizationprofileListResponse
  property_count: 1
  slug: cisco-ise-authorizationprofile-list-response
- name: authorizationprofileResponse
  property_count: 1
  slug: cisco-ise-authorizationprofile-response
- name: BaseResponse
  property_count: 2
  slug: cisco-ise-base-response
- name: BindCSRRequest
  property_count: 17
  slug: cisco-ise-bind-csrrequest
- name: bindings
  property_count: 1
  slug: cisco-ise-bindings
- name: BulkEndpoints
  property_count: 1
  slug: cisco-ise-bulk-endpoints
- name: bulkrequest
  property_count: 1
  slug: cisco-ise-bulkrequest
- name: byodportalListResponse
  property_count: 1
  slug: cisco-ise-byodportal-list-response
- name: byodportalResponse
  property_count: 1
  slug: cisco-ise-byodportal-response
- name: ca.certificateprofile
  property_count: 1
  slug: cisco-ise-ca-certificateprofile
- name: ca.endpointcert
  property_count: 1
  slug: cisco-ise-ca-endpointcert
- name: CdpClassificationRuleFilterWithPage
  property_count: 3
  slug: cisco-ise-cdp-classification-rule-filter-with-page
- name: CdpClassificationRuleListResponseEntity
  property_count: 2
  slug: cisco-ise-cdp-classification-rule-list-response-entity
- name: CdpClassificationRulePreviewResponseEntity
  property_count: 2
  slug: cisco-ise-cdp-classification-rule-preview-response-entity
- name: CdpClassificationRuleRankRequestList
  property_count: 1
  slug: cisco-ise-cdp-classification-rule-rank-request-list
- name: CdpClassificationRuleResponseEntity
  property_count: 2
  slug: cisco-ise-cdp-classification-rule-response-entity
- name: CdpClassificationRule
  property_count: 4
  slug: cisco-ise-cdp-classification-rule
- name: certificateprofileListResponse
  property_count: 1
  slug: cisco-ise-certificateprofile-list-response
- name: certificateprofileResponse
  property_count: 1
  slug: cisco-ise-certificateprofile-response
- name: certificatetemplateListResponse
  property_count: 1
  slug: cisco-ise-certificatetemplate-list-response
- name: certificatetemplateResponse
  property_count: 1
  slug: cisco-ise-certificatetemplate-response
- name: CoAResult
  property_count: 2
  slug: cisco-ise-co-aresult
- name: CommandSet
  property_count: 2
  slug: cisco-ise-command-set
- name: Condition
  property_count: 3
  slug: cisco-ise-condition
- name: ConfigBackup
  property_count: 3
  slug: cisco-ise-config-backup
- name: ConfigBackupStatusResponse
  property_count: 2
  slug: cisco-ise-config-backup-status-response
- name: ConfigRestore
  property_count: 4
  slug: cisco-ise-config-restore
- name: ConfigScheduleStatusResponse
  property_count: 2
  slug: cisco-ise-config-schedule-status-response
- name: Config
  property_count: 3
  slug: cisco-ise-config
- name: DataAccessByNameResponse
  property_count: 5
  slug: cisco-ise-data-access-by-name-response
- name: DataAccessRequest
  property_count: 3
  slug: cisco-ise-data-access-request
- name: DataAccessResponse
  property_count: 3
  slug: cisco-ise-data-access-response
- name: DataconnectPasswordExpiry
  property_count: 1
  slug: cisco-ise-dataconnect-password-expiry
- name: DataconnectPassword
  property_count: 1
  slug: cisco-ise-dataconnect-password
- name: DataconnectResponse
  property_count: 2
  slug: cisco-ise-dataconnect-response
- name: Dataconnect
  property_count: 1
  slug: cisco-ise-dataconnect
- name: DeviceAdminAuthorizationRuleListResponseEntity
  property_count: 2
  slug: cisco-ise-device-admin-authorization-rule-list-response-entity
- name: DeviceAdminAuthorizationRuleResponseEntity
  property_count: 2
  slug: cisco-ise-device-admin-authorization-rule-response-entity
- name: DeviceTypeEntry
  property_count: 2
  slug: cisco-ise-device-type-entry
- name: DictionaryAttributeListResponseEntity
  property_count: 2
  slug: cisco-ise-dictionary-attribute-list-response-entity
- name: downloadable
  property_count: 1
  slug: cisco-ise-downloadable
- name: downloadableaclListResponse
  property_count: 1
  slug: cisco-ise-downloadableacl-list-response
- name: downloadableaclResponse
  property_count: 1
  slug: cisco-ise-downloadableacl-response
- name: egressmatrixcellListResponse
  property_count: 1
  slug: cisco-ise-egressmatrixcell-list-response
- name: egressmatrixcellResponse
  property_count: 1
  slug: cisco-ise-egressmatrixcell-response
- name: endpointListResponse
  property_count: 1
  slug: cisco-ise-endpoint-list-response
- name: endpointResponse
  property_count: 1
  slug: cisco-ise-endpoint-response
- name: endpointcert
  property_count: 1
  slug: cisco-ise-endpointcert
- name: Error
  property_count: 2
  slug: cisco-ise-error
- name: ERSADResourceReservation_2
  property_count: 2
  slug: cisco-ise-ersadresource-reservation-2
- name: ExportMapper
  property_count: 6
  slug: cisco-ise-export-mapper
- name: ExternalConnectionSummaryResponse
  property_count: 2
  slug: cisco-ise-external-connection-summary-response
- name: ExternalGroupResponse
  property_count: 4
  slug: cisco-ise-external-group-response
- name: ExternalUserResponse
  property_count: 4
  slug: cisco-ise-external-user-response
- name: externalradiusserverListResponse
  property_count: 1
  slug: cisco-ise-externalradiusserver-list-response
- name: FetchEpgRequest
  property_count: 8
  slug: cisco-ise-fetch-epg-request
- name: FileStatus
  property_count: 2
  slug: cisco-ise-file-status
- name: GenerateSelfsignedCertRequest
  property_count: 32
  slug: cisco-ise-generate-selfsigned-cert-request
- name: getall
  property_count: 1
  slug: cisco-ise-getall
- name: getbyname
  property_count: 1
  slug: cisco-ise-getbyname
- name: IdResponseEntity
  property_count: 1
  slug: cisco-ise-id-response-entity
- name: identity.endpoint
  property_count: 1
  slug: cisco-ise-identity-endpoint
- name: IdentityStore
  property_count: 2
  slug: cisco-ise-identity-store
- name: identitystores.adresourcereservation
  property_count: 1
  slug: cisco-ise-identitystores-adresourcereservation
- name: IdentitysyncGetAllResponse
  property_count: 2
  slug: cisco-ise-identitysync-get-all-response
- name: IdentitysyncGetResponse
  property_count: 2
  slug: cisco-ise-identitysync-get-response
- name: IdentitysyncInfo
  property_count: 1
  slug: cisco-ise-identitysync-info
- name: LibraryConditionListResponseEntity
  property_count: 2
  slug: cisco-ise-library-condition-list-response-entity
- name: LibraryConditionResponseEntity
  property_count: 2
  slug: cisco-ise-library-condition-response-entity
- name: MessageResponseEntity
  property_count: 1
  slug: cisco-ise-message-response-entity
- name: MfaFeatureEnable
  property_count: 1
  slug: cisco-ise-mfa-feature-enable
- name: MfaGetAllResponse
  property_count: 2
  slug: cisco-ise-mfa-get-all-response
- name: MfaGetResponse
  property_count: 2
  slug: cisco-ise-mfa-get-response
- name: MfaInfo
  property_count: 1
  slug: cisco-ise-mfa-info
- name: MfaRuleListResponseEntity
  property_count: 2
  slug: cisco-ise-mfa-rule-list-response-entity
- name: MfaRuleResponseEntity
  property_count: 2
  slug: cisco-ise-mfa-rule-response-entity
- name: NetworkConditionListResponseEntity
  property_count: 2
  slug: cisco-ise-network-condition-list-response-entity
- name: NetworkConditionResponseEntity
  property_count: 2
  slug: cisco-ise-network-condition-response-entity
- name: NetworkCondition
  property_count: 5
  slug: cisco-ise-network-condition
- name: network.downloadableacl
  property_count: 1
  slug: cisco-ise-network-downloadableacl
- name: OdbcDetailResponse
  property_count: 2
  slug: cisco-ise-odbc-detail-response
- name: OpenApiAdminGroup
  property_count: 5
  slug: cisco-ise-open-api-admin-group
- name: OpenApiAdminUser
  property_count: 13
  slug: cisco-ise-open-api-admin-user
- name: OpenAPIEndpoint
  property_count: 22
  slug: cisco-ise-open-apiendpoint
- name: OperationResultEntity
  property_count: 1
  slug: cisco-ise-operation-result-entity
- name: OperationResult
  property_count: 1
  slug: cisco-ise-operation-result
- name: patchRequest
  property_count: 1
  slug: cisco-ise-patch-request
- name: policy.allowedprotocols
  property_count: 1
  slug: cisco-ise-policy-allowedprotocols
- name: policy.authorizationprofile
  property_count: 1
  slug: cisco-ise-policy-authorizationprofile
- name: PolicySetListResponseEntity
  property_count: 2
  slug: cisco-ise-policy-set-list-response-entity
- name: PolicySetResponseEntity
  property_count: 2
  slug: cisco-ise-policy-set-response-entity
- name: PolicySet
  property_count: 11
  slug: cisco-ise-policy-set
- name: portal.byodportal
  property_count: 1
  slug: cisco-ise-portal-byodportal
- name: profile_name
  property_count: 1
  slug: cisco-ise-profile-name
- name: profile
  property_count: 1
  slug: cisco-ise-profile
- name: ReadinessResponse
  property_count: 8
  slug: cisco-ise-readiness-response
- name: ReportDefinitionWithSections
  property_count: 2
  slug: cisco-ise-report-definition-with-sections
- name: ResetExternalGroupNames
  property_count: 1
  slug: cisco-ise-reset-external-group-names
- name: Resource
  property_count: 8
  slug: cisco-ise-resource
- name: Result
  property_count: 1
  slug: cisco-ise-result
- name: RuleAuthorizationDeviceAdmin
  property_count: 4
  slug: cisco-ise-rule-authorization-device-admin
- name: RuleMfa
  property_count: 5
  slug: cisco-ise-rule-mfa
- name: ScheduleConfigBackupRequest
  property_count: 11
  slug: cisco-ise-schedule-config-backup-request
- name: search
  property_count: 1
  slug: cisco-ise-search
- name: SelectedEpgApplicationProfileResponse
  property_count: 2
  slug: cisco-ise-selected-epg-application-profile-response
- name: SelectedEpgFilterRequest
  property_count: 7
  slug: cisco-ise-selected-epg-filter-request
- name: SelectedEpgTenantResponse
  property_count: 2
  slug: cisco-ise-selected-epg-tenant-response
- name: SelectedEpgVirtualNetworkResponse
  property_count: 2
  slug: cisco-ise-selected-epg-virtual-network-response
- name: ServiceName
  property_count: 4
  slug: cisco-ise-service-name
- name: SingleAdminGroup
  property_count: 6
  slug: cisco-ise-single-admin-group
- name: StopReplicationStatus
  property_count: 2
  slug: cisco-ise-stop-replication-status
- name: StopReplicationUpdateStatus
  property_count: 1
  slug: cisco-ise-stop-replication-update-status
- name: SuccessResponse
  property_count: 2
  slug: cisco-ise-success-response
- name: SyncUpdate
  property_count: 2
  slug: cisco-ise-sync-update
- name: SystemCert
  property_count: 21
  slug: cisco-ise-system-cert
- name: TaskResponse
  property_count: 1
  slug: cisco-ise-task-response
- name: threat
  property_count: 1
  slug: cisco-ise-threat
- name: TimeAndDateConditionListResponseEntity
  property_count: 2
  slug: cisco-ise-time-and-date-condition-list-response-entity
- name: TimeAndDateConditionResponseEntity
  property_count: 2
  slug: cisco-ise-time-and-date-condition-response-entity
- name: TimeAndDateCondition
  property_count: 12
  slug: cisco-ise-time-and-date-condition
- name: TrustCert
  property_count: 11
  slug: cisco-ise-trust-cert
- name: trustsec.ctsenvdata
  property_count: 1
  slug: cisco-ise-trustsec-ctsenvdata
- name: trustsec.ctsmatrix
  property_count: 1
  slug: cisco-ise-trustsec-ctsmatrix
- name: trustsec.egressmatrixcell
  property_count: 1
  slug: cisco-ise-trustsec-egressmatrixcell
- name: Update
  property_count: 1
  slug: cisco-ise-update
- name: UpdateSystemCertRequest
  property_count: 16
  slug: cisco-ise-update-system-cert-request
- name: UpdateTrustCertRequest
  property_count: 23
  slug: cisco-ise-update-trust-cert-request
- name: UpdatedFieldsResponse
  property_count: 1
  slug: cisco-ise-updated-fields-response
- name: VersionInfo
  property_count: 1
  slug: cisco-ise-version-info
jsonld:
- class_count: 120
  name: Cisco Ise Context
  property_count: 178
  slug: cisco-ise-context
layout: provider
modified: '2026-08-19'
name: Cisco Identity Services Engine
nav: Providers
network: true
overview: 'Cisco Identity Services Engine publishes 104 API contracts, indexed on the [APIs.io](https://apis.io/) network as 198 APIs, including Acct Status API, Acct Status TT API, ACI Connection API, and 195 more. Tagged areas include Identity, Network Access, Zero Trust, Security, and Policy.


  The Cisco Identity Services Engine catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cisco Identity Services Engine''s developer surface includes developer portal, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 75 more developer resources.'
plans:
- name: Cisco Identity Services Engine Plans Pricing
  plan_count: 0
  slug: cisco-ise-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Cisco Identity Services Engine Rate Limits
  slug: cisco-ise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Cisco Identity Services Engine API Rules
  rule_count: 51
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 15
  slug: cisco-ise-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 20.6
      score: 40.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.22
  coverage:
    artifact_dirs: 47
    catalog_earned: 63.5
    catalog_earned_first_party: 8.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 63.5
    developer_ergonomics: 71.5
    discoverability: 89.3
    operational_transparency: 66.7
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 26
      marker_coverage: 99.5
      total: 198
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 40.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-ise/cisco-ise-2026-09-02T145046.png
security:
- kind: authentication
  name: Cisco Identity Services Engine Authentication
  slug: cisco-ise-authentication
  summary_line: http · 4 schemes
- kind: domain-security
  name: Cisco Identity Services Engine Domain Security
  slug: cisco-ise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Identity Services Engine Vulnerability Disclosure
  slug: cisco-ise-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cisco Identity Services Engine Trust Center
  slug: cisco-ise-trust-center
  summary_line: FIPS 140-2, FIPS 140-3
skill_count: 5
skills:
- name: Wire Cisco ISE alarms to a webhook
  slug: cisco-ise-alarms-and-webhooks
  url: https://artifacts.apis.io/cisco-ise/skills/cisco-ise-alarms-and-webhooks.md
- name: Manage Cisco ISE system certificates
  slug: cisco-ise-certificate-lifecycle
  url: https://artifacts.apis.io/cisco-ise/skills/cisco-ise-certificate-lifecycle.md
- name: Take and verify a Cisco ISE configuration backup
  slug: cisco-ise-config-backup
  url: https://artifacts.apis.io/cisco-ise/skills/cisco-ise-config-backup.md
- name: Inventory and classify endpoints in Cisco ISE
  slug: cisco-ise-endpoint-inventory
  url: https://artifacts.apis.io/cisco-ise/skills/cisco-ise-endpoint-inventory.md
- name: Review Cisco ISE TrustSec segmentation
  slug: cisco-ise-trustsec-review
  url: https://artifacts.apis.io/cisco-ise/skills/cisco-ise-trustsec-review.md
slug: cisco-ise
tags:
- Identity
- Network Access
- Zero Trust
- Security
- Policy
- Enterprise
- 802.1X
- RADIUS
- TACACS+
- Trust Sec
- Guest Access
- BYOD
- Endpoint Profiling
- Posture
- Network Segmentation
- NAC
website: https://www.cisco.com/site/us/en/products/security/identity-services-engine/index.html
---
