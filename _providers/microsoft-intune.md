---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 685
  human_in_the_loop: 9
  name: Microsoft Intune Agentic Access
  operation_count: 1367
  slug: microsoft-intune-agentic-access
  summary_line: 1367 operations · 685 acting · 9 human-in-the-loop
api_count: 1
apis:
- description: The Intune Data Warehouse API provides access to your Intune data in a machine-readable format for use in your favorite analytics tool. You can use the API to generate reports that provide insight int
  name: Intune Data Warehouse API
  slug: intune-data-warehouse-api
- description: The Microsoft Graph Device Management API enables programmatic management of devices enrolled in Intune, including listing managed devices, performing remote actions such as wipe and retire, and retri
  name: Intune Device Management API
  slug: intune-device-management-api
- description: The Microsoft Graph Device Configuration API allows you to define and deploy device configuration policies across enrolled devices, including operating system platform and versioning, domain membershi
  name: Intune Device Configuration API
  slug: intune-device-configuration-api
- description: The Microsoft Graph Device Compliance API enables you to define and enforce device compliance policies, such as password complexity, encryption, and threat protection levels, and retrieve compliance s
  name: Intune Device Compliance API
  slug: intune-device-compliance-api
- description: The Microsoft Graph Device Enrollment API enables you to enroll organization-owned or corporate-owned devices for management with Intune, supporting various enrollment methods depending on device type
  name: Intune Device Enrollment API
  slug: intune-device-enrollment-api
- description: The Microsoft Graph Mobile App Management (MAM) API enables you to manage app protection policies, deploy apps to devices, configure app settings, and manage app usage policies to protect organization
  name: Intune Mobile App Management API
  slug: intune-mobile-app-management-api
