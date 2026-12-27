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
  - rate-limits
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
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
    pagination_ratio: partial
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
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 524
  human_in_the_loop: 15
  name: Mist Agentic Access
  operation_count: 1050
  slug: mist-agentic-access
  summary_line: 1050 operations · 524 acting · 15 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: 'Admin API calls can be used to create, manage or authenticate Mist administrators. To register administrators into an existing MSP account or Organization, please check: * [Invite Msp Admin](/#operati'
  name: Mist Admins API
  phrasing_intents:
  - id: verifyAdminInvite
    intent: Accept an admin invite
    question: How do I accept an administrator invite I was emailed?
  - id: registerNewAdmin
    intent: Register a new admin and organization
    question: How do I register as an administrator and create an organization?
  - id: getAdminRegistrationInfo
    intent: Get CAPTCHA settings for admin registration
    question: Which CAPTCHA provider do I need to render before registering a new admin?
  - id: verifyRegistration
    intent: Verify a new admin registration
    question: How do I verify my new administrator registration after receiving the email?
  phrasing_ops: 4
  slug: mist-admins-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Login Endpoints when using Login/Password authentication, with or without 2FA. If the Login/Password authentication is successful, Mist will add a `csrftoken` cookie that must be added into the later '
  name: Mist Admins Login API
  phrasing_intents:
  - id: login
    intent: Log in as an administrator
    question: How do I authenticate as an admin to get a session cookie?
  - id: twoFactor
    intent: Complete the two-factor step of admin login
    question: What do I send after the first admin login step to finish two-factor?
  phrasing_ops: 2
  slug: mist-admins-login-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A Mist account can be linked to OAuth2 providers: 1. First, login with your Mist account 2. Obtain the Authorization URL for Linking with [Get Oauth 2 Authorization Url for Login](/#operations/getOaut'
  name: Mist Admins Login - OAuth2 API
  phrasing_intents:
  - id: unlinkOauth2Provider
    intent: Unlink an OAuth provider from my admin account
    question: How do I stop using a social provider to log in?
  - id: getOauth2AuthorizationUrlForLogin
    intent: Get the OAuth login URL for a provider
    question: How do I start an OAuth login for a social provider?
  - id: loginOauth2
    intent: Complete an OAuth login with a code
    question: How do I exchange an OAuth authorization code for a Mist admin session?
  phrasing_ops: 3
  slug: mist-admins-login-oauth2-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Logout Endpoints when using Login/Password authentication, with or without 2FA.
  name: Mist Admins Logout API
  phrasing_intents:
  - id: logout
    intent: End my admin session
    question: How do I sign out of the admin console so my session cookies are invalidated?
  phrasing_ops: 1
  slug: mist-admins-logout-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Admin Lookup API Call is mainly used by Web UIs to know if a user must be redirected to an SSO URL for login.
  name: Mist Admins Lookup API
  phrasing_intents:
  - id: lookup
    intent: Look up an admin's login method
    question: Does this admin sign in with a local password or SSO?
  phrasing_ops: 1
  slug: mist-admins-lookup-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Endpoints used to trigger a password recovery and validate the token sent by email.
  name: Mist Admins Recover Password API
  phrasing_intents:
  - id: recoverPassword
    intent: Start admin password recovery
    question: How do I reset an administrator's password when they've forgotten it?
  - id: verifyRecoverPassword
    intent: Verify an admin password recovery token
    question: How do I confirm a password recovery link from the email?
  phrasing_ops: 2
  slug: mist-admins-recover-password-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: API Calls to retrieve constant values that can be used in different parts of the configuration
  name: Mist Constants Definitions API
  phrasing_intents:
  - id: listApChannels
    intent: List supported AP radio channels for a country
    question: Which 2.4 and 5 GHz radio channels are allowed for a country?
  - id: listApLEslVersions
    intent: List ESL firmware versions per AP model
    question: Which electronic shelf label firmware versions are available for my AP model?
  - id: listApLedDefinition
    intent: List AP LED status definitions
    question: What do the LED colors and error codes mean on my access point?
  - id: listAppCategoryDefinitions
    intent: List application categories for policy matching
    question: What application categories are used for traffic classification and policy matching?
  - id: listAppSubCategoryDefinitions
    intent: List application subcategories for policy matching
    question: What application subcategories exist for traffic classification?
  - id: listApplications
    intent: List applications recognized by Mist for analytics
    question: Which applications does Mist recognize for traffic classification and analytics?
  - id: listCountryCodes
    intent: List supported country codes
    question: Which country codes can I use for Mist configuration?
  - id: listFingerprintTypes
    intent: List client fingerprint attribute values
    question: What client fingerprint attributes can I use in NAC rules?
  phrasing_ops: 16
  slug: mist-constants-definitions-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: API Calls to retrieve the definitions of the Mist events. These definitions are providing example of the Webhook payloads
  name: Mist Constants Events API
  phrasing_intents:
  - id: listAlarmDefinitions
    intent: List alarm type definitions
    question: What alarm types and example payloads does alarm search use?
  - id: listClientEventsDefinitions
    intent: List client event definitions
    question: Which client event keys and metadata are used in client event search?
  - id: listDeviceEventsDefinitions
    intent: List device event definitions
    question: Which device event keys and metadata are used in device event search?
  - id: listMxEdgeEventsDefinitions
    intent: List Mist Edge event definitions
    question: Which Mist Edge event keys and metadata are used in Edge event search?
  - id: listNacEventsDefinitions
    intent: List NAC client event definitions
    question: What client events can I search or count for in NAC?
  - id: listOtherDeviceEventsDefinitions
    intent: List third-party device event definitions
    question: Which events from third-party devices does Mist monitor?
  - id: listSystemEventsDefinitions
    intent: List system event definitions
    question: Which system event keys and metadata are used in system event search?
  phrasing_ops: 7
  slug: mist-constants-events-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: API Calls to retrieve the list of Hardware Models and their features
  name: Mist Constants Models API
  phrasing_intents:
  - id: getGatewayDefaultConfig
    intent: Generate a default gateway config for a model
    question: What default gateway settings does a Mist model need?
  - id: listDeviceModels
    intent: List supported AP, switch and gateway models
    question: Which access point, switch and gateway models does Mist support?
  - id: listMxEdgeModels
    intent: List Mist Edge models
    question: Which Mist Edge models are supported?
  - id: listSupportedOtherDeviceModels
    intent: List supported third-party device models
    question: Which third-party devices are supported?
  phrasing_ops: 4
  slug: mist-constants-models-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: In a typical enterprise, a separate group of people, Installers, are responsible for install new devices. May it be a new installation (e.g. new stores), a replacement installation (e.g. replacing Cis
  name: Mist Installer API
  phrasing_intents:
  - id: listInstallerAlarmTemplates
    intent: List alarm templates for installer workflows
    question: Which alarm templates can installers use when provisioning devices?
  - id: listInstallerDeviceProfiles
    intent: List device profiles installers can use
    question: What device profiles are available for provisioning recently claimed devices?
  - id: listInstallerListOfRecentlyClaimedDevices
    intent: List recently claimed devices
    question: Which recently claimed devices can installers see?
  - id: claimInstallerDevices
    intent: Claim devices into the organization inventory
    question: How do installers claim devices into the organization inventory by activation code?
  - id: unassignInstallerRecentlyClaimedDevice
    intent: Unassign a claimed device from its site
    question: How do I unassign a recently claimed device so it can be provisioned again?
  - id: provisionInstallerDevices
    intent: Provision or replace an installer-managed device
    question: How do I provision a recently claimed device onto a site?
  - id: startInstallerLocateDevice
    intent: Blink a device's LED to locate it
    question: How do I blink a device's LED so installers can find it?
  - id: stopInstallerLocateDevice
    intent: Stop blinking a device's LED
    question: How do I stop a device's LED from blinking?
  phrasing_ops: 23
  slug: mist-installer-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An MSP Admin refers to a user who has access to the Juniper Mist managed service provider (MSP) portal and is responsible for managing and administering the network operations of multiple customer org
  name: Mist MSPs Admins API
  phrasing_intents:
  - id: listMspAdmins
    intent: List administrators in an MSP hierarchy
    question: Which MSP administrators have privileges across my organization and sites?
  - id: revokeMspAdmin
    intent: Remove an admin's MSP privileges
    question: How do I strip an MSP administrator of all their privileges but keep the account?
  - id: getMspAdmin
    intent: Get one MSP administrator's privileges
    question: What privileges does a specific MSP administrator hold?
  - id: updateMspAdmin
    intent: Update an existing MSP administrator
    question: How do I change an existing MSP admin's email or privileges?
  - id: inviteMspAdmin
    intent: Invite an administrator to the MSP
    question: How do I invite a new administrator to my MSP?
  - id: uninviteMspAdmin
    intent: Cancel a pending admin invitation
    question: How do I cancel an admin invitation before the invitee accepts it?
  - id: updateMspAdminInvite
    intent: Change a pending admin invitation
    question: Can I change the email or privileges on an admin invite that hasn't been accepted?
  phrasing_ops: 7
  slug: mist-msps-admins-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: MSP (Managed Service Provider) contains multiple Organizations.
  name: Mist MSPs API
  phrasing_intents:
  - id: createMsp
    intent: Create an MSP account
    question: How do I create a managed service provider account?
  - id: deleteMsp
    intent: Delete an MSP account
    question: How do I delete an MSP account and its organization groups?
  - id: getMspDetails
    intent: Get an MSP account's details
    question: What tier and support access setting does an MSP account have?
  - id: updateMsp
    intent: Update an MSP account
    question: How do I change an MSP's display name or support access setting?
  - id: searchMspOrgGroup
    intent: Search an MSP's organizations
    question: Which organizations belong to an MSP?
  phrasing_ops: 5
  slug: mist-msps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to locate a device across all the Organizations attached to the MSP account.
  name: Mist MSPs Inventory API
  phrasing_intents:
  - id: getMspInventoryByMac
    intent: Look up a device by MAC address in an MSP's inventory
    question: Which organization and site owns a given device MAC address?
  phrasing_ops: 1
  slug: mist-msps-inventory-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Licenses are a type of service or access that customers can purchase for various features or services offered by a company. Subscriptions can have different statuses, such as active, expired, exceeded
  name: Mist MSPs Licenses API
  phrasing_intents:
  - id: claimMspLicense
    intent: Claim an MSP license order
    question: How do I activate a license order for my MSP with its activation code?
  - id: listMspLicenses
    intent: List an MSP's license entitlement and usage
    question: What license entitlement and usage summary does my MSP have?
  - id: moveOrDeleteMspLicenseToAnotherOrg
    intent: Amend, delete or annotate an MSP license
    question: How do I move license quantity from one organization to another?
  - id: listMspOrgLicenses
    intent: Get license stats per organization for an MSP
    question: How many licenses are used by each organization my MSP manages?
  phrasing_ops: 4
  slug: mist-msps-licenses-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Manage the Mist portal logo at the MSP level. This logo will be displayed instead of the Juniper Mist Logo for all the Organizations attached to this MSP account.
  name: Mist MSPs Logo API
  phrasing_intents:
  - id: deleteMspLogo
    intent: Remove an MSP's public logo
    question: How do I clear the logo from an advanced-tier MSP account?
  - id: postMspLogo
    intent: Upload or update an MSP's public logo
    question: How do I set the public logo URL for an advanced-tier MSP account?
  phrasing_ops: 2
  slug: mist-msps-logo-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Audit Logs are records of activities initiated by users, providing a history of actions such as accessing, creating, updating, or deleting resources or components at the MSP level. These logs allow su
  name: Mist MSPs Logs API
  phrasing_intents:
  - id: listMspAuditLogs
    intent: List an MSP's audit log entries
    question: Who changed configuration settings in my MSP?
  - id: countMspAuditLogs
    intent: Count an MSP's audit log entries
    question: How many audit log entries exist for each administrator in my MSP?
  phrasing_ops: 2
  slug: mist-msps-logs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Marvis is an AI-driven, interactive virtual network assistant that streamlines network operations, simplifies troubleshooting, and provides an enhanced user experience. It offers real-time network vis
  name: Mist MSPs Marvis API
  phrasing_intents:
  - id: countMspsMarvisActions
    intent: Count Marvis actions for an MSP
    question: How many Marvis actions has my MSP generated?
  phrasing_ops: 1
  slug: mist-msps-marvis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Org Groups a way to group Organizations together based on certain criteria. They can be used for easier management and organization of multiple organizations within the MSP portal.
  name: Mist MSPs Org Groups API
  phrasing_intents:
  - id: listMspOrgGroups
    intent: List an MSP's organization groups
    question: Which organization groups are defined under my MSP?
  - id: createMspOrgGroup
    intent: Create an MSP organization group
    question: How do I group several organizations under my MSP?
  - id: deleteMspOrgGroup
    intent: Delete an MSP organization group
    question: How do I remove an organization group without deleting its member organizations?
  - id: getMspOrgGroup
    intent: Get an MSP organization group
    question: What organizations are in a particular group?
  - id: updateMspOrgGroup
    intent: Update an MSP organization group
    question: How do I rename an organization group?
  phrasing_ops: 5
  slug: mist-msps-org-groups-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An organization usually represents a customer - which has inventories, licenses. An Organization can contain multiple sites. A site usually represents a deployment at the same location (a campus, an o
  name: Mist MSPs Orgs API
  phrasing_intents:
  - id: listMspOrgs
    intent: List organizations managed by an MSP
    question: Which organizations does this managed service provider account manage?
  - id: createMspOrg
    intent: Create an organization under an MSP
    question: How do I create a new organization under my MSP account?
  - id: manageMspOrgs
    intent: Assign or unassign organizations to an MSP
    question: How do I assign existing organizations to my MSP account?
  - id: searchMspOrgs
    intent: Search organizations under an MSP
    question: Which organizations under my MSP are on trial?
  - id: deleteMspOrg
    intent: Delete an organization managed by an MSP
    question: How do I delete an organization from my MSP account?
  - id: getMspOrg
    intent: Get one organization managed by an MSP
    question: What are the support access and session settings of one MSP-managed organization?
  - id: updateMspOrg
    intent: Update an organization managed by an MSP
    question: How do I change the session expiry of an organization I manage?
  - id: listMspOrgStats
    intent: List organization statistics for an MSP
    question: How many devices and sites does each organization managed by my MSP have?
  phrasing_ops: 8
  slug: mist-msps-orgs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SLEs, or Service-Level Expectations, are metrics used to monitor and report on the user experience of a Wireless, Wired or Wan network. They are generated through data science and machine learning alg
  name: Mist MSPs SLEs API
  phrasing_intents:
  - id: getMspSle
    intent: Get MSP-level SLE insight metrics
    question: What is the average SLE for an MSP over a time range?
  phrasing_ops: 1
  slug: mist-msps-sles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: MSP SSO, or Single Sign-On, is a method of authentication that allows users to securely log in to multiple applications and websites with a single set of login credentials. It involves integrating the
  name: Mist MSPs SSO API
  phrasing_intents:
  - id: listMspSsos
    intent: List an MSP's SSO identity provider configs
    question: Which SSO identity providers are configured for my MSP?
  - id: createMspSso
    intent: Create an MSP SSO identity provider config
    question: How do I set up SSO for my MSP admins with a SAML IdP?
  - id: deleteMspSso
    intent: Delete an MSP SSO config
    question: How do I remove an SSO config so it stops working for admins?
  - id: getMspSso
    intent: Get an MSP SSO config
    question: What IdP settings does one of my SSO configs use?
  - id: updateMspSso
    intent: Update an MSP SSO config
    question: How do I change the IdP URLs or certificate on an existing SSO config?
  - id: deleteMspSsoAdmins
    intent: Remove SSO-linked admins from an MSP SSO config
    question: How do I unlink specific admin accounts from an SSO profile?
  - id: listMspSsoLatestFailures
    intent: List recent SSO login failures
    question: Why are users failing to log in to my MSP through SSO?
  - id: getMspSamlMetadata
    intent: Get an MSP SSO config's SAML metadata as JSON
    question: Where do I get the SAML service provider metadata for an MSP SSO config?
  phrasing_ops: 9
  slug: mist-msps-sso-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: MSP SSO roles refer to the different functions assigned to users within a Single Sign-On (SSO) system. These roles determine the tasks and actions that users can perform within the SSO system. There a
  name: Mist MSPs SSO Roles API
  phrasing_intents:
  - id: listMspSsoRoles
    intent: List SSO roles for an MSP
    question: Which SSO roles map identity-provider roles to MSP privileges for my MSP?
  - id: createMspSsoRole
    intent: Create an MSP SSO role
    question: How do I map an identity-provider role to MSP privileges for my MSP?
  - id: deleteMspSsoRole
    intent: Delete an MSP SSO role
    question: How do I stop an SSO role from granting MSP privileges?
  - id: updateMspSsoRole
    intent: Update an MSP SSO role
    question: Can I change the privileges granted by an existing SSO role?
  phrasing_ops: 4
  slug: mist-msps-sso-roles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Support tickets are a means for users to seek assistance and resolve issues they encounter with a product or service. They allow users to communicate their problems or questions to the Juniper Mist su
  name: Mist MSPs Tickets API
  phrasing_intents:
  - id: listMspTickets
    intent: List an MSP's support tickets
    question: Which support tickets have been opened for my MSP in the last week?
  - id: countMspTickets
    intent: Count an MSP's support tickets by field
    question: How many tickets does my MSP have by status?
  phrasing_ops: 2
  slug: mist-msps-tickets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'An org admin, or organization administrator, is a user with administrative privileges within a specific organization. They have the authority to manage and oversee the operations and settings of that '
  name: Mist Orgs Admins API
  phrasing_intents:
  - id: listOrgAdmins
    intent: List administrators in an organization
    question: Which users have admin privileges across my organization, site and site group scopes?
  - id: revokeOrgAdmin
    intent: Revoke an admin's privileges
    question: How do I remove all privileges from an admin without deleting their account?
  - id: updateOrgAdmin
    intent: Update an existing admin's privileges
    question: How do I change the privileges of an admin account I already set up?
  - id: inviteOrgAdmin
    intent: Invite a new admin to an organization
    question: How do I invite a new administrator to my organization?
  - id: uninviteOrgAdmin
    intent: Cancel a pending admin invite
    question: How do I cancel an admin invite that hasn't been accepted?
  - id: updateOrgAdminInvite
    intent: Update a pending admin invite
    question: Can I change the email or privileges on an admin invite that hasn't been accepted yet?
  phrasing_ops: 6
  slug: mist-orgs-admins-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The "Advanced Anti-Malware" feature in Sky ATP is a comprehensive security solution that leverages multiple techniques to detect and prevent malware attacks. Here are the key components of this featur
  name: Mist Orgs Advanced Anti Malware Profiles API
  phrasing_intents:
  - id: listOrgAAMWProfiles
    intent: List organization anti-malware profiles
    question: Which Advanced Anti Malware profiles exist for my organization?
  - id: createOrgAAMWProfile
    intent: Create an organization anti-malware profile
    question: How do I block files with a Sky ATP verdict below a threshold for my whole organization?
  - id: deleteOrgAAMWProfile
    intent: Delete an organization anti-malware profile
    question: How do I remove an Advanced Anti Malware profile from my organization?
  - id: getOrgAAMWProfile
    intent: Get an organization anti-malware profile
    question: What verdict threshold and actions does one org-level anti-malware profile use?
  - id: updateOrgAAMWProfile
    intent: Update an organization anti-malware profile
    question: Can I raise the verdict threshold on an existing org anti-malware profile?
  phrasing_ops: 5
  slug: mist-orgs-advanced-anti-malware-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Alarm Template is a set of Alarm Rules that could be applied to one or more sites (while each site can only pick one Alarm Template), or to the whole org. Once created, the Alarm template must be a
  name: Mist Orgs Alarm Templates API
  phrasing_intents:
  - id: listOrgAlarmTemplates
    intent: List organization alarm templates
    question: Which alarm templates are defined for my organization?
  - id: createOrgAlarmTemplate
    intent: Create an organization alarm template
    question: How do I define default delivery settings and per-alarm overrides for my organization?
  - id: unsuppressOrgSuppressedAlarms
    intent: Remove alarm suppression entries
    question: How do I lift all alarm suppression for my organization?
  - id: listOrgSuppressedAlarms
    intent: List alarm suppression entries
    question: Which alarms are currently suppressed across my organization?
  - id: suppressOrgAlarm
    intent: Suppress alarms for the organization
    question: How do I silence alarms during planned maintenance?
  - id: deleteOrgAlarmTemplate
    intent: Delete an organization alarm template
    question: How do I remove an alarm template I no longer use?
  - id: getOrgAlarmTemplate
    intent: Get one organization alarm template
    question: What delivery settings and per-alarm rules does a specific template have?
  - id: updateOrgAlarmTemplate
    intent: Update an organization alarm template
    question: How do I change the default delivery settings of an existing alarm template?
  phrasing_ops: 8
  slug: mist-orgs-alarm-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Alarms are triggered based on certain events. Alarms could be configured using an Alarm Template.
  name: Mist Orgs Alarms API
  phrasing_intents:
  - id: ackOrgMultipleAlarms
    intent: Acknowledge several alarms in an organization
    question: How do I acknowledge a batch of alarms across my organization?
  - id: ackOrgAllAlarms
    intent: Acknowledge every alarm in an organization
    question: How do I acknowledge all alarms across my organization in one call?
  - id: countOrgAlarms
    intent: Count alarms across an organization
    question: How many alarms does my organization have?
  - id: searchOrgAlarms
    intent: Search alarms across an organization
    question: Which alarms are firing across my organization right now?
  - id: unackOrgMultipleAlarms
    intent: Remove acknowledgement from several alarms
    question: How do I unacknowledge a batch of alarms in my organization?
  - id: unackOrgAllAlarms
    intent: Remove acknowledgement from all alarms
    question: How do I clear the acknowledgement on every alarm in my organization?
  - id: ackOrgAlarm
    intent: Acknowledge an organization alarm
    question: What's the way to acknowledge an alarm for my organization?
  - id: unsubscribeOrgAlarmsReports
    intent: Unsubscribe from organization alarm reports
    question: How do I stop receiving organization alarm reports?
  phrasing_ops: 9
  slug: mist-orgs-alarms-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Antivirus profiles are used to define the content to scan for any malware and the action to be taken when malware is detected. These profiles can be assigned to Content Security policies to scan Web, '
  name: Mist Orgs Antivirus Profiles API
  phrasing_intents:
  - id: listOrgAntivirusProfiles
    intent: List an organization's antivirus profiles
    question: Which antivirus scanning profiles are configured for my organization?
  - id: createOrgAntivirusProfile
    intent: Create an organization antivirus profile
    question: How do I set up antivirus scanning for my organization?
  - id: deleteOrgAntivirusProfile
    intent: Delete an organization antivirus profile
    question: How do I remove an antivirus profile from my organization?
  - id: getOrgAntivirusProfile
    intent: Get one organization antivirus profile
    question: What protocols and file size limits does a specific antivirus profile use?
  - id: updateOrgAntivirusProfile
    intent: Update an organization antivirus profile
    question: Can I change the protocols an antivirus profile monitors?
  phrasing_ops: 5
  slug: mist-orgs-antivirus-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: AP Templates are defining Wi-Fi and AP settings that can be assigned to Access Points based on different types of rules. AP Templates must be assigned to one or multiple sites to be used.
  name: Mist Orgs AP Templates API
  phrasing_intents:
  - id: listOrgAptemplates
    intent: List organization AP templates
    question: Which organization-wide AP templates define Wi-Fi and mesh settings for my sites?
  - id: createOrgAptemplate
    intent: Create an organization AP template
    question: How do I create an organization-wide template that sets Wi-Fi and port settings for all sites?
  - id: deleteOrgAptemplate
    intent: Delete an organization AP template
    question: How do I delete an organization-wide AP template?
  - id: getOrgAptemplate
    intent: Get an organization AP template
    question: What AP matching rules and Wi-Fi settings does a specific organization template have?
  - id: updateOrgAptemplate
    intent: Update an organization AP template
    question: How do I change the Wi-Fi settings on an existing organization AP template?
  phrasing_ops: 5
  slug: mist-orgs-ap-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An organization usually represents a customer - which has inventories, licenses. An Organization can contain multiple sites. A site usually represents a deployment at the same location (a campus, an o
  name: Mist Orgs API
  phrasing_intents:
  - id: createOrg
    intent: Create an organization
    question: How do I create a new Mist organization with its own admin session lifetime?
  - id: deleteOrg
    intent: Delete an organization
    question: How do I delete an organization and its organization-level resources?
  - id: getOrg
    intent: Get an organization's details
    question: Which MSP owns a given organization?
  - id: updateOrg
    intent: Update an organization's settings
    question: How do I change the default alarm template for an organization?
  - id: cloneOrg
    intent: Clone an organization
    question: How do I duplicate an organization's settings and templates?
  phrasing_ops: 5
  slug: mist-orgs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Org API token is a unique identifier used by an application to authenticate and access a service's API. These tokens are used to authenticate requests made to the API server and ensure secure access t
  name: Mist Orgs API Tokens API
  phrasing_intents:
  - id: listOrgApiTokens
    intent: List an organization's API tokens
    question: Which API tokens exist in my organization?
  - id: createOrgApiToken
    intent: Create an organization API token
    question: How do I generate a new API token for my organization?
  - id: deleteOrgApiToken
    intent: Delete an organization API token
    question: How do I revoke an organization API token?
  - id: getOrgApiToken
    intent: Get an organization API token
    question: What privileges does a specific org API token have?
  - id: updateOrgApiToken
    intent: Update an organization API token
    question: Can I rename an existing organization API token?
  phrasing_ops: 5
  slug: mist-orgs-api-tokens-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Asset Filter is a feature that allows users to define specific criteria or conditions to filter and display only certain assets based on their attributes or properties. This requires the Asset Visi
  name: Mist Orgs Asset Filters API
  phrasing_intents:
  - id: listOrgAssetFilters
    intent: List BLE asset filters
    question: Which BLE asset filters are set up for my organization?
  - id: createOrgAssetFilter
    intent: Create a BLE asset filter
    question: How do I filter BLE assets by MAC address or RSSI?
  - id: deleteOrgAssetFilter
    intent: Delete a BLE asset filter
    question: How do I remove a BLE asset filter?
  - id: getOrgAssetFilter
    intent: Get a BLE asset filter
    question: What criteria does a specific BLE asset filter use?
  - id: updateOrgAssetFilter
    intent: Update a BLE asset filter
    question: How do I change the RSSI threshold on an existing BLE asset filter?
  phrasing_ops: 5
  slug: mist-orgs-asset-filters-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Asset refers to any equipment or item that is being tracked and monitored using Bluetooth Low Energy (BLE) beacon tags. This requires the Asset Visibility subscription.
  name: Mist Orgs Assets API
  phrasing_intents:
  - id: listOrgAssets
    intent: List BLE assets in an organization
    question: Which BLE assets are registered in my Mist organization?
  - id: createOrgAsset
    intent: Register a BLE asset
    question: How do I register a Bluetooth beacon as a BLE asset?
  - id: importOrgAssets
    intent: Import BLE assets from a file
    question: Can I bulk import BLE assets from a CSV file?
  - id: deleteOrgAsset
    intent: Delete a BLE asset
    question: How do I remove a BLE asset from my organization?
  - id: getOrgAsset
    intent: Get a BLE asset
    question: What MAC address and metadata does one BLE asset have?
  - id: updateOrgAsset
    intent: Update a BLE asset
    question: How do I rename a BLE asset or change its MAC?
  phrasing_ops: 6
  slug: mist-orgs-assets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to manage Organization Certificates. The certificates can be used bu Access Assurance, during the SSO/SAML Authentication, ...
  name: Mist Orgs Cert API
  phrasing_intents:
  - id: listOrgCertificates
    intent: List an organization's CA certificates
    question: What CA certificate does my organization currently use?
  - id: rotateOrgCertificate
    intent: Replace the CA certificate with the pending one
    question: How do I activate the pending certificate on my organization?
  - id: clearOrgCertificates
    intent: Clear and regenerate an organization's certificates
    question: How do I clear my organization's certificates and start over?
  - id: truncateOrgCrlFile
    intent: Truncate an organization's CRL
    question: How do I shrink the CRL for an organization?
  - id: getOrgSslProxyCert
    intent: Get an organization's SSL proxy certificate
    question: Where do I get the SSL proxy certificate for my organization?
  phrasing_ops: 5
  slug: mist-orgs-cert-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Marvis Invites can be generated for (and belongs to) an Org. They can be generated by an Admin of an Org and can be revoked at anytime. Marvis Clients are devices that have the Marvis Android Client i
  name: Mist Orgs Clients - Marvis API
  phrasing_intents:
  - id: getOrgMarvisClientInsights
    intent: Get time-series metrics for a Marvis Client
    question: How has a specific Marvis Client device performed over a time range?
  - id: countOrgMarvisClientEvents
    intent: Count Marvis Client events by a field
    question: How many Marvis Client events happened on a given Wi-Fi channel?
  - id: searchOrgMarvisClientEvents
    intent: Search Marvis Client events
    question: Which Marvis Client roamed from one BSSID to another?
  - id: deleteOrgMarvisClient
    intent: Delete Marvis Client stats
    question: How do I delete Marvis Client statistics for an organization?
  phrasing_ops: 4
  slug: mist-orgs-clients-marvis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC Clients are devices connected to the network and authenticated by Juniper Mist Access Assurance.
  name: Mist Orgs Clients - NAC API
  phrasing_intents:
  - id: countOrgNacClients
    intent: Count NAC clients in an organization
    question: How many NAC clients does my organization have?
  - id: countOrgNacClientEvents
    intent: Count NAC client events in an organization
    question: How many NAC authentication events happened in my organization?
  - id: searchOrgNacClientEvents
    intent: Search NAC client authentication events
    question: Which clients failed 802.1X authentication in my organization?
  - id: searchOrgNacClients
    intent: Search NAC clients in an organization
    question: Which clients in my organization are not MDM-compliant?
  - id: sendOrgNacClientCoA
    intent: Disconnect or re-authenticate a NAC client
    question: How do I kick a rogue client off the network?
  phrasing_ops: 5
  slug: mist-orgs-clients-nac-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SDK Clients are devices that have installed an application using the Mist Software Development Kit (SDK). These clients can provide specific data and information that is not available without the inst
  name: Mist Orgs Clients - SDK API
  phrasing_intents:
  - id: updateSdkClient
    intent: Rename an SDK client
    question: How do I rename an SDK client in my organization?
  phrasing_ops: 1
  slug: mist-orgs-clients-sdk-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: WAN Clients are devices connected to a Juniper SRX or SSX gateway monitor or managed by Mist
  name: Mist Orgs Clients - Wan API
  phrasing_intents:
  - id: countOrgWanClientEvents
    intent: Count WAN client events by attribute
    question: How many WAN client events happened on my network last week?
  - id: countOrgWanClients
    intent: Count WAN clients by attribute
    question: How many WAN clients does my organization have?
  - id: searchOrgWanClientEvents
    intent: Search WAN client events
    question: What kind of events have my WAN clients been sending?
  - id: searchOrgWanClients
    intent: Search WAN clients
    question: Which WAN clients are connected to my network?
  phrasing_ops: 4
  slug: mist-orgs-clients-wan-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wired Clients are Wired devices connected to a Juniper switch monitored or managed by Mist.
  name: Mist Orgs Clients - Wired API
  phrasing_intents:
  - id: countOrgWiredClients
    intent: Count wired clients by attribute
    question: How many wired clients are connected to my switches right now?
  - id: searchOrgWiredClients
    intent: Search wired clients in an organization
    question: Which wired clients are still unauthenticated?
  phrasing_ops: 2
  slug: mist-orgs-clients-wired-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wireless Clients are Wi-Fi devices connected to a Juniper Mist Access Point.
  name: Mist Orgs Clients - Wireless API
  phrasing_intents:
  - id: countOrgWirelessClients
    intent: Count wireless clients in an organization
    question: How many wireless clients are connected across my organization?
  - id: countOrgWirelessClientEvents
    intent: Count wireless client events in an organization
    question: How many client association and disassociation events happened across my organization?
  - id: searchOrgWirelessClientEvents
    intent: Search wireless client events in an organization
    question: Which client association events happened on a specific AP?
  - id: searchOrgWirelessClients
    intent: Search wireless clients in an organization
    question: Which wireless clients are connected to a particular AP?
  - id: countOrgWirelessClientsSessions
    intent: Count wireless client sessions in an organization
    question: How many wireless client sessions were recorded across my organization?
  - id: searchOrgWirelessClientSessions
    intent: Search wireless client sessions in an organization
    question: Which clients connected to a specific WLAN over a time range?
  phrasing_ops: 6
  slug: mist-orgs-clients-wireless-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: CRLs, or Certificate Revocation Lists, are time-stamped lists that identify digital certificates that have been invalidated before their expiration date. They include information about the reasons for
  name: Mist Orgs CRL API
  phrasing_intents:
  - id: getOrgCrlFile
    intent: Download an organization's certificate revocation list
    question: Where do I get the CRL file for my organization?
  phrasing_ops: 1
  slug: mist-orgs-crl-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'While Templates / RF Templates / Network Templates / Gateway Templates provides powerful ways to control how a Device\''s configuration is derived for a Site. There are cases where you\''d like another '
  name: Mist Orgs Device Profiles API
  phrasing_intents:
  - id: listOrgDeviceProfiles
    intent: List org-level device profiles
    question: Which reusable AP, switch or gateway profiles exist in my organization?
  - id: createOrgDeviceProfile
    intent: Create an org-level device profile
    question: How do I create a reusable profile for my access points?
  - id: deleteOrgDeviceProfile
    intent: Delete an org-level device profile
    question: How do I remove a device profile I no longer need?
  - id: getOrgDeviceProfile
    intent: Get an org-level device profile
    question: What configuration is stored in a particular device profile?
  - id: updateOrgDeviceProfile
    intent: Update an org-level device profile
    question: How do I change the settings in an existing device profile?
  - id: assignOrgDeviceProfile
    intent: Assign a device profile to devices
    question: How do I push a profile to a set of access points by MAC address?
  - id: unassignOrgDeviceProfile
    intent: Unassign a device profile from devices
    question: How do I stop a profile from being applied to certain devices?
  phrasing_ops: 7
  slug: mist-orgs-device-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to AOS (Aruba Operating System) devices
  name: Mist Orgs Devices - AOS API
  phrasing_intents:
  - id: getOrgAosRegisterCmd
    intent: Generate a TPM registration challenge for AOS devices
    question: How do I register a brownfield AOS device with TPM attestation?
  phrasing_ops: 1
  slug: mist-orgs-devices-aos-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Devices are any Network device managed or monitored by Juniper Mist. It can be * Wireless Access Points * Juniper Switch (EX, QFX) * Juniper WAN Gateway (SRX, SSR) * Mist Edges * Other or 3rd party de
  name: Mist Orgs Devices API
  phrasing_intents:
  - id: listOrgDevices
    intent: List all devices in an organization
    question: Which access points, switches and gateways does Mist manage or monitor in my organization?
  - id: countOrgDevices
    intent: Count devices in an organization
    question: How many devices does my organization have?
  - id: countOrgDeviceEvents
    intent: Count device events across an organization
    question: How many device events happened across my organization in a time range?
  - id: searchOrgDeviceEvents
    intent: Search device event logs
    question: Which devices are reporting a specific event type in my organization?
  - id: countOrgDeviceLastConfigs
    intent: Count device config history records
    question: How many times has each device in my organization had its configuration changed?
  - id: searchOrgDeviceLastConfigs
    intent: Search device config history records
    question: When was the configuration last changed on a particular device?
  - id: listOrgApsMacs
    intent: List BSSID radio MACs for an organization
    question: Which BSSID MAC addresses are assigned to each access point in my organization?
  - id: searchOrgDevices
    intent: Search organization devices
    question: Which access points are on a particular channel or bandwidth?
  phrasing_ops: 10
  slug: mist-orgs-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Call for 3rd party devices
  name: Mist Orgs Devices - Others API
  phrasing_intents:
  - id: listOrgOtherDevices
    intent: List third-party devices across the org
    question: Which third-party devices has Mist discovered outside the managed inventory?
  - id: updateOrgOtherDevices
    intent: Assign or unassign third-party devices to a site
    question: How do I assign other devices to a site by MAC address?
  - id: countOrgOtherDeviceEvents
    intent: Count third-party device events
    question: How many third-party device events happened in my organization?
  - id: searchOrgOtherDeviceEvents
    intent: Search third-party device events
    question: Which third-party device events happened at a site in a time range?
  - id: deleteOrgOtherDevice
    intent: Delete a third-party device record
    question: How do I remove a third-party device record from the organization?
  - id: getOrgOtherDevice
    intent: Get a third-party device record
    question: What vendor, model and site is a third-party device assigned to?
  - id: updateOrgOtherDevice
    intent: Update a third-party device's site or attached device
    question: How do I manually assign a third-party device to a site?
  - id: rebootOrgOtherDevice
    intent: Reboot a third-party device
    question: How do I reboot a third-party device that's not a Mist device?
  phrasing_ops: 8
  slug: mist-orgs-devices-others-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to SSR devices
  name: Mist Orgs Devices - SSR API
  phrasing_intents:
  - id: getOrg128TRegistrationCommands
    intent: Get registration commands for 128T routers
    question: How do I get registration commands for 128T routers in my organization?
  - id: exportOrgSsrIdTokens
    intent: Export ID tokens for device MAC addresses
    question: Can I export Site-to-Site Router ID tokens for device MAC addresses?
  - id: getOrgSsrRegistrationCommands
    intent: Get SSR registration commands and token
    question: What registration token and conductor commands do I need to onboard SSR routers?
  phrasing_ops: 3
  slug: mist-orgs-devices-ssr-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Orgs Events are all the system level changes at the org level
  name: Mist Orgs Events API
  phrasing_intents:
  - id: searchOrgEvents
    intent: Search an organization's events
    question: What failed during the cradlepoint sync for my organization?
  - id: countOrgSystemEvents
    intent: Count an organization's system events
    question: How many system events has my organization had?
  - id: searchOrgSystemEvents
    intent: Search an organization's system events
    question: What system events happened in my organization recently?
  phrasing_ops: 3
  slug: mist-orgs-events-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: EVPN allows an alternative but more efficient LAN architecture utilizing VxLAN / MP-BGP - separating control plane (MAC / IP Learning) from forwarding plane. In our implementation, following the steps
  name: Mist Orgs EVPN Topologies API
  phrasing_intents:
  - id: listOrgEvpnTopologies
    intent: List EVPN topologies in an organization
    question: Which EVPN topologies exist across my organization?
  - id: createOrgEvpnTopology
    intent: Create an EVPN topology
    question: How do I build an EVPN topology for my campus fabric?
  - id: deleteOrgEvpnTopology
    intent: Delete an EVPN topology
    question: How do I remove an EVPN topology from my organization?
  - id: getOrgEvpnTopology
    intent: Get an EVPN topology's roles and links
    question: What switch roles and links does a given EVPN topology have?
  - id: updateOrgEvpnTopology
    intent: Update an EVPN topology
    question: Can I change the switches in an existing EVPN topology?
  phrasing_ops: 5
  slug: mist-orgs-evpn-topologies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Gateway Template is applied to a site for gateway(s) in a site. When Templates are not used, Site Setting holds settings for multiple device types and they can differ to set device_type specific confi
  name: Mist Orgs Gateway Templates API
  phrasing_intents:
  - id: listOrgGatewayTemplates
    intent: List organization WAN gateway templates
    question: Which WAN gateway templates exist in my organization?
  - id: createOrgGatewayTemplate
    intent: Create a reusable WAN gateway template
    question: How do I create a gateway template with BGP and DHCP settings for my sites?
  - id: deleteOrgGatewayTemplate
    intent: Delete a gateway template
    question: How do I remove a gateway template I no longer use?
  - id: getOrgGatewayTemplate
    intent: Get a gateway template's configuration
    question: What BGP and routing settings does a specific gateway template have?
  - id: updateOrgGatewayTemplate
    intent: Update a gateway template's configuration
    question: Can I change the DNS servers on an existing gateway template?
  phrasing_ops: 5
  slug: mist-orgs-gateway-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Guests are users who are accessing the wi-fi network as a temporary or non-permanent visitor.
  name: Mist Orgs Guests API
  phrasing_intents:
  - id: listOrgGuestAuthorizations
    intent: List guest authorizations in an organization
    question: Which guests have been authorized on my organization's WLANs?
  - id: countOrgGuestAuthorizations
    intent: Count guest authorizations in an organization
    question: How many guest authorizations exist in my organization?
  - id: searchOrgGuestAuthorization
    intent: Search guest authorizations by WLAN, SSID or time
    question: Which guests connected to a specific WLAN or SSID in a time range?
  - id: deleteOrgGuestAuthorization
    intent: Delete a guest authorization
    question: How do I revoke a guest's WLAN authorization?
  - id: getOrgGuestAuthorization
    intent: Get a guest authorization by MAC address
    question: What are the details of the guest authorization for a specific MAC address?
  - id: updateOrgGuestAuthorization
    intent: Update a guest authorization
    question: How do I extend a guest's authorization duration?
  phrasing_ops: 6
  slug: mist-orgs-guests-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An IDP profile is a set of predefined rules and actions that determine how the Intrusion Detection and Prevention (IDP) system handles network traffic. It allows you to selectively enforce attack dete
  name: Mist Orgs IDP Profiles API
  phrasing_intents:
  - id: listOrgIdpProfiles
    intent: List an organization's IDP profiles
    question: Which Intrusion Detection and Prevention profiles does my organization have?
  - id: createOrgIdpProfile
    intent: Create an organization IDP profile
    question: How do I create a new Intrusion Detection and Prevention profile for my organization?
  - id: deleteOrgIdpProfile
    intent: Delete an organization IDP profile
    question: How do I delete an Intrusion Detection and Prevention profile from my organization?
  - id: getOrgIdpProfile
    intent: Get an organization IDP profile
    question: What base profile and signature overwrites does one of my IDP profiles have?
  - id: updateOrgIdpProfile
    intent: Update an organization IDP profile
    question: Can I change the base profile or signature overwrites of an existing IDP profile?
  phrasing_ops: 5
  slug: mist-orgs-idp-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The integration between Mist and Cradlepoint allows users to utilize Cradlepoint 5G cellular adapters with Juniper's wired, wireless, and SD-WAN solutions driven by Mist AI. With this integration, use
  name: Mist Orgs Integration Cradlepoint API
  phrasing_intents:
  - id: deleteOrgCradlepointConnection
    intent: Remove Cradlepoint integration
    question: How do I disconnect Cradlepoint from Mist?
  - id: testOrgCradlepointConnection
    intent: Test the Cradlepoint integration
    question: Is my Cradlepoint integration active?
  - id: setupOrgCradlepointConnectionToMist
    intent: Set up Cradlepoint integration
    question: How do I connect Cradlepoint to Mist?
  - id: updateOrgCradlepointConnectionToMist
    intent: Update Cradlepoint credentials
    question: How do I rotate the Cradlepoint API key Mist uses?
  - id: syncOrgCradlepointRouters
    intent: Sync Cradlepoint routers
    question: How do I pull Cradlepoint routers into Mist?
  phrasing_ops: 5
  slug: mist-orgs-integration-cradlepoint-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'JSE stands for Juniper Secure Edge and it is a feature within the Mist UI that allows customers to configure Secure Cloud Connectors. With JSE, users can establish a tunnel via IPSec protocol and use '
  name: Mist Orgs Integration JSE API
  phrasing_intents:
  - id: getOrgJseInfo
    intent: List JSE organizations for the account
    question: Which JSE organizations are configured on my account?
  - id: deleteOrgJseIntegration
    intent: Remove the JSE integration
    question: How do I disconnect the JSE integration from my account?
  - id: getOrgJseIntegration
    intent: Get the JSE integration setup
    question: What cloud hostname and JSE organization names does the JSE integration use?
  - id: setupOrgJseIntegration
    intent: Set up the JSE integration
    question: How do I connect my account to JSE with a custom role?
  phrasing_ops: 4
  slug: mist-orgs-integration-jse-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Juniper Integration can be used to synchronize Juniper Support Insights (JSI) information.
  name: Mist Orgs Integration Juniper API
  phrasing_intents:
  - id: linkOrgToJuniperJuniperAccount
    intent: Link a Juniper account to an org
    question: How do I connect my Juniper account to an organization?
  - id: unlinkOrgFromJuniperCustomerId
    intent: Unlink a Juniper account from an org
    question: How do I disconnect a Juniper account from an organization?
  phrasing_ops: 2
  slug: mist-orgs-integration-juniper-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Sky Advanced Threat Prevention (Sky ATP) is a cloud-based security designed to detect and mitigate advanced threats in real-time, ensuring the security and integrity of your network. The integration o
  name: Mist Orgs Integration SkyATP API
  phrasing_intents:
  - id: udpateOrgAtpAllowedList
    intent: Update the Sky ATP allowlist
    question: How do I add domains and IPs to the Sky ATP allowlist?
  - id: udpateOrgAtpBlockedList
    intent: Update the Sky ATP blocklist
    question: How do I block domains and IPs through Sky ATP?
  - id: deleteOrgSkyAtpIntegration
    intent: Remove the Sky ATP integration
    question: How do I unlink Sky ATP from my organization?
  - id: getOrgSkyAtpIntegration
    intent: Get the Sky ATP integration setup
    question: What realm and SecIntel URLs are set up for Sky ATP?
  - id: setupOrgAtpIntegration
    intent: Set up Sky ATP integration
    question: How do I enable Security Intelligence and Advanced Anti-Malware with Sky ATP?
  - id: udpateOrgAtpIntegration
    intent: Configure the Sky ATP SecIntel feed
    question: How do I enable third-party threat feeds for Sky ATP?
  phrasing_ops: 6
  slug: mist-orgs-integration-skyatp-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'In Zscaler UI: 1. add Partner Integration at https://admin.zscalerbeta.net/#administration/partner-integration 2. Add Partner Administrator Role at https://admin.zscalerbeta.net/#administration/role-m'
  name: Mist Orgs Integration Zscaler API
  phrasing_intents:
  - id: deleteOrgZscalerIntegration
    intent: Remove the Zscaler integration
    question: How do I disconnect Zscaler from my organization?
  - id: getOrgZscalerIntegration
    intent: Get the Zscaler integration setup
    question: Which Zscaler cloud name and partner key is my organization using?
  - id: setupOrgZscalerIntegration
    intent: Set up the Zscaler integration
    question: How do I connect Zscaler Internet Access to my organization?
  phrasing_ops: 3
  slug: mist-orgs-integration-zscaler-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Org Inventory allows administrators to view and manage all devices registered (claimed) to the Organization.
  name: Mist Orgs Inventory API
  phrasing_intents:
  - id: getOrgInventory
    intent: List devices in an organization's inventory
    question: Which access points and gateways are in my organization's inventory?
  - id: addOrgInventory
    intent: Claim devices into inventory with codes
    question: How do I claim devices into my organization's inventory using order activation codes?
  - id: updateOrgInventoryAssignment
    intent: Assign or unassign devices in inventory
    question: How do I assign unassigned devices to a site?
  - id: countOrgInventory
    intent: Count inventory devices by type, site or status
    question: How many devices of each model are in my organization?
  - id: createOrgGatewayHaCluster
    intent: Create a gateway high availability cluster
    question: How do I create a high availability cluster from unassigned gateways?
  - id: deleteOrgGatewayHaCluster
    intent: Delete a gateway high availability cluster
    question: What happens to the gateways in an HA cluster when I delete it?
  - id: reevaluateOrgAutoAssignment
    intent: Re-run auto-assignment rules on eligible devices
    question: Can I re-run auto-assignment rules on devices that are eligible for automatic site assignment?
  - id: replaceOrgDevices
    intent: Replace a device while copying its attributes
    question: How do I replace a failed access point and copy its configuration to the new one?
  phrasing_ops: 9
  slug: mist-orgs-inventory-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Juniper Support Insight is a free service provided to all Mist customers. You can adopt your devices via a few lines CLI commands. Allowing you to * get some basic information about the adopted device
  name: Mist Orgs JSI API
  phrasing_intents:
  - id: listOrgJsiDevices
    intent: List devices connected to Juniper Support Insights
    question: Which Junos devices in my org are connected to Juniper Support Insights?
  - id: adoptOrgJsiDevice
    intent: Get the SSH command to onboard devices to JSI
    question: How do I onboard a Junos device to Juniper Support Insights?
  - id: createOrgJsiDeviceShellSession
    intent: Open a shell session on a JSI device
    question: Can I open a shell on a Juniper device that is connected to JSI?
  - id: listOrgJsiPastPurchases
    intent: List devices purchased under the org's accounts
    question: What devices has my organization purchased from Juniper?
  - id: countOrgJsiAssetsAndContracts
    intent: Count devices and contracts in the org's inventory
    question: How many devices and contracts does my organization have in Juniper Support Insights?
  - id: searchOrgJsiAssetsAndContracts
    intent: Search the org's device inventory
    question: Which devices in my org are covered by an active support contract?
  - id: countOrgJsiPbn
    intent: Count PBN advisories for an organization
    question: How many PBN advisories does my organization have, grouped by customer risk or bug type?
  - id: searchOrgJsiPbn
    intent: Search Problem Bug Notification advisories
    question: What Problem Bug Notification advisories affect my devices?
  phrasing_ops: 10
  slug: mist-orgs-jsi-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Licenses are a type of service or access that customers can purchase for various features or services offered by a company. Subscriptions can have different statuses, such as active, expired, exceeded
  name: Mist Orgs Licenses API
  phrasing_intents:
  - id: claimOrgLicense
    intent: Claim licenses or inventory from an activation code
    question: How do I redeem an activation code to claim licenses for my organization?
  - id: GetOrgLicenseAsyncClaimStatus
    intent: Check an async license claim
    question: Has my organization's async license claim finished processing?
  - id: listOrgAsyncClaims
    intent: List async inventory claim jobs
    question: Which inventory devices has my organization claimed in the background?
  - id: createOrgAsyncClaim
    intent: Schedule an async claim of inventory devices
    question: How do I queue a background claim of inventory devices?
  - id: getOrgAsyncClaimStatus
    intent: Check the status of an async license claim
    question: Has my organization's large license claim finished processing?
  - id: getOrgLicensesSummary
    intent: Get the organization's license summary
    question: How many licenses does my organization have, and how many are consumed?
  - id: moveOrDeleteOrgLicenseToAnotherOrg
    intent: Move, delete or undo a license move
    question: How do I move licenses from one organization to another?
  - id: getOrgLicensesBySite
    intent: Show license usage by site
    question: How many licenses does each site in my organization need?
  phrasing_ops: 8
  slug: mist-orgs-licenses-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Linked Application are Third party applications linked to the Mist Organization. This is usually using OAuth2.0 or API integrations for a Cloud-to-Cloud Communication.
  name: Mist Orgs Linked Applications API
  phrasing_intents:
  - id: getOrgOauthAppLinkedStatus
    intent: Get the linked-account status of an OAuth app
    question: Is my organization's Zoom or Teams account already linked to Mist?
  - id: addOrgOauthAppAccounts
    intent: Link an OAuth app account to an organization
    question: How do I connect my organization's Zoom account to Mist?
  - id: deleteOrgOauthAppAuthorization
    intent: Unlink an OAuth app account
    question: How do I unlink a Zoom account from my organization?
  - id: updateOrgOauthAppAccount
    intent: Update settings of a linked OAuth app account
    question: Can I change the daily API request limit for a linked Zoom account?
  phrasing_ops: 4
  slug: mist-orgs-linked-applications-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Audit Logs are records of activities initiated by users, providing a history of actions such as accessing, creating, updating, or deleting resources or components at the Org level. These logs allow su
  name: Mist Orgs Logs API
  phrasing_intents:
  - id: listOrgAuditLogsLegacy
    intent: List audit logs for an organization (legacy)
    question: Who changed settings in my organization recently?
  - id: countOrgAuditLogs
    intent: Count audit log records for an organization
    question: How many audit log entries exist for my organization?
  - id: listOrgAuditLogs
    intent: Search audit logs for an organization
    question: Who changed settings in my organization and when?
  phrasing_ops: 3
  slug: mist-orgs-logs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: These API Calls to import Site Maps at the Org level
  name: Mist Orgs Maps API
  phrasing_intents:
  - id: importOrgMaps
    intent: Import a floorplan into an organization
    question: How do I import an Ekahau or iBwave floorplan into my organization?
  - id: importOrgMapToSite
    intent: Import a floorplan into a site
    question: How do I import a floorplan into one site?
  phrasing_ops: 2
  slug: mist-orgs-maps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Marvis is an AI-driven, interactive virtual network assistant that streamlines network operations, simplifies troubleshooting, and provides an enhanced user experience. It offers real-time network vis
  name: Mist Orgs Marvis API
  phrasing_intents:
  - id: troubleshootOrg
    intent: Troubleshoot sites, devices and clients
    question: Why is a client losing connectivity on my Mist network?
  phrasing_ops: 1
  slug: mist-orgs-marvis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Marvis Clients are devices that have the Marvis Android Client installed on them and are connected to a Juniper Mist AP. They provide detailed data and telemetry about the client's wireless connection
  name: Mist Orgs Marvis Invites API
  phrasing_intents:
  - id: listOrgMarvisClientInvites
    intent: List Marvis Client onboarding profiles
    question: Which Marvis Client profiles exist for my organization?
  - id: createOrgMarvisClientInvite
    intent: Create a Marvis Client onboarding profile
    question: How do I create a Marvis Client profile that enables telemetry and synthetic tests?
  - id: deleteOrgMarvisClientInvite
    intent: Delete a Marvis Client onboarding profile
    question: How do I remove a Marvis Client profile I no longer need?
  - id: getOrgMarvisClientInvite
    intent: Get a Marvis Client onboarding profile
    question: What telemetry and synthetic test settings does a Marvis Client profile have?
  - id: updateOrgMarvisClientInvite
    intent: Update a Marvis Client onboarding profile
    question: Can I change the telemetry settings on an existing Marvis Client profile?
  phrasing_ops: 5
  slug: mist-orgs-marvis-invites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A Mist Edge Cluster (MxCluster) is a group of Juniper Mist Edge devices that are configured to work together in order to provide high availability and load balancing for the tunneling of traffic from '
  name: Mist Orgs MxClusters API
  phrasing_intents:
  - id: listOrgMxEdgeClusters
    intent: List Mist Edge clusters in an organization
    question: Which Mist Edge clusters exist in my organization?
  - id: createOrgMxEdgeCluster
    intent: Create a Mist Edge cluster
    question: How do I create a Mist Edge cluster for tunnel termination?
  - id: deleteOrgMxEdgeCluster
    intent: Delete a Mist Edge cluster
    question: How do I remove a Mist Edge cluster from my organization?
  - id: getOrgMxEdgeCluster
    intent: Get a Mist Edge cluster's settings
    question: What tunneling, RadSec and NAC settings does a Mist Edge cluster have?
  - id: updateOrgMxEdgeCluster
    intent: Update a Mist Edge cluster's settings
    question: How do I change the tunnel termination hosts on an existing Mist Edge cluster?
  phrasing_ops: 5
  slug: mist-orgs-mxclusters-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Mist Edge (MxEdge) is a physical or virtual appliance that is deployed in a network to provide centralized data path for user traffic or as a RADIUS Proxy, which was traditionally performed by legac
  name: Mist Orgs MxEdges API
  phrasing_intents:
  - id: listOrgMxEdges
    intent: List Mist Edge appliances in an organization
    question: Which Mist Edge appliances are in my organization?
  - id: createOrgMxEdge
    intent: Create a Mist Edge appliance configuration
    question: How do I configure a new Mist Edge with a cluster and tunnel termination?
  - id: assignOrgMxEdgeToSite
    intent: Assign Mist Edges to a site
    question: How do I move Mist Edge appliances into a site?
  - id: claimOrgMxEdge
    intent: Claim Mist Edge appliances by claim code
    question: How do I claim Mist Edge appliances into my organization using their claim codes?
  - id: countOrgMxEdges
    intent: Count Mist Edge appliances in an organization
    question: How many Mist Edge appliances do I have in total?
  - id: countOrgSiteMxEdgeEvents
    intent: Count Mist Edge events across the organization
    question: How many Mist Edge events have happened across my organization?
  - id: searchOrgMistEdgeEvents
    intent: Search Mist Edge event records
    question: Where can I find Mist Edge events for a specific device?
  - id: searchOrgMxEdges
    intent: Search Mist Edge appliances
    question: How do I find a Mist Edge by hostname or model?
  phrasing_ops: 22
  slug: mist-orgs-mxedges-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Mist Tunnel (MxTunnel) is a configuration object that allows for the tunneling of user VLANs from the Access Points (APs) to a central point on the network. It specifies the VLAN IDs that need to be
  name: Mist Orgs MxTunnels API
  phrasing_intents:
  - id: listOrgMxTunnels
    intent: List organization MX Tunnel configurations
    question: Which Mist Tunnel configurations does my organization use to carry AP VLANs to Edge clusters?
  - id: createOrgMxTunnel
    intent: Create a Mist Tunnel
    question: How do I carry VLANs over Mist Tunnels to Edge clusters?
  - id: deleteOrgMxTunnel
    intent: Delete a Mist Tunnel
    question: How do I remove a Mist Tunnel I no longer use?
  - id: getOrgMxTunnel
    intent: Get a Mist Tunnel
    question: What VLANs and clusters does a specific Mist Tunnel carry?
  - id: updateOrgMxTunnel
    intent: Update a Mist Tunnel
    question: Can I change the VLANs or MTU on an existing Mist Tunnel?
  phrasing_ops: 5
  slug: mist-orgs-mxtunnels-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: By default, Mist is automatically retrieving the PKI CRL by using the CRL Distribution Point provided by Certification Authority. In case this information is not provided, or the CRL is not publicly a
  name: Mist Orgs NAC CRL API
  phrasing_intents:
  - id: getOrgNacCrl
    intent: List uploaded NAC CRL files
    question: Which certificate revocation lists have I uploaded for NAC?
  - id: importOrgNacCrl
    intent: Upload a NAC certificate revocation list
    question: How do I upload a CRL file for NAC certificate revocation?
  - id: deleteOrgNacCrl
    intent: Delete an uploaded NAC CRL
    question: How do I delete a NAC CRL file I uploaded?
  phrasing_ops: 3
  slug: mist-orgs-nac-crl-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The NAC IDP allows users to integrate with various Identity Providers (IDPs) to enhance authentication and access control. Admins can configure identity providers such as microsoft EntraID, okta workf
  name: Mist Orgs NAC IDP API
  phrasing_intents:
  - id: validateOrgIdpCredential
    intent: Test an organization's IDP credentials
    question: How do I test whether an organization's identity provider credentials work?
  phrasing_ops: 1
  slug: mist-orgs-nac-idp-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC Portals are for onboard Wireless and Wired client with 802.1X The NAC Portal is a web-based interface that allows users to authenticate and gain access to the network. It is typically used for gue
  name: Mist Orgs NAC Portals API
  phrasing_intents:
  - id: listOrgNacPortals
    intent: List NAC portals in an organization
    question: Which guest, admin or Marvis Client NAC portals exist in my organization?
  - id: createOrgNacPortal
    intent: Create a NAC portal for guests or Marvis Client onboarding
    question: How do I set up a guest portal that issues certificates valid for a set number of days?
  - id: deleteOrgNacPortal
    intent: Delete a NAC portal
    question: How do I remove a guest portal I no longer need?
  - id: getOrgNacPortal
    intent: Get a NAC portal's configuration
    question: What SSID and SSO settings does a specific NAC portal have?
  - id: updateOrgNacPortal
    intent: Update a NAC portal's configuration
    question: How do I change the terms of service text on a NAC portal?
  - id: listOrgNacPortalSsoLatestFailures
    intent: List recent SSO failures for a NAC portal
    question: Why are users failing to sign in to my NAC portal over SSO?
  - id: deleteOrgNacPortalImage
    intent: Remove a NAC portal's custom background image
    question: How do I make a NAC portal use the default background image again?
  - id: uploadOrgNacPortalImage
    intent: Upload a custom background image for a NAC portal
    question: How do I upload a custom background image for a NAC portal?
  phrasing_ops: 11
  slug: mist-orgs-nac-portals-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The NAC Rules (or Auth Policies) are a set of rules that devices and users must fulfill in order to gain access to the network and use network resources. Juniper Mist Access Assurance evaluates authen
  name: Mist Orgs NAC Rules API
  phrasing_intents:
  - id: listOrgNacRules
    intent: List NAC authentication policy rules
    question: Which rules decide whether a user gets network access during NAC authentication?
  - id: createOrgNacRule
    intent: Create a NAC authentication policy rule
    question: How do I block guests from the network using NAC rules?
  - id: deleteOrgNacRule
    intent: Delete a NAC authentication policy rule
    question: How do I remove a NAC rule from my organization?
  - id: getOrgNacRule
    intent: Get a NAC authentication policy rule
    question: What action and priority does one NAC rule have?
  - id: updateOrgNacRule
    intent: Update a NAC authentication policy rule
    question: How do I change the action of an existing NAC rule?
  phrasing_ops: 5
  slug: mist-orgs-nac-rules-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC Tags are the building blocks to compose nacrules. They can either appear in the "matching" / "not_matching" sections of a nacrule, in which case they play the role of classifiers, or they could ap
  name: Mist Orgs NAC Tags API
  phrasing_intents:
  - id: listOrgNacTags
    intent: List NAC tags in an organization
    question: Which NAC tags are configured for my organization?
  - id: createOrgNacTag
    intent: Create a NAC tag
    question: How do I create a NAC tag that redirects users to a portal?
  - id: deleteOrgNacTag
    intent: Delete a NAC tag
    question: How do I remove a NAC tag so it stops being used by rules?
  - id: getOrgNacTag
    intent: Get a NAC tag's configuration
    question: What type and values does a specific NAC tag have?
  - id: updateOrgNacTag
    intent: Update a NAC tag
    question: How do I change the VLAN or session timeout on an existing NAC tag?
  phrasing_ops: 5
  slug: mist-orgs-nac-tags-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Network Template is a configuration template that allows for the consistent and standardized configuration of switches across an organization's network infrastructure. It includes settings such as R
  name: Mist Orgs Network Templates API
  phrasing_intents:
  - id: listOrgNetworkTemplates
    intent: List organization network templates
    question: Which network templates exist for my organization?
  - id: createOrgNetworkTemplate
    intent: Create an organization network template
    question: How do I create a network template that applies to many sites?
  - id: deleteOrgNetworkTemplate
    intent: Delete an organization network template
    question: How do I delete a network template so it can't be applied to sites?
  - id: getOrgNetworkTemplate
    intent: Get an organization network template
    question: What settings does a specific organization network template have?
  - id: updateOrgNetworkTemplate
    intent: Update an organization network template
    question: How do I change the BGP or OSPF settings on an organization network template?
  phrasing_ops: 5
  slug: mist-orgs-network-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Network refers to a group or segment of users that are defined for use across the entire organization.
  name: Mist Orgs Networks API
  phrasing_intents:
  - id: listOrgNetworks
    intent: List organization networks
    question: What Layer 3 networks are defined for my organization?
  - id: createOrgNetwork
    intent: Create an organization network
    question: How do I define a new network for my organization's gateways?
  - id: deleteOrgNetwork
    intent: Delete an organization network
    question: How do I remove an org network so it's no longer referenced by gateways?
  - id: getOrgNetwork
    intent: Get an organization network
    question: What subnet and VLAN does a specific org network use?
  - id: updateOrgNetwork
    intent: Update an organization network
    question: How do I change the gateway or VLAN of an existing org network?
  phrasing_ops: 5
  slug: mist-orgs-networks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Premium Analytics is an advanced, cloud-based analytics service offered by Juniper Mist. It provides end-to-end network observability and allows users to gain unique insights into networking and locat
  name: Mist Orgs Premium Analytics API
  phrasing_intents:
  - id: listOrgPmaDashboards
    intent: List Premium Analytics dashboards
    question: Which Premium Analytics dashboards are available to my organization?
  phrasing_ops: 1
  slug: mist-orgs-premium-analytics-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: PSK Self-Service Portals are for 1. **Wi-Fi users** who want to connect to a WLAN with personal PSK, they're told to connect to a URL where they can login (likely through company\u2019s SSO) and get t
  name: Mist Orgs Psk Portals API
  phrasing_intents:
  - id: listOrgPskPortals
    intent: List self-service PSK portals
    question: Which self-service PSK portals exist in my organization?
  - id: createOrgPskPortal
    intent: Create a self-service PSK portal
    question: How do I let guests generate their own Wi-Fi passwords through a portal?
  - id: listOrgPskPortalLogs
    intent: List PSK portal log entries
    question: Who created or edited PSKs through our portals recently?
  - id: countOrgPskPortalLogs
    intent: Count PSK portal log entries
    question: How many PSKs were issued through our portals last month?
  - id: searchOrgPskPortalLogs
    intent: Search PSK portal log entries
    question: Which PSK was created by a specific admin through a portal?
  - id: deleteOrgPskPortal
    intent: Delete a PSK portal
    question: How do I remove a self-service PSK portal?
  - id: getOrgPskPortal
    intent: Get a PSK portal's configuration
    question: What SSID and authentication does a particular PSK portal use?
  - id: updateOrgPskPortal
    intent: Update a PSK portal's configuration
    question: How do I change the expiry time on an existing PSK portal?
  phrasing_ops: 11
  slug: mist-orgs-psk-portals-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A multi PSK (Pre-Shared Key) is a feature that allows the use of multiple PSKs for securing network connections. It provides a simple and comprehensive way to onboard client devices without relying on
  name: Mist Orgs Psks API
  phrasing_intents:
  - id: listOrgPsks
    intent: List an organization's personal PSKs
    question: Which personal PSKs does my organization have for WLAN access?
  - id: createOrgPsk
    intent: Create a personal PSK for WLAN access
    question: How do I create a personal PSK for a guest WLAN?
  - id: updateOrgMultiplePsks
    intent: Update many organization PSKs at once
    question: Can I rotate the passphrases of several personal PSKs in one request?
  - id: deleteOrgPskList
    intent: Delete organization PSKs by ID
    question: Can I delete several personal PSKs by their IDs?
  - id: importOrgPsks
    intent: Import organization PSKs from a file
    question: Can I bulk import personal PSKs from a CSV file?
  - id: deleteOrgPsk
    intent: Delete one organization personal PSK
    question: How do I stop a guest from using a personal PSK?
  - id: getOrgPsk
    intent: Get one organization personal PSK
    question: What SSID, VLAN and expiration does a personal PSK have?
  - id: updateOrgPsk
    intent: Update one organization personal PSK
    question: Can I change the passphrase of one personal PSK?
  phrasing_ops: 9
  slug: mist-orgs-psks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to manage organization-level reports, such as E911 AP BSSID report exports.
  name: Mist Orgs Reports API
  phrasing_intents:
  - id: disableOrgE911Report
    intent: Disable automatic E911 BSSID reports
    question: Can I stop automatic E911 BSSID report generation?
  - id: getOrgE911Report
    intent: Check E911 BSSID report status
    question: Is my organization's E911 BSSID report ready to download?
  - id: enableOrgE911Report
    intent: Enable automatic E911 BSSID reports
    question: How do I turn on automatic E911 AP BSSID report generation?
  phrasing_ops: 3
  slug: mist-orgs-reports-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Rf Templates are a feature in Juniper Mist wireless assurance that allow for uniform radio configurations to be applied across all sites in an organization. These templates can be customized to includ
  name: Mist Orgs RF Templates API
  phrasing_intents:
  - id: listOrgRfTemplates
    intent: List RF templates for an organization
    question: Which RF templates are available for my organization's radio settings?
  - id: createOrgRfTemplate
    intent: Create an RF template for an organization
    question: How do I create a new RF template that sets 2.4, 5 and 6 GHz radio settings for my organization?
  - id: deleteOrgRfTemplate
    intent: Delete an RF template for an organization
    question: How do I delete an RF template so it can no longer be applied to sites?
  - id: getOrgRfTemplate
    intent: Get an RF template for an organization
    question: What radio settings and country code does a specific organization RF template use?
  - id: updateOrgRfTemplate
    intent: Update an RF template for an organization
    question: Can I change the country code on an existing organization RF template?
  phrasing_ops: 5
  slug: mist-orgs-rf-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Orgs SCEP API from Mist — 3 operation(s) for orgs scep.
  name: Mist Orgs SCEP API
  phrasing_intents:
  - id: disableOrgMistScep
    intent: Disable SCEP for an organization
    question: How do I turn off SCEP for my organization?
  - id: getOrgMistScep
    intent: Get an organization's SCEP settings
    question: Is SCEP enabled and suspended for my organization?
  - id: updateOrgMistScep
    intent: Update an organization's SCEP settings
    question: How do I turn SCEP on or off for my organization?
  - id: listOrgIssuedClientCertificates
    intent: List client certificates issued by SCEP
    question: Which client certificates has my organization issued through SCEP?
  - id: revokeOrgIssuedClientCertificates
    intent: Revoke issued SCEP client certificates
    question: How do I revoke a client certificate issued by SCEP?
  phrasing_ops: 5
  slug: mist-orgs-scep-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SDK Invites can be generated for (and belongs to) an Org. They can be generated by an Admin of an Org and can be revoked at anytime.
  name: Mist Orgs SDK Invites API
  phrasing_intents:
  - id: activateSdkInvite
    intent: Onboard a mobile SDK client with an invite secret
    question: How does a mobile device activate an SDK invite using its secret?
  - id: listSdkInvites
    intent: List SDK invites for an organization
    question: Which mobile SDK invites are configured for my organization?
  - id: createSdkInvite
    intent: Create an SDK invite for mobile onboarding
    question: How do I create an SDK invite so mobile SDK clients can onboard?
  - id: revokeSdkInvite
    intent: Revoke an SDK invite
    question: How do I stop an SDK invite from being used for onboarding?
  - id: getSdkInvite
    intent: Get an SDK invite's status and settings
    question: Is a particular SDK invite enabled, and when does it expire?
  - id: updateSdkInvite
    intent: Update an SDK invite's onboarding settings
    question: Can I change the display name or expiration time of an existing SDK invite?
  - id: sendSdkInviteEmail
    intent: Email an SDK invite to a recipient
    question: How do I send an SDK invite to someone by email?
  - id: getSdkInviteQrCode
    intent: Download a QR code for an SDK invite
    question: Can I download a QR code so a mobile device can scan an SDK invite?
  phrasing_ops: 9
  slug: mist-orgs-sdk-invites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Orgs SDK Templates API from Mist — 2 operation(s) for orgs sdk templates.
  name: Mist Orgs SDK Templates API
  phrasing_intents:
  - id: listSdkTemplates
    intent: List mobile SDK templates
    question: Which branding templates are configured for our mobile SDK?
  - id: createSdkTemplate
    intent: Create a mobile SDK template
    question: How do I brand the mobile SDK with our company colors and logo?
  - id: deleteSdkTemplate
    intent: Delete an SDK template
    question: How do I remove a branding template from the mobile SDK?
  - id: getSdkTemplate
    intent: Get an SDK template's settings
    question: What colors and welcome message does a particular SDK template use?
  - id: updateSdkTemplate
    intent: Update an SDK template
    question: Can I change the welcome message on an existing SDK template?
  phrasing_ops: 5
  slug: mist-orgs-sdk-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Sky ATP Secintel Profile
  name: Mist Orgs SecIntel Profiles API
  phrasing_intents:
  - id: listOrgSecIntelProfiles
    intent: List SecIntel profiles for an organization
    question: Which SecIntel profiles are defined for my organization?
  - id: createOrgSecIntelProfile
    intent: Create a SecIntel profile for an organization
    question: How do I define a new protection level for threat intelligence feeds?
  - id: deleteOrgSecIntelProfile
    intent: Remove a SecIntel profile
    question: How do I delete a SecIntel profile from my organization?
  - id: getOrgSecIntelProfile
    intent: Get one SecIntel profile
    question: What protection level is set for each SecIntel feed category?
  - id: updateOrgSecIntelProfile
    intent: Update a SecIntel profile
    question: Can I rename an existing SecIntel profile?
  phrasing_ops: 5
  slug: mist-orgs-secintel-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Security Policy is designed to audit / catch discrepancies between "what''s intended to be running" versus "what''s actually running" in a network. Many big organizations have separated Security and IT '
  name: Mist Orgs Security Policies API
  phrasing_intents:
  - id: listOrgSecPolicies
    intent: List an organization's WLAN compliance security policies
    question: Which WLAN configuration baselines are set up for auditing wireless compliance?
  - id: createOrgSecPolicy
    intent: Create an organization WLAN compliance security policy
    question: How do I define a WLAN configuration baseline for auditing wireless settings?
  - id: deleteOrgSecPolicy
    intent: Delete an organization WLAN compliance security policy
    question: How do I remove a WLAN compliance policy so it can't be assigned to sites?
  - id: getOrgSecPolicy
    intent: Get an organization WLAN compliance security policy
    question: What WLAN configurations does a particular security policy audit?
  - id: updateOrgSecPolicy
    intent: Update an organization WLAN compliance security policy
    question: Can I change the WLAN baselines a security policy audits?
  phrasing_ops: 5
  slug: mist-orgs-security-policies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Services Policies are a security policy that defines who can access applications, they are used to control access to applications and ensure proper traffic management within a network. It determines t
  name: Mist Orgs Service Policies API
  phrasing_intents:
  - id: listOrgServicePolicies
    intent: List organization service policies
    question: Which service policies apply tenants to specific services in my organization?
  - id: createOrgServicePolicy
    intent: Create an organization service policy
    question: How do I block traffic to a service group for certain tenants?
  - id: deleteOrgServicePolicy
    intent: Delete an organization service policy
    question: How do I remove a service policy from my organization?
  - id: getOrgServicePolicy
    intent: Get an organization service policy
    question: What tenants and services does a specific org service policy cover?
  - id: updateOrgServicePolicy
    intent: Update an organization service policy
    question: Can I change the action of an existing org service policy?
  phrasing_ops: 5
  slug: mist-orgs-service-policies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A Service refers to the applications that network users will connect to. These applications represent traffic destinations and are essential for defining network policies and security configurations. '
  name: Mist Orgs Services API
  phrasing_intents:
  - id: listOrgServices
    intent: List organization services
    question: Which applications, URLs and hostnames are defined as organization services?
  - id: createOrgService
    intent: Create an organization service definition
    question: How do I define a custom service for gateway and SSR policies?
  - id: deleteOrgService
    intent: Delete an organization service
    question: How do I remove a service from the organization catalog?
  - id: getOrgService
    intent: Get an organization service definition
    question: What match criteria and SSR thresholds does a service use?
  - id: updateOrgService
    intent: Update an organization service definition
    question: Can I change the hostnames or URLs a service matches?
  phrasing_ops: 5
  slug: mist-orgs-services-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to manage the Mist Organization Settings
  name: Mist Orgs Setting API
  phrasing_intents:
  - id: getOrgSettings
    intent: Get organization-wide settings
    question: What feature flags and security controls are set for my organization?
  - id: updateOrgSettings
    intent: Update organization-wide settings
    question: How do I change the organization's password policy or disable remote shell access?
  - id: deleteOrgWirelessClientsBlocklist
    intent: Clear the wireless client blocklist
    question: How do I unblock every wireless client I added to the blocklist?
  - id: createOrgWirelessClientsBlocklist
    intent: Replace the wireless client blocklist
    question: How do I block specific wireless clients by MAC address?
  - id: setOrgCustomBucket
    intent: Start setting up a custom packet capture bucket
    question: How do I point Mist to my own S3 bucket for packet captures?
  - id: verifyOrgCustomBucket
    intent: Verify a custom packet capture bucket
    question: How do I prove ownership of a custom packet capture bucket?
  phrasing_ops: 6
  slug: mist-orgs-setting-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site templates are pre-configured sets of attributes and settings that can be applied to one or more sites in a Mist Organization. These templates allow for quick and consistent configuration of sites
  name: Mist Orgs Site Templates API
  phrasing_intents:
  - id: listOrgSiteTemplates
    intent: List site templates in an organization
    question: Which site templates are configured in my organization?
  - id: createOrgSiteTemplate
    intent: Create a site template
    question: How do I create a site template with automatic upgrades and variables?
  - id: deleteOrgSiteTemplate
    intent: Delete a site template
    question: How do I remove a site template from my organization?
  - id: getOrgSiteTemplate
    intent: Get a site template
    question: What automatic upgrade settings does a site template have?
  - id: updateOrgSiteTemplate
    intent: Update a site template
    question: Can I change the automatic upgrade settings of an existing site template?
  phrasing_ops: 5
  slug: mist-orgs-site-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site groups are a group of sites under the same Org. It's many-to-many mapping to sites
  name: Mist Orgs Sitegroups API
  phrasing_intents:
  - id: listOrgSiteGroups
    intent: List site groups in an organization
    question: Which site groups are configured in my organization?
  - id: createOrgSiteGroup
    intent: Create a site group
    question: How do I group several sites together so I can manage them as one?
  - id: deleteOrgSiteGroup
    intent: Delete a site group
    question: How do I remove a site group I no longer use?
  - id: getOrgSiteGroup
    intent: Get a site group
    question: Which sites are in a particular site group?
  - id: updateOrgSiteGroup
    intent: Rename a site group
    question: Can I change the display name of a site group?
  phrasing_ops: 5
  slug: mist-orgs-sitegroups-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to Create or Get the Organization Sites. Use the [Site Settings](https://www.juniper.net/documentation/us/en/software/mist/api/http/api/sites/setting/overview) to configure or update the Sit
  name: Mist Orgs Sites API
  phrasing_intents:
  - id: listOrgSites
    intent: List sites in an organization
    question: Which sites exist in my Mist organization?
  - id: createOrgSite
    intent: Create a site in an organization
    question: How do I add a new site to my organization with a location and timezone?
  - id: countOrgSites
    intent: Count sites by a site attribute
    question: How many sites in my organization have automatic upgrades enabled?
  - id: searchOrgSites
    intent: Search organization sites
    question: Which sites in my organization have rogue detection enabled?
  phrasing_ops: 4
  slug: mist-orgs-sites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Org SLEs, or Service-Level Expectations, are metrics used to monitor and report on the user experience of a Wireless, Wired or Wan network. They are generated through data science and machine learning
  name: Mist Orgs SLEs API
  phrasing_intents:
  - id: getOrgSitesSle
    intent: Get per-site SLE scores
    question: How is Wi-Fi, wired or WAN service performing site by site?
  - id: getOrgSle
    intent: Get organization-level insight data
    question: What are the worst sites in my organization?
  phrasing_ops: 2
  slug: mist-orgs-sles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Org SSO, or Single Sign-On, is a method of authentication that allows users to securely log in to multiple applications and websites with a single set of login credentials. It involves integrating the
  name: Mist Orgs SSO API
  phrasing_intents:
  - id: listOrgSsos
    intent: List SSO identity provider configurations
    question: Which SSO identity providers are configured for my organization?
  - id: createOrgSso
    intent: Create an organization SSO configuration
    question: How do I set up SSO for my organization's administrators?
  - id: deleteOrgSso
    intent: Delete an organization SSO configuration
    question: How do I stop using an SSO profile for admin login?
  - id: getOrgSso
    intent: Get one organization SSO configuration
    question: What are the IdP URLs and certificates for a specific SSO profile?
  - id: updateOrgSso
    intent: Update an organization SSO configuration
    question: How do I change the IdP single sign-on URL on an existing SSO profile?
  - id: deleteOrgSsoAdmins
    intent: Remove SSO-linked admin accounts
    question: How do I revoke admin access for users who signed in through SSO?
  - id: listOrgSsoLatestFailures
    intent: List recent SSO authentication failures
    question: Why are users failing to sign in through SSO recently?
  - id: getOrgSamlMetadata
    intent: Get SAML service provider metadata as JSON
    question: Where do I get the SAML service provider metadata for my SSO profile as JSON?
  phrasing_ops: 9
  slug: mist-orgs-sso-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SSO roles refer to the different functions assigned to users within a Single Sign-On (SSO) system. These roles determine the tasks and actions that users can perform within the SSO system. There are t
  name: Mist Orgs SSO Roles API
  phrasing_intents:
  - id: listOrgSsoRoles
    intent: List SSO role mappings for an organization
    question: Which identity-provider roles map to organization, site or site group privileges?
  - id: createOrgSsoRole
    intent: Create an organization SSO role
    question: How do I map an identity-provider role to site-level privileges?
  - id: deleteOrgSsoRole
    intent: Delete an organization SSO role
    question: How do I stop an SSO role from granting privileges?
  - id: getOrgSsoRole
    intent: Get one organization SSO role
    question: What privileges does a specific SSO role grant?
  - id: updateOrgSsoRole
    intent: Update an organization SSO role
    question: Can I change the privileges granted by an existing SSO role?
  phrasing_ops: 5
  slug: mist-orgs-sso-roles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Org and related items
  name: Mist Orgs Stats API
  phrasing_intents:
  - id: getOrgStats
    intent: Get an organization's device and site statistics
    question: How many devices and sites does my organization have?
  phrasing_ops: 1
  slug: mist-orgs-stats-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Assets at the Org level
  name: Mist Orgs Stats - Assets API
  phrasing_intents:
  - id: listOrgAssetsStats
    intent: List BLE asset location and advertisement stats
    question: How often do BLE beacons advertise in my organization?
  - id: countOrgAssetsByDistanceField
    intent: Count BLE assets by a distinct field
    question: How many BLE assets report the same MAC address in my organization?
  - id: searchOrgAssets
    intent: Search BLE asset statistics
    question: Which BLE asset reported a specific MAC address at a given RSSI?
  phrasing_ops: 3
  slug: mist-orgs-stats-assets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the BGP Peers (WAN Assurance)
  name: Mist Orgs Stats - BGP Peers API
  phrasing_intents:
  - id: countOrgBgpStats
    intent: Count BGP peers by attribute
    question: How many BGP peers does my organization have?
  - id: searchOrgBgpStats
    intent: Search BGP peer stats
    question: Which BGP peers are up in a site or VRF?
  phrasing_ops: 2
  slug: mist-orgs-stats-bgp-peers-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Managed and Monitored Devices at the Org level By default, the API call only returns a subset of the available fields. Additional fields can be requeste
  name: Mist Orgs Stats - Devices API
  phrasing_intents:
  - id: listOrgDevicesStats
    intent: Get high-level stats for an organization's devices
    question: How many access points and switches are connected in my organization?
  phrasing_ops: 1
  slug: mist-orgs-stats-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Orgs Stats - Marvis Clients API from Mist — 2 operation(s) for orgs stats - marvis clients.
  name: Mist Orgs Stats - Marvis Clients API
  phrasing_intents:
  - id: countOrgMarvisClientsStats
    intent: Count Marvis Client stats by a field
    question: How many Marvis Client stats records exist for each device model in my org?
  - id: searchOrgMarvisClientsStats
    intent: Search Marvis Client stats records
    question: Which Marvis Client stats records match a hostname in my organization?
  phrasing_ops: 2
  slug: mist-orgs-stats-marvis-clients-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Edges at the Org level
  name: Mist Orgs Stats - MxEdges API
  phrasing_intents:
  - id: listOrgMxEdgesStats
    intent: List an organization's Mist Edge stats
    question: How many Mist Edge devices does my organization have?
  - id: getOrgMxEdgeStats
    intent: Get stats for one Mist Edge
    question: What stats are available for a single Mist Edge device?
  phrasing_ops: 2
  slug: mist-orgs-stats-mxedges-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about OSPF peers at the Org level
  name: Mist Orgs Stats - Ospf API
  phrasing_intents:
  - id: countOrgOspfStats
    intent: Count OSPF peer stats by distinct field
    question: How many OSPF neighbors are up in my organization?
  - id: searchOrgOspfStats
    intent: Search OSPF neighbor stats
    question: Which OSPF neighbors are up on a specific site?
  phrasing_ops: 2
  slug: mist-orgs-stats-ospf-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Other/3rd party devices at the Org level
  name: Mist Orgs Stats - Other Devices API
  phrasing_intents:
  - id: getOrgOtherDeviceStats
    intent: Get stats for an other device
    question: How do I see the stats for an other device on my network?
  phrasing_ops: 1
  slug: mist-orgs-stats-other-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Wired Ports at the Org level
  name: Mist Orgs Stats - Ports API
  phrasing_intents:
  - id: countOrgSwOrGwPorts
    intent: Count switch and gateway ports by attribute
    question: How many switch ports on my network are up?
  - id: searchOrgSwOrGwPorts
    intent: Search switch and gateway port stats
    question: What are the current stats for a switch port that is up?
  phrasing_ops: 2
  slug: mist-orgs-stats-ports-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Organization Sites
  name: Mist Orgs Stats - Sites API
  phrasing_intents:
  - id: listOrgSiteStats
    intent: List an organization's site statistics
    question: What are the statistics for each site in my organization?
  phrasing_ops: 1
  slug: mist-orgs-stats-sites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Tunnels at the Org level
  name: Mist Orgs Stats - Tunnels API
  phrasing_intents:
  - id: countOrgTunnelsStats
    intent: Count a tunnel type by attribute
    question: How many of each type of tunnel does my Mist organization have?
  - id: searchOrgTunnelsStats
    intent: Search tunnel statistics
    question: Which site-to-site tunnels are up right now?
  phrasing_ops: 2
  slug: mist-orgs-stats-tunnels-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the VPN Peers (WAN Assurance)
  name: Mist Orgs Stats - VPN Peers API
  phrasing_intents:
  - id: countOrgPeerPathStats
    intent: Count VPN peers by attribute
    question: How many VPN peers does my organization have?
  - id: searchOrgPeerPathStats
    intent: Search VPN peer path stats
    question: Which VPN peers are connected to a specific site?
  phrasing_ops: 2
  slug: mist-orgs-stats-vpn-peers-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Support tickets are a means for users to seek assistance and resolve issues they encounter with a product or service. They allow users to communicate their problems or questions to the Juniper Mist su
  name: Mist Orgs Tickets API
  phrasing_intents:
  - id: listOrgTickets
    intent: List an organization's support tickets
    question: How do I see all support tickets for my organization?
  - id: createOrgTicket
    intent: Open a support ticket
    question: How do I open a new support ticket for my organization?
  - id: countOrgTickets
    intent: Count tickets by status or type
    question: How many support tickets does my organization have in each status?
  - id: getOrgTicket
    intent: Get a support ticket
    question: How do I view the details of one support ticket?
  - id: updateOrgTicket
    intent: Update a support ticket
    question: How do I change the status of an existing support ticket?
  - id: UploadOrgTicketAttachment
    intent: Upload an attachment to a ticket
    question: How do I attach an Ekahau or ibwave file to a support ticket?
  - id: GetOrgTicketAttachment
    intent: Download a ticket attachment
    question: How do I download an attachment that was already uploaded to a ticket?
  - id: addOrgTicketComment
    intent: Comment on a support ticket
    question: How do I add a comment to an existing support ticket?
  phrasing_ops: 8
  slug: mist-orgs-tickets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Org UI Settings are used to configure the MArvis dashboards
  name: Mist Orgs UI Settings API
  phrasing_intents:
  - id: listOrgUiSettings
    intent: List an organization's UI settings
    question: Which UI settings and databoards are configured for my organization?
  - id: createOrgUiSettings
    intent: Create an organization UI settings object
    question: How do I create a new UI settings object for my organization?
  - id: deleteOrgUiSetting
    intent: Delete an organization UI settings object
    question: How do I remove a UI settings object from my organization?
  - id: getOrgUiSetting
    intent: Get an organization UI settings object
    question: What tiles and settings are in one UI settings object?
  - id: updateOrgUiSetting
    intent: Update an organization UI settings object
    question: How do I change the tiles in an existing UI settings object?
  phrasing_ops: 5
  slug: mist-orgs-ui-settings-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC User MACs (Endpoints) provide a database of endpoints identified by their MAC addresses. They can be used assign each endpoint with various attributes, such as name, VLAN, role and client label. O
  name: Mist Orgs User MACs API
  phrasing_intents:
  - id: createOrgUserMac
    intent: Add a single user MAC entry
    question: How do I add a user MAC for a device that isn't on the network yet?
  - id: updateOrgMultipleUserMacs
    intent: Update several user MAC addresses
    question: How do I bulk update the MAC addresses of user devices in an organization?
  - id: countOrgUserMacs
    intent: Count user MACs by an attribute
    question: How many user MACs does my organization have?
  - id: deleteOrgMultipleUserMacs
    intent: Delete several user MACs at once
    question: Can I remove multiple user MACs in one request?
  - id: importOrgUserMacs
    intent: Import user MACs from a CSV file
    question: How do I bulk import user MACs from a CSV file?
  - id: searchOrgUserMacs
    intent: Search user MACs
    question: Which user MACs have a given label?
  - id: deleteOrgUserMac
    intent: Delete one user MAC entry
    question: How do I remove a user MAC entry from my organization?
  - id: getOrgUserMac
    intent: Get one user MAC entry
    question: What VLAN and RADIUS group is a particular user MAC assigned to?
  phrasing_ops: 9
  slug: mist-orgs-user-macs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Vars endpoints are used to retrieve the list of Site Variables across all the Sites.
  name: Mist Orgs Vars API
  phrasing_intents:
  - id: searchOrgVars
    intent: Search an organization's variables
    question: Can I search an organization's variables by name?
  phrasing_ops: 1
  slug: mist-orgs-vars-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: VPNs endpoints are used to create the WAN Assurance Overlay configuration between a Hub and one or multiple WAN Edge Gateways. When configuring the Hub and Spokes from the Mist UI, the UI is automatic
  name: Mist Orgs VPNs API
  phrasing_intents:
  - id: listOrgVpns
    intent: List an organization's VPN configurations
    question: Which VPN configurations exist in my organization?
  - id: createOrgVpn
    intent: Create a VPN configuration for an organization
    question: How do I set up a hub-and-spoke VPN for my organization?
  - id: deleteOrgVpn
    intent: Delete an organization VPN configuration
    question: How do I remove a VPN configuration from my organization?
  - id: getOrgVpn
    intent: Get an organization VPN configuration
    question: What paths and type does a specific org VPN have?
  - id: updateOrgVpn
    intent: Update an organization VPN configuration
    question: Can I change the name or paths of an existing org VPN?
  phrasing_ops: 5
  slug: mist-orgs-vpns-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Org Webhook is a configuration that allows real-time events and data from the Org to be pushed to a provided url. It enables the collection of information about various topics such as device events
  name: Mist Orgs Webhooks API
  phrasing_intents:
  - id: listOrgWebhooks
    intent: List an organization's webhooks
    question: Which webhooks are configured for my Mist organization?
  - id: createOrgWebhook
    intent: Create an organization webhook
    question: How do I send Mist alarms to a Splunk instance?
  - id: deleteOrgWebhook
    intent: Delete an organization webhook
    question: How do I remove a webhook from my organization?
  - id: getOrgWebhook
    intent: Get an organization webhook
    question: What topics and URL does a particular org webhook use?
  - id: updateOrgWebhook
    intent: Update an organization webhook
    question: How do I change the URL of an existing org webhook?
  - id: countOrgWebhooksDeliveries
    intent: Count an org webhook's deliveries
    question: How many times has a webhook in my organization failed?
  - id: searchOrgWebhooksDeliveries
    intent: Search an org webhook's deliveries
    question: What did a webhook in my organization fail to deliver, and why?
  - id: pingOrgWebhook
    intent: Ping an organization webhook
    question: Can I test that a webhook in my organization is reachable?
  phrasing_ops: 8
  slug: mist-orgs-webhooks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A WLAN template is a collection of WLAN policies, Tunneling Policies, and WxLAN policies. It is used for creating and managing WLAN configurations at an organizational level. WLAN templates allow for '
  name: Mist Orgs WLAN Templates API
  phrasing_intents:
  - id: listOrgTemplates
    intent: List WLAN templates for an organization
    question: Which WLAN templates are configured for my organization?
  - id: createOrgTemplate
    intent: Create a WLAN template for an organization
    question: How do I create a new WLAN template for my organization?
  - id: deleteOrgTemplate
    intent: Delete a WLAN template
    question: How do I delete a WLAN template I no longer use?
  - id: getOrgTemplate
    intent: Get a WLAN template
    question: What settings does a particular WLAN template have?
  - id: updateOrgTemplate
    intent: Update a WLAN template
    question: How do I rename an existing WLAN template?
  - id: cloneOrgTemplate
    intent: Clone a WLAN template
    question: How do I copy an existing WLAN template to a new one?
  phrasing_ops: 6
  slug: mist-orgs-wlan-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Org Wlan is a wireless local area network that is configured at the Org level and applied to a WLAN template. It allows for the creation and management of wireless network settings, such as SSIDs (
  name: Mist Orgs Wlans API
  phrasing_intents:
  - id: listOrgWlans
    intent: List wireless LANs in an organization
    question: Which wireless LANs exist in my Mist organization?
  - id: createOrgWlan
    intent: Create a wireless LAN
    question: How do I create a new wireless LAN with a given SSID?
  - id: deleteOrgWlan
    intent: Delete a wireless LAN
    question: How do I remove a wireless LAN from my organization?
  - id: getOrgWLAN
    intent: Get a wireless LAN
    question: What are the settings of one wireless LAN in my organization?
  - id: updateOrgWlan
    intent: Update a wireless LAN
    question: How do I change the SSID or VLAN of an existing WLAN?
  - id: deleteOrgWlanPortalImage
    intent: Remove a WLAN portal image
    question: How do I remove the custom logo from a guest portal?
  - id: uploadOrgWlanPortalImage
    intent: Upload a guest portal image for a WLAN
    question: How do I upload a custom background image for a guest portal?
  - id: updateOrgWlanPortalTemplate
    intent: Update a WLAN guest portal template
    question: How do I change the text on the guest portal for a WLAN?
  phrasing_ops: 8
  slug: mist-orgs-wlans-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: ORg WxRules are a set of rules, restrictions, and settings that can be applied to WLANs within a specific WLAN Template. These policies determine how the devices and traffic are treated by the network
  name: Mist Orgs WxRules API
  phrasing_intents:
  - id: listOrgWxRules
    intent: List an organization's WxLAN rules
    question: Which WxLAN rules are configured for my organization?
  - id: createOrgWxRule
    intent: Create an organization WxLAN rule
    question: How do I block certain apps for users on my organization's wireless network?
  - id: deleteOrgWxRule
    intent: Delete an organization WxLAN rule
    question: How do I remove a WxLAN rule from my organization?
  - id: getOrgWxRule
    intent: Get an organization WxLAN rule
    question: What source tags and action does one WxLAN rule use?
  - id: updateOrgWxRule
    intent: Update an organization WxLAN rule
    question: How do I change the action of an existing WxLAN rule?
  phrasing_ops: 5
  slug: mist-orgs-wxrules-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wxtags are tags or groups that can be created and used within the Org. They are used to classify users and resources and can be applied to Access Points, WLAN configurations or WxRules within that sit
  name: Mist Orgs WxTags API
  phrasing_intents:
  - id: listOrgWxTags
    intent: List WxLAN tags in an organization
    question: Which WxLAN tags are configured in my organization?
  - id: createOrgWxTag
    intent: Create a WxLAN tag
    question: How do I create a WxLAN tag that matches clients by MAC address?
  - id: getOrgApplicationList
    intent: List WxLAN application names
    question: What application names can I use in WxLAN tags?
  - id: deleteOrgWxTag
    intent: Delete a WxLAN tag
    question: How do I remove a WxLAN tag I no longer use?
  - id: getOrgWxTag
    intent: Get a WxLAN tag
    question: What type and values does a specific WxLAN tag have?
  - id: updateOrgWxTag
    intent: Update a WxLAN tag
    question: How do I change the name of an existing WxLAN tag?
  - id: getOrgCurrentMatchingClientsOfAWxTag
    intent: List clients matching a WxLAN tag
    question: Which clients are currently matching a WxLAN tag?
  phrasing_ops: 7
  slug: mist-orgs-wxtags-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A WxLan Tunnel (WxTunnel) are used to create a secure connection between Juniper Mist Access Points and third-party VPN concentrators using protocols such as L2TPv3 or dmvpn. These tunnels allow for t
  name: Mist Orgs WxTunnels API
  phrasing_intents:
  - id: listOrgWxTunnels
    intent: List WxLAN tunnels in an organization
    question: Which WxLAN tunnels exist in my Mist organization?
  - id: createOrgWxTunnel
    intent: Create a WxLAN tunnel
    question: How do I set up a WxLAN tunnel between two sites?
  - id: deleteOrgWxTunnel
    intent: Delete a WxLAN tunnel
    question: How do I remove a WxLAN tunnel?
  - id: getOrgWxTunnel
    intent: Get a WxLAN tunnel
    question: What are the settings of one WxLAN tunnel?
  - id: updateOrgWxTunnel
    intent: Update a WxLAN tunnel
    question: How do I change the peers on an existing WxLAN tunnel?
  phrasing_ops: 5
  slug: mist-orgs-wxtunnels-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API calls related to the currently connected user account.
  name: Mist Self Account API
  phrasing_intents:
  - id: deleteSelf
    intent: Delete my own account and everything in it
    question: How do I permanently delete my own admin account?
  - id: getSelf
    intent: See who I am and which orgs and sites I can access
    question: Which org and sites does my admin account have access to?
  - id: updateSelf
    intent: Update my own account details
    question: How do I change my own email address?
  - id: getSelfLoginFailures
    intent: List my failed login attempts across all orgs
    question: How many failed logins have I had across all orgs?
  - id: updateSelfEmail
    intent: Change my account email
    question: How do I update the email on my own Mist admin account?
  - id: verifySelfEmail
    intent: Confirm a pending email change
    question: How do I confirm the new email address after requesting a change?
  - id: getSelfApiUsage
    intent: Check my own API usage
    question: How much API usage have I consumed?
  phrasing_ops: 7
  slug: mist-self-account-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API calls related to the alarm subscriptions for the currently connected user account.
  name: Mist Self Alarms API
  phrasing_intents:
  - id: listAlarmSubscriptions
    intent: List my self alarm subscriptions
    question: Which self alarm subscriptions do I have set up?
  phrasing_ops: 1
  slug: mist-self-alarms-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Like many other API providers, it's also possible to generate API Tokens to be used (in HTTP Header) for authentication. An API token ties to a Admin with equal or less privileges. **Notes:** * an API
  name: Mist Self API Token API
  phrasing_intents:
  - id: listApiTokens
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: createApiToken
    intent: Create an API token
    question: How do I generate a new API key?
  - id: deleteApiToken
    intent: Delete an API token
    question: How do I revoke an API token I no longer use?
  - id: getApiToken
    intent: Get an API token
    question: What name and last used time does a specific API token have?
  - id: updateApiToken
    intent: Rename or relabel an API token
    question: Can I rename an API token I already created?
  phrasing_ops: 5
  slug: mist-self-api-token-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API calls related to the audit logs subscriptions for the currently connected user account.
  name: Mist Self Audit Logs API
  phrasing_intents:
  - id: listSelfAuditLogs
    intent: List admin audit logs across all orgs
    question: What administrative actions has the current admin taken across all orgs?
  phrasing_ops: 1
  slug: mist-self-audit-logs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API calls related to Two Factor Authentication for the currently connected user account.
  name: Mist Self MFA API
  phrasing_intents:
  - id: generateSecretFor2faVerification
    intent: Get a secret key for 2FA
    question: How do I get the secret key for two-factor authentication?
  - id: verifyTwoFactor
    intent: Verify a two-factor code
    question: How do I confirm a one-time password from my authenticator app?
  phrasing_ops: 2
  slug: mist-self-mfa-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A Mist account can be linked to OAuth2 providers: 1. First, login with your Mist account 2. Obtain the Authorization URL for Linking 3. Obtain the authorization code by clicking / going through Author'
  name: Mist Self OAuth2 API
  phrasing_intents:
  - id: getOauth2UrlForLinking
    intent: Get the OAuth link URL for a provider
    question: How do I get the OAuth authorization URL to link my account with a provider?
  - id: linkOauth2MistAccount
    intent: Link my Mist account to an OAuth provider
    question: How do I link my Mist account to an OAuth provider with an authorization code?
  phrasing_ops: 2
  slug: mist-self-oauth2-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Advanced Anti Malware Profiles at the site level can be used to get the site derived profiles, meaning the org level configuration with the site variables resolved..
  name: Mist Sites Advanced Anti Malware Profiles API
  phrasing_intents:
  - id: listSiteAAMWProfilesDerived
    intent: List derived Sky ATP malware profiles for a site
    question: Which derived Advanced Anti Malware profiles are configured for a site?
  phrasing_ops: 1
  slug: mist-sites-advanced-anti-malware-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Alarms are triggered based on certain events. Alarms could be configured using an [Orgs Alarm Template]($h/Orgs%20Alarm%20Templates/_overview).
  name: Mist Sites Alarms API
  phrasing_intents:
  - id: AckSiteMultipleAlarms
    intent: Acknowledge several site alarms at once
    question: How do I acknowledge a batch of alarms on a site in one request?
  - id: ackSiteAllAlarms
    intent: Acknowledge all alarms on a site
    question: How do I acknowledge every alarm on a site at once?
  - id: countSiteAlarms
    intent: Count a site's alarms
    question: How many alarms are raised on a site?
  - id: searchSiteAlarms
    intent: Search a site's alarms
    question: How do I find alarms on a site by severity or type?
  - id: unackSiteMultipleAlarms
    intent: Unacknowledge several alarms at a site
    question: How do I clear the acknowledgement on many alarms at once?
  - id: unackSiteAllAlarms
    intent: Unacknowledge all alarms on a site
    question: How do I clear the acknowledgement on every alarm on a site at once?
  - id: ackSiteAlarm
    intent: Acknowledge an alarm at a site
    question: How do I acknowledge an alarm on a site?
  - id: unackSiteAlarm
    intent: Unacknowledge an alarm at a site
    question: How do I clear the acknowledgement on a single alarm?
  phrasing_ops: 10
  slug: mist-sites-alarms-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Sites Anomaly API from Mist — 3 operation(s) for sites anomaly.
  name: Mist Sites Anomaly API
  phrasing_intents:
  - id: getSiteAnomalyEventsForClient
    intent: List a client's anomaly events for a metric
    question: Which anomalies has a specific client triggered on my site?
  - id: getSiteAnomalyEventsForDevice
    intent: List a device's anomaly events for a metric
    question: What anomalies has a specific access point or radio triggered?
  - id: listSiteAnomalyEvents
    intent: List a site's anomaly events for a metric
    question: What anomalies has my whole site reported for a metric?
  phrasing_ops: 3
  slug: mist-sites-anomaly-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Antivirus Profiles at the site level can be used to get the site derived profiles, meaning the org level configuration with the site variables resolved..
  name: Mist Sites Antivirus Profiles API
  phrasing_intents:
  - id: listSiteAntivirusProfilesDerived
    intent: List antivirus profiles derived for a site
    question: Which antivirus profiles are derived for my site?
  phrasing_ops: 1
  slug: mist-sites-antivirus-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: AP Templates are defining Wi-Fi and AP settings that can be assigned to Access Points based on different types of rules. Site AP Templates are created and managed at the site level and can only be ref
  name: Mist Sites AP Templates API
  phrasing_intents:
  - id: listSiteApTemplatesDerived
    intent: List derived access point templates for a site
    question: Which derived access point templates exist for a site?
  phrasing_ops: 1
  slug: mist-sites-ap-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A site represents a project, a deployment. For MSP, it can be as small as a coffee shop or a five-star 600-room hotel. A site contains a set of Maps, Wlans, Policies, Zones.
  name: Mist Sites API
  phrasing_intents:
  - id: deleteSite
    intent: Delete a site
    question: How do I delete a site?
  - id: getSiteInfo
    intent: Get a site's configuration
    question: What name, address and timezone is configured for a site?
  - id: updateSiteInfo
    intent: Update a site's configuration
    question: How do I change a site's address or timezone?
  phrasing_ops: 3
  slug: mist-sites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Applications contains a list of applications users are interested in monitoring / routing / policing
  name: Mist Sites Applications API
  phrasing_intents:
  - id: listSiteApps
    intent: List the applications on a site
    question: Which applications are installed on a Mist site?
  phrasing_ops: 1
  slug: mist-sites-applications-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Asset Filter is a feature that allows users to define specific criteria or conditions to filter and display only certain assets based on their attributes or properties. Site Asset Filters are creat
  name: Mist Sites Asset Filters API
  phrasing_intents:
  - id: listSiteAssetFilters
    intent: List BLE asset filters on a site
    question: Which BLE asset filters are set up on my Mist site?
  - id: createSiteAssetFilter
    intent: Create a BLE asset filter on a site
    question: How do I alert on BLE beacons from a specific iBeacon UUID?
  - id: deleteSiteAssetFilter
    intent: Delete a BLE asset filter
    question: How do I remove a BLE asset filter from a site?
  - id: getSiteAssetFilter
    intent: Get a BLE asset filter
    question: What RSSI and MAC address does a particular asset filter use?
  - id: updateSiteAssetFilter
    intent: Update a BLE asset filter
    question: Can I change the RSSI threshold on an existing asset filter?
  phrasing_ops: 5
  slug: mist-sites-asset-filters-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Asset refers to any equipment or item that is being tracked and monitored using Bluetooth Low Energy (BLE) beacon tags. This requires the Asset Visibility subscription.
  name: Mist Sites Assets API
  phrasing_intents:
  - id: listSiteAssets
    intent: List BLE assets on a site
    question: What BLE beacons are deployed at a site?
  - id: createSiteAsset
    intent: Add a BLE asset to a site
    question: How do I add a BLE beacon to a site?
  - id: importSiteAssets
    intent: Import BLE assets into a site
    question: Can I bulk import BLE beacons into a site?
  - id: deleteSiteAsset
    intent: Delete a BLE asset from a site
    question: How do I remove a beacon from a site?
  - id: getSiteAsset
    intent: Get a BLE asset on a site
    question: What MAC and map is a specific site asset on?
  - id: updateSiteAsset
    intent: Update a BLE asset on a site
    question: Can I rename a beacon already on a site?
  - id: deleteSiteAssetImage
    intent: Remove an image from a BLE asset
    question: How do I delete the photo on a beacon asset?
  - id: attachSiteAssetImage
    intent: Attach an image to a BLE asset
    question: Can I add a photo to a beacon asset?
  phrasing_ops: 8
  slug: mist-sites-assets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Auto Map Assignment allows devices to be automatically assigned to maps based on their location data. These API calls can be used to manage, apply, and clear auto map assignments for devices at the si
  name: Mist Sites Auto Map Assignment API
  phrasing_intents:
  - id: applySiteAutoMapAssignment
    intent: Accept auto map assignments for a site
    question: How do I accept the automatically suggested map assignments for my site?
  - id: cancelSiteAutoMapAssignment
    intent: Cancel an in-progress auto map assignment
    question: How do I stop auto map assignment that is already running?
  - id: getSiteAutoMapAssignmentStatus
    intent: Check the auto map assignment status
    question: What is the current status of auto map assignment for my site?
  - id: startSiteAutoMapAssignment
    intent: Start auto map assignment for a site
    question: How do I kick off automatic map assignment for my site?
  - id: clearSiteAutoMapAssignment
    intent: Clear auto map assignments without applying them
    question: How do I reject auto map assignment results without applying them?
  phrasing_ops: 5
  slug: mist-sites-auto-map-assignment-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Sites Beacons API from Mist — 2 operation(s) for sites beacons.
  name: Mist Sites Beacons API
  phrasing_intents:
  - id: listSiteBeacons
    intent: List beacons at a site
    question: Which iBeacons are placed at a Mist site?
  - id: createSiteBeacon
    intent: Place a beacon at a site
    question: How do I add an iBeacon to a site?
  - id: deleteSiteBeacon
    intent: Remove a beacon from a site
    question: How do I remove a beacon from a site?
  - id: getSiteBeacon
    intent: Get a site beacon's details
    question: What type and power is a specific beacon at a site?
  - id: updateSiteBeacon
    intent: Update a site beacon
    question: How do I change an existing beacon's power or position?
  phrasing_ops: 5
  slug: mist-sites-beacons-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC Clients are devices connected to the network and authenticated by Juniper Mist Access Assurance.
  name: Mist Sites Clients - NAC API
  phrasing_intents:
  - id: countSiteNacClients
    intent: Count NAC clients on a site
    question: How many NAC clients are on my site?
  - id: countSiteNacClientEvents
    intent: Count NAC client events on a site
    question: How many NAC client events happened on my site?
  - id: searchSiteNacClientEvents
    intent: Search NAC client events on a site
    question: What NAC events happened on my site, like re-authentication or VLAN changes?
  - id: searchSiteNacClients
    intent: Search NAC clients on a site
    question: Which devices are connected to my site's network?
  - id: sendSiteNacClientCoA
    intent: Send a change-of-authorization to a NAC client
    question: How do I force a client on my site to re-authenticate?
  phrasing_ops: 5
  slug: mist-sites-clients-nac-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: WAN Clients are devices connected to a Juniper SRX or SSX gateway monitor or managed by Mist
  name: Mist Sites Clients - Wan API
  phrasing_intents:
  - id: countSiteWanClientEvents
    intent: Count WAN client events at a site
    question: How many WAN client events happened at a site in a time range?
  - id: countSiteWanClients
    intent: Count WAN clients at a site
    question: How many WAN clients are connected at a site?
  - id: searchSiteWanClientEvents
    intent: Search WAN client events at a site
    question: Which WAN client events happened at a site for a given MAC address?
  - id: searchSiteWanClients
    intent: Search WAN clients at a site
    question: Which WAN clients are connected at a site?
  phrasing_ops: 4
  slug: mist-sites-clients-wan-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wired Clients are Wired devices connected to a Juniper switch monitored or managed by Mist.
  name: Mist Sites Clients - Wired API
  phrasing_intents:
  - id: countSiteWiredClients
    intent: Count wired clients on a site
    question: How many wired clients are connected to my Mist site?
  - id: searchSiteWiredClients
    intent: Search wired clients on a site
    question: Which wired clients are connected to my site right now?
  phrasing_ops: 2
  slug: mist-sites-clients-wired-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wireless Clients are Wi-Fi devices connected to a Juniper Mist Access Point.
  name: Mist Sites Clients - Wireless API
  phrasing_intents:
  - id: countSiteWirelessClients
    intent: Count wireless clients at a site
    question: How many wireless clients are connected to my site right now?
  - id: countSiteWirelessClientEvents
    intent: Count wireless client events at a site
    question: How many wireless client association or disassociation events happened at my site?
  - id: searchSiteWirelessClientEvents
    intent: Search wireless client events at a site
    question: What association or disassociation events happened to a client at my site?
  - id: searchSiteWirelessClients
    intent: Search wireless clients at a site
    question: Which wireless clients are connected to my site?
  - id: countSiteWirelessClientSessions
    intent: Count wireless client sessions at a site
    question: How many wireless client sessions has my site had?
  - id: searchSiteWirelessClientSessions
    intent: Search wireless client sessions at a site
    question: Which wireless client sessions happened at my site?
  - id: getSiteEventsForClient
    intent: List events for one wireless client
    question: What events happened to a specific wireless client at my site?
  phrasing_ops: 7
  slug: mist-sites-clients-wireless-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Device Profiles at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved..
  name: Mist Sites Device Profiles API
  phrasing_intents:
  - id: listSiteDeviceProfilesDerived
    intent: List a site's derived device profiles
    question: What device profiles are derived for a site?
  phrasing_ops: 1
  slug: mist-sites-device-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Mist provides many ways (device_type specific template, site template, device profile, per-device) to configure devices for different kind of scenarios. The precedence goes from most specific to least
  name: Mist Sites Devices API
  phrasing_intents:
  - id: listSiteDevices
    intent: List devices in a site
    question: Which access points and gateways are in my site?
  - id: countSiteDeviceConfigHistory
    intent: Count device config history entries
    question: How many times has a device's configuration changed in a time range?
  - id: searchSiteDeviceConfigHistory
    intent: Search device config history
    question: What configuration changes were made to a device over time?
  - id: countSiteDevices
    intent: Count devices at a site
    question: How many MX Edge devices are at one of my sites?
  - id: countSiteDeviceEvents
    intent: Count device events in a site
    question: How many device events happened in my site?
  - id: searchSiteDeviceEvents
    intent: Search device events in a site
    question: What events have happened on a device in my site?
  - id: exportSiteDevices
    intent: Export device inventory for a site
    question: Can I download the device inventory for a site?
  - id: setSiteDevicesGbpTag
    intent: Set a GBP tag on several devices
    question: How do I tag a batch of devices with a Group-Based Policy tag?
  phrasing_ops: 16
  slug: mist-sites-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Call for 3rd party devices
  name: Mist Sites Devices - Others API
  phrasing_intents:
  - id: listSiteOtherDevices
    intent: List third-party devices discovered outside the inventory
    question: Which third-party devices, like printers or IP cameras, have been discovered in my site but not managed by Mist?
  - id: countSiteOtherDeviceEvents
    intent: Count third-party device events in a site
    question: How many third-party device events happened in my site over a time range?
  - id: searchSiteOtherDeviceEvents
    intent: Search third-party device events at a site
    question: Can I search third-party device events at my site by MAC address?
  phrasing_ops: 3
  slug: mist-sites-devices-others-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to manage (form/delete) the SRX/SSR Clusters
  name: Mist Sites Devices - WAN Cluster API
  phrasing_intents:
  - id: deleteSiteDeviceHaCluster
    intent: Delete an HA cluster
    question: How do I tear down an HA cluster on a device?
  - id: GetSiteDeviceHaClusterNode
    intent: Get the HA cluster status of a device
    question: Is my device part of an HA cluster?
  - id: createSiteDeviceHaCluster
    intent: Create an HA cluster between two gateways
    question: How do I cluster two gateways into an HA cluster?
  phrasing_ops: 3
  slug: mist-sites-devices-wan-cluster-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to the Juniper Switches managed by Mist
  name: Mist Sites Devices - Wired API
  phrasing_intents:
  - id: deleteSiteLocalSwitchPortConfig
    intent: Clear a switch port's local overrides
    question: How do I remove local port overrides and fall back to the device plan?
  - id: updateSiteLocalSwitchPortConfig
    intent: Override a switch port's local config
    question: How do I change a switch port's VLAN or PoE settings without touching the switch?
  phrasing_ops: 2
  slug: mist-sites-devices-wired-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to the Juniper Switches Virtual Chassis managed by Mist
  name: Mist Sites Devices - Wired - Virtual Chassis API
  phrasing_intents:
  - id: changeSiteSwitchVcPortMode
    intent: Change a switch's VCP port mode
    question: How do I change a switch's VCP port mode to network or VCP?
  - id: deleteSiteVirtualChassis
    intent: Convert VC switches back to standalone
    question: How do I turn a virtual chassis back into standalone switches?
  - id: getSiteDeviceVirtualChassis
    intent: Get a switch's virtual chassis status
    question: What is the virtual chassis topology and stats for a switch?
  - id: createSiteVirtualChassis
    intent: Form a virtual chassis from switches
    question: How do I form a virtual chassis from several switches?
  - id: updateSiteVirtualChassisMember
    intent: Add or reconfigure a switch in a virtual chassis
    question: How do I add a switch to a virtual chassis at a site?
  - id: convertSiteVirtualChassisToVirtualMac
    intent: Convert an FPC0-based VC to virtual MAC
    question: How do I convert an FPC0-based VC to a virtual MAC VC?
  - id: setSiteVcPort
    intent: Set or delete ports on a VC switch
    question: How do I set or delete ports on a switch that is part of a VC?
  phrasing_ops: 7
  slug: mist-sites-devices-wired-virtual-chassis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to the Mist Access Points
  name: Mist Sites Devices - Wireless API
  phrasing_intents:
  - id: listSiteDeviceRadioChannels
    intent: List allowed wireless channels per width
    question: Which Wi-Fi channels are allowed on my access points in a given country?
  - id: getSiteDeviceIotPort
    intent: Read IoT pin states on a device
    question: What state are the IoT output pins on my access point in?
  - id: setSiteDeviceIotPort
    intent: Set IoT pin states on a device
    question: How do I turn IoT pins on my access point on or off?
  - id: enableSiteDeviceZigbeeJoin
    intent: Allow Zigbee devices to join a device
    question: How do I let Zigbee end devices join my access point for a while?
  phrasing_ops: 4
  slug: mist-sites-devices-wireless-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Site events are issues or incidents that affect site-assigned access points (aps) and radius, dhcp, and dns servers. They can be investigated and monitored using the insights dashboard in the juniper '
  name: Mist Sites Events API
  phrasing_intents:
  - id: listSiteRoamingEvents
    intent: List fast roaming events for a site
    question: How often do clients roam between access points at my site?
  - id: countSiteSystemEvents
    intent: Count a site's system events
    question: How many system events has my site generated?
  - id: searchSiteSystemEvents
    intent: Search a site's system events
    question: What system events happened at my site over a time range?
  phrasing_ops: 3
  slug: mist-sites-events-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: EVPN allows an alternative but more efficient LAN architecture utilizing VxLAN / MP-BGP - separating control plane (MAC / IP Learning) from forwarding plane. In our implementation, following the steps
  name: Mist Sites EVPN Topologies API
  phrasing_intents:
  - id: listSiteEvpnTopologies
    intent: List a site's EVPN topologies
    question: Which EVPN topologies exist for a campus site?
  - id: createSiteEvpnTopology
    intent: Create an EVPN topology for a site
    question: How do I build an EVPN topology for a campus fabric?
  - id: deleteSiteEvpnTopology
    intent: Delete an EVPN topology
    question: How do I remove an EVPN topology from a site?
  - id: getSiteEvpnTopology
    intent: Get one EVPN topology
    question: What switches and options make up a specific EVPN topology?
  - id: updateSiteEvpnTopology
    intent: Update an EVPN topology
    question: Can I change the switches in an existing EVPN topology?
  phrasing_ops: 5
  slug: mist-sites-evpn-topologies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Gateway Templates at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved..
  name: Mist Sites Gateway Templates API
  phrasing_intents:
  - id: listSiteGatewayTemplatesDerived
    intent: List a site's derived gateway templates
    question: Which derived gateway templates does a site have?
  phrasing_ops: 1
  slug: mist-sites-gateway-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Guests are users who are accessing the wi-fi network as a temporary or non-permanent visitor.
  name: Mist Sites Guests API
  phrasing_intents:
  - id: listSiteAllGuestAuthorizations
    intent: List guest authorizations on a site
    question: Which guests have been authorized to connect to my site?
  - id: countSiteGuestAuthorizations
    intent: Count guest authorizations on a site
    question: How many guests have been authorized on my site?
  - id: listSiteAllGuestAuthorizationsDerived
    intent: List derived guest authorizations on a site
    question: What guest authorizations are derived from other sites on my site?
  - id: searchSiteGuestAuthorization
    intent: Search guest authorizations on a site
    question: Which guests connected to a particular SSID on my site?
  - id: deleteSiteGuestAuthorization
    intent: Delete a guest authorization
    question: How do I revoke a guest's Wi-Fi access?
  - id: getSiteGuestAuthorization
    intent: Get one guest authorization
    question: What are the details of a specific guest authorization on my site?
  - id: updateSiteGuestAuthorization
    intent: Update a guest authorization
    question: How do I extend a guest's authorization time?
  phrasing_ops: 7
  slug: mist-sites-guests-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the IDP Profiles at the site level can be used to get the site derived profiles, meaning the org level configuration with the site variables resolved..
  name: Mist Sites IDP Profiles API
  phrasing_intents:
  - id: listSiteIdpProfilesDerived
    intent: List derived IDP profiles for a site
    question: Which identity provider profiles are derived for my Mist site?
  phrasing_ops: 1
  slug: mist-sites-idp-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Insights is a feature that provides an overview of network experience across the entire site, access points, or clients. It offers useful information about current conditions, such as telemetry data f
  name: Mist Sites Insights API
  phrasing_intents:
  - id: getSiteInsightMetrics
    intent: Get site-wide insight metrics
    question: How many clients and access points does my site have?
  - id: getSiteInsightMetricsForAP
    intent: Get insight metrics for an access point
    question: How is a specific access point performing?
  - id: getSiteInsightMetricsForClient
    intent: Get insight metrics for a client
    question: What is a specific client's top application usage?
  - id: getSiteInsightMetricsForDevice
    intent: Get insight metrics for a device port
    question: How much traffic is flowing through a switch port?
  - id: getSiteInsightMetricsForGateway
    intent: Get insight metrics for a gateway port
    question: How is a gateway's port performing?
  - id: getSiteInsightMetricsForMxEdge
    intent: Get insights for an MxEdge device
    question: How do I pull insights for a specific MxEdge device in my network?
  - id: getSiteInsightMetricsForSwitch
    intent: Get insight metrics for a switch port
    question: How much traffic is a switch port carrying?
  phrasing_ops: 7
  slug: mist-sites-insights-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'JSE stands for Juniper Secure Edge and it is a feature within the Mist UI that allows customers to configure Secure Cloud Connectors. With JSE, users can establish a tunnel via IPSec protocol and use '
  name: Mist Sites JSE API
  phrasing_intents:
  - id: getSiteJseInfo
    intent: List JSE orgs for a site
    question: Which JSE organisations are linked to my site?
  phrasing_ops: 1
  slug: mist-sites-jse-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Licenses at the site level can be used to get license usages for a specific site.
  name: Mist Sites Licenses API
  phrasing_intents:
  - id: getSiteLicenseUsage
    intent: See how many licenses a site needs
    question: How many licenses does a site need based on its enabled features?
  phrasing_ops: 1
  slug: mist-sites-licenses-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Location Diagnostics allows users to retrieve and analyze coverage and performance data for mist access points (aps) and devices.
  name: Mist Sites Location API
  phrasing_intents:
  - id: getSiteBeamCoverageOverview
    intent: Get beam coverage for a site
    question: How strong is the beam coverage at a site over a time range?
  - id: getSiteMachineLearningCurrentStat
    intent: Get current ML stats for a site
    question: What are the current machine learning model parameters for a site?
  - id: getSiteDefaultPlfForModels
    intent: Get default path-loss factors for models
    question: What default path-loss factors do the location models use?
  - id: clearSiteMlOverwriteForDevice
    intent: Clear ML overwrite for a device
    question: How do I stop forcing a device's ML model parameters?
  - id: overwriteSiteMlForDevice
    intent: Overwrite ML for a device
    question: Can I force a device's ML model parameters to a new value?
  - id: clearSiteMlOverwriteForMap
    intent: Clear ML overwrite for a map
    question: How do I stop forcing a map's ML model parameters?
  - id: overwriteSiteMlForMap
    intent: Overwrite ML for a map
    question: Can I overwrite the ML model for an entire map?
  - id: resetSiteMlStatsByMap
    intent: Reset ML stats for a map
    question: Can I reset the machine learning statistics for a map?
  phrasing_ops: 8
  slug: mist-sites-location-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Map Stacks are a way to group multiple maps together within a site, typically representing different floors or levels in a building. Map Stacks help organize and manage floorplans for multi-story buil
  name: Mist Sites Map Stacks API
  phrasing_intents:
  - id: listSiteMapStacks
    intent: List a site's map stacks
    question: What map stacks exist on my site?
  - id: createSiteMapStack
    intent: Create a map stack on a site
    question: How do I create a map stack for a site?
  phrasing_ops: 2
  slug: mist-sites-map-stacks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Site Map is a visual representation of the layout and structure of a location, such as a building or campus. It includes accurate information about the placement, positions, heights, and orientation
  name: Mist Sites Maps API
  phrasing_intents:
  - id: listSiteMaps
    intent: List a site's maps
    question: Which maps exist for a site?
  - id: createSiteMap
    intent: Create a site map
    question: How do I add a new map to a site?
  - id: startSiteMapsAutoGeofence
    intent: Auto-generate geofences for all site maps
    question: Can Mist auto-detect building exteriors on every map of a site?
  - id: importSiteMaps
    intent: Import floorplan files into a site
    question: How do I import an Ekahau or iBwave floorplan into a site?
  - id: deleteSiteMap
    intent: Delete a site map
    question: How do I remove a map from a site?
  - id: getSiteMap
    intent: Get a site map
    question: What are the details of one site map?
  - id: updateSiteMap
    intent: Update a site map
    question: How do I change the name or orientation of an existing map?
  - id: startSiteMapAutoGeofence
    intent: Auto-generate geofences on one map
    question: Can Mist auto-detect the building outline on a single map?
  phrasing_ops: 13
  slug: mist-sites-maps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: '### AP Auto-Placement AP Auto-Placement is a feature in Juniper Mist wireless assurance that automatically determines and sets the positions of Access Points (APs) on a floorplan. It saves time and si'
  name: Mist Sites Maps - Auto-placement API
  phrasing_intents:
  - id: acceptSiteApLocalizationData
    intent: Accept cached auto placement or orientation
    question: How do I accept the cached auto placement values for a map?
  - id: deleteSiteApAutoOrientation
    intent: Stop auto orientation for a map
    question: Can I turn off auto orientation on a site map?
  - id: getSiteApAutoOrientation
    intent: Check auto orientation status
    question: Is auto orientation running on a map?
  - id: startSiteApAutoOrientation
    intent: Start auto orientation
    question: How do I trigger auto orientation on a map?
  - id: deleteSiteApAutoplacement
    intent: Stop auto placement for a map
    question: Can I stop auto placement from choosing device locations on a map?
  - id: getSiteApAutoPlacement
    intent: Check auto placement status
    question: Is auto placement done on a map?
  - id: runSiteApAutoplacement
    intent: Start auto placement
    question: How do I trigger auto placement on a map?
  - id: clearSiteApAutoOrient
    intent: Clear auto orientation values
    question: How do I destroy the auto orientations of a map?
  phrasing_ops: 10
  slug: mist-sites-maps-auto-placement-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The auto zones service is a map parsing service that uses map image data to suggest spaces to designate as location zones.
  name: Mist Sites Maps - Auto-Zone API
  phrasing_intents:
  - id: deleteSiteMapAutoZone
    intent: Stop the auto zones service on a map
    question: Can I turn off auto zones on a map that is still processing?
  - id: getSiteMapAutoZoneStatus
    intent: Check the auto zones service status for a map
    question: Is the auto zones service running for my map?
  - id: startSiteMapAutoZone
    intent: Start the auto zones service on a map
    question: How do I kick off auto zones on a map that has an image?
  phrasing_ops: 3
  slug: mist-sites-maps-auto-zone-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Marvis Config Actions are config changes injected by Marvis into network devices. These actions can be searched, counted, deleted, and given feedback.
  name: Mist Sites Marvis Configs API
  phrasing_intents:
  - id: countSiteMarvisConfigActions
    intent: Count Marvis config actions on a site
    question: How many Marvis config actions has a site received?
  - id: searchSiteMarvisConfigActions
    intent: Search Marvis config actions on a site
    question: Which Marvis config actions were applied to a site?
  - id: deleteSiteMarvisConfigAction
    intent: Delete a Marvis config action
    question: Can I remove a Marvis config action from a site?
  - id: submitSiteMarvisConfigFeedback
    intent: Mark a Marvis config action as invalid
    question: Can I tell Marvis a config action was invalid?
  phrasing_ops: 4
  slug: mist-sites-marvis-configs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: MxEdges (Mist Edges) at the site level are deployed to tunnel traffic at each site due to network constraints or security concerns. They can be assigned to a specific site and configured to provide tu
  name: Mist Sites MxEdges API
  phrasing_intents:
  - id: listSiteMxEdges
    intent: List Mist Edges at a site
    question: Which Mist Edges are deployed at my site?
  - id: countSiteMxEdgeEvents
    intent: Count Mist Edge events by attribute
    question: How many Mist Edge events happened on a site in a time window?
  - id: searchSiteMistEdgeEvents
    intent: Search Mist Edge events at a site
    question: What Mist Edge events happened at my site last week?
  - id: deleteSiteMxEdge
    intent: Delete a Mist Edge at a site
    question: How do I remove a Mist Edge from my site?
  - id: getSiteMxEdge
    intent: Get a Mist Edge at a site
    question: What are the settings of one Mist Edge at my site?
  - id: updateSiteMxEdge
    intent: Update a Mist Edge at a site
    question: How do I rename a Mist Edge at my site?
  - id: uploadSiteMxEdgeSupportFiles
    intent: Upload support files for a Mist Edge
    question: How do I upload a support file for a Mist Edge at my site?
  phrasing_ops: 7
  slug: mist-sites-mxedges-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The NAC IDP allows users to integrate with various Identity Providers (IDPs) to enhance authentication and access control. Admins can configure identity providers such as microsoft EntraID, okta workf
  name: Mist Sites NAC Fingerprints API
  phrasing_intents:
  - id: countSiteClientFingerprints
    intent: Count client fingerprints at a site
    question: How many unique client fingerprints have been seen at my site?
  - id: searchSiteClientFingerprints
    intent: Search client fingerprints at a site
    question: Which devices have fingerprinted at my site?
  phrasing_ops: 2
  slug: mist-sites-nac-fingerprints-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Network Templates at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved.
  name: Mist Sites Network Templates API
  phrasing_intents:
  - id: listSiteNetworkTemplatesDerived
    intent: List derived network templates for a site
    question: Which network templates are derived for a site?
  phrasing_ops: 1
  slug: mist-sites-network-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Networks at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved.
  name: Mist Sites Networks API
  phrasing_intents:
  - id: listSiteNetworksDerived
    intent: List derived networks of a site
    question: Which derived networks exist on a Mist site?
  phrasing_ops: 1
  slug: mist-sites-networks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A multi PSK (Pre-Shared Key) is a feature that allows the use of multiple PSKs for securing network connections. It provides a simple and comprehensive way to onboard client devices without relying on
  name: Mist Sites Psks API
  phrasing_intents:
  - id: listSitePsks
    intent: List a site's PSKs
    question: What pre-shared keys are set up on my Mist site?
  - id: createSitePsk
    intent: Create a PSK for a site SSID
    question: How do I create a pre-shared key for a guest WLAN?
  - id: updateSiteMultiplePsks
    intent: Update several PSKs on a site at once
    question: Can I change many site PSKs in one request?
  - id: importSitePsks
    intent: Import PSKs from a CSV or JSON file
    question: Can I bulk import pre-shared keys from a CSV file?
  - id: deleteSitePsk
    intent: Delete a site PSK
    question: How do I remove a pre-shared key from a site?
  - id: getSitePsk
    intent: Get a site PSK
    question: What passphrase and expiry does a specific site PSK have?
  - id: updateSitePsk
    intent: Update a site PSK
    question: How do I rotate the passphrase of a site PSK?
  phrasing_ops: 7
  slug: mist-sites-psks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the RF Templates at the site level can be used to get the site derived configuration, meaning the org level configuration with the site variables resolved..
  name: Mist Sites RF Templates API
  phrasing_intents:
  - id: listSiteRfTemplatesDerived
    intent: List a site's derived RF templates
    question: Which RF templates are derived for a site?
  phrasing_ops: 1
  slug: mist-sites-rf-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Rf Diags is a feature in Juniper Mist location services that allows users to replay recorded sessions of the RF (radio frequency) environment. It enables users to gain an understanding of current issu
  name: Mist Sites Rfdiags API
  phrasing_intents:
  - id: getSiteSiteRfdiagRecording
    intent: List RF Glass recordings for a site
    question: What RF Glass recordings have been captured at a site recently?
  - id: startSiteRecording
    intent: Start an RF Glass recording
    question: How do I start an RF Glass recording for a device at a site?
  - id: deleteSiteRfdiagRecording
    intent: Delete an RF Glass recording
    question: How do I delete an RF Glass recording?
  - id: getSiteRfdiagRecording
    intent: Get an RF Glass recording
    question: What are the details of one RF Glass recording?
  - id: updateSiteRfdiagRecording
    intent: Update an RF Glass recording
    question: Can I rename an RF Glass recording or change its duration?
  - id: downloadSiteRfdiagRecording
    intent: Download an RF Glass recording
    question: How do I download the raw events of an RF Glass recording?
  - id: stopSiteRfdiagRecording
    intent: Stop an active RF Glass recording
    question: How do I stop an RF Glass recording that is still in progress?
  phrasing_ops: 7
  slug: mist-sites-rfdiags-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Rogues are unauthorized wireless access points that are installed on a network without authorization. They can be connected to the LAN via an ethernet cable, similar to a pc, and are typically set up '
  name: Mist Sites Rogues API
  phrasing_intents:
  - id: listSiteRogueAPs
    intent: List rogue access points at a site
    question: Which rogue access points have been seen at my site?
  - id: listSiteRogueClients
    intent: List rogue clients seen at a site
    question: Which rogue clients have connected to rogue access points at my site?
  - id: countSiteRogueEvents
    intent: Count rogue events by attribute
    question: How many rogue events were seen at my site, grouped by AP or channel?
  - id: searchSiteRogueEvents
    intent: Search rogue events at a site
    question: Which rogue access points have been seen at my site, and which clients connected to them?
  - id: getSiteRogueAP
    intent: Get details of one rogue access point
    question: What details are recorded for a specific rogue access point?
  phrasing_ops: 5
  slug: mist-sites-rogues-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: RRM, or Radio Resource Management, is a tool used by large multi-site organizations to efficiently manage their RF spectrum. It involves making decisions on channel and power settings for access point
  name: Mist Sites RRM API
  phrasing_intents:
  - id: getSiteChannelScores
    intent: Get 802.11 channel scores for a band
    question: What channel scores does RRM report for a band at my site?
  - id: getSiteCurrentChannelPlanning
    intent: Get current RRM channel planning
    question: What channel plan is RRM currently using at my site?
  - id: getSiteCurrentRrmConsiderations
    intent: Get RRM considerations for an AP band
    question: Why is RRM considering a channel change on a specific access point?
  - id: listSiteRrmEvents
    intent: List RRM events at a site
    question: What RRM events have happened at my site?
  - id: listSiteCurrentRrmNeighbors
    intent: List RRM-observed neighbors on a band
    question: Which neighboring access points has RRM seen on a band?
  phrasing_ops: 5
  slug: mist-sites-rrm-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: RSSI Zones are zones based on the RSSI (Received Signal Strength Indicator, i.e. the power of the signal received by the Access Points from the Wireless Clients).
  name: Mist Sites RSSI Zones API
  phrasing_intents:
  - id: listSiteRssiZones
    intent: List RSSI zones at a site
    question: Which RSSI zones are defined for my site?
  - id: createSiteRssiZone
    intent: Create an RSSI zone
    question: How do I define a zone based on RSSI values?
  - id: deleteSiteRssiZone
    intent: Delete an RSSI zone
    question: How do I remove an RSSI zone?
  - id: getSiteRssiZone
    intent: Get an RSSI zone
    question: What RSSI values define a particular zone?
  - id: updateSiteRssiZone
    intent: Update an RSSI zone
    question: Can I change the RSSI values a zone covers?
  phrasing_ops: 5
  slug: mist-sites-rssi-zones-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Sky ATP Secintel Profile
  name: Mist Sites SecIntel Profiles API
  phrasing_intents:
  - id: listSiteSecIntelProfilesDerived
    intent: List derived security profiles for a site
    question: Which derived Sky-ATP security profiles are applied to a site?
  phrasing_ops: 1
  slug: mist-sites-secintel-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Service Policies at the site level can be used to get the site derived configuration, meaning the merge between the site level configuration and the org level configuration.
  name: Mist Sites Service Policies API
  phrasing_intents:
  - id: listSiteServicePoliciesDerived
    intent: List a site's derived service policies
    question: What service policies apply to a site once its variables are resolved?
  phrasing_ops: 1
  slug: mist-sites-service-policies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Service represents an a traffic destination or an application that network users connect to. They are associated with users and networks and are used in application policies to permit or deny access
  name: Mist Sites Services API
  phrasing_intents:
  - id: listSiteServicesDerived
    intent: List derived services for a site
    question: Which derived services are running on my site?
  - id: countSiteServicePathEvents
    intent: Count service path events
    question: How many service path events happened on a site?
  - id: searchSiteServicePathEvents
    intent: Search service path events
    question: What caused a service path to go down on my site?
  phrasing_ops: 3
  slug: mist-sites-services-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site settings refer to the configuration and management of of site within a Mist Organization. These settings include access point settings, firmware upgrade schedules, and various features such as lo
  name: Mist Sites Setting API
  phrasing_intents:
  - id: getSiteSetting
    intent: Get a site's wireless settings
    question: What Wi-Fi and radio settings are configured on a site?
  - id: updateSiteSettings
    intent: Update a site's wireless settings
    question: How do I change the Wi-Fi settings on a site?
  - id: deleteSiteWirelessClientsBlocklist
    intent: Clear a site's wireless client blacklist
    question: How do I clear the wireless client blacklist on a site?
  - id: createSiteWirelessClientsBlocklist
    intent: Block wireless clients on a site
    question: How do I block certain MAC addresses from connecting to a site?
  - id: getSiteSettingDerived
    intent: Get a site's merged settings
    question: What settings does a site actually use after merging org and site configs?
  - id: deleteSiteWatchedStations
    intent: Clear a site's watched stations list
    question: How do I stop watching wireless clients on a site?
  - id: createSiteWatchedStations
    intent: Watch specific wireless clients on a site
    question: How do I monitor certain MAC addresses on a site?
  - id: deleteSiteWirelessClientsAllowlist
    intent: Clear a site's wireless client whitelist
    question: How do I clear the wireless client whitelist on a site?
  phrasing_ops: 9
  slug: mist-sites-setting-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Site Templates at the site level can be used to get the site derived configuration, meaning the org level configuration with the site variables resolved..
  name: Mist Sites Site Templates API
  phrasing_intents:
  - id: listSiteSiteTemplatesDerived
    intent: List derived site templates for a site
    question: Which site templates were derived for my site?
  phrasing_ops: 1
  slug: mist-sites-site-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SkyATP is a cloud-based solution that provides advanced threat protection for network security. It allows security analysts to update their defense against new attack techniques in real-time and distr
  name: Mist Sites Skyatp API
  phrasing_intents:
  - id: countSiteSkyatpEvents
    intent: Count SkyATP events by attribute
    question: How many SkyATP events happened at my site?
  - id: searchSiteSkyatpEvents
    intent: Search SkyATP events
    question: How do I search SkyATP events for a device MAC?
  phrasing_ops: 2
  slug: mist-sites-skyatp-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site SLEs, or Service-Level Expectations, are metrics used to monitor and report on the user experience of a Wireless, Wired or Wan network. They are generated through data science and machine learnin
  name: Mist Sites SLEs API
  phrasing_intents:
  - id: getSiteSleClassifierDetails
    intent: Get details for an SLE classifier (deprecated)
    question: Is the old SLE classifier details endpoint deprecated?
  - id: getSiteSleClassifierSummaryTrend
    intent: Get an SLE classifier trend
    question: How has a wireless SLE classifier like bad-threshold been performing over time?
  - id: listSiteSleMetricClassifiers
    intent: List classifiers for an SLE metric
    question: Which classifiers exist for an SLE metric like latency at a site?
  - id: getSiteSleHistogram
    intent: Get an SLE histogram
    question: What does the distribution of a site's latency look like over time?
  - id: getSiteSleImpactSummary
    intent: Get SLE impact summary
    question: Which wireless clients are most affected by a bad-threshold classifier?
  - id: listSiteSleImpactedApplications
    intent: List applications affected by a WAN SLE
    question: Which WAN application connections see the most SLE impact?
  - id: listSiteSleImpactedAps
    intent: List wireless APs affected by a SLE
    question: Which access points are most affected by a bad-threshold classifier on a wireless metric?
  - id: listSiteSleImpactedChassis
    intent: List switches and WAN gateways affected by a SLE
    question: Which chassis are most affected by a wired SLE classifier?
  phrasing_ops: 19
  slug: mist-sites-sles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Spectrum Analysis feature provides insights into the radio frequency environment, helping to identify interference and optimize wireless network performance. It allows users to monitor and analyze
  name: Mist Sites Spectrum Analysis API
  phrasing_intents:
  - id: getSiteRunningSpectrumAnalysis
    intent: Get the spectrum analysis in progress at a site
    question: Is a spectrum analysis currently running at my site?
  - id: initiateSiteAnalyzeSpectrum
    intent: Start a spectrum analysis at a site
    question: How do I start a spectrum scan on a site?
  - id: listSiteSpectrumAnalysis
    intent: List past spectrum analyses at a site
    question: What spectrum analyses have run at a site?
  phrasing_ops: 3
  slug: mist-sites-spectrum-analysis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The stats are providing access to raw data about a specific type of entities.
  name: Mist Sites Stats API
  phrasing_intents:
  - id: getSiteStats
    intent: Get a site's stats
    question: How do I get the stats for one Mist site?
  phrasing_ops: 1
  slug: mist-sites-stats-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve the stats of the Applications used on side
  name: Mist Sites Stats - Apps API
  phrasing_intents:
  - id: countSiteApps
    intent: Count applications by attribute
    question: How many applications are running on a site, grouped by category?
  phrasing_ops: 1
  slug: mist-sites-stats-apps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Sites Stats - Assets API from Mist — 7 operation(s) for sites stats - assets.
  name: Mist Sites Stats - Assets API
  phrasing_intents:
  - id: listSiteAssetsStats
    intent: List asset statistics for a site
    question: How many BLE assets were seen at my site over the last week?
  - id: countSiteAssets
    intent: Count assets by a distinct attribute
    question: How many unique iBeacon UUIDs are seen at my site?
  - id: searchSiteAssets
    intent: Search asset statistics with filters
    question: Which iBeacon UUIDs have been seen at my site recently?
  - id: getSiteAssetStats
    intent: Get statistics for one asset
    question: What does the statistics history look like for a single asset?
  - id: listSiteDiscoveredAssets
    intent: List BLE assets not matched to an asset
    question: Which BLE devices did my site detect but aren't defined as assets?
  - id: getSiteAssetsOfInterest
    intent: List assets matching an asset or asset filter
    question: Which BLE beacons match my asset or asset filter?
  - id: getSiteDiscoveredAssetByMap
    intent: List discovered assets on a map
    question: Which BLE devices were discovered on a specific map?
  phrasing_ops: 7
  slug: mist-sites-stats-assets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Sites Stats - Beacons API from Mist — 1 operation(s) for sites stats - beacons.
  name: Mist Sites Stats - Beacons API
  phrasing_intents:
  - id: listSiteBeaconsStats
    intent: Get beacon stats for a site
    question: How many beacons has my site reported over a time range?
  phrasing_ops: 1
  slug: mist-sites-stats-beacons-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve BGP Peers statistics of the Site Wen Edge Gateways at the Site level
  name: Mist Sites Stats - BGP Peers API
  phrasing_intents:
  - id: countSiteBgpStats
    intent: Count BGP peers at a site
    question: How many BGP peers are up at my site?
  - id: searchSiteBgpStats
    intent: Search BGP peer statistics at a site
    question: How do I see BGP peer statistics for a site over a time range?
  phrasing_ops: 2
  slug: mist-sites-stats-bgp-peers-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve the stats of the calls (Zoom/Teams) detected by Mist
  name: Mist Sites Stats - Calls API
  phrasing_intents:
  - id: troubleshootSiteCall
    intent: Troubleshoot a call for a client
    question: How do I troubleshoot a specific call a client made on my site?
  - id: countSiteCalls
    intent: Count calls by distinct attribute
    question: How many calls did each client make on my site?
  - id: searchSiteCalls
    intent: Search calls on a site
    question: Which calls happened on my site between two dates?
  - id: getSiteCallsSummary
    intent: Summarize calls on a site
    question: What are the overall call statistics for my site?
  - id: listSiteTroubleshootCalls
    intent: List calls troubleshooted on a site
    question: Which calls have been troubleshooted on my site?
  phrasing_ops: 5
  slug: mist-sites-stats-calls-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SDK Clients are devices that have installed an application using the Mist Software Development Kit (SDK). These clients can provide specific data and information that is not available without the inst
  name: Mist Sites Stats - Clients SDK API
  phrasing_intents:
  - id: getSiteSdkStatsByMap
    intent: List SDK clients for a map
    question: Which SDK clients are connected to a map on my site?
  - id: getSiteSdkStats
    intent: Get stats for one SDK client
    question: How many requests has a single SDK client made?
  phrasing_ops: 2
  slug: mist-sites-stats-clients-sdk-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve the stats of the wireless clients detected (connected or not connected) on this site.
  name: Mist Sites Stats - Clients Wireless API
  phrasing_intents:
  - id: listSiteWirelessClientsStats
    intent: List wireless clients at a site
    question: Which wireless clients are connected to my site right now?
  - id: getSiteWirelessClientStats
    intent: Get wireless stats for one client
    question: How do I see the wireless signal stats for a single device on my site?
  - id: getSiteWirelessClientsStatsByMap
    intent: List wireless clients on a map
    question: Which wireless clients are on a particular map?
  - id: listSiteUnconnectedClientStats
    intent: List devices not connected to a map
    question: Which devices are in a map but not connected to any client?
  phrasing_ops: 4
  slug: mist-sites-stats-clients-wireless-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Managed and Monitored Devices at the Site level
  name: Mist Sites Stats - Devices API
  phrasing_intents:
  - id: listSiteDevicesStats
    intent: List device stats for a site
    question: How many devices are connected at my site right now?
  - id: getSiteDeviceStats
    intent: Get stats for one device
    question: What are the performance stats for a specific device at my site?
  - id: getSiteAllClientsStatsByDevice
    intent: List wireless clients per device
    question: Which wireless clients are connected to a specific access point?
  - id: getSiteGatewayMetrics
    intent: Get gateway metrics for a site
    question: What metrics are available for my site's gateways?
  - id: getSiteSwitchesMetrics
    intent: Get switch version compliance metrics
    question: Are my managed switches running the right firmware version?
  phrasing_ops: 5
  slug: mist-sites-stats-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Discovered Switches at the Site level
  name: Mist Sites Stats - Discovered Switches API
  phrasing_intents:
  - id: searchSiteDiscoveredSwitchesMetrics
    intent: Search discovered switch metrics
    question: Which switches in my site have inactive wired VLANs?
  - id: countSiteDiscoveredSwitches
    intent: Count discovered switches
    question: How many switches has Mist discovered in my site?
  - id: listSiteDiscoveredSwitchesMetrics
    intent: Get discovered switch metrics for a site
    question: Which switches have been discovered at a Mist site and how many access points are on each?
  - id: searchSiteDiscoveredSwitches
    intent: Search discovered switches
    question: Which switches in my site are not adopted?
  phrasing_ops: 4
  slug: mist-sites-stats-discovered-switches-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve IoT Endpoint statistics for the current Site
  name: Mist Sites Stats - IoT Endpoints API
  phrasing_intents:
  - id: searchSiteIotEndpoints
    intent: Search IoT endpoints at a site
    question: Which IoT endpoints are connected to a site's access points?
  phrasing_ops: 1
  slug: mist-sites-stats-iot-endpoints-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Edges at the Site level
  name: Mist Sites Stats - MxEdges API
  phrasing_intents:
  - id: listSiteMxEdgesStats
    intent: List Mist Edge stats for a site
    question: How do I see Mist Edge statistics for one site over a time range?
  - id: getSiteMxEdgeStats
    intent: Get stats for one Mist Edge
    question: How do I get statistics for a single Mist Edge device?
  phrasing_ops: 2
  slug: mist-sites-stats-mxedges-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about OSPF peers at the Site level
  name: Mist Sites Stats - Ospf API
  phrasing_intents:
  - id: countSiteOspfStats
    intent: Count OSPF peers at a site
    question: How many OSPF peers are up at my site right now?
  - id: searchSiteOspfStats
    intent: Search OSPF peer statistics at a site
    question: Which OSPF peers are up on a device at my site?
  phrasing_ops: 2
  slug: mist-sites-stats-ospf-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Wired Ports at the Site level
  name: Mist Sites Stats - Ports API
  phrasing_intents:
  - id: countSiteSwOrGwPorts
    intent: Count switch and gateway ports at a site
    question: How many switch and gateway ports are up at my site?
  - id: searchSiteSwOrGwPorts
    intent: Search switch and gateway port stats at a site
    question: Which switch ports at a site are up and running?
  phrasing_ops: 2
  slug: mist-sites-stats-ports-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve WxRules statistics for the current Site
  name: Mist Sites Stats - WxRules API
  phrasing_intents:
  - id: getSiteWxRulesUsage
    intent: Get Wxlan rule usage for a site
    question: How many Wxlan rules are in use at my site?
  phrasing_ops: 1
  slug: mist-sites-stats-wxrules-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve Zones statistics for the current Site
  name: Mist Sites Stats - Zones API
  phrasing_intents:
  - id: listSiteRssiZonesStats
    intent: List RSSI zones for a site
    question: Which RSSI zones are active at a site?
  - id: getSiteRssiZoneStats
    intent: Get RSSI across an access zone
    question: What RSSI and noise level does a connected client see in an access zone?
  - id: listSiteZonesStats
    intent: List zones for a site
    question: Which zones at a site have users spending the most time?
  - id: getSiteZoneStats
    intent: Get detailed stats for a single zone
    question: How many clients are in a particular zone, and what are their throughput totals?
  phrasing_ops: 4
  slug: mist-sites-stats-zones-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Synthetic Tests (Marvis Minis) are a feature of Juniper Networks' Mist platform, designed to proactively identify and resolve network issues before they impact users by simulating user connections and
  name: Mist Sites Synthetic Tests API
  phrasing_intents:
  - id: startSiteSwitchRadiusSyntheticTest
    intent: Ping a RADIUS server from an access point
    question: Can I ping a RADIUS server from an access point to check reachability?
  - id: getSiteDeviceSyntheticTest
    intent: Get a device's synthetic test results
    question: What did a synthetic test on one device report?
  - id: triggerSiteDeviceSyntheticTest
    intent: Run a synthetic test on a device
    question: Can I run a DNS, DHCP or ARP synthetic test on a device?
  - id: triggerSiteSyntheticTest
    intent: Run synthetic tests across a site
    question: Can I trigger synthetic testing for every device in a site?
  - id: searchSiteSyntheticTest
    intent: Search synthetic test results
    question: Which synthetic tests failed on a site's devices?
  phrasing_ops: 5
  slug: mist-sites-synthetic-tests-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Site UI Settings are used to configure the site Network and Analytics reports
  name: Mist Sites UI Settings API
  phrasing_intents:
  - id: listSiteUiSettings
    intent: List a site's UI settings
    question: What UI settings are configured for a Mist site?
  - id: createSiteUiSettings
    intent: Create a site UI settings object
    question: How do I create a custom dashboard for a site?
  - id: listSiteUiSettingDerived
    intent: List site and org UI settings
    question: What UI settings does a site inherit from its organization?
  - id: deleteSiteUiSetting
    intent: Delete a site UI settings object
    question: How do I remove a dashboard from a site?
  - id: getSiteUiSetting
    intent: Get a site UI settings object
    question: How do I read one site UI settings object?
  - id: updateSiteUiSetting
    intent: Update a site UI settings object
    question: How do I change the tiles on an existing site dashboard?
  phrasing_ops: 6
  slug: mist-sites-ui-settings-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A vBeacon is a virtual beacon that is created and configured on a floorplan and are configured with a name and message It is a Mist patented technology that provides proximity-related notifications to
  name: Mist Sites vBeacons API
  phrasing_intents:
  - id: listSiteVBeacons
    intent: List a site's virtual beacons
    question: Which virtual beacons are defined at my site?
  - id: createSiteVBeacon
    intent: Create a virtual beacon at a site
    question: How do I add a virtual beacon to a site?
  - id: deleteSiteVBeacon
    intent: Delete a site virtual beacon
    question: How do I remove a virtual beacon from a site?
  - id: getSiteVBeacon
    intent: Get a site virtual beacon
    question: What are the details of one virtual beacon at a site?
  - id: updateSiteVBeacon
    intent: Update a site virtual beacon
    question: How do I move a virtual beacon on a site map?
  phrasing_ops: 5
  slug: mist-sites-vbeacons-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve the list of Org VPNs configuration available for the Site
  name: Mist Sites VPNs API
  phrasing_intents:
  - id: listSiteVpnsDerived
    intent: List derived VPNs for a site
    question: Which derived VPNs exist for a site?
  phrasing_ops: 1
  slug: mist-sites-vpns-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve WAN Assurance statistics about the WAN Usage
  name: Mist Sites WAN Usages API
  phrasing_intents:
  - id: countSiteWanUsage
    intent: Count WAN usage records
    question: How many WAN usage records exist for a site?
  - id: searchSiteWanUsage
    intent: Search WAN usage records
    question: Which WAN usage records passed through a site's ports?
  phrasing_ops: 2
  slug: mist-sites-wan-usages-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Site Webhook is a configuration that allows real-time events and data from a specific site to be pushed to a provided url. It enables the collection of information about various topics such as devic
  name: Mist Sites Webhooks API
  phrasing_intents:
  - id: listSiteWebhooks
    intent: List a site's webhooks
    question: Which webhooks are configured for my site?
  - id: createSiteWebhook
    intent: Create a site webhook
    question: How do I send site events to a webhook URL?
  - id: deleteSiteWebhook
    intent: Delete a site webhook
    question: How do I remove a webhook from my site?
  - id: getSiteWebhook
    intent: Get a site webhook
    question: What URL and topics does a site webhook use?
  - id: updateSiteWebhook
    intent: Update a site webhook
    question: How do I change the URL of an existing site webhook?
  - id: countSiteWebhooksDeliveries
    intent: Count a site webhook's deliveries
    question: How many deliveries has a site webhook received?
  - id: searchSiteWebhooksDeliveries
    intent: Search a site webhook's deliveries
    question: What did a site webhook deliver over a time range?
  - id: pingSiteWebhook
    intent: Ping a site webhook
    question: How do I test that a site webhook URL is reachable?
  phrasing_ops: 8
  slug: mist-sites-webhooks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Site Wlan is a wireless local area network that is configured and applied to a specific site within an organization. It allows for the creation and management of wireless network settings, such as S
  name: Mist Sites Wlans API
  phrasing_intents:
  - id: listSiteWlans
    intent: List a site's WLANs
    question: Which wireless LANs are configured on my site?
  - id: createSiteWlan
    intent: Create a site WLAN
    question: How do I create a new wireless LAN on a site?
  - id: listSiteWlansDerived
    intent: List derived WLANs for a site
    question: What are the effective WLAN settings for a site after resolving variables?
  - id: deleteSiteWlan
    intent: Delete a WLAN from a site
    question: How do I remove a wireless LAN from a site?
  - id: getSiteWlan
    intent: Get a site WLAN
    question: How do I view the settings of one WLAN on a site?
  - id: updateSiteWlan
    intent: Update a site WLAN
    question: How do I change the settings of an existing WLAN?
  - id: deleteSiteWlanPortalImage
    intent: Remove a WLAN's guest portal image
    question: How do I clear the logo from a WLAN's guest portal?
  - id: uploadSiteWlanPortalImage
    intent: Upload a guest portal image for a WLAN
    question: How do I upload a logo or background image for a WLAN's guest portal?
  phrasing_ops: 9
  slug: mist-sites-wlans-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site WxRules are a set of rules, restrictions, and settings that can be applied to WLANs within a specific site. These policies determine how the devices and traffic are treated by the network and can
  name: Mist Sites WxRules API
  phrasing_intents:
  - id: listSiteWxRules
    intent: List a site's WxLAN rules
    question: Which WxLAN rules apply to a site's wireless clients?
  - id: createSiteWxRule
    intent: Create a site WxLAN rule
    question: How do I block certain apps for wireless clients on a site?
  - id: ListSiteWxRulesDerived
    intent: Get a site's derived wireless LAN rules
    question: What wireless LAN rules are actually in effect for my site's access points?
  - id: deleteSiteWxRule
    intent: Delete a site WxLAN rule
    question: How do I remove a wireless access rule from a site?
  - id: getSiteWxRule
    intent: Get a site WxLAN rule
    question: What does one wireless access rule on a site do?
  - id: updateSiteWxRule
    intent: Update a site WxLAN rule
    question: How do I change the order of a wireless access rule?
  phrasing_ops: 6
  slug: mist-sites-wxrules-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Wxtags are tags or groups that can be created and used within a specific site. They are used to classify users and resources and can be applied to Access Points, WLAN configurations or WxRules within '
  name: Mist Sites WxTags API
  phrasing_intents:
  - id: listSiteWxTags
    intent: List a site's WxLAN tags
    question: Which WxLAN tags are defined on my site?
  - id: createSiteWxTag
    intent: Create a WxLAN tag on a site
    question: How do I create a WxLAN tag that matches a client's MAC address?
  - id: getSiteApplicationList
    intent: List applications a site can tag
    question: Which applications can I tag on a site?
  - id: deleteSiteWxTag
    intent: Delete a site WxLAN tag
    question: How do I remove a WxLAN tag from a site?
  - id: getSiteWxTag
    intent: Get a site WxLAN tag
    question: What type and values does a specific WxLAN tag on my site have?
  - id: updateSiteWxTag
    intent: Update a site WxLAN tag
    question: How do I change the values of an existing WxLAN tag?
  phrasing_ops: 6
  slug: mist-sites-wxtags-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A WxLan Tunnel (WxTunnel) are used to create a secure connection between Juniper Mist Access Points and third-party VPN concentrators using protocols such as L2TPv3 or dmvpn. These tunnels allow for t
  name: Mist Sites WxTunnels API
  phrasing_intents:
  - id: listSiteWxTunnels
    intent: List WxLAN tunnels on a site
    question: Which WxLAN tunnels are configured on my Mist site?
  - id: createSiteWxTunnel
    intent: Create a WxLAN tunnel
    question: How do I connect two sites with a wireless LAN tunnel?
  - id: deleteSiteWxTunnel
    intent: Delete a WxLAN tunnel
    question: How do I remove a wireless LAN tunnel from a site?
  - id: getSiteWxTunnel
    intent: Get a WxLAN tunnel
    question: What are the settings of one WxLAN tunnel?
  - id: updateSiteWxTunnel
    intent: Update a WxLAN tunnel
    question: How do I change the peers or MTU of an existing WxLAN tunnel?
  phrasing_ops: 5
  slug: mist-sites-wxtunnels-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Zone is a custom area defined by a user on a floor plan. Zones can be used for capturing entry and exit events of clients, assets, and sdk clients, providing insights such as wait time and the numbe
  name: Mist Sites Zones API
  phrasing_intents:
  - id: listSiteZones
    intent: List a site's Wi-Fi zones
    question: Which Wi-Fi zones are defined on a Mist site?
  - id: createSiteZone
    intent: Create a Wi-Fi zone on a site
    question: How do I draw a new Wi-Fi zone on a site map?
  - id: deleteSiteZone
    intent: Delete a site zone
    question: Can I remove a Wi-Fi zone I no longer need?
  - id: getSiteZone
    intent: Get a site zone's details
    question: What vertices define a particular zone?
  - id: updateSiteZone
    intent: Update a site zone's vertices
    question: How do I move the corners of an existing zone?
  - id: countSiteZoneSessions
    intent: Count zone sessions by attribute
    question: How many Wi-Fi sessions happened in a zone over a time range?
  - id: searchSiteZoneSessions
    intent: Search zone sessions
    question: Which clients visited a zone during a time window?
  phrasing_ops: 7
  slug: mist-sites-zones-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools. Some API Calls can be used with any type of devices (Access Points, Switches and Gateways), and some others may be limited to some types of devices (e.g
  name: Mist Utilities Common API
  phrasing_intents:
  - id: restartSiteMultipleDevices
    intent: Restart several devices at once
    question: How do I reboot a list of devices on a site at the same time?
  - id: arpFromDevice
    intent: ARP from a device
    question: How do I send an ARP request from an access point?
  - id: bounceDevicePort
    intent: Bounce a switch port
    question: How do I bounce a port on a switch or gateway?
  - id: clearSiteDeviceMacTable
    intent: Clear a device's MAC table
    question: How do I clear the MAC table on a switch?
  - id: clearSiteDevicePolicyHitCount
    intent: Reset application policy hit counts
    question: How do I reset the hit counters for an application policy?
  - id: getSiteDeviceConfigCmd
    intent: Get CLI config commands for a switch
    question: What CLI commands would Mist generate for a brown-field switch?
  - id: startSiteLocateDevice
    intent: Locate a device by blinking its LEDs
    question: How do I make an access point blink its LED to find it?
  - id: monitorSiteDeviceTraffic
    intent: Monitor switch or SRX traffic
    question: How do I monitor traffic on a switch port?
  phrasing_ops: 24
  slug: mist-utilities-common-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Wired Assurance
  name: Mist Utilities LAN API
  phrasing_intents:
  - id: reauthOrgDot1xWiredClient
    intent: Trigger a CoA on a wired client (org)
    question: How do I force a wired client to re-authenticate on my organization's network?
  - id: clearSiteMultipleDevicePendingVersion
    intent: Clear pending firmware on several site devices
    question: How do I clear the pending firmware version on multiple devices at once?
  - id: restoreSiteMultipleDeviceBackupVersion
    intent: Restore backup firmware on several site devices
    question: How do I roll back several devices to their backup firmware version?
  - id: upgradeSiteDevicesBios
    intent: Upgrade BIOS on several site devices
    question: How do I upgrade the BIOS on multiple devices at a site?
  - id: upgradeSiteDevicesFpga
    intent: Upgrade FPGA on several site devices
    question: How do I upgrade the FPGA firmware on multiple devices at a site?
  - id: cableTestFromSwitch
    intent: Run a cable test from a switch port
    question: How do I test a cable from a switch port?
  - id: clearBpduErrorsFromPortsOnSwitch
    intent: Clear STP BPDU errors on switch ports
    question: How do I clear the BPDU error on a switch port?
  - id: clearSiteDeviceDot1xSession
    intent: Clear 802.1X sessions on a switch
    question: How do I clear the 802.1X session on a switch port?
  phrasing_ops: 18
  slug: mist-utilities-lan-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Asset Tracking and User Management
  name: Mist Utilities Location API
  phrasing_intents:
  - id: sendSiteDevicesArbitraryBleBeacon
    intent: Send an arbitrary BLE beacon
    question: How do I send a custom BLE beacon frame to devices in a site?
  phrasing_ops: 1
  slug: mist-utilities-location-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Mx Edges
  name: Mist Utilities MxEdge API
  phrasing_intents:
  - id: preemptSitesMxTunnel
    intent: Preempt APs on an MX tunnel
    question: How do I force APs on an MX tunnel to connect to their preferred peer?
  phrasing_ops: 1
  slug: mist-utilities-mxedge-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to start, stop or managed Packet Captures at the device level
  name: Mist Utilities PCAPs API
  phrasing_intents:
  - id: listOrgPacketCaptures
    intent: List organization packet captures
    question: Which packet captures exist across my whole organization?
  - id: stopOrgPacketCapture
    intent: Stop org packet capture
    question: How do I stop the running organization packet capture?
  - id: getOrgCapturingStatus
    intent: Check org packet capture status
    question: Is packet capture currently running at the organization level?
  - id: startOrgPacketCapture
    intent: Start org packet capture
    question: How do I start capturing packets across all my organization's Mist Edges?
  - id: listSitePacketCaptures
    intent: List a site's packet captures
    question: Which packet captures exist for one site?
  - id: stopSitePacketCapture
    intent: Stop a site packet capture
    question: How do I stop the running site packet capture?
  - id: getSiteCapturingStatus
    intent: Check site packet capture status
    question: Is packet capture currently running at a site?
  - id: startSitePacketCapture
    intent: Start a site packet capture
    question: How do I start capturing packets at a single site?
  phrasing_ops: 9
  slug: mist-utilities-pcaps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls used to manage device upgrades for a single device, at the site level or at the organization level.
  name: Mist Utilities Upgrade API
  phrasing_intents:
  - id: listOrgDeviceUpgrades
    intent: List organization device upgrade jobs
    question: What device upgrade jobs have been run across my organization?
  - id: upgradeOrgDevices
    intent: Upgrade organization devices
    question: How do I push a firmware upgrade to every site in my organization?
  - id: getOrgDeviceUpgrade
    intent: Get an organization device upgrade job
    question: What devices were targeted in an org-wide device upgrade?
  - id: cancelOrgDeviceUpgrade
    intent: Cancel an organization device upgrade job
    question: Can I stop an org-wide device upgrade that is still in progress?
  - id: listOrgAvailableDeviceVersions
    intent: List firmware versions for org devices
    question: Which firmware versions are available for my organization's devices?
  - id: upgradeOrgJsiDevice
    intent: Upgrade a JSI-connected device
    question: How do I upgrade a single Mist Cloud Services device connected through JSI?
  - id: listOrgMxEdgeUpgrades
    intent: List Mist Edge upgrade requests
    question: What Mist Edge upgrades are scheduled or in progress for my organization?
  - id: upgradeOrgMxEdges
    intent: Upgrade Mist Edges
    question: How do I upgrade Mist Edges in my organization to a specific Linux distro?
  phrasing_ops: 29
  slug: mist-utilities-upgrade-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to WAN Assurance
  name: Mist Utilities WAN API
  phrasing_intents:
  - id: clearSiteSsrArpCache
    intent: Clear ARP entries on a switch or firewall
    question: How do I clear the ARP cache on a switch port?
  - id: clearSiteSsrBgpRoutes
    intent: Clear BGP routes for a neighbor
    question: How do I clear BGP routes for one neighbor?
  - id: clearSiteDeviceSession
    intent: Clear active sessions on a device
    question: How do I clear active sessions on a firewall?
  - id: releaseSiteSsrDhcpLease
    intent: Release a DHCP lease on a switch
    question: How do I release an active DHCP lease on a switch?
  - id: testSiteSsrDnsResolution
    intent: Resolve DNS on a site device
    question: How does firmware on a site's device resolve a DNS name?
  - id: runSiteSrxTopCommand
    intent: Run top on a switch or firewall
    question: How do I see CPU and memory usage on a switch?
  - id: servicePingFromSsr
    intent: Ping a service from a firewall
    question: How do I ping a service from a firewall?
  - id: showSiteGatewayOspfDatabase
    intent: Show OSPF database entries
    question: What OSPF database entries does a firewall have?
  phrasing_ops: 14
  slug: mist-utilities-wan-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Wireless Assurance
  name: Mist Utilities Wi-Fi API
  phrasing_intents:
  - id: reauthOrgDot1xWirelessClient
    intent: Trigger a CoA on an org client
    question: How do I force a client to re-authenticate at the organization level?
  - id: disconnectSiteMultipleClients
    intent: Disconnect several clients from a site
    question: How do I kick several users off my Mist Wi-Fi at once?
  - id: unauthorizeSiteMultipleClients
    intent: Unauthorize and disconnect several guests at a site
    question: How do I make several guests re-sign in to the splash page?
  - id: reauthSiteDot1xWirelessClient
    intent: Trigger a CoA on a site client
    question: How do I force a single client to re-authenticate on my site?
  - id: disconnectSiteWirelessClient
    intent: Disconnect a single client from a site
    question: How do I kick one user off my site's Wi-Fi?
  - id: unauthorizeSiteWirelessClient
    intent: Unauthorize and reconnect a guest client
    question: How do I make a guest re-sign in to the splash page?
  - id: reprovisionSiteAllDevices
    intent: Reprovision all devices at a site
    question: How do I force every device at a site to reprovision?
  - id: resetSiteAllApsToUseRrm
    intent: Reset all site APs to use RRM
    question: How do I make all access points at a site use RRM again?
  phrasing_ops: 14
  slug: mist-utilities-wi-fi-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Mist API API from Mist — 0 operation(s) for mist api.
  name: Mist API
  slug: mist-mist-api-api
artifact_total: 434
asyncapis:
- description: ''
  name: Mist Webhooks
  slug: mist-webhooks
collections:
- collection_type: open
  name: Mist Admins API
  slug: open-mist-admins-api
- collection_type: open
  name: Mist Admins Admins Login API
  slug: open-mist-admins-login-api
- collection_type: open
  name: Mist Admins Admins Login - OAuth2 API
  slug: open-mist-admins-login-oauth2-api
- collection_type: open
  name: Mist Admins Admins Logout API
  slug: open-mist-admins-logout-api
- collection_type: open
  name: Mist Admins Admins Lookup API
  slug: open-mist-admins-lookup-api
- collection_type: open
  name: Mist Admins Admins Recover Password API
  slug: open-mist-admins-recover-password-api
- collection_type: open
  name: Mist Admins Constants Definitions API
  slug: open-mist-constants-definitions-api
- collection_type: open
  name: Mist Admins Constants Events API
  slug: open-mist-constants-events-api
- collection_type: open
  name: Mist Admins Constants Models API
  slug: open-mist-constants-models-api
- collection_type: open
  name: Mist Admins Installer API
  slug: open-mist-installer-api
- collection_type: open
  name: Mist Admins MSPs Admins API
  slug: open-mist-msps-admins-api
- collection_type: open
  name: Mist Admins MSPs API
  slug: open-mist-msps-api
- collection_type: open
  name: Mist Admins MSPs Inventory API
  slug: open-mist-msps-inventory-api
- collection_type: open
  name: Mist Admins MSPs Licenses API
  slug: open-mist-msps-licenses-api
- collection_type: open
  name: Mist Admins MSPs Logo API
  slug: open-mist-msps-logo-api
- collection_type: open
  name: Mist Admins MSPs Logs API
  slug: open-mist-msps-logs-api
- collection_type: open
  name: Mist Admins MSPs Marvis API
  slug: open-mist-msps-marvis-api
- collection_type: open
  name: Mist Admins MSPs Org Groups API
  slug: open-mist-msps-org-groups-api
- collection_type: open
  name: Mist Admins MSPs Orgs API
  slug: open-mist-msps-orgs-api
- collection_type: open
  name: Mist Admins MSPs SLEs API
  slug: open-mist-msps-sles-api
- collection_type: open
  name: Mist Admins MSPs SSO API
  slug: open-mist-msps-sso-api
- collection_type: open
  name: Mist Admins MSPs SSO Roles API
  slug: open-mist-msps-sso-roles-api
- collection_type: open
  name: Mist Admins MSPs Tickets API
  slug: open-mist-msps-tickets-api
- collection_type: open
  name: Mist Admins Orgs Admins API
  slug: open-mist-orgs-admins-api
- collection_type: open
  name: Mist Admins Orgs Advanced Anti Malware Profiles API
  slug: open-mist-orgs-advanced-anti-malware-profiles-api
- collection_type: open
  name: Mist Admins Orgs Alarm Templates API
  slug: open-mist-orgs-alarm-templates-api
- collection_type: open
  name: Mist Admins Orgs Alarms API
  slug: open-mist-orgs-alarms-api
- collection_type: open
  name: Mist Admins Orgs Antivirus Profiles API
  slug: open-mist-orgs-antivirus-profiles-api
- collection_type: open
  name: Mist Admins Orgs AP Templates API
  slug: open-mist-orgs-ap-templates-api
- collection_type: open
  name: Mist Admins Orgs API Tokens API
  slug: open-mist-orgs-api-tokens-api
- collection_type: open
  name: Mist Admins Orgs API
  slug: open-mist-orgs-api
- collection_type: open
  name: Mist Admins Orgs Asset Filters API
  slug: open-mist-orgs-asset-filters-api
- collection_type: open
  name: Mist Admins Orgs Assets API
  slug: open-mist-orgs-assets-api
- collection_type: open
  name: Mist Admins Orgs Cert API
  slug: open-mist-orgs-cert-api
- collection_type: open
  name: Mist Admins Orgs Clients - Marvis API
  slug: open-mist-orgs-clients-marvis-api
- collection_type: open
  name: Mist Admins Orgs Clients - NAC API
  slug: open-mist-orgs-clients-nac-api
- collection_type: open
  name: Mist Admins Orgs Clients - SDK API
  slug: open-mist-orgs-clients-sdk-api
- collection_type: open
  name: Mist Admins Orgs Clients - Wan API
  slug: open-mist-orgs-clients-wan-api
- collection_type: open
  name: Mist Admins Orgs Clients - Wired API
  slug: open-mist-orgs-clients-wired-api
- collection_type: open
  name: Mist Admins Orgs Clients - Wireless API
  slug: open-mist-orgs-clients-wireless-api
- collection_type: open
  name: Mist Admins Orgs CRL API
  slug: open-mist-orgs-crl-api
- collection_type: open
  name: Mist Admins Orgs Device Profiles API
  slug: open-mist-orgs-device-profiles-api
- collection_type: open
  name: Mist Admins Orgs Devices - AOS API
  slug: open-mist-orgs-devices-aos-api
- collection_type: open
  name: Mist Admins Orgs Devices API
  slug: open-mist-orgs-devices-api
- collection_type: open
  name: Mist Admins Orgs Devices - Others API
  slug: open-mist-orgs-devices-others-api
- collection_type: open
  name: Mist Admins Orgs Devices - SSR API
  slug: open-mist-orgs-devices-ssr-api
- collection_type: open
  name: Mist Admins Orgs Events API
  slug: open-mist-orgs-events-api
- collection_type: open
  name: Mist Admins Orgs EVPN Topologies API
  slug: open-mist-orgs-evpn-topologies-api
- collection_type: open
  name: Mist Admins Orgs Gateway Templates API
  slug: open-mist-orgs-gateway-templates-api
- collection_type: open
  name: Mist Admins Orgs Guests API
  slug: open-mist-orgs-guests-api
- collection_type: open
  name: Mist Admins Orgs IDP Profiles API
  slug: open-mist-orgs-idp-profiles-api
- collection_type: open
  name: Mist Admins Orgs Integration Cradlepoint API
  slug: open-mist-orgs-integration-cradlepoint-api
- collection_type: open
  name: Mist Admins Orgs Integration JSE API
  slug: open-mist-orgs-integration-jse-api
- collection_type: open
  name: Mist Admins Orgs Integration Juniper API
  slug: open-mist-orgs-integration-juniper-api
- collection_type: open
  name: Mist Admins Orgs Integration SkyATP API
  slug: open-mist-orgs-integration-skyatp-api
- collection_type: open
  name: Mist Admins Orgs Integration Zscaler API
  slug: open-mist-orgs-integration-zscaler-api
- collection_type: open
  name: Mist Admins Orgs Inventory API
  slug: open-mist-orgs-inventory-api
- collection_type: open
  name: Mist Admins Orgs JSI API
  slug: open-mist-orgs-jsi-api
- collection_type: open
  name: Mist Admins Orgs Licenses API
  slug: open-mist-orgs-licenses-api
- collection_type: open
  name: Mist Admins Orgs Linked Applications API
  slug: open-mist-orgs-linked-applications-api
- collection_type: open
  name: Mist Admins Orgs Logs API
  slug: open-mist-orgs-logs-api
- collection_type: open
  name: Mist Admins Orgs Maps API
  slug: open-mist-orgs-maps-api
- collection_type: open
  name: Mist Admins Orgs Marvis API
  slug: open-mist-orgs-marvis-api
- collection_type: open
  name: Mist Admins Orgs Marvis Invites API
  slug: open-mist-orgs-marvis-invites-api
- collection_type: open
  name: Mist Admins Orgs MxClusters API
  slug: open-mist-orgs-mxclusters-api
- collection_type: open
  name: Mist Admins Orgs MxEdges API
  slug: open-mist-orgs-mxedges-api
- collection_type: open
  name: Mist Admins Orgs MxTunnels API
  slug: open-mist-orgs-mxtunnels-api
- collection_type: open
  name: Mist Admins Orgs NAC CRL API
  slug: open-mist-orgs-nac-crl-api
- collection_type: open
  name: Mist Admins Orgs NAC IDP API
  slug: open-mist-orgs-nac-idp-api
- collection_type: open
  name: Mist Admins Orgs NAC Portals API
  slug: open-mist-orgs-nac-portals-api
- collection_type: open
  name: Mist Admins Orgs NAC Rules API
  slug: open-mist-orgs-nac-rules-api
- collection_type: open
  name: Mist Admins Orgs NAC Tags API
  slug: open-mist-orgs-nac-tags-api
- collection_type: open
  name: Mist Admins Orgs Network Templates API
  slug: open-mist-orgs-network-templates-api
- collection_type: open
  name: Mist Admins Orgs Networks API
  slug: open-mist-orgs-networks-api
- collection_type: open
  name: Mist Admins Orgs Premium Analytics API
  slug: open-mist-orgs-premium-analytics-api
- collection_type: open
  name: Mist Admins Orgs Psk Portals API
  slug: open-mist-orgs-psk-portals-api
- collection_type: open
  name: Mist Admins Orgs Psks API
  slug: open-mist-orgs-psks-api
- collection_type: open
  name: Mist Admins Orgs Reports API
  slug: open-mist-orgs-reports-api
- collection_type: open
  name: Mist Admins Orgs RF Templates API
  slug: open-mist-orgs-rf-templates-api
- collection_type: open
  name: Mist Admins Orgs SCEP API
  slug: open-mist-orgs-scep-api
- collection_type: open
  name: Mist Admins Orgs SDK Invites API
  slug: open-mist-orgs-sdk-invites-api
- collection_type: open
  name: Mist Admins Orgs SDK Templates API
  slug: open-mist-orgs-sdk-templates-api
- collection_type: open
  name: Mist Admins Orgs SecIntel Profiles API
  slug: open-mist-orgs-secintel-profiles-api
- collection_type: open
  name: Mist Admins Orgs Security Policies API
  slug: open-mist-orgs-security-policies-api
- collection_type: open
  name: Mist Admins Orgs Service Policies API
  slug: open-mist-orgs-service-policies-api
- collection_type: open
  name: Mist Admins Orgs Services API
  slug: open-mist-orgs-services-api
- collection_type: open
  name: Mist Admins Orgs Setting API
  slug: open-mist-orgs-setting-api
- collection_type: open
  name: Mist Admins Orgs Site Templates API
  slug: open-mist-orgs-site-templates-api
- collection_type: open
  name: Mist Admins Orgs Sitegroups API
  slug: open-mist-orgs-sitegroups-api
- collection_type: open
  name: Mist Admins Orgs Sites API
  slug: open-mist-orgs-sites-api
- collection_type: open
  name: Mist Admins Orgs SLEs API
  slug: open-mist-orgs-sles-api
- collection_type: open
  name: Mist Admins Orgs SSO API
  slug: open-mist-orgs-sso-api
- collection_type: open
  name: Mist Admins Orgs SSO Roles API
  slug: open-mist-orgs-sso-roles-api
- collection_type: open
  name: Mist Admins Orgs Stats API
  slug: open-mist-orgs-stats-api
- collection_type: open
  name: Mist Admins Orgs Stats - Assets API
  slug: open-mist-orgs-stats-assets-api
- collection_type: open
  name: Mist Admins Orgs Stats - BGP Peers API
  slug: open-mist-orgs-stats-bgp-peers-api
- collection_type: open
  name: Mist Admins Orgs Stats - Devices API
  slug: open-mist-orgs-stats-devices-api
- collection_type: open
  name: Mist Admins Orgs Stats - Marvis Clients API
  slug: open-mist-orgs-stats-marvis-clients-api
- collection_type: open
  name: Mist Admins Orgs Stats - MxEdges API
  slug: open-mist-orgs-stats-mxedges-api
- collection_type: open
  name: Mist Admins Orgs Stats - Ospf API
  slug: open-mist-orgs-stats-ospf-api
- collection_type: open
  name: Mist Admins Orgs Stats - Other Devices API
  slug: open-mist-orgs-stats-other-devices-api
- collection_type: open
  name: Mist Admins Orgs Stats - Ports API
  slug: open-mist-orgs-stats-ports-api
- collection_type: open
  name: Mist Admins Orgs Stats - Sites API
  slug: open-mist-orgs-stats-sites-api
- collection_type: open
  name: Mist Admins Orgs Stats - Tunnels API
  slug: open-mist-orgs-stats-tunnels-api
- collection_type: open
  name: Mist Admins Orgs Stats - VPN Peers API
  slug: open-mist-orgs-stats-vpn-peers-api
- collection_type: open
  name: Mist Admins Orgs Tickets API
  slug: open-mist-orgs-tickets-api
- collection_type: open
  name: Mist Admins Orgs UI Settings API
  slug: open-mist-orgs-ui-settings-api
- collection_type: open
  name: Mist Admins Orgs User MACs API
  slug: open-mist-orgs-user-macs-api
- collection_type: open
  name: Mist Admins Orgs Vars API
  slug: open-mist-orgs-vars-api
- collection_type: open
  name: Mist Admins Orgs VPNs API
  slug: open-mist-orgs-vpns-api
- collection_type: open
  name: Mist Admins Orgs Webhooks API
  slug: open-mist-orgs-webhooks-api
- collection_type: open
  name: Mist Admins Orgs WLAN Templates API
  slug: open-mist-orgs-wlan-templates-api
- collection_type: open
  name: Mist Admins Orgs Wlans API
  slug: open-mist-orgs-wlans-api
- collection_type: open
  name: Mist Admins Orgs WxRules API
  slug: open-mist-orgs-wxrules-api
- collection_type: open
  name: Mist Admins Orgs WxTags API
  slug: open-mist-orgs-wxtags-api
- collection_type: open
  name: Mist Admins Orgs WxTunnels API
  slug: open-mist-orgs-wxtunnels-api
- collection_type: open
  name: Mist Admins Self Account API
  slug: open-mist-self-account-api
- collection_type: open
  name: Mist Admins Self Alarms API
  slug: open-mist-self-alarms-api
- collection_type: open
  name: Mist Admins Self API Token API
  slug: open-mist-self-api-token-api
- collection_type: open
  name: Mist Admins Self Audit Logs API
  slug: open-mist-self-audit-logs-api
- collection_type: open
  name: Mist Admins Self MFA API
  slug: open-mist-self-mfa-api
- collection_type: open
  name: Mist Admins Self OAuth2 API
  slug: open-mist-self-oauth2-api
- collection_type: open
  name: Mist Admins Sites Advanced Anti Malware Profiles API
  slug: open-mist-sites-advanced-anti-malware-profiles-api
- collection_type: open
  name: Mist Admins Sites Alarms API
  slug: open-mist-sites-alarms-api
- collection_type: open
  name: Mist Admins Sites Anomaly API
  slug: open-mist-sites-anomaly-api
- collection_type: open
  name: Mist Admins Sites Antivirus Profiles API
  slug: open-mist-sites-antivirus-profiles-api
- collection_type: open
  name: Mist Admins Sites AP Templates API
  slug: open-mist-sites-ap-templates-api
- collection_type: open
  name: Mist Admins Sites API
  slug: open-mist-sites-api
- collection_type: open
  name: Mist Admins Sites Applications API
  slug: open-mist-sites-applications-api
- collection_type: open
  name: Mist Admins Sites Asset Filters API
  slug: open-mist-sites-asset-filters-api
- collection_type: open
  name: Mist Admins Sites Assets API
  slug: open-mist-sites-assets-api
- collection_type: open
  name: Mist Admins Sites Auto Map Assignment API
  slug: open-mist-sites-auto-map-assignment-api
- collection_type: open
  name: Mist Admins Sites Beacons API
  slug: open-mist-sites-beacons-api
- collection_type: open
  name: Mist Admins Sites Clients - NAC API
  slug: open-mist-sites-clients-nac-api
- collection_type: open
  name: Mist Admins Sites Clients - Wan API
  slug: open-mist-sites-clients-wan-api
- collection_type: open
  name: Mist Admins Sites Clients - Wired API
  slug: open-mist-sites-clients-wired-api
- collection_type: open
  name: Mist Admins Sites Clients - Wireless API
  slug: open-mist-sites-clients-wireless-api
- collection_type: open
  name: Mist Admins Sites Device Profiles API
  slug: open-mist-sites-device-profiles-api
- collection_type: open
  name: Mist Admins Sites Devices API
  slug: open-mist-sites-devices-api
- collection_type: open
  name: Mist Admins Sites Devices - Others API
  slug: open-mist-sites-devices-others-api
- collection_type: open
  name: Mist Admins Sites Devices - WAN Cluster API
  slug: open-mist-sites-devices-wan-cluster-api
- collection_type: open
  name: Mist Admins Sites Devices - Wired API
  slug: open-mist-sites-devices-wired-api
- collection_type: open
  name: Mist Admins Sites Devices - Wired - Virtual Chassis API
  slug: open-mist-sites-devices-wired-virtual-chassis-api
- collection_type: open
  name: Mist Admins Sites Devices - Wireless API
  slug: open-mist-sites-devices-wireless-api
- collection_type: open
  name: Mist Admins Sites Events API
  slug: open-mist-sites-events-api
- collection_type: open
  name: Mist Admins Sites EVPN Topologies API
  slug: open-mist-sites-evpn-topologies-api
- collection_type: open
  name: Mist Admins Sites Gateway Templates API
  slug: open-mist-sites-gateway-templates-api
- collection_type: open
  name: Mist Admins Sites Guests API
  slug: open-mist-sites-guests-api
- collection_type: open
  name: Mist Admins Sites IDP Profiles API
  slug: open-mist-sites-idp-profiles-api
- collection_type: open
  name: Mist Admins Sites Insights API
  slug: open-mist-sites-insights-api
- collection_type: open
  name: Mist Admins Sites JSE API
  slug: open-mist-sites-jse-api
- collection_type: open
  name: Mist Admins Sites Licenses API
  slug: open-mist-sites-licenses-api
- collection_type: open
  name: Mist Admins Sites Location API
  slug: open-mist-sites-location-api
- collection_type: open
  name: Mist Admins Sites Map Stacks API
  slug: open-mist-sites-map-stacks-api
- collection_type: open
  name: Mist Admins Sites Maps API
  slug: open-mist-sites-maps-api
- collection_type: open
  name: Mist Admins Sites Maps - Auto-placement API
  slug: open-mist-sites-maps-auto-placement-api
- collection_type: open
  name: Mist Admins Sites Maps - Auto-Zone API
  slug: open-mist-sites-maps-auto-zone-api
- collection_type: open
  name: Mist Admins Sites Marvis Configs API
  slug: open-mist-sites-marvis-configs-api
- collection_type: open
  name: Mist Admins Sites MxEdges API
  slug: open-mist-sites-mxedges-api
- collection_type: open
  name: Mist Admins Sites NAC Fingerprints API
  slug: open-mist-sites-nac-fingerprints-api
- collection_type: open
  name: Mist Admins Sites Network Templates API
  slug: open-mist-sites-network-templates-api
- collection_type: open
  name: Mist Admins Sites Networks API
  slug: open-mist-sites-networks-api
- collection_type: open
  name: Mist Admins Sites Psks API
  slug: open-mist-sites-psks-api
- collection_type: open
  name: Mist Admins Sites RF Templates API
  slug: open-mist-sites-rf-templates-api
- collection_type: open
  name: Mist Admins Sites Rfdiags API
  slug: open-mist-sites-rfdiags-api
- collection_type: open
  name: Mist Admins Sites Rogues API
  slug: open-mist-sites-rogues-api
- collection_type: open
  name: Mist Admins Sites RRM API
  slug: open-mist-sites-rrm-api
- collection_type: open
  name: Mist Admins Sites RSSI Zones API
  slug: open-mist-sites-rssi-zones-api
- collection_type: open
  name: Mist Admins Sites SecIntel Profiles API
  slug: open-mist-sites-secintel-profiles-api
- collection_type: open
  name: Mist Admins Sites Service Policies API
  slug: open-mist-sites-service-policies-api
- collection_type: open
  name: Mist Admins Sites Services API
  slug: open-mist-sites-services-api
- collection_type: open
  name: Mist Admins Sites Setting API
  slug: open-mist-sites-setting-api
- collection_type: open
  name: Mist Admins Sites Site Templates API
  slug: open-mist-sites-site-templates-api
- collection_type: open
  name: Mist Admins Sites Skyatp API
  slug: open-mist-sites-skyatp-api
- collection_type: open
  name: Mist Admins Sites SLEs API
  slug: open-mist-sites-sles-api
- collection_type: open
  name: Mist Admins Sites Spectrum Analysis API
  slug: open-mist-sites-spectrum-analysis-api
- collection_type: open
  name: Mist Admins Sites Stats API
  slug: open-mist-sites-stats-api
- collection_type: open
  name: Mist Admins Sites Stats - Apps API
  slug: open-mist-sites-stats-apps-api
- collection_type: open
  name: Mist Admins Sites Stats - Assets API
  slug: open-mist-sites-stats-assets-api
- collection_type: open
  name: Mist Admins Sites Stats - Beacons API
  slug: open-mist-sites-stats-beacons-api
- collection_type: open
  name: Mist Admins Sites Stats - BGP Peers API
  slug: open-mist-sites-stats-bgp-peers-api
- collection_type: open
  name: Mist Admins Sites Stats - Calls API
  slug: open-mist-sites-stats-calls-api
- collection_type: open
  name: Mist Admins Sites Stats - Clients SDK API
  slug: open-mist-sites-stats-clients-sdk-api
- collection_type: open
  name: Mist Admins Sites Stats - Clients Wireless API
  slug: open-mist-sites-stats-clients-wireless-api
- collection_type: open
  name: Mist Admins Sites Stats - Devices API
  slug: open-mist-sites-stats-devices-api
- collection_type: open
  name: Mist Admins Sites Stats - Discovered Switches API
  slug: open-mist-sites-stats-discovered-switches-api
- collection_type: open
  name: Mist Admins Sites Stats - IoT Endpoints API
  slug: open-mist-sites-stats-iot-endpoints-api
- collection_type: open
  name: Mist Admins Sites Stats - MxEdges API
  slug: open-mist-sites-stats-mxedges-api
- collection_type: open
  name: Mist Admins Sites Stats - Ospf API
  slug: open-mist-sites-stats-ospf-api
- collection_type: open
  name: Mist Admins Sites Stats - Ports API
  slug: open-mist-sites-stats-ports-api
- collection_type: open
  name: Mist Admins Sites Stats - WxRules API
  slug: open-mist-sites-stats-wxrules-api
- collection_type: open
  name: Mist Admins Sites Stats - Zones API
  slug: open-mist-sites-stats-zones-api
- collection_type: open
  name: Mist Admins Sites Synthetic Tests API
  slug: open-mist-sites-synthetic-tests-api
- collection_type: open
  name: Mist Admins Sites UI Settings API
  slug: open-mist-sites-ui-settings-api
- collection_type: open
  name: Mist Admins Sites vBeacons API
  slug: open-mist-sites-vbeacons-api
- collection_type: open
  name: Mist Admins Sites VPNs API
  slug: open-mist-sites-vpns-api
- collection_type: open
  name: Mist Admins Sites WAN Usages API
  slug: open-mist-sites-wan-usages-api
- collection_type: open
  name: Mist Admins Sites Webhooks API
  slug: open-mist-sites-webhooks-api
- collection_type: open
  name: Mist Admins Sites Wlans API
  slug: open-mist-sites-wlans-api
- collection_type: open
  name: Mist Admins Sites WxRules API
  slug: open-mist-sites-wxrules-api
- collection_type: open
  name: Mist Admins Sites WxTags API
  slug: open-mist-sites-wxtags-api
- collection_type: open
  name: Mist Admins Sites WxTunnels API
  slug: open-mist-sites-wxtunnels-api
- collection_type: open
  name: Mist Admins Sites Zones API
  slug: open-mist-sites-zones-api
- collection_type: open
  name: Mist Admins Utilities Common API
  slug: open-mist-utilities-common-api
- collection_type: open
  name: Mist Admins Utilities LAN API
  slug: open-mist-utilities-lan-api
- collection_type: open
  name: Mist Admins Utilities Location API
  slug: open-mist-utilities-location-api
- collection_type: open
  name: Mist Admins Utilities MxEdge API
  slug: open-mist-utilities-mxedge-api
- collection_type: open
  name: Mist Admins Utilities PCAPs API
  slug: open-mist-utilities-pcaps-api
- collection_type: open
  name: Mist Admins Utilities Upgrade API
  slug: open-mist-utilities-upgrade-api
- collection_type: open
  name: Mist Admins Utilities WAN API
  slug: open-mist-utilities-wan-api
- collection_type: open
  name: Mist Admins Utilities Wi-Fi API
  slug: open-mist-utilities-wi-fi-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mist/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://mist.io/pricing
- group: commercial
  href: https://artifacts.apis.io/mist/plans/mist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mist-plans-pricing.yml
- group: other
  title: Juniper Networks
  type: ParentCompany
  url: https://apis.io/providers/juniper-networks/
- group: other
  href: https://artifacts.apis.io/mist/capabilities/mist-capability-edges.yml
  title: Mist Business Capability Map
  type: CapabilityMap
  url: capabilities/mist-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.juniper.net/documentation/us/en/software/mist/automation-integration/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mist.com/documentation/category/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.juniper.net/documentation/us/en/software/mist/api/http/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mist.com/documentation/category/getting-started-api/
- group: operate
  title: ''
  type: Support
  url: https://support.mist.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mistsys
- group: start
  title: ''
  type: Login
  url: https://manage.mist.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juniper.net/us/en/privacy-policy.html
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/juniper-mist/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mist.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/task/create-token-for-rest-api.html
- group: auth
  href: https://artifacts.apis.io/mist/authentication/mist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mist-authentication.yml
- group: docs
  href: https://artifacts.apis.io/mist/openapi/_original/mist-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/mist-openapi-original.json
- group: other
  href: https://artifacts.apis.io/mist/overlays/mist-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mist-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/mist/lifecycle/mist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mist-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mist/changelog/mist-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mist-changelog.yml
- group: operate
  href: https://artifacts.apis.io/mist/rate-limits/mist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mist-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mist/conventions/mist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mist-conventions.yml
- group: design
  href: https://artifacts.apis.io/mist/errors/mist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mist/data-model/mist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mist-data-model.yml
- group: design
  href: https://artifacts.apis.io/mist/conformance/mist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mist-conformance.yml
- group: build
  href: https://artifacts.apis.io/mist/packages/mist-packages.yml
  title: ''
  type: Packages
  url: packages/mist-packages.yml
- group: build
  href: https://artifacts.apis.io/mist/packages/mist-packages.yml
  title: ''
  type: SDKs
  url: packages/mist-packages.yml
- group: agent
  href: https://artifacts.apis.io/mist/mcp/mist-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mist-mcp.yml
- group: design
  href: https://artifacts.apis.io/mist/asyncapi/mist-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mist-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mist/llms/mist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mist-llms.txt
- group: agent
  href: https://artifacts.apis.io/mist/agentic-access/mist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mist-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mist/security/mist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mist-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/mist/deprecation/mist-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/mist-deprecation-policy.yml
created: '2026-07-17'
description: Mist (Mist Systems), acquired by Juniper Networks and now Juniper Mist, is an AI-driven cloud platform for wireless, wired, and WAN networking. The Juniper Mist Cloud API is a RESTful HTTPS/JSON API organized around an Org -> Site -> Device hierarchy, giving programmatic access to configuration, inventory, client analytics (SLE), the Marvis virtual network assistant, location services, and real-time event webhooks. Mist was an early Lightspeed Venture Partners portfolio company (seed, 2014) before its Juniper acquisition.
finops:
- has_sources: true
  method: derived
  name: Mist Finops
  primary_unit: vcpu
  service_category: ''
  slug: mist-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mist.png
layout: provider
modified: '2026-09-16'
name: Mist
nav: Providers
network: true
overview: 'Mist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 212 APIs, including Admins API, Admins Login API, Admins Login - OAuth2 API, and 209 more. Tagged areas include Company, Networking, Wireless, Wi-Fi, and Cloud Management.


  The Mist catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mist''s developer surface includes pricing, documentation, API reference, getting-started guide, support, authentication, changelog, and 28 more developer resources.'
plans:
- name: Mist Plans Pricing
  plan_count: 8
  slug: mist-plans-pricing
- name: Mist Price Estimates
  plan_count: 0
  slug: mist-price-estimates
random_paper: 5
rate_limits:
- limit_count: 2
  name: Mist Rate Limits
  slug: mist-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Mist API Rules
  rule_count: 70
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 14
  slug: mist-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.64
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 67.0
    developer_ergonomics: 56.4
    discoverability: 73.2
    operational_transparency: 71.4
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 212
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/mist/mist-2026-08-07T183800.png
security:
- kind: authentication
  name: Mist Authentication
  slug: mist-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Mist Domain Security
  slug: mist-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Provision a Mist site and claim a device
  slug: mist-provision-site-and-claim-device
  url: https://artifacts.apis.io/mist/skills/mist-provision-site-and-claim-device.md
- name: Subscribe to Mist events via webhook
  slug: mist-subscribe-to-events-webhook
  url: https://artifacts.apis.io/mist/skills/mist-subscribe-to-events-webhook.md
slug: mist
tags:
- Company
- Networking
- Wireless
- Wi-Fi
- Cloud Management
- Artificial Intelligence
- Network Automation
- Location Services
- Webhook
- Juniper
website: https://www.juniper.net/documentation/us/en/software/mist/automation-integration/
---