- description: The Intune Reports Export API enables you to export Intune reporting data using Microsoft Graph API export jobs. You can create export jobs to generate reports that provide insight into device complia
  name: Intune Reports Export API
  slug: intune-reports-export-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.androidManagedAppProtection API from Microsoft Intune — 10 operation(s) for deviceappmanagement.androidmanagedappprotection.
  name: Microsoft Intune Device App Management.android Managed App Protection API
  phrasing_intents:
  - id: deviceAppManagement.ListAndroidManagedAppProtections
    intent: List Android app protection policies
    question: Which Android app protection policies are configured in Intune?
  - id: deviceAppManagement.CreateAndroidManagedAppProtections
    intent: Create an Android app protection policy
    question: How do I restrict Android apps to users with a device pin?
  - id: deviceAppManagement.GetAndroidManagedAppProtections
    intent: Get an Android app protection policy
    question: What settings does one Android app protection policy have?
  - id: deviceAppManagement.UpdateAndroidManagedAppProtections
    intent: Update an Android app protection policy
    question: How do I change the settings of an Android app protection policy?
  - id: deviceAppManagement.DeleteAndroidManagedAppProtections
    intent: Delete an Android app protection policy
    question: How do I remove an Android app protection policy?
  - id: deviceAppManagement.androidManagedAppProtections.ListApps
    intent: List apps deployed to an Android policy
    question: Which apps are deployed under an Android app protection policy?
  - id: deviceAppManagement.androidManagedAppProtections.CreateApps
    intent: Deploy an app to an Android policy
    question: How do I deploy an Android app to a managed app protection policy?
  - id: deviceAppManagement.androidManagedAppProtections.GetApps
    intent: Get an app deployed to an Android policy
    question: What app settings does one Android app protection policy apply to?
  phrasing_ops: 21
  slug: microsoft-intune-deviceappmanagement-androidmanagedappprotection-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.defaultManagedAppProtection API from Microsoft Intune — 7 operation(s) for deviceappmanagement.defaultmanagedappprotection.
  name: Microsoft Intune Device App Management.default Managed App Protection API
  phrasing_intents:
  - id: deviceAppManagement.ListDefaultManagedAppProtections
    intent: List default managed app protection policies
    question: What default app protection policies are configured for my apps?
  - id: deviceAppManagement.CreateDefaultManagedAppProtections
    intent: Create a default managed app protection policy
    question: How do I set up a default policy that blocks screen capture on Android apps?
  - id: deviceAppManagement.GetDefaultManagedAppProtections
    intent: Get a default managed app protection policy
    question: What settings does one default app protection policy have?
  - id: deviceAppManagement.UpdateDefaultManagedAppProtections
    intent: Update a default managed app protection policy
    question: How do I change the screen capture setting on an existing default app protection policy?
  - id: deviceAppManagement.DeleteDefaultManagedAppProtections
    intent: Delete a default managed app protection policy
    question: How do I remove a default app protection policy?
  - id: deviceAppManagement.defaultManagedAppProtections.ListApps
    intent: List apps deployed to a default policy
    question: Which apps is a given default managed app protection policy deployed to?
  - id: deviceAppManagement.defaultManagedAppProtections.CreateApps
    intent: Deploy an app to a default policy
    question: How do I deploy a new mobile app to a default managed app protection policy?
  - id: deviceAppManagement.defaultManagedAppProtections.GetApps
    intent: Get an app deployed to a default policy
    question: What app identifier is a particular app deployed under a default policy?
  phrasing_ops: 15
  slug: microsoft-intune-deviceappmanagement-defaultmanagedappprotection-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.deviceAppManagement.Actions API from Microsoft Intune — 1 operation(s) for deviceappmanagement.deviceappmanagement.actions.
  name: Microsoft Intune Device App Management.device App Management.Actions API
  phrasing_intents:
  - id: deviceAppManagement.syncMicrosoftStoreForBusinessApps
    intent: Sync the Intune account with Microsoft Store For Business
    question: How do I sync my Intune account with Microsoft Store For Business?
  phrasing_ops: 1
  slug: microsoft-intune-deviceappmanagement-deviceappmanagement-actions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.deviceAppManagement API from Microsoft Intune — 1 operation(s) for deviceappmanagement.deviceappmanagement.
  name: Microsoft Intune Device App Management.device App Management API
  phrasing_intents:
  - id: deviceAppManagement.deviceAppManagement.GetDeviceAppManagement
    intent: Get the app management settings
    question: What app management settings are configured for my tenant?
  - id: deviceAppManagement.deviceAppManagement.UpdateDeviceAppManagement
    intent: Update the app management settings
    question: How do I turn on Microsoft Store for Business app sync for my account?
  phrasing_ops: 2
  slug: microsoft-intune-deviceappmanagement-deviceappmanagement-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.iosManagedAppProtection API from Microsoft Intune — 10 operation(s) for deviceappmanagement.iosmanagedappprotection.
  name: Microsoft Intune Device App Management.ios Managed App Protection API
  phrasing_intents:
  - id: deviceAppManagement.ListIosManagedAppProtections
    intent: List iOS managed app protection policies
    question: Which iOS managed app protection policies are configured in Intune?
  - id: deviceAppManagement.CreateIosManagedAppProtections
    intent: Create an iOS managed app protection policy
    question: How do I create a new iOS managed app protection policy?
  - id: deviceAppManagement.GetIosManagedAppProtections
    intent: Get an iOS managed app protection policy
    question: What settings does a specific iOS app protection policy have?
  - id: deviceAppManagement.UpdateIosManagedAppProtections
    intent: Update an iOS managed app protection policy
    question: How do I change the settings of an existing iOS app protection policy?
  - id: deviceAppManagement.DeleteIosManagedAppProtections
    intent: Delete an iOS managed app protection policy
    question: How do I delete an iOS managed app protection policy?
  - id: deviceAppManagement.iosManagedAppProtections.ListApps
    intent: List apps deployed to an iOS app protection policy
    question: Which apps are deployed to a given iOS app protection policy?
  - id: deviceAppManagement.iosManagedAppProtections.CreateApps
    intent: Deploy an app to an iOS app protection policy
    question: How do I deploy an app to an iOS managed app protection policy?
  - id: deviceAppManagement.iosManagedAppProtections.GetApps
    intent: Get an app deployed to an iOS app protection policy
    question: What app identifier is deployed to a specific iOS app protection policy?
  phrasing_ops: 21
  slug: microsoft-intune-deviceappmanagement-iosmanagedappprotection-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.managedAppPolicy API from Microsoft Intune — 4 operation(s) for deviceappmanagement.managedapppolicy.
  name: Microsoft Intune Device App Management.managed App Policy API
  phrasing_intents:
  - id: deviceAppManagement.ListManagedAppPolicies
    intent: List managed app protection policies
    question: Which managed app protection policies are configured for my apps?
  - id: deviceAppManagement.CreateManagedAppPolicies
    intent: Create a managed app protection policy
    question: How do I create a new managed app protection policy?
  - id: deviceAppManagement.GetManagedAppPolicies
    intent: Get a managed app protection policy
    question: What apps and settings does one managed app policy cover?
  - id: deviceAppManagement.UpdateManagedAppPolicies
    intent: Update a managed app protection policy
    question: Can I rename an existing managed app protection policy?
  - id: deviceAppManagement.DeleteManagedAppPolicies
    intent: Delete a managed app protection policy
    question: How do I remove a managed app protection policy?
  - id: deviceAppManagement.managedAppPolicies.managedAppPolicy.targetApps
    intent: Target apps at a managed app policy
    question: How do I assign specific apps to a managed app protection policy?
  - id: deviceAppManagement.managedAppPolicies.GetCount-b24d
    intent: Count managed app protection policies
    question: How many managed app protection policies exist?
  phrasing_ops: 7
  slug: microsoft-intune-deviceappmanagement-managedapppolicy-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.managedAppRegistration API from Microsoft Intune — 15 operation(s) for deviceappmanagement.managedappregistration.
  name: Microsoft Intune Device App Management.managed App Registration API
  phrasing_intents:
  - id: deviceAppManagement.ListManagedAppRegistrations
    intent: List managed app registrations
    question: Which apps are registered for app protection management?
  - id: deviceAppManagement.CreateManagedAppRegistrations
    intent: Register an app for app protection
    question: How do I register an app so it can be managed by app protection policies?
  - id: deviceAppManagement.GetManagedAppRegistrations
    intent: Get a managed app registration
    question: What version and last sync time does a managed app registration have?
  - id: deviceAppManagement.UpdateManagedAppRegistrations
    intent: Update a managed app registration
    question: Can I change the app version recorded on a managed app registration?
  - id: deviceAppManagement.DeleteManagedAppRegistrations
    intent: Unregister an app from app protection
    question: How do I unregister an app so it stops being managed?
  - id: deviceAppManagement.managedAppRegistrations.ListAppliedPolicies
    intent: List policies applied to an app registration
    question: Which app protection policies are already applied to an app registration?
  - id: deviceAppManagement.managedAppRegistrations.CreateAppliedPolicies
    intent: Apply a policy to an app registration
    question: How do I apply an existing app protection policy to an app registration?
  - id: deviceAppManagement.managedAppRegistrations.GetAppliedPolicies
    intent: Get an applied policy on an app registration
    question: What does one policy applied to an app registration look like?
  phrasing_ops: 27
  slug: microsoft-intune-deviceappmanagement-managedappregistration-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.managedAppStatus API from Microsoft Intune — 3 operation(s) for deviceappmanagement.managedappstatus.
  name: Microsoft Intune Device App Management.managed App Status API
  phrasing_intents:
  - id: deviceAppManagement.ListManagedAppStatuses
    intent: List managed app status reports
    question: What app status reports exist for my managed apps?
  - id: deviceAppManagement.CreateManagedAppStatuses
    intent: Create a managed app status report
    question: How do I add a new status report for a managed app?
  - id: deviceAppManagement.GetManagedAppStatuses
    intent: Get a managed app status report
    question: What is the status of one managed app status report?
  - id: deviceAppManagement.UpdateManagedAppStatuses
    intent: Update a managed app status report
    question: Can I rename an existing managed app status report?
  - id: deviceAppManagement.DeleteManagedAppStatuses
    intent: Delete a managed app status report
    question: How do I remove a managed app status report?
  - id: deviceAppManagement.managedAppStatuses.GetCount-1655
    intent: Count managed app status reports
    question: How many managed app status reports are there?
  phrasing_ops: 6
  slug: microsoft-intune-deviceappmanagement-managedappstatus-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.managedDeviceMobileAppConfiguration API from Microsoft Intune — 15 operation(s) for deviceappmanagement.manageddevicemobileappconfiguration.
  name: Microsoft Intune Device App Management.managed Device Mobile App Configuration API
  phrasing_intents:
  - id: deviceAppManagement.ListMobileAppConfigurations
    intent: List mobile app configurations
    question: Which mobile app configurations are deployed to my devices?
  - id: deviceAppManagement.CreateMobileAppConfigurations
    intent: Create a mobile app configuration
    question: How do I create a mobile app configuration for an app?
  - id: deviceAppManagement.GetMobileAppConfigurations
    intent: Get a mobile app configuration
    question: What apps are targeted by a given mobile app configuration?
  - id: deviceAppManagement.UpdateMobileAppConfigurations
    intent: Update a mobile app configuration
    question: Can I change the description of an existing mobile app configuration?
  - id: deviceAppManagement.DeleteMobileAppConfigurations
    intent: Delete a mobile app configuration
    question: How do I remove a mobile app configuration?
  - id: deviceAppManagement.mobileAppConfigurations.ListAssignments
    intent: List assignments of a mobile app configuration
    question: Which groups is a mobile app configuration assigned to?
  - id: deviceAppManagement.mobileAppConfigurations.CreateAssignments
    intent: Assign a mobile app configuration to a group
    question: How do I assign a mobile app configuration to a group?
  - id: deviceAppManagement.mobileAppConfigurations.GetAssignments
    intent: Get one assignment of a mobile app configuration
    question: Which group is a specific assignment of a mobile app configuration pointing at?
  phrasing_ops: 31
  slug: microsoft-intune-deviceappmanagement-manageddevicemobileappconfiguration-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.managedEBook API from Microsoft Intune — 17 operation(s) for deviceappmanagement.managedebook.
  name: Microsoft Intune Device App Management.managed E Book API
  phrasing_intents:
  - id: deviceAppManagement.ListManagedEBooks
    intent: List managed eBooks
    question: Which e-books are managed in Intune for my devices?
  - id: deviceAppManagement.CreateManagedEBooks
    intent: Add a managed eBook
    question: How do I add an e-book to the managed eBook catalog?
  - id: deviceAppManagement.GetManagedEBooks
    intent: Get a managed eBook
    question: What publisher and information URL are set on a managed eBook?
  - id: deviceAppManagement.UpdateManagedEBooks
    intent: Update a managed eBook
    question: Can I change the description of a managed eBook?
  - id: deviceAppManagement.DeleteManagedEBooks
    intent: Delete a managed eBook
    question: How do I remove a managed eBook from the catalog?
  - id: deviceAppManagement.managedEBooks.ListAssignments
    intent: List assignments of a managed eBook
    question: Which groups have been assigned a managed eBook?
  - id: deviceAppManagement.managedEBooks.CreateAssignments
    intent: Assign a managed eBook to a group
    question: How do I assign a managed eBook to a group of users?
  - id: deviceAppManagement.managedEBooks.GetAssignments
    intent: Get an assignment of a managed eBook
    question: What install intent is set on one assignment of a managed eBook?
  phrasing_ops: 34
  slug: microsoft-intune-deviceappmanagement-managedebook-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.mdmWindowsInformationProtectionPolicy API from Microsoft Intune — 12 operation(s) for deviceappmanagement.mdmwindowsinformationprotectionpolicy.
  name: Microsoft Intune Device App Management.mdm Windows Information Protection Policy API
  phrasing_intents:
  - id: deviceAppManagement.ListMdmWindowsInformationProtectionPolicies
    intent: List Windows information protection policies
    question: Which Windows information protection policies are configured for MDM-managed devices?
  - id: deviceAppManagement.CreateMdmWindowsInformationProtectionPolicies
    intent: Create a Windows information protection policy
    question: How do I create a Windows information protection policy for MDM-managed devices?
  - id: deviceAppManagement.GetMdmWindowsInformationProtectionPolicies
    intent: Get a Windows information protection policy
    question: What settings does one Windows information protection policy contain?
  - id: deviceAppManagement.UpdateMdmWindowsInformationProtectionPolicies
    intent: Update a Windows information protection policy
    question: How do I change the settings of an existing Windows information protection policy?
  - id: deviceAppManagement.DeleteMdmWindowsInformationProtectionPolicies
    intent: Delete a Windows information protection policy
    question: How do I remove a Windows information protection policy?
  - id: deviceAppManagement.mdmWindowsInformationProtectionPolicies.ListAssignments
    intent: List assignments of a Windows information protection policy
    question: Which security groups is a Windows information protection policy assigned to?
  - id: deviceAppManagement.mdmWindowsInformationProtectionPolicies.CreateAssignments
    intent: Assign a Windows information protection policy to a group
    question: How do I assign a Windows information protection policy to a security group?
  - id: deviceAppManagement.mdmWindowsInformationProtectionPolicies.GetAssignments
    intent: Get an MDM WIP policy assignment
    question: Which security group is a given Windows information protection policy assigned to?
  phrasing_ops: 24
  slug: microsoft-intune-deviceappmanagement-mdmwindowsinformationprotectionpolicy-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.mobileApp API from Microsoft Intune — 278 operation(s) for deviceappmanagement.mobileapp.
  name: Microsoft Intune Device App Management.mobile App API
  slug: microsoft-intune-deviceappmanagement-mobileapp-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.mobileAppCategory API from Microsoft Intune — 3 operation(s) for deviceappmanagement.mobileappcategory.
  name: Microsoft Intune Device App Management.mobile App Category API
  phrasing_intents:
  - id: deviceAppManagement.ListMobileAppCategories
    intent: List mobile app categories
    question: What mobile app categories are set up in Intune for app deployment?
  - id: deviceAppManagement.CreateMobileAppCategories
    intent: Create a mobile app category
    question: How do I create a new category for mobile apps in Intune?
  - id: deviceAppManagement.GetMobileAppCategories
    intent: Get a mobile app category
    question: What is the display name of one mobile app category?
  - id: deviceAppManagement.UpdateMobileAppCategories
    intent: Rename a mobile app category
    question: Can I rename an existing mobile app category?
  - id: deviceAppManagement.DeleteMobileAppCategories
    intent: Delete a mobile app category
    question: How do I remove a mobile app category I no longer use?
  - id: deviceAppManagement.mobileAppCategories.GetCount-03a0
    intent: Count mobile app categories
    question: How many mobile app categories exist in Intune?
  phrasing_ops: 6
  slug: microsoft-intune-deviceappmanagement-mobileappcategory-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.mobileAppRelationship API from Microsoft Intune — 3 operation(s) for deviceappmanagement.mobileapprelationship.
  name: Microsoft Intune Device App Management.mobile App Relationship API
  phrasing_intents:
  - id: deviceAppManagement.ListMobileAppRelationships
    intent: List mobile app relationships
    question: Which apps depend on or supersede other mobile apps in Intune?
  - id: deviceAppManagement.CreateMobileAppRelationships
    intent: Create an app relationship
    question: How do I record that one mobile app depends on another?
  - id: deviceAppManagement.GetMobileAppRelationships
    intent: Get a mobile app relationship
    question: What source and target apps does a given relationship connect?
  - id: deviceAppManagement.UpdateMobileAppRelationships
    intent: Update a mobile app relationship
    question: Can I change the source or target of an existing app relationship?
  - id: deviceAppManagement.DeleteMobileAppRelationships
    intent: Delete a mobile app relationship
    question: How do I remove an app dependency or supersedence relationship?
  - id: deviceAppManagement.mobileAppRelationships.GetCount-a82f
    intent: Count mobile app relationships
    question: How many mobile app relationships exist?
  phrasing_ops: 6
  slug: microsoft-intune-deviceappmanagement-mobileapprelationship-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.targetedManagedAppConfiguration API from Microsoft Intune — 12 operation(s) for deviceappmanagement.targetedmanagedappconfiguration.
  name: Microsoft Intune Device App Management.targeted Managed App Configuration API
  phrasing_intents:
  - id: deviceAppManagement.ListTargetedManagedAppConfigurations
    intent: List targeted managed app configurations
    question: Which targeted managed app configurations are deployed to apps?
  - id: deviceAppManagement.CreateTargetedManagedAppConfigurations
    intent: Create a targeted managed app configuration
    question: How do I create a configuration that targets certain apps?
  - id: deviceAppManagement.GetTargetedManagedAppConfigurations
    intent: Get a targeted managed app configuration
    question: What apps and assignments does a targeted app configuration cover?
  - id: deviceAppManagement.UpdateTargetedManagedAppConfigurations
    intent: Update a targeted managed app configuration
    question: Can I change the apps a targeted app configuration applies to?
  - id: deviceAppManagement.DeleteTargetedManagedAppConfigurations
    intent: Delete a targeted managed app configuration
    question: How do I remove a targeted app configuration?
  - id: deviceAppManagement.targetedManagedAppConfigurations.ListApps
    intent: List apps deployed by a targeted configuration
    question: Which apps is a targeted managed app configuration deployed to?
  - id: deviceAppManagement.targetedManagedAppConfigurations.CreateApps
    intent: Add an app to a targeted configuration
    question: How do I add an app to a targeted managed app configuration?
  - id: deviceAppManagement.targetedManagedAppConfigurations.GetApps
    intent: Get an app deployed by a targeted configuration
    question: What app identifier does a targeted configuration use for one app?
  phrasing_ops: 23
  slug: microsoft-intune-deviceappmanagement-targetedmanagedappconfiguration-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.vppToken API from Microsoft Intune — 4 operation(s) for deviceappmanagement.vpptoken.
  name: Microsoft Intune Device App Management.vpp Token API
  phrasing_intents:
  - id: deviceAppManagement.ListVppTokens
    intent: List Apple Volume Purchase Program tokens
    question: Which Apple Volume Purchase Program tokens are registered in my Intune tenant?
  - id: deviceAppManagement.CreateVppTokens
    intent: Register an Apple Volume Purchase Program token
    question: How do I register a new Apple Volume Purchase Program token in Intune?
  - id: deviceAppManagement.GetVppTokens
    intent: Get one Apple Volume Purchase Program token
    question: What are the details of a specific VPP token?
  - id: deviceAppManagement.UpdateVppTokens
    intent: Update an Apple Volume Purchase Program token
    question: Can I change the expiration date of a VPP token?
  - id: deviceAppManagement.DeleteVppTokens
    intent: Remove an Apple Volume Purchase Program token
    question: How do I remove a VPP token from Intune?
  - id: deviceAppManagement.vppTokens.vppToken.syncLicenses
    intent: Sync licenses for a VPP token
    question: How do I refresh the app licenses for a VPP token?
  - id: deviceAppManagement.vppTokens.GetCount-d643
    intent: Count Apple Volume Purchase Program tokens
    question: How many VPP tokens are registered in my tenant?
  phrasing_ops: 7
  slug: microsoft-intune-deviceappmanagement-vpptoken-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceAppManagement.windowsInformationProtectionPolicy API from Microsoft Intune — 12 operation(s) for deviceappmanagement.windowsinformationprotectionpolicy.
  name: Microsoft Intune Device App Management.windows Information Protection Policy API
  phrasing_intents:
  - id: deviceAppManagement.ListWindowsInformationProtectionPolicies
    intent: List Windows information protection policies
    question: Which Windows information protection policies are configured for apps on non-MDM-enrolled devices?
  - id: deviceAppManagement.CreateWindowsInformationProtectionPolicies
    intent: Create a Windows information protection policy
    question: How do I create a Windows information protection policy for apps on non-MDM-enrolled devices?
  - id: deviceAppManagement.GetWindowsInformationProtectionPolicies
    intent: Get a Windows information protection policy
    question: What PIN length and lockout settings does a specific Windows information protection policy use?
  - id: deviceAppManagement.UpdateWindowsInformationProtectionPolicies
    intent: Update a Windows information protection policy
    question: How do I change the PIN expiration days on an existing Windows information protection policy?
  - id: deviceAppManagement.DeleteWindowsInformationProtectionPolicies
    intent: Delete a Windows information protection policy
    question: How do I delete a Windows information protection policy?
  - id: deviceAppManagement.windowsInformationProtectionPolicies.ListAssignments
    intent: List assignments of a Windows information protection policy
    question: Which security groups is a Windows information protection policy assigned to?
  - id: deviceAppManagement.windowsInformationProtectionPolicies.CreateAssignments
    intent: Assign a Windows information protection policy to a group
    question: How do I assign a Windows information protection policy to a security group?
  - id: deviceAppManagement.windowsInformationProtectionPolicies.GetAssignments
    intent: Get the group a WIP policy is assigned to
    question: Is a given Windows Information Protection policy assigned to a security group?
  phrasing_ops: 24
  slug: microsoft-intune-deviceappmanagement-windowsinformationprotectionpolicy-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.applePushNotificationCertificate API from Microsoft Intune — 2 operation(s) for devicemanagement.applepushnotificationcertificate.
  name: Microsoft Intune Device Management.apple Push Notification Certificate API
  phrasing_intents:
  - id: deviceManagement.GetApplePushNotificationCertificate
    intent: Get the Apple push notification certificate
    question: What push certificate is currently installed for Apple push notifications?
  - id: deviceManagement.UpdateApplePushNotificationCertificate
    intent: Update the Apple push notification certificate
    question: How do I upload a new Apple push notification certificate?
  - id: deviceManagement.DeleteApplePushNotificationCertificate
    intent: Remove the Apple push notification certificate
    question: How do I remove the Apple push notification certificate?
  - id: deviceManagement.applePushNotificationCertificate.downloadApplePushNotificationCertificateSigningRequest
    intent: Download the Apple push notification signing request
    question: How do I download the signing request for a new Apple push notification certificate?
  phrasing_ops: 4
  slug: microsoft-intune-devicemanagement-applepushnotificationcertificate-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.auditEvent API from Microsoft Intune — 5 operation(s) for devicemanagement.auditevent.
  name: Microsoft Intune Device Management.audit Event API
  phrasing_intents:
  - id: deviceManagement.ListAuditEvents
    intent: List audit events in Intune
    question: Who changed what in Intune over the last week?
  - id: deviceManagement.CreateAuditEvents
    intent: Create a custom audit event
    question: Can I add a custom audit event for an internal test?
  - id: deviceManagement.GetAuditEvents
    intent: Get one audit event
    question: What happened in a specific audit event?
  - id: deviceManagement.UpdateAuditEvents
    intent: Update an audit event
    question: Can I correct the category on an existing audit event?
  - id: deviceManagement.DeleteAuditEvents
    intent: Delete an audit event
    question: Can I remove a test audit event?
  - id: deviceManagement.auditEvents.GetCount-7cd0
    intent: Count audit events
    question: How many audit events are there in total?
  - id: deviceManagement.auditEvents.getAuditActivityTypes
    intent: List audit activity types for a category
    question: Which activity types exist in the device management category?
  - id: deviceManagement.auditEvents.getAuditCategories
    intent: List audit categories
    question: What audit categories are available?
  phrasing_ops: 8
  slug: microsoft-intune-devicemanagement-auditevent-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.complianceManagementPartner API from Microsoft Intune — 3 operation(s) for devicemanagement.compliancemanagementpartner.
  name: Microsoft Intune Device Management.compliance Management Partner API
  phrasing_intents:
  - id: deviceManagement.ListComplianceManagementPartners
    intent: List compliance management partners
    question: Which compliance management partners are configured for my tenant?
  - id: deviceManagement.CreateComplianceManagementPartners
    intent: Add a compliance management partner
    question: How do I onboard a third-party partner for compliance management?
  - id: deviceManagement.GetComplianceManagementPartners
    intent: Get a compliance management partner
    question: What state is a particular compliance management partner in?
  - id: deviceManagement.UpdateComplianceManagementPartners
    intent: Update a compliance management partner
    question: Can I change the user groups a partner enrolls for iOS devices?
  - id: deviceManagement.DeleteComplianceManagementPartners
    intent: Remove a compliance management partner
    question: How do I stop using a compliance management partner?
  - id: deviceManagement.complianceManagementPartners.GetCount-eeb1
    intent: Count compliance management partners
    question: How many compliance management partners are configured?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-compliancemanagementpartner-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.detectedApp API from Microsoft Intune — 6 operation(s) for devicemanagement.detectedapp.
  name: Microsoft Intune Device Management.detected App API
  phrasing_intents:
  - id: deviceManagement.ListDetectedApps
    intent: List discovered apps
    question: Which apps have been discovered on our devices?
  - id: deviceManagement.CreateDetectedApps
    intent: Add a discovered app
    question: How do I add a discovered app to Intune?
  - id: deviceManagement.GetDetectedApps
    intent: Get a discovered app
    question: What publisher and version does a discovered app have?
  - id: deviceManagement.UpdateDetectedApps
    intent: Update a discovered app
    question: Can I change the publisher of a discovered app?
  - id: deviceManagement.DeleteDetectedApps
    intent: Remove a discovered app
    question: How do I remove a discovered app?
  - id: deviceManagement.detectedApps.ListManagedDevices
    intent: List devices with a discovered app
    question: Which devices have a particular discovered app installed?
  - id: deviceManagement.detectedApps.GetManagedDevices
    intent: Get one device with a discovered app
    question: What details are recorded for a single device that has a discovered app?
  - id: deviceManagement.detectedApps.managedDevices.GetCount-d78c
    intent: Count devices with a discovered app
    question: How many devices have a particular discovered app?
  phrasing_ops: 9
  slug: microsoft-intune-devicemanagement-detectedapp-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceAndAppManagementRoleAssignment API from Microsoft Intune — 4 operation(s) for devicemanagement.deviceandappmanagementroleassignment.
  name: Microsoft Intune Device Management.device And App Management Role Assignment API
  phrasing_intents:
  - id: deviceManagement.ListRoleAssignments
    intent: List role assignments
    question: Which security groups are assigned to Intune admin roles?
  - id: deviceManagement.CreateRoleAssignments
    intent: Assign a security group to a role
    question: How do I give a security group admin rights in Intune?
  - id: deviceManagement.GetRoleAssignments
    intent: Get a role assignment
    question: Who is assigned to a specific role?
  - id: deviceManagement.UpdateRoleAssignments
    intent: Change the groups in a role assignment
    question: Can I change which security groups are assigned to a role?
  - id: deviceManagement.DeleteRoleAssignments
    intent: Revoke a role assignment
    question: How do I remove a security group from a role?
  - id: deviceManagement.roleAssignments.GetRoleDefinition
    intent: Get the role definition of an assignment
    question: What permissions does a given role assignment grant?
  - id: deviceManagement.roleAssignments.GetCount-13e6
    intent: Count role assignments
    question: How many role assignments exist?
  phrasing_ops: 7
  slug: microsoft-intune-devicemanagement-deviceandappmanagementroleassignment-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceCategory API from Microsoft Intune — 3 operation(s) for devicemanagement.devicecategory.
  name: Microsoft Intune Device Management.device Category API
  phrasing_intents:
  - id: deviceManagement.ListDeviceCategories
    intent: List device categories
    question: What device categories have been defined in my tenant?
  - id: deviceManagement.CreateDeviceCategories
    intent: Create a device category
    question: How do I group devices into a new category?
  - id: deviceManagement.GetDeviceCategories
    intent: Get a device category
    question: What is the description of one device category?
  - id: deviceManagement.UpdateDeviceCategories
    intent: Update a device category
    question: Can I rename an existing device category?
  - id: deviceManagement.DeleteDeviceCategories
    intent: Delete a device category
    question: How do I remove a device category?
  - id: deviceManagement.deviceCategories.GetCount-ed54
    intent: Count device categories
    question: How many device categories exist in my tenant?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-devicecategory-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceCompliancePolicy API from Microsoft Intune — 25 operation(s) for devicemanagement.devicecompliancepolicy.
  name: Microsoft Intune Device Management.device Compliance Policy API
  phrasing_intents:
  - id: deviceManagement.ListDeviceCompliancePolicies
    intent: List device compliance policies
    question: What compliance policies are defined for our devices?
  - id: deviceManagement.CreateDeviceCompliancePolicies
    intent: Create a device compliance policy
    question: How do I create a new compliance policy for iOS devices?
  - id: deviceManagement.GetDeviceCompliancePolicies
    intent: Get a device compliance policy
    question: What settings does one device compliance policy contain?
  - id: deviceManagement.UpdateDeviceCompliancePolicies
    intent: Update a device compliance policy
    question: Can I rename an existing device compliance policy?
  - id: deviceManagement.DeleteDeviceCompliancePolicies
    intent: Delete a device compliance policy
    question: How do I delete a device compliance policy?
  - id: deviceManagement.deviceCompliancePolicies.ListAssignments
    intent: List assignments of a compliance policy
    question: Which groups is a device compliance policy assigned to?
  - id: deviceManagement.deviceCompliancePolicies.CreateAssignments
    intent: Assign a compliance policy to a group
    question: How do I assign a device compliance policy to a group?
  - id: deviceManagement.deviceCompliancePolicies.GetAssignments
    intent: Get one assignment of a compliance policy
    question: What target does a specific compliance policy assignment have?
  phrasing_ops: 50
  slug: microsoft-intune-devicemanagement-devicecompliancepolicy-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceCompliancePolicyDeviceStateSummary API from Microsoft Intune — 1 operation(s) for devicemanagement.devicecompliancepolicydevicestatesummary.
  name: Microsoft Intune Device Management.device Compliance Policy Device State Summary API
  phrasing_intents:
  - id: deviceManagement.GetDeviceCompliancePolicyDeviceStateSummary
    intent: Get the device compliance policy summary
    question: How many devices are compliant versus non-compliant against my compliance policies?
  - id: deviceManagement.UpdateDeviceCompliancePolicyDeviceStateSummary
    intent: Update the device compliance policy summary
    question: How do I update the compliance policy device state summary?
  - id: deviceManagement.DeleteDeviceCompliancePolicyDeviceStateSummary
    intent: Delete the device compliance policy summary
    question: Can I delete the compliance policy device state summary?
  phrasing_ops: 3
  slug: microsoft-intune-devicemanagement-devicecompliancepolicydevicestatesummary-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceCompliancePolicySettingStateSummary API from Microsoft Intune — 6 operation(s) for devicemanagement.devicecompliancepolicysettingstatesummary.
  name: Microsoft Intune Device Management.device Compliance Policy Setting State Summary API
  phrasing_intents:
  - id: deviceManagement.ListDeviceCompliancePolicySettingStateSummaries
    intent: List compliance setting state summaries
    question: How many devices are compliant, non-compliant or in error for each compliance policy setting?
  - id: deviceManagement.CreateDeviceCompliancePolicySettingStateSummaries
    intent: Create a compliance setting state summary
    question: How do I record the summary state of a compliance policy setting across my devices?
  - id: deviceManagement.GetDeviceCompliancePolicySettingStateSummaries
    intent: Get a compliance setting state summary
    question: What are the counts for a single compliance setting state summary?
  - id: deviceManagement.UpdateDeviceCompliancePolicySettingStateSummaries
    intent: Update a compliance setting state summary
    question: How do I correct the compliant or error counts in a setting summary?
  - id: deviceManagement.DeleteDeviceCompliancePolicySettingStateSummaries
    intent: Delete a compliance setting state summary
    question: How do I remove a compliance setting state summary?
  - id: deviceManagement.deviceCompliancePolicySettingStateSummaries.ListDeviceComplianceSettingStates
    intent: List device compliance setting states
    question: Which devices are failing a particular compliance policy setting?
  - id: deviceManagement.deviceCompliancePolicySettingStateSummaries.CreateDeviceComplianceSettingStates
    intent: Record a device's compliance state for a setting
    question: How do I report that a specific device is compliant or non-compliant with a policy setting?
  - id: deviceManagement.deviceCompliancePolicySettingStateSummaries.GetDeviceComplianceSettingStates
    intent: Get a device's compliance state for a setting
    question: What state is one device in for a compliance policy setting?
  phrasing_ops: 12
  slug: microsoft-intune-devicemanagement-devicecompliancepolicysettingstatesummary-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceConfiguration API from Microsoft Intune — 19 operation(s) for devicemanagement.deviceconfiguration.
  name: Microsoft Intune Device Management.device Configuration API
  phrasing_intents:
  - id: deviceManagement.ListDeviceConfigurations
    intent: List device configurations
    question: Which device configurations are deployed in my tenant?
  - id: deviceManagement.CreateDeviceConfigurations
    intent: Create a device configuration
    question: How do I create a new device configuration for Windows devices?
  - id: deviceManagement.GetDeviceConfigurations
    intent: Get a device configuration
    question: What settings does a particular device configuration contain?
  - id: deviceManagement.UpdateDeviceConfigurations
    intent: Update a device configuration
    question: Can I rename an existing device configuration?
  - id: deviceManagement.DeleteDeviceConfigurations
    intent: Delete a device configuration
    question: How do I remove a device configuration I no longer use?
  - id: deviceManagement.deviceConfigurations.ListAssignments
    intent: List assignments of a device configuration
    question: Which groups or users is a device configuration assigned to?
  - id: deviceManagement.deviceConfigurations.CreateAssignments
    intent: Assign a device configuration to a group
    question: How do I deploy a device configuration to a group of devices?
  - id: deviceManagement.deviceConfigurations.GetAssignments
    intent: Get one assignment of a device configuration
    question: What does a specific device configuration assignment look like?
  phrasing_ops: 38
  slug: microsoft-intune-devicemanagement-deviceconfiguration-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceConfigurationDeviceStateSummary API from Microsoft Intune — 1 operation(s) for devicemanagement.deviceconfigurationdevicestatesummary.
  name: Microsoft Intune Device Management.device Configuration Device State Summary API
  phrasing_intents:
  - id: deviceManagement.GetDeviceConfigurationDeviceStateSummaries
    intent: Summarize compliance state of device configurations
    question: How many devices are compliant with each device configuration?
  - id: deviceManagement.UpdateDeviceConfigurationDeviceStateSummaries
    intent: Update the device configuration state summary
    question: How do I correct the number of non-compliant devices in the summary?
  - id: deviceManagement.DeleteDeviceConfigurationDeviceStateSummaries
    intent: Delete the device configuration state summary
    question: Can I clear the device configuration state summary?
  phrasing_ops: 3
  slug: microsoft-intune-devicemanagement-deviceconfigurationdevicestatesummary-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceEnrollmentConfiguration API from Microsoft Intune — 8 operation(s) for devicemanagement.deviceenrollmentconfiguration.
  name: Microsoft Intune Device Management.device Enrollment Configuration API
  phrasing_intents:
  - id: deviceManagement.ListDeviceEnrollmentConfigurations
    intent: List device enrollment configurations
    question: Which device enrollment configurations are set up in Intune?
  - id: deviceManagement.CreateDeviceEnrollmentConfigurations
    intent: Create a device enrollment configuration
    question: How do I create a new enrollment configuration for Windows devices?
  - id: deviceManagement.GetDeviceEnrollmentConfigurations
    intent: Get a device enrollment configuration
    question: What priority and assignments does a particular enrollment configuration have?
  - id: deviceManagement.UpdateDeviceEnrollmentConfigurations
    intent: Update a device enrollment configuration
    question: Can I change the priority of an existing enrollment configuration?
  - id: deviceManagement.DeleteDeviceEnrollmentConfigurations
    intent: Delete a device enrollment configuration
    question: How do I remove an enrollment configuration I no longer use?
  - id: deviceManagement.deviceEnrollmentConfigurations.ListAssignments
    intent: List assignments of an enrollment configuration
    question: Which groups is a given enrollment configuration assigned to?
  - id: deviceManagement.deviceEnrollmentConfigurations.CreateAssignments
    intent: Assign an enrollment configuration to a group
    question: How do I assign an enrollment configuration to a security group?
  - id: deviceManagement.deviceEnrollmentConfigurations.GetAssignments
    intent: Get one assignment of an enrollment configuration
    question: What does a specific enrollment configuration assignment target?
  phrasing_ops: 14
  slug: microsoft-intune-devicemanagement-deviceenrollmentconfiguration-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceManagement API from Microsoft Intune — 1 operation(s) for devicemanagement.devicemanagement.
  name: Microsoft Intune Device Management.device Management API
  phrasing_intents:
  - id: deviceManagement.deviceManagement.GetDeviceManagement
    intent: Get device management settings
    question: What device management settings are configured in Intune?
  - id: deviceManagement.deviceManagement.UpdateDeviceManagement
    intent: Update the Intune device management account
    question: How do I change the subscription state of my Intune device management account?
  phrasing_ops: 2
  slug: microsoft-intune-devicemanagement-devicemanagement-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceManagement.Functions API from Microsoft Intune — 3 operation(s) for devicemanagement.devicemanagement.functions.
  name: Microsoft Intune Device Management.device Management.Functions API
  phrasing_intents:
  - id: deviceManagement.getEffectivePermissions
    intent: Get my effective device management permissions
    question: Which device management permissions does the signed-in user actually have?
  - id: deviceManagement.userExperienceAnalyticsSummarizeWorkFromAnywhereDevices
    intent: Summarize work-from-anywhere devices
    question: How many of my devices are being used for work-from-anywhere?
  - id: deviceManagement.verifyWindowsEnrollmentAutoDiscovery
    intent: Check Windows enrollment auto-discovery
    question: Is Windows enrollment auto-discovery working for my domain?
  phrasing_ops: 3
  slug: microsoft-intune-devicemanagement-devicemanagement-functions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceManagementExchangeConnector API from Microsoft Intune — 4 operation(s) for devicemanagement.devicemanagementexchangeconnector.
  name: Microsoft Intune Device Management.device Management Exchange Connector API
  phrasing_intents:
  - id: deviceManagement.ListExchangeConnectors
    intent: List Exchange connectors
    question: Which Exchange connectors are configured in my tenant?
  - id: deviceManagement.CreateExchangeConnectors
    intent: Create an Exchange connector
    question: How do I add an Exchange connector for email sync?
  - id: deviceManagement.GetExchangeConnectors
    intent: Get an Exchange connector
    question: What status and last sync time does a particular Exchange connector have?
  - id: deviceManagement.UpdateExchangeConnectors
    intent: Update an Exchange connector
    question: Can I change the status of an existing Exchange connector?
  - id: deviceManagement.DeleteExchangeConnectors
    intent: Delete an Exchange connector
    question: How do I remove an Exchange connector I no longer use?
  - id: deviceManagement.exchangeConnectors.deviceManagementExchangeConnector.sync
    intent: Sync an Exchange connector
    question: How do I force an Exchange connector to sync now?
  - id: deviceManagement.exchangeConnectors.GetCount-7e43
    intent: Count Exchange connectors
    question: How many Exchange connectors are configured in my tenant?
  phrasing_ops: 7
  slug: microsoft-intune-devicemanagement-devicemanagementexchangeconnector-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceManagementPartner API from Microsoft Intune — 4 operation(s) for devicemanagement.devicemanagementpartner.
  name: Microsoft Intune Device Management.device Management Partner API
  phrasing_intents:
  - id: deviceManagement.ListDeviceManagementPartners
    intent: List device management partners
    question: Which third-party device management partners are configured in my tenant?
  - id: deviceManagement.CreateDeviceManagementPartners
    intent: Add a device management partner
    question: How do I connect a partner app to Intune for device management?
  - id: deviceManagement.GetDeviceManagementPartners
    intent: Get a device management partner
    question: What state is a particular device management partner in?
  - id: deviceManagement.UpdateDeviceManagementPartners
    intent: Update a device management partner
    question: Can I change the groups that require partner enrollment?
  - id: deviceManagement.DeleteDeviceManagementPartners
    intent: Remove a device management partner
    question: How do I disconnect a partner from Intune?
  - id: deviceManagement.deviceManagementPartners.deviceManagementPartner.terminate
    intent: Terminate a device management partner
    question: How do I end a partner's management of my devices?
  - id: deviceManagement.deviceManagementPartners.GetCount-6f25
    intent: Count device management partners
    question: How many device management partners are configured?
  phrasing_ops: 7
  slug: microsoft-intune-devicemanagement-devicemanagementpartner-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceManagementReports API from Microsoft Intune — 23 operation(s) for devicemanagement.devicemanagementreports.
  name: Microsoft Intune Device Management.device Management Reports API
  phrasing_intents:
  - id: deviceManagement.GetReports
    intent: List device compliance and configuration reports
    question: What compliance and configuration reports does Intune offer?
  - id: deviceManagement.UpdateReports
    intent: Update the device management reports settings
    question: Is it possible to change the device management reports configuration?
  - id: deviceManagement.DeleteReports
    intent: Delete the device management reports container
    question: Can I delete the device management reports container?
  - id: deviceManagement.reports.ListExportJobs
    intent: List report export jobs
    question: Which report export jobs have been run?
  - id: deviceManagement.reports.CreateExportJobs
    intent: Export a device management report
    question: How do I export a compliance or configuration report as a file?
  - id: deviceManagement.reports.GetExportJobs
    intent: Get a report export job
    question: Has my report export finished?
  - id: deviceManagement.reports.UpdateExportJobs
    intent: Update a report export job
    question: Can I change the status of a report export job?
  - id: deviceManagement.reports.DeleteExportJobs
    intent: Delete a report export job
    question: Can I delete a report export job?
  phrasing_ops: 28
  slug: microsoft-intune-devicemanagement-devicemanagementreports-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceManagementTroubleshootingEvent API from Microsoft Intune — 3 operation(s) for devicemanagement.devicemanagementtroubleshootingevent.
  name: Microsoft Intune Device Management.device Management Troubleshooting Event API
  phrasing_intents:
  - id: deviceManagement.ListTroubleshootingEvents
    intent: List device troubleshooting events
    question: What troubleshooting events have been logged for devices in my tenant?
  - id: deviceManagement.CreateTroubleshootingEvents
    intent: Record a device troubleshooting event
    question: How do I log a troubleshooting event for a device?
  - id: deviceManagement.GetTroubleshootingEvents
    intent: Get a device troubleshooting event
    question: What happened in a specific device troubleshooting event?
  - id: deviceManagement.UpdateTroubleshootingEvents
    intent: Update a device troubleshooting event
    question: Can I change the correlation ID on a troubleshooting event?
  - id: deviceManagement.DeleteTroubleshootingEvents
    intent: Delete a device troubleshooting event
    question: Can I delete a troubleshooting event I logged by mistake?
  - id: deviceManagement.troubleshootingEvents.GetCount-0f54
    intent: Count device troubleshooting events
    question: How many troubleshooting events are logged in my tenant?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-devicemanagementtroubleshootingevent-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.importedWindowsAutopilotDeviceIdentity API from Microsoft Intune — 4 operation(s) for devicemanagement.importedwindowsautopilotdeviceidentity.
  name: Microsoft Intune Device Management.imported Windows Autopilot Device Identity API
  phrasing_intents:
  - id: deviceManagement.ListImportedWindowsAutopilotDeviceIdentities
    intent: List imported Windows Autopilot devices
    question: Which Windows Autopilot devices have been imported into Intune?
  - id: deviceManagement.CreateImportedWindowsAutopilotDeviceIdentities
    intent: Import a Windows Autopilot device
    question: How do I import a Windows Autopilot device into Intune?
  - id: deviceManagement.GetImportedWindowsAutopilotDeviceIdentities
    intent: Get an imported Windows Autopilot device
    question: What state is a particular imported Windows Autopilot device in?
  - id: deviceManagement.UpdateImportedWindowsAutopilotDeviceIdentities
    intent: Update an imported Windows Autopilot device
    question: Can I change the user a Windows Autopilot device is assigned to?
  - id: deviceManagement.DeleteImportedWindowsAutopilotDeviceIdentities
    intent: Delete an imported Windows Autopilot device
    question: How do I remove an imported Windows Autopilot device?
  - id: deviceManagement.importedWindowsAutopilotDeviceIdentities.GetCount-36aa
    intent: Count imported Windows Autopilot devices
    question: How many Windows Autopilot devices have been imported?
  - id: deviceManagement.importedWindowsAutopilotDeviceIdentities.import
    intent: Import Windows Autopilot devices in bulk
    question: How do I bulk import several Windows Autopilot devices at once?
  phrasing_ops: 7
  slug: microsoft-intune-devicemanagement-importedwindowsautopilotdeviceidentity-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.iosUpdateDeviceStatus API from Microsoft Intune — 3 operation(s) for devicemanagement.iosupdatedevicestatus.
  name: Microsoft Intune Device Management.ios Update Device Status API
  phrasing_intents:
  - id: deviceManagement.ListIosUpdateStatuses
    intent: List iOS update installation statuses
    question: Which iOS devices are still waiting for an update?
  - id: deviceManagement.CreateIosUpdateStatuses
    intent: Report an iOS update status
    question: How do I report that an iOS device has installed an update?
  - id: deviceManagement.GetIosUpdateStatuses
    intent: Get an iOS update status
    question: What install status does a specific iOS device report?
  - id: deviceManagement.UpdateIosUpdateStatuses
    intent: Update an iOS update status
    question: How do I correct the install status of an iOS device?
  - id: deviceManagement.DeleteIosUpdateStatuses
    intent: Delete an iOS update status
    question: Can I remove an iOS update status record?
  - id: deviceManagement.iosUpdateStatuses.GetCount-c734
    intent: Count iOS update statuses
    question: How many iOS devices have reported update statuses?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-iosupdatedevicestatus-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.managedDevice API from Microsoft Intune — 38 operation(s) for devicemanagement.manageddevice.
  name: Microsoft Intune Device Management.managed Device API
  phrasing_intents:
  - id: deviceManagement.ListManagedDevices
    intent: List managed devices
    question: Which devices are enrolled in Intune and managed by my tenant?
  - id: deviceManagement.CreateManagedDevices
    intent: Enroll a new device into Intune
    question: How do I enroll a new iPhone into Intune management?
  - id: deviceManagement.GetManagedDevices
    intent: Get a managed device
    question: What is the compliance state of one managed device?
  - id: deviceManagement.UpdateManagedDevices
    intent: Update a managed device
    question: Can I change the notes on a managed device?
  - id: deviceManagement.DeleteManagedDevices
    intent: Remove a managed device
    question: How do I remove a device from Intune management?
  - id: deviceManagement.managedDevices.GetDeviceCategory
    intent: Get a device's category
    question: Which device category is a managed device assigned to?
  - id: deviceManagement.managedDevices.UpdateDeviceCategory
    intent: Update a device category for a device
    question: How do I rename the device category a device belongs to?
  - id: deviceManagement.managedDevices.DeleteDeviceCategory
    intent: Unassign a device category from a device
    question: How do I remove the category from a managed device?
  phrasing_ops: 59
  slug: microsoft-intune-devicemanagement-manageddevice-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.managedDeviceOverview API from Microsoft Intune — 1 operation(s) for devicemanagement.manageddeviceoverview.
  name: Microsoft Intune Device Management.managed Device Overview API
  phrasing_intents:
  - id: deviceManagement.GetManagedDeviceOverview
    intent: Get the managed device overview
    question: How many devices are managed in Intune, and what's the overall compliance status?
  phrasing_ops: 1
  slug: microsoft-intune-devicemanagement-manageddeviceoverview-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.mobileAppTroubleshootingEvent API from Microsoft Intune — 7 operation(s) for devicemanagement.mobileapptroubleshootingevent.
  name: Microsoft Intune Device Management.mobile App Troubleshooting Event API
  phrasing_intents:
  - id: deviceManagement.ListMobileAppTroubleshootingEvents
    intent: List mobile app troubleshooting events
    question: Which mobile app troubleshooting events have been recorded for my apps?
  - id: deviceManagement.CreateMobileAppTroubleshootingEvents
    intent: Record a mobile app troubleshooting event
    question: How do I log a new troubleshooting event for a mobile app?
  - id: deviceManagement.GetMobileAppTroubleshootingEvents
    intent: Get a mobile app troubleshooting event
    question: What details are stored on one mobile app troubleshooting event?
  - id: deviceManagement.UpdateMobileAppTroubleshootingEvents
    intent: Update a mobile app troubleshooting event
    question: Can I change the type of an existing mobile app troubleshooting event?
  - id: deviceManagement.DeleteMobileAppTroubleshootingEvents
    intent: Delete a mobile app troubleshooting event
    question: How do I remove a mobile app troubleshooting event?
  - id: deviceManagement.mobileAppTroubleshootingEvents.ListAppLogCollectionRequests
    intent: List log requests for an app troubleshooting event
    question: Is there a log collection request attached to an app troubleshooting event?
  - id: deviceManagement.mobileAppTroubleshootingEvents.CreateAppLogCollectionRequests
    intent: Request app logs for a troubleshooting event
    question: How do I ask for app logs to be collected for a mobile app troubleshooting event?
  - id: deviceManagement.mobileAppTroubleshootingEvents.GetAppLogCollectionRequests
    intent: Get one app log collection request
    question: What status does one app log collection request have?
  phrasing_ops: 13
  slug: microsoft-intune-devicemanagement-mobileapptroubleshootingevent-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.mobileThreatDefenseConnector API from Microsoft Intune — 3 operation(s) for devicemanagement.mobilethreatdefenseconnector.
  name: Microsoft Intune Device Management.mobile Threat Defense Connector API
  phrasing_intents:
  - id: deviceManagement.ListMobileThreatDefenseConnectors
    intent: List Mobile Threat Defense connectors
    question: Which Mobile Threat Defense connectors are configured in my tenant?
  - id: deviceManagement.CreateMobileThreatDefenseConnectors
    intent: Add a Mobile Threat Defense connector
    question: How do I connect a Mobile Threat Defense partner to Intune?
  - id: deviceManagement.GetMobileThreatDefenseConnectors
    intent: Get a Mobile Threat Defense connector
    question: What state is one Mobile Threat Defense connector in?
  - id: deviceManagement.UpdateMobileThreatDefenseConnectors
    intent: Update a Mobile Threat Defense connector
    question: Can I change how long Intune waits before marking an MTD partner unresponsive?
  - id: deviceManagement.DeleteMobileThreatDefenseConnectors
    intent: Remove a Mobile Threat Defense connector
    question: How do I disconnect a Mobile Threat Defense partner?
  - id: deviceManagement.mobileThreatDefenseConnectors.GetCount-7a2a
    intent: Count Mobile Threat Defense connectors
    question: How many Mobile Threat Defense connectors are configured?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-mobilethreatdefenseconnector-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.notificationMessageTemplate API from Microsoft Intune — 7 operation(s) for devicemanagement.notificationmessagetemplate.
  name: Microsoft Intune Device Management.notification Message Template API
  phrasing_intents:
  - id: deviceManagement.ListNotificationMessageTemplates
    intent: List notification message templates
    question: What notification message templates are available for sending to devices?
  - id: deviceManagement.CreateNotificationMessageTemplates
    intent: Create a notification message template
    question: How do I create a template for push notifications to devices?
  - id: deviceManagement.GetNotificationMessageTemplates
    intent: Get a notification message template
    question: What locales and branding does one notification message template include?
  - id: deviceManagement.UpdateNotificationMessageTemplates
    intent: Update a notification message template
    question: Can I change the display name of an existing notification message template?
  - id: deviceManagement.DeleteNotificationMessageTemplates
    intent: Delete a notification message template
    question: How do I remove a notification message template I no longer send?
  - id: deviceManagement.notificationMessageTemplates.ListLocalizedNotificationMessages
    intent: List localized messages on a template
    question: What localized messages are defined on a notification message template?
  - id: deviceManagement.notificationMessageTemplates.CreateLocalizedNotificationMessages
    intent: Add a localized message to a template
    question: How do I add a Spanish message to a notification message template?
  - id: deviceManagement.notificationMessageTemplates.GetLocalizedNotificationMessages
    intent: Get a localized message from a template
    question: What text is a localized message in a notification template showing?
  phrasing_ops: 13
  slug: microsoft-intune-devicemanagement-notificationmessagetemplate-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.onPremisesConditionalAccessSettings API from Microsoft Intune — 1 operation(s) for devicemanagement.onpremisesconditionalaccesssettings.
  name: Microsoft Intune Device Management.on Premises Conditional Access Settings API
  phrasing_intents:
  - id: deviceManagement.GetConditionalAccessSettings
    intent: Get on-premises conditional access settings
    question: Is on-premises conditional access enabled for my organization?
  - id: deviceManagement.UpdateConditionalAccessSettings
    intent: Update on-premises conditional access settings
    question: How do I turn on on-premises conditional access?
  - id: deviceManagement.DeleteConditionalAccessSettings
    intent: Delete on-premises conditional access settings
    question: Can I remove the on-premises conditional access settings?
  phrasing_ops: 3
  slug: microsoft-intune-devicemanagement-onpremisesconditionalaccesssettings-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.remoteAssistancePartner API from Microsoft Intune — 5 operation(s) for devicemanagement.remoteassistancepartner.
  name: Microsoft Intune Device Management.remote Assistance Partner API
  phrasing_intents:
  - id: deviceManagement.ListRemoteAssistancePartners
    intent: List remote assistance partners
    question: Which remote assistance partners are configured for remote help?
  - id: deviceManagement.CreateRemoteAssistancePartners
    intent: Add a remote assistance partner
    question: How do I add a remote assistance partner for remote help?
  - id: deviceManagement.GetRemoteAssistancePartners
    intent: Get a remote assistance partner
    question: When did a specific remote assistance partner last connect?
  - id: deviceManagement.UpdateRemoteAssistancePartners
    intent: Update a remote assistance partner
    question: Can I change the onboarding URL of an existing remote assistance partner?
  - id: deviceManagement.DeleteRemoteAssistancePartners
    intent: Remove a remote assistance partner
    question: How do I remove a remote assistance partner from remote help?
  - id: deviceManagement.remoteAssistancePartners.remoteAssistancePartner.beginOnboarding
    intent: Start onboarding a remote assistance partner
    question: How do I start onboarding a remote assistance partner?
  - id: deviceManagement.remoteAssistancePartners.remoteAssistancePartner.disconnect
    intent: Disconnect a remote assistance partner
    question: How do I remove the active TeamViewer connector from a remote assistance partner?
  - id: deviceManagement.remoteAssistancePartners.GetCount-427d
    intent: Count remote assistance partners
    question: How many remote assistance partners are configured?
  phrasing_ops: 8
  slug: microsoft-intune-devicemanagement-remoteassistancepartner-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.resourceOperation API from Microsoft Intune — 3 operation(s) for devicemanagement.resourceoperation.
  name: Microsoft Intune Device Management.resource Operation API
  phrasing_intents:
  - id: deviceManagement.ListResourceOperations
    intent: List resource operations
    question: Which custom resource operations have been defined for device management?
  - id: deviceManagement.CreateResourceOperations
    intent: Create a resource operation
    question: How do I add a custom action to a resource in Intune?
  - id: deviceManagement.GetResourceOperations
    intent: Get a resource operation
    question: What action and resource does a given resource operation cover?
  - id: deviceManagement.UpdateResourceOperations
    intent: Update a resource operation
    question: Can I rename an existing resource operation?
  - id: deviceManagement.DeleteResourceOperations
    intent: Delete a resource operation
    question: How do I remove a custom resource operation?
  - id: deviceManagement.resourceOperations.GetCount-db11
    intent: Count resource operations
    question: How many resource operations are defined?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-resourceoperation-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.roleDefinition API from Microsoft Intune — 7 operation(s) for devicemanagement.roledefinition.
  name: Microsoft Intune Device Management.role Definition API
  phrasing_intents:
  - id: deviceManagement.ListRoleDefinitions
    intent: List role definitions
    question: Which built-in and custom role definitions exist in Intune for device management?
  - id: deviceManagement.CreateRoleDefinitions
    intent: Create a role definition
    question: How do I create a custom role definition with specific permissions?
  - id: deviceManagement.GetRoleDefinitions
    intent: Get a role definition
    question: What permissions and scope does a particular role definition grant?
  - id: deviceManagement.UpdateRoleDefinitions
    intent: Update a role definition
    question: Can I rename a role definition or change its description?
  - id: deviceManagement.DeleteRoleDefinitions
    intent: Delete a role definition
    question: How do I remove a custom role definition?
  - id: deviceManagement.roleDefinitions.ListRoleAssignments
    intent: List role assignments for a role definition
    question: Which users or groups hold a given role definition?
  - id: deviceManagement.roleDefinitions.CreateRoleAssignments
    intent: Assign a role to users or groups
    question: How do I assign a role to a group of users?
  - id: deviceManagement.roleDefinitions.GetRoleAssignments
    intent: Get a role assignment
    question: Who holds a specific role assignment?
  phrasing_ops: 13
  slug: microsoft-intune-devicemanagement-roledefinition-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.softwareUpdateStatusSummary API from Microsoft Intune — 1 operation(s) for devicemanagement.softwareupdatestatussummary.
  name: Microsoft Intune Device Management.software Update Status Summary API
  phrasing_intents:
  - id: deviceManagement.GetSoftwareUpdateStatusSummary
    intent: Summarize software update status across devices
    question: How many of my devices are up to date on Windows Update?
  phrasing_ops: 1
  slug: microsoft-intune-devicemanagement-softwareupdatestatussummary-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.termsAndConditions API from Microsoft Intune — 10 operation(s) for devicemanagement.termsandconditions.
  name: Microsoft Intune Device Management.terms And Conditions API
  phrasing_intents:
  - id: deviceManagement.ListTermsAndConditions
    intent: List terms and conditions
    question: What terms and conditions policies are configured for device management?
  - id: deviceManagement.CreateTermsAndConditions
    intent: Create a terms and conditions policy
    question: How do I create a new terms and conditions policy for my organization?
  - id: deviceManagement.GetTermsAndConditions
    intent: Get a terms and conditions policy
    question: What title and body text does a specific T&C policy have?
  - id: deviceManagement.UpdateTermsAndConditions
    intent: Update a terms and conditions policy
    question: Can I change the body text of an existing T&C policy?
  - id: deviceManagement.DeleteTermsAndConditions
    intent: Delete a terms and conditions policy
    question: How do I delete a terms and conditions policy?
  - id: deviceManagement.termsAndConditions.ListAcceptanceStatuses
    intent: List acceptance statuses for a T&C policy
    question: Which users have accepted a particular terms and conditions policy?
  - id: deviceManagement.termsAndConditions.CreateAcceptanceStatuses
    intent: Record a user's acceptance of a T&C policy
    question: How do I record that a user accepted a terms and conditions policy?
  - id: deviceManagement.termsAndConditions.GetAcceptanceStatuses
    intent: Get one user's acceptance of a T&C policy
    question: Did a specific user accept a given terms and conditions policy?
  phrasing_ops: 19
  slug: microsoft-intune-devicemanagement-termsandconditions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsAppHealthApplicationPerformance API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsapphealthapplicationperformance.
  name: Microsoft Intune Device Management.user Experience Analytics App Health Application Performance API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsAppHealthApplicationPerformance
    intent: List app health performance for user experience analytics
    question: Which apps have the worst crash and hang counts in my user experience analytics?
  - id: deviceManagement.CreateUserExperienceAnalyticsAppHealthApplicationPerformance
    intent: Report app health performance for user experience analytics
    question: How do I report crash and hang counts for an app in user experience analytics?
  - id: deviceManagement.GetUserExperienceAnalyticsAppHealthApplicationPerformance
    intent: Get one app's health performance
    question: What is the crash and hang count for a specific app in user experience analytics?
  - id: deviceManagement.UpdateUserExperienceAnalyticsAppHealthApplicationPerformance
    intent: Update an app health performance record
    question: How do I correct the crash count for an app in user experience analytics?
  - id: deviceManagement.DeleteUserExperienceAnalyticsAppHealthApplicationPerformance
    intent: Delete an app health performance record
    question: Can I remove an app health performance record from user experience analytics?
  - id: deviceManagement.userExperienceAnalyticsAppHealthApplicationPerformance.GetCount-6ac7
    intent: Count app health performance records
    question: How many app health performance records exist in user experience analytics?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsapphealthapplicationperformance-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsAppHealthAppPerformanceByAppVersionDetails API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsapphealthappperformancebya
  name: Microsoft Intune Device Management.user Experience Analytics App Health App Performance By App Version Details API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDetails
    intent: List app crash performance by app version
    question: Which app versions crash most on my devices?
  - id: deviceManagement.CreateUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDetails
    intent: Report app crash performance by app version
    question: How do I send crash data for an app version to user experience analytics?
  - id: deviceManagement.GetUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDetails
    intent: Get app crash performance for one app version
    question: What crash count does a specific app version have?
  - id: deviceManagement.UpdateUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDetails
    intent: Update app crash performance for an app version
    question: Can I correct the crash count for an app version?
  - id: deviceManagement.DeleteUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDetails
    intent: Delete app crash performance data for an app version
    question: Can I remove crash performance data for an app version?
  - id: deviceManagement.userExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDetails.GetCount-2b1f
    intent: Count app crash performance by app version
    question: How many app versions have crash performance data?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsapphealthappperformancebyappversiondetails-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsAppHealthAppPerformanceByAppVersionDeviceId API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsapphealthappperformanceby
  name: Microsoft Intune Device Management.user Experience Analytics App Health App Performance By App Version Device ID API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDeviceId
    intent: List app crash performance by device
    question: How many crashes has each app version had on each device?
  - id: deviceManagement.CreateUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDeviceId
    intent: Report app health performance by app version and device
    question: How do I send crash data for an app version on a specific device?
  - id: deviceManagement.GetUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDeviceId
    intent: Get an app health record by device ID
    question: How many crashes has a particular app version had on a given device?
  - id: deviceManagement.UpdateUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDeviceId
    intent: Update an app health record by device ID
    question: Can I edit the crash count on an existing per-device app health record?
  - id: deviceManagement.DeleteUserExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDeviceId
    intent: Delete an app health record by device ID
    question: Can I delete a user experience analytics app performance record for one device?
  - id: deviceManagement.userExperienceAnalyticsAppHealthApplicationPerformanceByAppVersionDeviceId.GetCount-d4df
    intent: Count app health records for a device
    question: How many per-device app health records exist for a specific device?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsapphealthappperformancebyappversiondeviceid-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsAppHealthAppPerformanceByOSVersion API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsapphealthappperformancebyosversion
  name: Microsoft Intune Device Management.user Experience Analytics App Health App Performance By OS Version API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsAppHealthApplicationPerformanceByOSVersion
    intent: List app health performance by OS version
    question: Which versions of Windows are my apps crashing on most?
  - id: deviceManagement.CreateUserExperienceAnalyticsAppHealthApplicationPerformanceByOSVersion
    intent: Report app health performance by OS version
    question: How do I send crash and usage data for an app on a specific OS version?
  - id: deviceManagement.GetUserExperienceAnalyticsAppHealthApplicationPerformanceByOSVersion
    intent: Get app health performance by OS version
    question: What are the crash and usage numbers for an app on one OS version?
  - id: deviceManagement.UpdateUserExperienceAnalyticsAppHealthApplicationPerformanceByOSVersion
    intent: Update app health performance by OS version
    question: Can I correct the crash count for an app on a given OS version?
  - id: deviceManagement.DeleteUserExperienceAnalyticsAppHealthApplicationPerformanceByOSVersion
    intent: Delete app health performance by OS version
    question: Can I remove an OS version performance record?
  - id: deviceManagement.userExperienceAnalyticsAppHealthApplicationPerformanceByOSVersion.GetCount-e423
    intent: Count app health performance by OS version
    question: How many OS version performance records do I have?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsapphealthappperformancebyosversion-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsAppHealthDeviceModelPerformance API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsapphealthdevicemodelperformance.
  name: Microsoft Intune Device Management.user Experience Analytics App Health Device Model Performance API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsAppHealthDeviceModelPerformance
    intent: List app health performance by device model
    question: Which device models have the worst app health scores?
  - id: deviceManagement.CreateUserExperienceAnalyticsAppHealthDeviceModelPerformance
    intent: Create a device model app health record
    question: How do I add a new device model's app health performance?
  - id: deviceManagement.GetUserExperienceAnalyticsAppHealthDeviceModelPerformance
    intent: Get a device model app health record
    question: What is the app health score for a specific device model?
  - id: deviceManagement.UpdateUserExperienceAnalyticsAppHealthDeviceModelPerformance
    intent: Update a device model app health record
    question: Can I change the health status of an existing device model record?
  - id: deviceManagement.DeleteUserExperienceAnalyticsAppHealthDeviceModelPerformance
    intent: Delete a device model app health record
    question: How do I remove a device model's app health record?
  - id: deviceManagement.userExperienceAnalyticsAppHealthDeviceModelPerformance.GetCount-d8bb
    intent: Count device model app health records
    question: How many device models have app health performance records?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsapphealthdevicemodelperformance-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsAppHealthDevicePerformance API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsapphealthdeviceperformance.
  name: Microsoft Intune Device Management.user Experience Analytics App Health Device Performance API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsAppHealthDevicePerformance
    intent: List app health performance per device
    question: Which devices have the worst app crash and hang counts?
  - id: deviceManagement.CreateUserExperienceAnalyticsAppHealthDevicePerformance
    intent: Report app health performance for a device
    question: How do I send app crash and hang counts for a device into user experience analytics?
  - id: deviceManagement.GetUserExperienceAnalyticsAppHealthDevicePerformance
    intent: Get app health performance for a device
    question: What are the app crash and hang counts for one device?
  - id: deviceManagement.UpdateUserExperienceAnalyticsAppHealthDevicePerformance
    intent: Update app health performance for a device
    question: How do I correct the app crash count for a device?
  - id: deviceManagement.DeleteUserExperienceAnalyticsAppHealthDevicePerformance
    intent: Delete app health performance for a device
    question: Can I remove app health performance data for a device?
  - id: deviceManagement.userExperienceAnalyticsAppHealthDevicePerformance.GetCount-3c87
    intent: Count app health performance records
    question: How many devices have app health performance records?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsapphealthdeviceperformance-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsAppHealthDevicePerformanceDetails API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsapphealthdeviceperformancedetails.
  name: Microsoft Intune Device Management.user Experience Analytics App Health Device Performance Details API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsAppHealthDevicePerformanceDetails
    intent: List app health device performance events
    question: Which apps are crashing most on devices in my tenant?
  - id: deviceManagement.CreateUserExperienceAnalyticsAppHealthDevicePerformanceDetails
    intent: Report an app health device performance event
    question: How do I report a crash or hang of an app on a device?
  - id: deviceManagement.GetUserExperienceAnalyticsAppHealthDevicePerformanceDetails
    intent: Get an app health device performance event
    question: What app, device and event type does one app health event record?
  - id: deviceManagement.UpdateUserExperienceAnalyticsAppHealthDevicePerformanceDetails
    intent: Update an app health device performance event
    question: Can I change the app or device on an existing app health event?
  - id: deviceManagement.DeleteUserExperienceAnalyticsAppHealthDevicePerformanceDetails
    intent: Delete an app health device performance event
    question: Can I remove an app health device performance event?
  - id: deviceManagement.userExperienceAnalyticsAppHealthDevicePerformanceDetails.GetCount-4666
    intent: Count app health device performance events
    question: How many app health device performance events are in my tenant?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsapphealthdeviceperformancedetails-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsAppHealthOSVersionPerformance API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsapphealthosversionperformance.
  name: Microsoft Intune Device Management.user Experience Analytics App Health OS Version Performance API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsAppHealthOSVersionPerformance
    intent: List OS version app health performance
    question: Which Windows versions have the worst app health scores?
  - id: deviceManagement.CreateUserExperienceAnalyticsAppHealthOSVersionPerformance
    intent: Report OS version app health performance
    question: How do I report app health performance for a Windows version?
  - id: deviceManagement.GetUserExperienceAnalyticsAppHealthOSVersionPerformance
    intent: Get OS version app health performance
    question: What is the app health score for a specific OS version?
  - id: deviceManagement.UpdateUserExperienceAnalyticsAppHealthOSVersionPerformance
    intent: Update OS version app health performance
    question: Can I correct the app health score for an OS version?
  - id: deviceManagement.DeleteUserExperienceAnalyticsAppHealthOSVersionPerformance
    intent: Delete OS version app health performance
    question: Can I remove an OS version from app health analytics?
  - id: deviceManagement.userExperienceAnalyticsAppHealthOSVersionPerformance.GetCount-d1f0
    intent: Count OS version app health records
    question: How many OS version app health records exist?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsapphealthosversionperformance-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsBaseline API from Microsoft Intune — 10 operation(s) for devicemanagement.userexperienceanalyticsbaseline.
  name: Microsoft Intune Device Management.user Experience Analytics Baseline API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsBaselines
    intent: List user experience analytics baselines
    question: What user experience analytics baselines are available for my devices?
  - id: deviceManagement.CreateUserExperienceAnalyticsBaselines
    intent: Create a custom user experience baseline
    question: How do I create a custom baseline for device experience analytics?
  - id: deviceManagement.GetUserExperienceAnalyticsBaselines
    intent: Get a user experience baseline
    question: What metrics does a particular user experience baseline contain?
  - id: deviceManagement.UpdateUserExperienceAnalyticsBaselines
    intent: Update a user experience baseline
    question: How do I change the metrics on an existing user experience baseline?
  - id: deviceManagement.DeleteUserExperienceAnalyticsBaselines
    intent: Delete a user experience baseline
    question: How do I delete a custom user experience baseline?
  - id: deviceManagement.userExperienceAnalyticsBaselines.GetAppHealthMetrics
    intent: Get app health metrics for a baseline
    question: What application health scores does a user experience baseline have?
  - id: deviceManagement.userExperienceAnalyticsBaselines.GetBatteryHealthMetrics
    intent: Get battery health metrics for a baseline
    question: What battery health scores does a user experience baseline report?
  - id: deviceManagement.userExperienceAnalyticsBaselines.GetBestPracticesMetrics
    intent: Get best practices metrics for a baseline
    question: What best practices scores does a user experience baseline have?
  phrasing_ops: 13
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsbaseline-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsCategory API from Microsoft Intune — 10 operation(s) for devicemanagement.userexperienceanalyticscategory.
  name: Microsoft Intune Device Management.user Experience Analytics Category API
  phrasing_intents:
  - id: deviceManagement.GetUserExperienceAnalyticsAppHealthOverview
    intent: Get the app health overview for user experience analytics
    question: What is the overall app health score for my users?
  - id: deviceManagement.UpdateUserExperienceAnalyticsAppHealthOverview
    intent: Update the app health overview
    question: How do I update the user experience analytics app health overview?
  - id: deviceManagement.DeleteUserExperienceAnalyticsAppHealthOverview
    intent: Delete the app health overview
    question: Can I delete the user experience analytics app health overview?
  - id: deviceManagement.userExperienceAnalyticsAppHealthOverview.ListMetricValues
    intent: List metric values for the app health overview
    question: What metric values are stored in the app health overview?
  - id: deviceManagement.userExperienceAnalyticsAppHealthOverview.CreateMetricValues
    intent: Add a metric value to the app health overview
    question: How do I add a new metric value to the app health overview?
  - id: deviceManagement.userExperienceAnalyticsAppHealthOverview.GetMetricValues
    intent: Get app health overview metric values
    question: What values are behind each user experience analytics metric for app health?
  - id: deviceManagement.userExperienceAnalyticsAppHealthOverview.UpdateMetricValues
    intent: Update a metric value in the app health overview
    question: How do I change an existing metric value in the app health overview?
  - id: deviceManagement.userExperienceAnalyticsAppHealthOverview.DeleteMetricValues
    intent: Delete an app health metric value
    question: Can I delete a metric value from the app health overview?
  phrasing_ops: 21
  slug: microsoft-intune-devicemanagement-userexperienceanalyticscategory-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsDevicePerformance API from Microsoft Intune — 4 operation(s) for devicemanagement.userexperienceanalyticsdeviceperformance.
  name: Microsoft Intune Device Management.user Experience Analytics Device Performance API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsDevicePerformance
    intent: List device performance analytics
    question: Which devices have the worst boot and login scores in my fleet?
  - id: deviceManagement.CreateUserExperienceAnalyticsDevicePerformance
    intent: Report device performance analytics
    question: How do I send a device's boot and login scores into user experience analytics?
  - id: deviceManagement.GetUserExperienceAnalyticsDevicePerformance
    intent: Get a device's performance analytics
    question: What is the boot and login score of a specific device?
  - id: deviceManagement.UpdateUserExperienceAnalyticsDevicePerformance
    intent: Update a device's performance analytics
    question: Can I correct the boot score I reported for a device?
  - id: deviceManagement.DeleteUserExperienceAnalyticsDevicePerformance
    intent: Delete device performance analytics
    question: How do I remove a device's performance analytics record?
  - id: deviceManagement.userExperienceAnalyticsDevicePerformance.GetCount-7e9c
    intent: Count device performance analytics records
    question: How many device performance analytics records exist?
  - id: deviceManagement.userExperienceAnalyticsDevicePerformance.summarizeDevicePerformanceDevices
    intent: Summarize device performance by a category
    question: How do I group device performance analytics by manufacturer?
  phrasing_ops: 7
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsdeviceperformance-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsDeviceScores API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsdevicescores.
  name: Microsoft Intune Device Management.user Experience Analytics Device Scores API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsDeviceScores
    intent: List device experience scores
    question: Which of my devices has the lowest startup performance score?
  - id: deviceManagement.CreateUserExperienceAnalyticsDeviceScores
    intent: Report a device experience score
    question: How do I report a device's app reliability and startup performance scores?
  - id: deviceManagement.GetUserExperienceAnalyticsDeviceScores
    intent: Get a device experience score
    question: What are the experience scores for one specific device?
  - id: deviceManagement.UpdateUserExperienceAnalyticsDeviceScores
    intent: Update a device experience score
    question: Can I change the app reliability score on a device experience score?
  - id: deviceManagement.DeleteUserExperienceAnalyticsDeviceScores
    intent: Delete a device experience score
    question: Can I delete a device experience score record?
  - id: deviceManagement.userExperienceAnalyticsDeviceScores.GetCount-396a
    intent: Count device experience scores
    question: How many devices have experience scores?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsdevicescores-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsDeviceStartupHistory API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsdevicestartuphistory.
  name: Microsoft Intune Device Management.user Experience Analytics Device Startup History API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsDeviceStartupHistory
    intent: List device startup performance history
    question: How long do devices take to boot and log in, according to user experience analytics?
  - id: deviceManagement.CreateUserExperienceAnalyticsDeviceStartupHistory
    intent: Record a device startup history entry
    question: Can I record a device's boot and login times for user experience analytics?
  - id: deviceManagement.GetUserExperienceAnalyticsDeviceStartupHistory
    intent: Get a device startup history record
    question: What were the boot and login times for one device?
  - id: deviceManagement.UpdateUserExperienceAnalyticsDeviceStartupHistory
    intent: Update a device startup history record
    question: Can I change the boot time recorded for a device?
  - id: deviceManagement.DeleteUserExperienceAnalyticsDeviceStartupHistory
    intent: Delete a device startup history record
    question: Can I remove a device startup history record?
  - id: deviceManagement.userExperienceAnalyticsDeviceStartupHistory.GetCount-a819
    intent: Count device startup history records
    question: How many device startup history records exist?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsdevicestartuphistory-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsDeviceStartupProcess API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsdevicestartupprocess.
  name: Microsoft Intune Device Management.user Experience Analytics Device Startup Process API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsDeviceStartupProcesses
    intent: List apps that run at device startup
    question: Which apps launch automatically when a device starts up?
  - id: deviceManagement.CreateUserExperienceAnalyticsDeviceStartupProcesses
    intent: Report a startup process to user experience analytics
    question: How do I report a process that starts on a device for analytics?
  - id: deviceManagement.GetUserExperienceAnalyticsDeviceStartupProcesses
    intent: Get a startup process from user experience analytics
    question: What startup impact does a specific process have?
  - id: deviceManagement.UpdateUserExperienceAnalyticsDeviceStartupProcesses
    intent: Update a startup process in user experience analytics
    question: Can I change the startup impact recorded for a process?
  - id: deviceManagement.DeleteUserExperienceAnalyticsDeviceStartupProcesses
    intent: Delete a startup process from user experience analytics
    question: Can I remove a startup process record from analytics?
  - id: deviceManagement.userExperienceAnalyticsDeviceStartupProcesses.GetCount-f629
    intent: Count apps that run at startup
    question: How many apps start automatically across all devices?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsdevicestartupprocess-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsDeviceStartupProcessPerformance API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsdevicestartupprocessperformance.
  name: Microsoft Intune Device Management.user Experience Analytics Device Startup Process Performance API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsDeviceStartupProcessPerformance
    intent: List startup process performance
    question: Which startup processes slow down my devices the most?
  - id: deviceManagement.CreateUserExperienceAnalyticsDeviceStartupProcessPerformance
    intent: Record startup process performance
    question: How do I report a startup process's impact on boot time?
  - id: deviceManagement.GetUserExperienceAnalyticsDeviceStartupProcessPerformance
    intent: Get a startup process performance record
    question: What are the details of one startup process's performance?
  - id: deviceManagement.UpdateUserExperienceAnalyticsDeviceStartupProcessPerformance
    intent: Update a startup process performance record
    question: Can I change the median startup impact of a process?
  - id: deviceManagement.DeleteUserExperienceAnalyticsDeviceStartupProcessPerformance
    intent: Delete a startup process performance record
    question: Can I remove a startup process performance record?
  - id: deviceManagement.userExperienceAnalyticsDeviceStartupProcessPerformance.GetCount-2dec
    intent: Count startup process performance records
    question: How many startup process performance records exist?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsdevicestartupprocessperformance-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsMetricHistory API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsmetrichistory.
  name: Microsoft Intune Device Management.user Experience Analytics Metric History API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsMetricHistory
    intent: List user experience analytics metric history
    question: What user experience analytics metrics have been recorded for devices?
  - id: deviceManagement.CreateUserExperienceAnalyticsMetricHistory
    intent: Record a user experience analytics metric
    question: How do I record a new user experience analytics metric for a device?
  - id: deviceManagement.GetUserExperienceAnalyticsMetricHistory
    intent: Get a user experience analytics metric
    question: What metric value was recorded for a specific user experience analytics metric history entry?
  - id: deviceManagement.UpdateUserExperienceAnalyticsMetricHistory
    intent: Update a user experience analytics metric
    question: Can I change the metric type on an existing user experience analytics metric history entry?
  - id: deviceManagement.DeleteUserExperienceAnalyticsMetricHistory
    intent: Delete a user experience analytics metric
    question: How do I remove a user experience analytics metric history entry?
  - id: deviceManagement.userExperienceAnalyticsMetricHistory.GetCount-6671
    intent: Count experience analytics metric history entries
    question: How many user experience analytics metric history records exist?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsmetrichistory-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsModelScores API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsmodelscores.
  name: Microsoft Intune Device Management.user Experience Analytics Model Scores API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsModelScores
    intent: List device model score trends
    question: Which PC models have the worst reliability trends in user experience analytics?
  - id: deviceManagement.CreateUserExperienceAnalyticsModelScores
    intent: Record a model score
    question: How do I record a device model's app reliability score?
  - id: deviceManagement.GetUserExperienceAnalyticsModelScores
    intent: Get a model score
    question: What is the work from anywhere score for a specific model?
  - id: deviceManagement.UpdateUserExperienceAnalyticsModelScores
    intent: Update a model score
    question: Can I change the battery health score on an existing model score?
  - id: deviceManagement.DeleteUserExperienceAnalyticsModelScores
    intent: Delete a model score
    question: How do I delete a model score record?
  - id: deviceManagement.userExperienceAnalyticsModelScores.GetCount-aff3
    intent: Count device model scores
    question: How many device model scores are in user experience analytics?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsmodelscores-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsOverview API from Microsoft Intune — 1 operation(s) for devicemanagement.userexperienceanalyticsoverview.
  name: Microsoft Intune Device Management.user Experience Analytics Overview API
  phrasing_intents:
  - id: deviceManagement.GetUserExperienceAnalyticsOverview
    intent: Get the user experience analytics overview
    question: What is the current state of user experience analytics for my devices?
  - id: deviceManagement.UpdateUserExperienceAnalyticsOverview
    intent: Update the user experience analytics overview
    question: Can I change the user experience analytics insights?
  - id: deviceManagement.DeleteUserExperienceAnalyticsOverview
    intent: Delete the user experience analytics overview
    question: How do I reset the user experience analytics overview?
  phrasing_ops: 3
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsoverview-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsScoreHistory API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsscorehistory.
  name: Microsoft Intune Device Management.user Experience Analytics Score History API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsScoreHistory
    intent: List device startup score history
    question: How has my device startup score trended over time?
  - id: deviceManagement.CreateUserExperienceAnalyticsScoreHistory
    intent: Record a user experience analytics score history entry
    question: How do I report one device startup's experience score history?
  - id: deviceManagement.GetUserExperienceAnalyticsScoreHistory
    intent: Get a device startup score history entry
    question: What startup score was recorded for a device on a given date?
  - id: deviceManagement.UpdateUserExperienceAnalyticsScoreHistory
    intent: Update a user experience analytics score history entry
    question: Can I correct an experience score history entry?
  - id: deviceManagement.DeleteUserExperienceAnalyticsScoreHistory
    intent: Delete a device startup score history entry
    question: How do I remove a startup score entry?
  - id: deviceManagement.userExperienceAnalyticsScoreHistory.GetCount-e5ba
    intent: Count device startup score history entries
    question: How many device startup score history entries exist?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsscorehistory-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsWorkFromAnywhereHardwareReadinessMetric API from Microsoft Intune — 1 operation(s) for devicemanagement.userexperienceanalyticsworkfromanywherehardwarereadi
  name: Microsoft Intune Device Management.user Experience Analytics Work From Anywhere Hardware Readiness Metric API
  phrasing_intents:
  - id: deviceManagement.GetUserExperienceAnalyticsWorkFromAnywhereHardwareReadinessMetric
    intent: Get work-from-anywhere hardware readiness metrics
    question: What percentage of devices fail the TPM check for Windows upgrade readiness?
  - id: deviceManagement.UpdateUserExperienceAnalyticsWorkFromAnywhereHardwareReadinessMetric
    intent: Update hardware readiness metrics for Windows upgrades
    question: How do I report hardware readiness metrics for Windows 11 upgrade eligibility?
  - id: deviceManagement.DeleteUserExperienceAnalyticsWorkFromAnywhereHardwareReadinessMetric
    intent: Delete the work-from-anywhere hardware readiness metric
    question: Can I delete the work-from-anywhere hardware readiness metric?
  phrasing_ops: 3
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsworkfromanywherehardwarereadinessmetric-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsWorkFromAnywhereMetric API from Microsoft Intune — 6 operation(s) for devicemanagement.userexperienceanalyticsworkfromanywheremetric.
  name: Microsoft Intune Device Management.user Experience Analytics Work From Anywhere Metric API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsWorkFromAnywhereMetrics
    intent: List work-from-anywhere scores
    question: Which devices have the lowest work-from-anywhere scores?
  - id: deviceManagement.CreateUserExperienceAnalyticsWorkFromAnywhereMetrics
    intent: Create a work-from-anywhere metric
    question: How do I add a new work-from-anywhere metric?
  - id: deviceManagement.GetUserExperienceAnalyticsWorkFromAnywhereMetrics
    intent: Get a work-from-anywhere metric
    question: What devices are in a specific work-from-anywhere metric?
  - id: deviceManagement.UpdateUserExperienceAnalyticsWorkFromAnywhereMetrics
    intent: Update a work-from-anywhere metric
    question: Can I change the devices in a work-from-anywhere metric?
  - id: deviceManagement.DeleteUserExperienceAnalyticsWorkFromAnywhereMetrics
    intent: Delete a work-from-anywhere metric
    question: Can I remove a work-from-anywhere metric?
  - id: deviceManagement.userExperienceAnalyticsWorkFromAnywhereMetrics.ListMetricDevices
    intent: List devices in a work-from-anywhere metric
    question: Which devices are included in a work-from-anywhere metric?
  - id: deviceManagement.userExperienceAnalyticsWorkFromAnywhereMetrics.CreateMetricDevices
    intent: Add a device to a work-from-anywhere metric
    question: How do I add a single device to a work-from-anywhere metric?
  - id: deviceManagement.userExperienceAnalyticsWorkFromAnywhereMetrics.GetMetricDevices
    intent: Get one device in a work-from-anywhere metric
    question: What is the work-from-anywhere score of one device?
  phrasing_ops: 12
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsworkfromanywheremetric-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.userExperienceAnalyticsWorkFromAnywhereModelPerformance API from Microsoft Intune — 3 operation(s) for devicemanagement.userexperienceanalyticsworkfromanywheremodelperformance.
  name: Microsoft Intune Device Management.user Experience Analytics Work From Anywhere Model Performance API
  phrasing_intents:
  - id: deviceManagement.ListUserExperienceAnalyticsWorkFromAnywhereModelPerformance
    intent: List device model work-from-anywhere scores
    question: Which device models score best for work from anywhere?
  - id: deviceManagement.CreateUserExperienceAnalyticsWorkFromAnywhereModelPerformance
    intent: Add a device model's work-from-anywhere score
    question: How do I add a Windows model's work-from-anywhere score to analytics?
  - id: deviceManagement.GetUserExperienceAnalyticsWorkFromAnywhereModelPerformance
    intent: Get a device model's work-from-anywhere score
    question: What is the work-from-anywhere score of a specific device model?
  - id: deviceManagement.UpdateUserExperienceAnalyticsWorkFromAnywhereModelPerformance
    intent: Update a device model's work-from-anywhere score
    question: Can I change the work-from-anywhere score of a model?
  - id: deviceManagement.DeleteUserExperienceAnalyticsWorkFromAnywhereModelPerformance
    intent: Delete a device model's work-from-anywhere score
    question: Can I remove a device model's work-from-anywhere score?
  - id: deviceManagement.userExperienceAnalyticsWorkFromAnywhereModelPerformance.GetCount-4b25
    intent: Count device model work-from-anywhere records
    question: How many device models have work-from-anywhere performance scores?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-userexperienceanalyticsworkfromanywheremodelperformance-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.virtualEndpoint API from Microsoft Intune — 54 operation(s) for devicemanagement.virtualendpoint.
  name: Microsoft Intune Device Management.virtual Endpoint API
  phrasing_intents:
  - id: deviceManagement.GetVirtualEndpoint
    intent: Get the Cloud PC virtual endpoint
    question: What Cloud PC service plan and user settings does my tenant have?
  - id: deviceManagement.UpdateVirtualEndpoint
    intent: Update the Cloud PC virtual endpoint
    question: Can I change the Cloud PC user settings or service plans?
  - id: deviceManagement.DeleteVirtualEndpoint
    intent: Delete the Cloud PC virtual endpoint
    question: How do I remove the Cloud PC virtual endpoint entirely?
  - id: deviceManagement.virtualEndpoint.ListAuditEvents
    intent: List Cloud PC audit events
    question: Who provisioned or deprovisioned Cloud PCs in my tenant?
  - id: deviceManagement.virtualEndpoint.CreateAuditEvents
    intent: Create a Cloud PC audit event
    question: Can I log a custom Cloud PC audit event?
  - id: deviceManagement.virtualEndpoint.GetAuditEvents
    intent: Get a Cloud PC audit event
    question: What actor and resources were involved in a specific Cloud PC audit event?
  - id: deviceManagement.virtualEndpoint.UpdateAuditEvents
    intent: Update a Cloud PC audit event
    question: Can I change the activity result on an existing Cloud PC audit event?
  - id: deviceManagement.virtualEndpoint.DeleteAuditEvents
    intent: Delete a Cloud PC audit event
    question: How do I remove a single Cloud PC audit event?
  phrasing_ops: 86
  slug: microsoft-intune-devicemanagement-virtualendpoint-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.windowsAutopilotDeviceIdentity API from Microsoft Intune — 6 operation(s) for devicemanagement.windowsautopilotdeviceidentity.
  name: Microsoft Intune Device Management.windows Autopilot Device Identity API
  phrasing_intents:
  - id: deviceManagement.ListWindowsAutopilotDeviceIdentities
    intent: List Windows Autopilot device identities
    question: Which Windows Autopilot devices have been enrolled in Intune?
  - id: deviceManagement.CreateWindowsAutopilotDeviceIdentities
    intent: Register a Windows Autopilot device identity
    question: How do I register a new Windows Autopilot device for enrollment?
  - id: deviceManagement.GetWindowsAutopilotDeviceIdentities
    intent: Get a Windows Autopilot device identity
    question: What are the details of one Windows Autopilot device identity?
  - id: deviceManagement.UpdateWindowsAutopilotDeviceIdentities
    intent: Update a Windows Autopilot device identity
    question: Can I change the group tag on an existing Autopilot device identity?
  - id: deviceManagement.DeleteWindowsAutopilotDeviceIdentities
    intent: Delete a Windows Autopilot device identity
    question: How do I remove an Autopilot device identity from Intune?
  - id: deviceManagement.windowsAutopilotDeviceIdentities.windowsAutopilotDeviceIdentity.assignUserToDevice
    intent: Assign a user to an Autopilot device
    question: How do I assign a user to a Windows Autopilot device?
  - id: deviceManagement.windowsAutopilotDeviceIdentities.windowsAutopilotDeviceIdentity.unassignUserFromDevice
    intent: Unassign a user from an Autopilot device
    question: How do I unassign a user from a Windows Autopilot device?
  - id: deviceManagement.windowsAutopilotDeviceIdentities.windowsAutopilotDeviceIdentity.updateDeviceProperties
    intent: Update properties on an Autopilot device
    question: Can I change the group tag or display name of an Autopilot device?
  phrasing_ops: 9
  slug: microsoft-intune-devicemanagement-windowsautopilotdeviceidentity-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.windowsInformationProtectionAppLearningSummary API from Microsoft Intune — 3 operation(s) for devicemanagement.windowsinformationprotectionapplearningsummary.
  name: Microsoft Intune Device Management.windows Information Protection App Learning Summary API
  phrasing_intents:
  - id: deviceManagement.ListWindowsInformationProtectionAppLearningSummaries
    intent: List apps learning WIP summary
    question: Which apps are learning Windows Information Protection rules?
  - id: deviceManagement.CreateWindowsInformationProtectionAppLearningSummaries
    intent: Add an app to WIP learning summaries
    question: How do I add an app to Windows Information Protection learning summaries?
  - id: deviceManagement.GetWindowsInformationProtectionAppLearningSummaries
    intent: Get a WIP app learning summary
    question: What does one app's WIP learning summary show?
  - id: deviceManagement.UpdateWindowsInformationProtectionAppLearningSummaries
    intent: Update a WIP app learning summary
    question: Can I change the device count on an app's WIP learning summary?
  - id: deviceManagement.DeleteWindowsInformationProtectionAppLearningSummaries
    intent: Delete a WIP app learning summary
    question: Can I remove an app from Windows Information Protection learning summaries?
  - id: deviceManagement.windowsInformationProtectionAppLearningSummaries.GetCount-07af
    intent: Count WIP app learning summaries
    question: How many apps are in Windows Information Protection learning summaries?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-windowsinformationprotectionapplearningsummary-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.windowsInformationProtectionNetworkLearningSummary API from Microsoft Intune — 3 operation(s) for devicemanagement.windowsinformationprotectionnetworklearningsummary.
  name: Microsoft Intune Device Management.windows Information Protection Network Learning Summary API
  phrasing_intents:
  - id: deviceManagement.ListWindowsInformationProtectionNetworkLearningSummaries
    intent: List network learning summaries
    question: Which websites are showing up most in Windows information protection network learning?
  - id: deviceManagement.CreateWindowsInformationProtectionNetworkLearningSummaries
    intent: Add a network learning summary
    question: How do I add a website to Windows information protection network learning?
  - id: deviceManagement.GetWindowsInformationProtectionNetworkLearningSummaries
    intent: Get a network learning summary
    question: What device count does a network learning summary show?
  - id: deviceManagement.UpdateWindowsInformationProtectionNetworkLearningSummaries
    intent: Update a network learning summary
    question: Can I change the device count on an existing network learning summary?
  - id: deviceManagement.DeleteWindowsInformationProtectionNetworkLearningSummaries
    intent: Delete a network learning summary
    question: How do I remove a Windows information protection network learning summary?
  - id: deviceManagement.windowsInformationProtectionNetworkLearningSummaries.GetCount-c2c3
    intent: Count network learning summaries
    question: How many Windows information protection network learning summaries exist?
  phrasing_ops: 6
  slug: microsoft-intune-devicemanagement-windowsinformationprotectionnetworklearningsummary-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.windowsMalwareInformation API from Microsoft Intune — 6 operation(s) for devicemanagement.windowsmalwareinformation.
  name: Microsoft Intune Device Management.windows Malware Information API
  phrasing_intents:
  - id: deviceManagement.ListWindowsMalwareInformation
    intent: List malware detected in the tenant
    question: Which malware has been detected across my tenant?
  - id: deviceManagement.CreateWindowsMalwareInformation
    intent: Add a new malware record to the tenant
    question: How do I record a new malware threat my devices detected?
  - id: deviceManagement.GetWindowsMalwareInformation
    intent: Get a malware record
    question: What category and severity does a specific malware record have?
  - id: deviceManagement.UpdateWindowsMalwareInformation
    intent: Update a malware record
    question: Can I change the severity of an existing malware record?
  - id: deviceManagement.DeleteWindowsMalwareInformation
    intent: Delete a malware record
    question: Can I remove a malware record from the tenant?
  - id: deviceManagement.windowsMalwareInformation.ListDeviceMalwareStates
    intent: List devices affected by a malware threat
    question: Which devices are infected by a given malware threat?
  - id: deviceManagement.windowsMalwareInformation.CreateDeviceMalwareStates
    intent: Record a device's malware state
    question: How do I record that a specific device is infected with malware?
  - id: deviceManagement.windowsMalwareInformation.GetDeviceMalwareStates
    intent: Get one device's malware state
    question: What state is a particular device in for a malware threat?
  phrasing_ops: 12
  slug: microsoft-intune-devicemanagement-windowsmalwareinformation-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.deviceManagementTroubleshootingEvent API from Microsoft Intune — 3 operation(s) for me.devicemanagementtroubleshootingevent.
  name: Microsoft Intune Me.device Management Troubleshooting Event API
  phrasing_intents:
  - id: me.ListDeviceManagementTroubleshootingEvents
    intent: List my device troubleshooting events
    question: What troubleshooting events have been logged for my devices?
  - id: me.CreateDeviceManagementTroubleshootingEvents
    intent: Record a device troubleshooting event
    question: How do I log a troubleshooting event for a device I'm investigating?
  - id: me.GetDeviceManagementTroubleshootingEvents
    intent: Get one of my device troubleshooting events
    question: What happened in a specific device troubleshooting event?
  - id: me.UpdateDeviceManagementTroubleshootingEvents
    intent: Update a device troubleshooting event
    question: Can I change the correlation ID on a troubleshooting event I already recorded?
  - id: me.DeleteDeviceManagementTroubleshootingEvents
    intent: Delete a device troubleshooting event
    question: How do I remove a troubleshooting event from my device history?
  - id: me.deviceManagementTroubleshootingEvents.GetCount-0d38
    intent: Count my device troubleshooting events
    question: How many troubleshooting events are logged for my devices?
  phrasing_ops: 6
  slug: microsoft-intune-me-devicemanagementtroubleshootingevent-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.deviceManagementTroubleshootingEvent API from Microsoft Intune — 3 operation(s) for users.devicemanagementtroubleshootingevent.
  name: Microsoft Intune Users.device Management Troubleshooting Event API
  phrasing_intents:
  - id: users.ListDeviceManagementTroubleshootingEvents
    intent: List a user's device troubleshooting events
    question: What device management troubleshooting events have been logged for a user?
  - id: users.CreateDeviceManagementTroubleshootingEvents
    intent: Record a device troubleshooting event for a user
    question: How do I log a troubleshooting event for a user's device?
  - id: users.GetDeviceManagementTroubleshootingEvents
    intent: Get a device troubleshooting event
    question: What happened in a specific device troubleshooting event?
  - id: users.UpdateDeviceManagementTroubleshootingEvents
    intent: Update a device troubleshooting event
    question: Can I change the correlation ID on a troubleshooting event?
  - id: users.DeleteDeviceManagementTroubleshootingEvents
    intent: Delete a device troubleshooting event
    question: Can I remove a troubleshooting event from a user?
  - id: users.deviceManagementTroubleshootingEvents.GetCount-3623
    intent: Count a user's device troubleshooting events
    question: How many troubleshooting events does a user have?
  phrasing_ops: 6
  slug: microsoft-intune-users-devicemanagementtroubleshootingevent-api
artifact_total: 191
collections:
- collection_type: open
  name: Microsoft Intune Graph Device Compliance Policies API
  slug: open-microsoft-intune-device-compliance-policies-api
- collection_type: open
  name: Microsoft Intune Graph Device Compliance Policies Device Configurations API
  slug: open-microsoft-intune-device-configurations-api
- collection_type: open
  name: Microsoft Intune Graph Device Compliance Policies Managed Devices API
  slug: open-microsoft-intune-managed-devices-api
- collection_type: open
  name: Microsoft Intune Graph Device Compliance Policies Remote Actions API
  slug: open-microsoft-intune-remote-actions-api
- collection_type: open
  name: Microsoft Intune Graph API
  slug: open-microsoft-intune
common:
- group: other
  href: https://artifacts.apis.io/microsoft-intune/capabilities/microsoft-intune-capability-edges.yml
  title: Microsoft Intune Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-intune-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-intune/changelog/microsoft-intune-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-intune-changelog.yml
- group: other
  href: https://artifacts.apis.io/microsoft-intune/overlays/microsoft-intune-deviceappmanagement-androidmanagedappprotection-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-intune-deviceappmanagement-androidmanagedappprotection-api-certification-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/microsoft-intune/well-known/microsoft-intune-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-intune-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-intune/well-known/microsoft-intune-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-intune-well-known.yml
- group: design
  href: https://artifacts.apis.io/microsoft-intune/rules/microsoft-intune-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-intune-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-intune/rules/microsoft-intune-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-intune-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-intune/json-ld/microsoft-intune-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-intune-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-intune/vocabulary/microsoft-intune-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-intune-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-intune/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-intune/data-model/microsoft-intune-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-intune-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-intune/conventions/microsoft-intune-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-intune-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: design
  href: https://artifacts.apis.io/microsoft-intune/lifecycle/microsoft-intune-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-intune-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-intune/errors/microsoft-intune-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-intune-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-intune/conformance/microsoft-intune-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-intune-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-intune/llms/microsoft-intune-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-intune-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-intune/mcp/microsoft-intune-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-intune-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-intune/mcp/microsoft-intune-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-intune-mcp.yml
- group: other
  href: https://artifacts.apis.io/microsoft-intune/hosts/microsoft-intune-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-intune-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-intune/vendors/microsoft-intune-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-intune-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-intune/packages/microsoft-intune-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-intune-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-intune/packages/microsoft-intune-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-intune-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: auth
  href: https://artifacts.apis.io/microsoft-intune/security/microsoft-intune-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-intune-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-intune/plans/microsoft-intune-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-intune-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-intune/rate-limits/microsoft-intune-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-intune-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-intune/finops/microsoft-intune-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-intune-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-intune/agentic-access/microsoft-intune-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-intune-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-intune/security/microsoft-intune-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-intune-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-intune/security/microsoft-intune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-intune-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-intune/authentication/microsoft-intune-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-intune-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-intune/scopes/microsoft-intune-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-intune-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/microsoft-intune-product
- group: start
  title: ''
  type: X-portal
  url: https://endpoint.microsoft.com/
- group: company
  title: ''
  type: X-blog
  url: https://techcommunity.microsoft.com/t5/microsoft-intune-blog/bg-p/MicrosoftEndpointManagerBlog
- group: learn
  title: ''
  type: X-learning
  url: https://docs.microsoft.com/en-us/learn/browse/?products=m365%2Cmem
- group: commercial
  title: ''
  type: X-privacy
  url: https://privacy.microsoft.com/
- group: commercial
  title: ''
  type: X-terms-of-service
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: operate
  title: ''
  type: X-status
  url: https://status.azure.com/
- group: build
  title: ''
  type: X-github
  url: https://github.com/microsoftgraph
- group: build
  title: ''
  type: X-github-samples
  url: https://github.com/microsoft/mggraph-intune-samples
- group: docs
  title: ''
  type: X-developer-documentation
  url: https://learn.microsoft.com/en-us/intune/intune-service/developer/intune-graph-apis
- group: build
  title: ''
  type: X-sdk
  url: https://learn.microsoft.com/en-us/intune/intune-service/developer/app-sdk
- group: start
  title: ''
  type: X-sdk-getting-started
  url: https://learn.microsoft.com/en-us/intune/intune-service/developer/app-sdk-get-started
- group: build
  title: ''
  type: X-app-wrapping-tool
  url: https://learn.microsoft.com/en-us/intune/intune-service/developer/apps-prepare-mobile-application-management
- group: operate
  title: ''
  type: X-community
  url: https://techcommunity.microsoft.com/t5/microsoft-intune/ct-p/MicrosoftIntune
- group: operate
  title: ''
  type: X-support
  url: https://learn.microsoft.com/en-us/mem/get-support
- group: company
  title: ''
  type: X-twitter
  url: https://twitter.com/MSIntune
- group: other
  title: ''
  type: X-whatsnew
  url: https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/in-development
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: company
  title: ''
  type: Blog
  url: https://www.microsoft.com/en-us/security/blog/product/microsoft-intune/feed/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/graph/intune-concept-overview
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/graph/api/resources/intune-graph-overview?view=graph-rest-1.0
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us/graph
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/security/microsoft-intune-pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoftgraph
- group: commercial
  title: ''
  type: TermsOfService
  url: https://learn.microsoft.com/en-us/legal/microsoft-apis/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/microsoftgraph/workspace/microsoft-graph/overview
- group: commercial
  href: https://artifacts.apis.io/microsoft-intune/terms/microsoft-intune-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-intune-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-intune/deprecation/microsoft-intune-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-intune-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-intune/eligibility/microsoft-intune-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-intune-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-intune/data-license/microsoft-intune-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-intune-data-license.yml
created: '2024'
description: Microsoft Intune is a cloud-based service that focuses on mobile device management (MDM) and mobile application management (MAM). It helps organizations control how their devices are used, including mobile phones, tablets, and laptops, and enables management of apps on those devices.
finops:
- has_sources: true
  method: derived
  name: Microsoft Intune Finops
  primary_unit: seat
  service_category: ''
  slug: microsoft-intune-finops
  template: false
image: https://docs.microsoft.com/en-us/mem/intune/fundamentals/media/what-is-intune/intune-logo.png
json_schemas:
- name: Base collection pagination and count responses
  property_count: 2
  slug: microsoft-intune-base-collection-pagination-count-response
- name: configurationManagerClientEnabledFeatures
  property_count: 7
  slug: microsoft-intune-configurationmanagerclientenabledfeatures
- name: deviceCompliancePolicyAssignment
  property_count: 3
  slug: microsoft-intune-device-compliance-policy-assignment
- name: deviceCompliancePolicy
  property_count: 7
  slug: microsoft-intune-device-compliance-policy
- name: deviceComplianceScheduledActionForRule
  property_count: 4
  slug: microsoft-intune-device-compliance-scheduled-action-for-rule
- name: deviceConfigurationAssignment
  property_count: 3
  slug: microsoft-intune-device-configuration-assignment
- name: deviceConfiguration
  property_count: 7
  slug: microsoft-intune-device-configuration
- name: deviceActionResult
  property_count: 5
  slug: microsoft-intune-deviceactionresult
- name: deviceAndAppManagementAssignmentTarget
  property_count: 1
  slug: microsoft-intune-deviceandappmanagementassignmenttarget
- name: deviceComplianceActionItem
  property_count: 6
  slug: microsoft-intune-devicecomplianceactionitem
- name: deviceCompliancePolicy
  property_count: 7
  slug: microsoft-intune-devicecompliancepolicy
- name: deviceCompliancePolicyAssignment
  property_count: 3
  slug: microsoft-intune-devicecompliancepolicyassignment
- name: deviceComplianceScheduledActionForRule
  property_count: 4
  slug: microsoft-intune-devicecompliancescheduledactionforrule
- name: deviceConfiguration
  property_count: 7
  slug: microsoft-intune-deviceconfiguration
- name: deviceConfigurationAssignment
  property_count: 3
  slug: microsoft-intune-deviceconfigurationassignment
- name: deviceHealthAttestationState
  property_count: 18
  slug: microsoft-intune-devicehealthattestationstate
- name: Microsoft Intune Managed Device
  property_count: 56
  slug: microsoft-intune-managed-device
- name: managedDevice
  property_count: 55
  slug: microsoft-intune-manageddevice
- name: microsoft.graph.androidManagedAppProtection
  property_count: 46
  slug: microsoft-intune-microsoft-graph-android-managed-app-protection
- name: microsoft.graph.applePushNotificationCertificate
  property_count: 10
  slug: microsoft-intune-microsoft-graph-apple-push-notification-certificate
- name: microsoft.graph.auditEvent
  property_count: 13
  slug: microsoft-intune-microsoft-graph-audit-event
- name: microsoft.graph.cloudPcOnPremisesConnection
  property_count: 21
  slug: microsoft-intune-microsoft-graph-cloud-pc-on-premises-connection
- name: microsoft.graph.complianceManagementPartner
  property_count: 11
  slug: microsoft-intune-microsoft-graph-compliance-management-partner
- name: microsoft.graph.defaultManagedAppProtection
  property_count: 46
  slug: microsoft-intune-microsoft-graph-default-managed-app-protection
- name: microsoft.graph.deviceAndAppManagementRoleAssignment
  property_count: 7
  slug: microsoft-intune-microsoft-graph-device-and-app-management-role-assignment
- name: deviceAppManagement
  property_count: 20
  slug: microsoft-intune-microsoft-graph-device-app-management
- name: microsoft.graph.deviceCategory
  property_count: 4
  slug: microsoft-intune-microsoft-graph-device-category
- name: microsoft.graph.deviceComplianceDeviceOverview
  property_count: 9
  slug: microsoft-intune-microsoft-graph-device-compliance-device-overview
- name: microsoft.graph.deviceComplianceDeviceStatus
  property_count: 9
  slug: microsoft-intune-microsoft-graph-device-compliance-device-status
- name: microsoft.graph.deviceCompliancePolicyDeviceStateSummary
  property_count: 11
  slug: microsoft-intune-microsoft-graph-device-compliance-policy-device-state-summary
- name: microsoft.graph.deviceCompliancePolicy
  property_count: 14
  slug: microsoft-intune-microsoft-graph-device-compliance-policy
- name: microsoft.graph.deviceCompliancePolicySettingStateSummary
  property_count: 13
  slug: microsoft-intune-microsoft-graph-device-compliance-policy-setting-state-summary
- name: microsoft.graph.deviceComplianceSettingState
  property_count: 13
  slug: microsoft-intune-microsoft-graph-device-compliance-setting-state
- name: microsoft.graph.deviceComplianceUserOverview
  property_count: 9
  slug: microsoft-intune-microsoft-graph-device-compliance-user-overview
- name: microsoft.graph.deviceComplianceUserStatus
  property_count: 7
  slug: microsoft-intune-microsoft-graph-device-compliance-user-status
- name: microsoft.graph.deviceConfigurationDeviceOverview
  property_count: 9
  slug: microsoft-intune-microsoft-graph-device-configuration-device-overview
- name: microsoft.graph.deviceConfigurationDeviceStateSummary
  property_count: 9
  slug: microsoft-intune-microsoft-graph-device-configuration-device-state-summary
- name: microsoft.graph.deviceConfigurationDeviceStatus
  property_count: 9
  slug: microsoft-intune-microsoft-graph-device-configuration-device-status
- name: microsoft.graph.deviceConfiguration
  property_count: 13
  slug: microsoft-intune-microsoft-graph-device-configuration
- name: microsoft.graph.deviceConfigurationUserOverview
  property_count: 9
  slug: microsoft-intune-microsoft-graph-device-configuration-user-overview
- name: microsoft.graph.deviceConfigurationUserStatus
  property_count: 7
  slug: microsoft-intune-microsoft-graph-device-configuration-user-status
- name: microsoft.graph.deviceEnrollmentConfiguration
  property_count: 9
  slug: microsoft-intune-microsoft-graph-device-enrollment-configuration
- name: microsoft.graph.deviceInstallState
  property_count: 10
  slug: microsoft-intune-microsoft-graph-device-install-state
- name: microsoft.graph.deviceManagement
  property_count: 66
  slug: microsoft-intune-microsoft-graph-device-management
- name: microsoft.graph.deviceManagementTroubleshootingEvent
  property_count: 4
  slug: microsoft-intune-microsoft-graph-device-management-troubleshooting-event
- name: microsoft.graph.eBookInstallSummary
  property_count: 8
  slug: microsoft-intune-microsoft-graph-e-book-install-summary
- name: microsoft.graph.enrollmentConfigurationAssignment
  property_count: 3
  slug: microsoft-intune-microsoft-graph-enrollment-configuration-assignment
- name: microsoft.graph.iosManagedAppProtection
  property_count: 43
  slug: microsoft-intune-microsoft-graph-ios-managed-app-protection
- name: microsoft.graph.iosVppApp
  property_count: 27
  slug: microsoft-intune-microsoft-graph-ios-vpp-app
- name: microsoft.graph.macOSLobApp
  property_count: 30
  slug: microsoft-intune-microsoft-graph-mac-oslob-app
- name: microsoft.graph.managedAppOperation
  property_count: 6
  slug: microsoft-intune-microsoft-graph-managed-app-operation
- name: microsoft.graph.managedAppPolicyDeploymentSummary
  property_count: 7
  slug: microsoft-intune-microsoft-graph-managed-app-policy-deployment-summary
- name: microsoft.graph.managedAppPolicy
  property_count: 7
  slug: microsoft-intune-microsoft-graph-managed-app-policy
- name: microsoft.graph.managedAppRegistration
  property_count: 17
  slug: microsoft-intune-microsoft-graph-managed-app-registration
- name: microsoft.graph.managedAppStatus
  property_count: 4
  slug: microsoft-intune-microsoft-graph-managed-app-status
- name: microsoft.graph.managedDeviceMobileAppConfigurationAssignment
  property_count: 3
  slug: microsoft-intune-microsoft-graph-managed-device-mobile-app-configuration-assignment
- name: microsoft.graph.managedDeviceMobileAppConfigurationDeviceStatus
  property_count: 9
  slug: microsoft-intune-microsoft-graph-managed-device-mobile-app-configuration-device-status
- name: microsoft.graph.managedDeviceMobileAppConfigurationDeviceSummary
  property_count: 9
  slug: microsoft-intune-microsoft-graph-managed-device-mobile-app-configuration-device-summary
- name: microsoft.graph.managedDeviceMobileAppConfiguration
  property_count: 13
  slug: microsoft-intune-microsoft-graph-managed-device-mobile-app-configuration
- name: microsoft.graph.managedDeviceMobileAppConfigurationUserStatus
  property_count: 7
  slug: microsoft-intune-microsoft-graph-managed-device-mobile-app-configuration-user-status
- name: microsoft.graph.managedDeviceMobileAppConfigurationUserSummary
  property_count: 9
  slug: microsoft-intune-microsoft-graph-managed-device-mobile-app-configuration-user-summary
- name: microsoft.graph.managedDevice
  property_count: 63
  slug: microsoft-intune-microsoft-graph-managed-device
- name: microsoft.graph.managedEBookAssignment
  property_count: 4
  slug: microsoft-intune-microsoft-graph-managed-ebook-assignment
- name: microsoft.graph.managedEBook
  property_count: 15
  slug: microsoft-intune-microsoft-graph-managed-ebook
- name: microsoft.graph.managedMobileApp
  property_count: 4
  slug: microsoft-intune-microsoft-graph-managed-mobile-app
- name: microsoft.graph.mdmWindowsInformationProtectionPolicy
  property_count: 32
  slug: microsoft-intune-microsoft-graph-mdm-windows-information-protection-policy
- name: microsoft.graph.mobileAppCategory
  property_count: 4
  slug: microsoft-intune-microsoft-graph-mobile-app-category
- name: microsoft.graph.mobileAppContentFile
  property_count: 12
  slug: microsoft-intune-microsoft-graph-mobile-app-content-file
- name: microsoft.graph.mobileAppRelationship
  property_count: 10
  slug: microsoft-intune-microsoft-graph-mobile-app-relationship
- name: microsoft.graph.mobileApp
  property_count: 17
  slug: microsoft-intune-microsoft-graph-mobile-app
- name: microsoft.graph.roleDefinition
  property_count: 7
  slug: microsoft-intune-microsoft-graph-role-definition
- name: microsoft.graph.settingStateDeviceSummary
  property_count: 11
  slug: microsoft-intune-microsoft-graph-setting-state-device-summary
- name: microsoft.graph.targetedManagedAppConfiguration
  property_count: 13
  slug: microsoft-intune-microsoft-graph-targeted-managed-app-configuration
- name: targetedManagedAppGroupType
  property_count: 0
  slug: microsoft-intune-microsoft-graph-targeted-managed-app-group-type
- name: microsoft.graph.targetedManagedAppPolicyAssignment
  property_count: 3
  slug: microsoft-intune-microsoft-graph-targeted-managed-app-policy-assignment
- name: microsoft.graph.userExperienceAnalyticsWorkFromAnywhereDevice
  property_count: 36
  slug: microsoft-intune-microsoft-graph-user-experience-analytics-work-from-anywhere-device
- name: microsoft.graph.userInstallStateSummary
  property_count: 7
  slug: microsoft-intune-microsoft-graph-user-install-state-summary
- name: microsoft.graph.user
  property_count: 139
  slug: microsoft-intune-microsoft-graph-user
- name: microsoft.graph.vppToken
  property_count: 13
  slug: microsoft-intune-microsoft-graph-vpp-token
- name: microsoft.graph.win32LobApp
  property_count: 35
  slug: microsoft-intune-microsoft-graph-win32-lob-app
- name: microsoft.graph.windowsInformationProtectionAppLockerFile
  property_count: 6
  slug: microsoft-intune-microsoft-graph-windows-information-protection-app-locker-file
- name: microsoft.graph.windowsInformationProtectionPolicy
  property_count: 44
  slug: microsoft-intune-microsoft-graph-windows-information-protection-policy
- name: microsoft.graph.windowsProtectionState
  property_count: 24
  slug: microsoft-intune-microsoft-graph-windows-protection-state
- name: microsoft.graph.windowsUniversalAppX
  property_count: 30
  slug: microsoft-intune-microsoft-graph-windows-universal-app-x
- name: odataError
  property_count: 1
  slug: microsoft-intune-odataerror
json_structures:
- name: Microsoft Intune Structure
  property_count: 0
  slug: microsoft-intune-structure
jsonld:
- class_count: 0
  name: Microsoft Intune Context
  property_count: 5
  slug: microsoft-intune-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.svc.cloud.microsoft requiring OAuth; 3 tools listed.
  name: Microsoft MCP Server for Enterprise
  slug: microsoft-mcp-server-for-enterprise
modified: '2026-11-04'
name: Microsoft Intune
nav: Providers
network: true
overview: 'Microsoft Intune publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 84 APIs, including Device App Management.android Managed App Protection API, Device App Management.default Managed App Protection API, Device App Management.device App Management.Actions API, and 81 more. Tagged areas include App Protection, Microsoft Azure, Compliance, Device Configuration, and Endpoint Management.


  The Microsoft Intune catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Microsoft Intune''s developer surface includes changelog, support, getting-started guide, authentication, engineering blog, documentation, API reference, and 64 more developer resources.'
plans:
- name: Microsoft Intune Plans Pricing
  plan_count: 10
  slug: microsoft-intune-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: Microsoft Intune Rate Limits
  slug: microsoft-intune-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Intune — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: microsoft-intune-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Microsoft Intune API Rules
  rule_count: 44
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 5
  slug: microsoft-intune-rules
scopes:
- name: Microsoft Intune Scopes
  scope_count: 4
  slug: microsoft-intune-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.92
  coverage:
    artifact_dirs: 46
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 66.9
    discoverability: 86.7
    operational_transparency: 83.3
  previous_composite: 70.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 77
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-intune/microsoft-intune-2026-06-20T185505.png
security:
- kind: authentication
  name: Microsoft Intune Authentication
  slug: microsoft-intune-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Intune Domain Security
  slug: microsoft-intune-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Intune Vulnerability Disclosure
  slug: microsoft-intune-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Intune Trust Center
  slug: microsoft-intune-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: microsoft-intune-app-deployment
  slug: microsoft-intune-app-deployment
  url: https://artifacts.apis.io/microsoft-intune/skills/microsoft-intune-app-deployment.md
- name: microsoft-intune-compliance-policy-rollout
  slug: microsoft-intune-compliance-policy-rollout
  url: https://artifacts.apis.io/microsoft-intune/skills/microsoft-intune-compliance-policy-rollout.md
- name: microsoft-intune-device-offboarding
  slug: microsoft-intune-device-offboarding
  url: https://artifacts.apis.io/microsoft-intune/skills/microsoft-intune-device-offboarding.md
slug: microsoft-intune
tags:
- App Protection
- Microsoft Azure
- Compliance
- Device Configuration
- Endpoint Management
- Enrollment
- MAM
- MDM
- Microsoft Graph
- Mobile Application Management
- Mobile Device Management
- Security
website: https://www.microsoft.com/
---
