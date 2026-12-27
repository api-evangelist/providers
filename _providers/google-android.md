---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 1
  name: Google Android Agentic Access
  operation_count: 140
  slug: google-android-agentic-access
  summary_line: 140 operations · 76 acting · 1 human-in-the-loop
api_count: 23
apis:
- description: The Android Device Provisioning Partner API allows device resellers and enterprise mobility management providers to programmatically manage zero-touch enrollment for enterprise Android devices, includ
  name: Android Device Provisioning Partner API
  slug: android-device-provisioning-partner-api
- description: 'The Google Play EMM API enables enterprise mobility management providers to manage the distribution of Android apps and configurations to enterprise users and devices. This API is no longer accepting '
  name: Google Play EMM API
  slug: google-play-emm-api
- description: The Play Integrity API helps protect your apps and games from potentially risky and fraudulent interactions by checking that interactions and server requests are coming from your genuine app binary ru
  name: Play Integrity API
  slug: play-integrity-api
- description: The Cloud Testing API powers Firebase Test Lab, enabling developers to test Android and iOS apps on real and virtual devices hosted in Google data centers, including instrumentation tests and robo tes
  name: Cloud Testing API
  slug: cloud-testing-api
- baseURL: https://androiddeviceprovisioning.googleapis.com
  baseurl_source: declared
  description: The Customers API from Google Android — 9 operation(s) for customers.
  name: Google Android Customers API
  phrasing_intents:
  - id: androiddeviceprovisioning.customers.list
    intent: List zero-touch customers
    question: Which zero-touch customers do I have?
  - id: androiddeviceprovisioning.customers.configurations.delete
    intent: Delete an unused zero-touch configuration
    question: Can I delete a zero-touch configuration that devices are still using?
  - id: androiddeviceprovisioning.customers.configurations.get
    intent: Get a zero-touch configuration
    question: What contact email and DPC does a particular zero-touch configuration use?
  - id: androiddeviceprovisioning.customers.configurations.patch
    intent: Update a zero-touch configuration
    question: Can I change the contact email or phone shown to users during zero-touch setup?
  - id: androiddeviceprovisioning.customers.configurations.create
    intent: Create a zero-touch configuration
    question: How do I create a zero-touch configuration for a new device team?
  - id: androiddeviceprovisioning.customers.configurations.list
    intent: List zero-touch configurations
    question: What zero-touch configurations exist for a customer?
  - id: androiddeviceprovisioning.customers.dpcs.list
    intent: List zero-touch DPCs
    question: Which device policy controllers support zero-touch enrollment?
  - id: androiddeviceprovisioning.customers.devices.removeConfiguration
    intent: Remove a zero-touch configuration from a device
    question: Can I take a zero-touch configuration off a device without unclaiming it?
  phrasing_ops: 12
  slug: google-android-customers-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Devices API from Google Android — 4 operation(s) for devices.
  name: Google Android Devices API
  phrasing_intents:
  - id: androidenterprise.devices.getState
    intent: Check a user's device access to Google services
    question: Is a particular device allowed to access Google Play and other Google apps?
  - id: androidenterprise.devices.setState
    intent: Enable or disable a user's device access to Google services
    question: How do I block a user's device from accessing Google Play?
  - id: androidenterprise.devices.update
    intent: Update a user's device policy or hardware details
    question: How do I change the policy enforced on a user's device?
  - id: androidenterprise.devices.get
    intent: Get the details of a user's device
    question: What are the model, brand and Android ID of a user's device?
  - id: androidenterprise.devices.list
    intent: List a user's managed devices
    question: Which devices are enrolled under a user's account?
  - id: androidenterprise.devices.forceReportUpload
    intent: Force a device to upload its app state report
    question: How do I make a device upload its app state report right away?
  phrasing_ops: 6
  slug: google-android-devices-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The EnrollmentTokens API from Google Android — 1 operation(s) for enrollmenttokens.
  name: Google Android Enrollment Tokens API
  phrasing_intents:
  - id: androidenterprise.enrollmentTokens.create
    intent: Create an enrollment token for a device
    question: How do I generate a token for a device to enroll in Android Enterprise?
  phrasing_ops: 1
  slug: google-android-enrollmenttokens-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Enterprises API from Google Android — 35 operation(s) for enterprises.
  name: Google Android Enterprises API
  phrasing_intents:
  - id: androidenterprise.enterprises.generateEnterpriseUpgradeUrl
    intent: Upgrade a managed Google Play Accounts enterprise
    question: How do I upgrade a managed Google Play Accounts enterprise to a managed Google domain?
  - id: androidenterprise.enterprises.sendTestPushNotification
    intent: Send a test push to validate Pub/Sub
    question: How do I test that my EMM integration with Google Cloud Pub/Sub works?
  - id: androidenterprise.enterprises.enroll
    intent: Enroll an enterprise with the EMM
    question: How do I enroll an enterprise with my EMM?
  - id: androidenterprise.enterprises.get
    intent: Get an enterprise's name and domain
    question: What name and domain does an enterprise have?
  - id: androidenterprise.enterprises.unenroll
    intent: Unenroll an enterprise from the EMM
    question: How do I unenroll an enterprise from my EMM?
  - id: androidenterprise.enterprises.getServiceAccount
    intent: Get the enterprise service account credentials
    question: Where do I get the service account credentials for an enterprise?
  - id: androidenterprise.enterprises.completeSignup
    intent: Complete the enterprise signup flow
    question: How do I finish the enterprise signup after generating the signup URL?
  - id: androidenterprise.enterprises.pullNotificationSet
    intent: Pull pending enterprise notifications
    question: How do I fetch the notifications waiting for my enterprise?
  phrasing_ops: 49
  slug: google-android-enterprises-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Entitlements API from Google Android — 2 operation(s) for entitlements.
  name: Google Android Entitlements API
  phrasing_intents:
  - id: androidenterprise.entitlements.delete
    intent: Remove an app entitlement for a user
    question: How do I revoke an app entitlement from a user?
  - id: androidenterprise.entitlements.get
    intent: Get an app entitlement for a user
    question: What does a specific app entitlement look like for one user?
  - id: androidenterprise.entitlements.update
    intent: Add or update an app entitlement for a user
    question: How do I give a user an app entitlement through the deprecated API?
  - id: androidenterprise.entitlements.list
    intent: List app entitlements for a user
    question: Which apps has a user been given entitlements for?
  phrasing_ops: 4
  slug: google-android-entitlements-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Grouplicenses API from Google Android — 2 operation(s) for grouplicenses.
  name: Google Android Grouplicenses API
  phrasing_intents:
  - id: androidenterprise.grouplicenses.list
    intent: List products with group licenses
    question: Which products has my enterprise been licensed to use?
  - id: androidenterprise.grouplicenses.get
    intent: Get a group license for a product
    question: What does our group license cover for a specific product?
  phrasing_ops: 2
  slug: google-android-grouplicenses-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Grouplicenseusers API from Google Android — 1 operation(s) for grouplicenseusers.
  name: Google Android Grouplicenseusers API
  phrasing_intents:
  - id: androidenterprise.grouplicenseusers.list
    intent: List users with group license entitlements
    question: Which users in my enterprise have been granted a group license for an app?
  phrasing_ops: 1
  slug: google-android-grouplicenseusers-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Installs API from Google Android — 2 operation(s) for installs.
  name: Google Android Installs API
  phrasing_intents:
  - id: androidenterprise.installs.list
    intent: List apps installed on a device
    question: Which apps are installed on a managed Android device?
  - id: androidenterprise.installs.delete
    intent: Remove an app from a device
    question: How do I uninstall an app from a managed Android device?
  - id: androidenterprise.installs.update
    intent: Install or update an app on a device
    question: How do I install the latest version of an app on a managed device?
  - id: androidenterprise.installs.get
    intent: Get an app install on a device
    question: What state is a particular app install on a device in?
  phrasing_ops: 4
  slug: google-android-installs-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Managedconfigurationsfordevice API from Google Android — 2 operation(s) for managedconfigurationsfordevice.
  name: Google Android Managedconfigurationsfordevice API
  phrasing_intents:
  - id: androidenterprise.managedconfigurationsfordevice.list
    intent: List per-device managed configurations for a device
    question: Which per-device managed configurations are set on a particular device?
  - id: androidenterprise.managedconfigurationsfordevice.get
    intent: Get a per-device managed configuration
    question: What values are set in one per-device managed configuration for a device?
  - id: androidenterprise.managedconfigurationsfordevice.delete
    intent: Remove per-device managed configurations from a device
    question: How do I remove per-device managed configurations from a device?
  - id: androidenterprise.managedconfigurationsfordevice.update
    intent: Set per-device managed configurations for a device
    question: How do I set per-device managed configurations for an app on a device?
  phrasing_ops: 4
  slug: google-android-managedconfigurationsfordevice-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Managedconfigurationsforuser API from Google Android — 2 operation(s) for managedconfigurationsforuser.
  name: Google Android Managedconfigurationsforuser API
  phrasing_intents:
  - id: androidenterprise.managedconfigurationsforuser.list
    intent: List per-user managed configurations for a user
    question: Which per-user managed configurations are set for a specific user?
  - id: androidenterprise.managedconfigurationsforuser.delete
    intent: Remove a per-user managed configuration
    question: How do I remove a managed configuration from one user?
  - id: androidenterprise.managedconfigurationsforuser.update
    intent: Set per-user managed configuration settings
    question: How do I apply managed configuration settings to one user?
  - id: androidenterprise.managedconfigurationsforuser.get
    intent: Get a per-user managed configuration
    question: What settings are applied to a user's managed configuration for an app?
  phrasing_ops: 4
  slug: google-android-managedconfigurationsforuser-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Managedconfigurationssettings API from Google Android — 1 operation(s) for managedconfigurationssettings.
  name: Google Android Managedconfigurationssettings API
  phrasing_intents:
  - id: androidenterprise.managedconfigurationssettings.list
    intent: List an app's managed configurations settings
    question: What managed configurations settings are defined for an app in my enterprise?
  phrasing_ops: 1
  slug: google-android-managedconfigurationssettings-api
- baseURL: https://androiddeviceprovisioning.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Android — 1 operation(s) for operations.
  name: Google Android Operations API
  phrasing_intents:
  - id: androiddeviceprovisioning.operations.get
    intent: Check a long-running operation
    question: Has my long-running provisioning operation finished?
  phrasing_ops: 1
  slug: google-android-operations-api
- baseURL: https://androiddeviceprovisioning.googleapis.com
  baseurl_source: declared
  description: The Partners API from Google Android — 13 operation(s) for partners.
  name: Google Android Partners API
  phrasing_intents:
  - id: androiddeviceprovisioning.partners.devices.unclaim
    intent: Unclaim a device from zero-touch enrollment
    question: Can I unclaim a single device from a customer so it leaves zero-touch enrollment?
  - id: androiddeviceprovisioning.partners.devices.unclaimAsync
    intent: Unclaim devices in bulk
    question: Can I unclaim a batch of devices for a customer in one request?
  - id: androiddeviceprovisioning.partners.devices.updateMetadataAsync
    intent: Update reseller metadata on devices
    question: How do I update the reseller metadata on a batch of devices?
  - id: androiddeviceprovisioning.partners.devices.findByOwner
    intent: Find devices claimed for customers
    question: Which devices has my reseller account claimed for a particular customer?
  - id: androiddeviceprovisioning.partners.devices.claim
    intent: Claim a device for a customer
    question: How do I claim an Android device for a customer so it enters zero-touch enrollment?
  - id: androiddeviceprovisioning.partners.devices.getSimLockState
    intent: Check a device's SIM lock state
    question: Is a device locked to a carrier's SIM?
  - id: androiddeviceprovisioning.partners.devices.get
    intent: Get a device
    question: What are the details of a single device?
  - id: androiddeviceprovisioning.partners.devices.claimAsync
    intent: Claim devices in bulk
    question: Can I claim a batch of devices for a customer in one request?
  phrasing_ops: 14
  slug: google-android-partners-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Permissions API from Google Android — 1 operation(s) for permissions.
  name: Google Android Permissions API
  phrasing_intents:
  - id: androidenterprise.permissions.get
    intent: Look up an Android app permission
    question: What does a particular Android app permission allow?
  phrasing_ops: 1
  slug: google-android-permissions-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Products API from Google Android — 7 operation(s) for products.
  name: Google Android Products API
  phrasing_intents:
  - id: androidenterprise.products.get
    intent: Get an enterprise app product
    question: What are the details of an app a customer has approved for their enterprise?
  - id: androidenterprise.products.getPermissions
    intent: List an app's permissions
    question: Which Android permissions does an enterprise app require?
  - id: androidenterprise.products.generateApprovalUrl
    intent: Generate an app approval iframe URL
    question: How does an admin review an app's permissions before approving it?
  - id: androidenterprise.products.unapprove
    intent: Unapprove an enterprise app
    question: How do I remove an app from an enterprise's approved list?
  - id: androidenterprise.products.approve
    intent: Approve an enterprise app
    question: How do I approve an app for my enterprise?
  - id: androidenterprise.products.list
    intent: List approved enterprise apps
    question: Which apps have been approved for my enterprise?
  - id: androidenterprise.products.getAppRestrictionsSchema
    intent: Get an app's configurable restrictions
    question: What settings can an admin configure for an enterprise app?
  phrasing_ops: 7
  slug: google-android-products-api
- baseURL: https://androidmanagement.googleapis.com
  baseurl_source: declared
  description: The ProvisioningInfo API from Google Android — 1 operation(s) for provisioninginfo.
  name: Google Android Provisioning Info API
  phrasing_intents:
  - id: androidmanagement.provisioningInfo.get
    intent: Get device provisioning info
    question: How do I look up the device provisioning information from a sign-in URL?
  phrasing_ops: 1
  slug: google-android-provisioninginfo-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Serviceaccountkeys API from Google Android — 2 operation(s) for serviceaccountkeys.
  name: Google Android Serviceaccountkeys API
  phrasing_intents:
  - id: androidenterprise.serviceaccountkeys.insert
    intent: Generate new service account credentials
    question: How do I rotate the service account credentials for my enterprise?
  - id: androidenterprise.serviceaccountkeys.list
    intent: List an enterprise's service account keys
    question: Which service account credentials exist for my enterprise?
  - id: androidenterprise.serviceaccountkeys.delete
    intent: Revoke a service account key
    question: How do I invalidate a leaked service account key?
  phrasing_ops: 3
  slug: google-android-serviceaccountkeys-api
- baseURL: https://androidmanagement.googleapis.com
  baseurl_source: declared
  description: The SignupUrls API from Google Android — 1 operation(s) for signupurls.
  name: Google Android Signup URLs API
  phrasing_intents:
  - id: androidmanagement.signupUrls.create
    intent: Create an enterprise signup URL
    question: How do I generate a link for an admin to set up an enterprise?
  phrasing_ops: 1
  slug: google-android-signupurls-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Storelayoutclusters API from Google Android — 2 operation(s) for storelayoutclusters.
  name: Google Android Storelayoutclusters API
  phrasing_intents:
  - id: androidenterprise.storelayoutclusters.insert
    intent: Add a cluster to a store layout page
    question: How do I add a new cluster of apps to a page in my store layout?
  - id: androidenterprise.storelayoutclusters.list
    intent: List clusters on a store layout page
    question: Which app clusters are on a page of my enterprise's store layout?
  - id: androidenterprise.storelayoutclusters.update
    intent: Update a store layout cluster
    question: How do I change the products in an existing store layout cluster?
  - id: androidenterprise.storelayoutclusters.get
    intent: Get a store layout cluster
    question: What products are in a specific cluster on my store layout?
  - id: androidenterprise.storelayoutclusters.delete
    intent: Delete a store layout cluster
    question: How do I remove a cluster from my store layout?
  phrasing_ops: 5
  slug: google-android-storelayoutclusters-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Storelayoutpages API from Google Android — 2 operation(s) for storelayoutpages.
  name: Google Android Storelayoutpages API
  phrasing_intents:
  - id: androidenterprise.storelayoutpages.get
    intent: Get a store layout page
    question: What links and name does one page of the managed Google Play store have?
  - id: androidenterprise.storelayoutpages.delete
    intent: Delete a store layout page
    question: How do I remove a page from the managed Play store layout?
  - id: androidenterprise.storelayoutpages.update
    intent: Update a store layout page
    question: How do I change the links shown on a store page?
  - id: androidenterprise.storelayoutpages.list
    intent: List store layout pages
    question: What pages make up the managed Play store layout?
  - id: androidenterprise.storelayoutpages.insert
    intent: Add a page to the store layout
    question: How do I add a new page to the managed Play store layout?
  phrasing_ops: 5
  slug: google-android-storelayoutpages-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Users API from Google Android — 5 operation(s) for users.
  name: Google Android Users API
  phrasing_intents:
  - id: androidenterprise.users.getAvailableProductSet
    intent: Get a user's product entitlements (deprecated)
    question: Which apps and licenses is a user entitled to access?
  - id: androidenterprise.users.setAvailableProductSet
    intent: Set the products a user is entitled to
    question: Can I restrict a user to only access approved products?
  - id: androidenterprise.users.list
    intent: Look up an EMM-managed user by email
    question: How do I find an EMM-managed user by their email address?
  - id: androidenterprise.users.insert
    intent: Create an EMM-managed user
    question: How do I add a new EMM-managed user to an enterprise?
  - id: androidenterprise.users.revokeDeviceAccess
    intent: Revoke a user's device access
    question: How do I stop a user from using the managed Play store on their devices?
  - id: androidenterprise.users.delete
    intent: Delete an EMM-managed user
    question: How do I remove an EMM-managed user from my enterprise?
  - id: androidenterprise.users.update
    intent: Update a user's details
    question: How do I rename an EMM-managed user?
  - id: androidenterprise.users.get
    intent: Get a user's details
    question: What are the details of a user in my enterprise?
  phrasing_ops: 9
  slug: google-android-users-api
- baseURL: https://androidenterprise.googleapis.com
  baseurl_source: declared
  description: The Webapps API from Google Android — 2 operation(s) for webapps.
  name: Google Android Webapps API
  phrasing_intents:
  - id: androidenterprise.webapps.insert
    intent: Add a web app to an enterprise
    question: How do I add a web app to my enterprise?
  - id: androidenterprise.webapps.list
    intent: List web apps in an enterprise
    question: Which web apps are published in my enterprise?
  - id: androidenterprise.webapps.update
    intent: Update a web app
    question: How do I change the start URL of a web app?
  - id: androidenterprise.webapps.get
    intent: Get a web app
    question: What are the details of one web app?
  - id: androidenterprise.webapps.delete
    intent: Delete a web app
    question: How do I remove a web app from my enterprise?
  phrasing_ops: 5
  slug: google-android-webapps-api
arazzos:
- description: Confirm the target policy exists, mint an enrollment token, then poll the fleet until the new device appears.
  name: Google Android Enroll a Device and Confirm It Checked In
  slug: google-android-device-enrollment-workflow
- description: Inventory the fleet, relinquish ownership of each managed device, then delete the enterprise.
  name: Google Android Offboard an Enterprise
  slug: google-android-enterprise-offboarding-workflow
- description: Bind a signup token to a new enterprise, attach a baseline policy, and mint a first enrollment token.
  name: Google Android Onboard an Enterprise
  slug: google-android-enterprise-onboarding-workflow
- description: Walk enterprises, devices, and policies read-only to produce a fleet inventory an auditor can sign off on.
  name: Google Android Audit an Enterprise Fleet
  slug: google-android-fleet-inventory-audit-workflow
- description: Read the enterprise, patch its Pub/Sub topic and notification types with an updateMask, then read back to confirm.
  name: Google Android Configure Enterprise Pub/Sub Notifications
  slug: google-android-notification-configuration-workflow
- description: Read the current policy, patch a targeted field with an updateMask, then confirm a device actually applied the new version.
  name: Google Android Roll Out a Policy Change and Verify It Applied
  slug: google-android-policy-rollout-workflow
- description: Confirm a device is reachable, issue a LOCK/REBOOT/RESET_PASSWORD command, then poll the device until it reports back.
  name: Google Android Issue a Remote Command and Poll the Device
  slug: google-android-remote-device-command-workflow
- description: Create a hosted web app, confirm it registered, then add it to a policy so it installs on the fleet.
  name: Google Android Publish a Web App and Push It to a Policy
  slug: google-android-web-app-publishing-workflow
artifact_total: 127
collections:
- collection_type: open
  name: Android Management Android Management API API
  slug: open-google-android-android-management-api-api
- collection_type: open
  name: Android Management Android Management API Device API
  slug: open-google-android-device-api
- collection_type: open
  name: Android Management Android Management API Devices API
  slug: open-google-android-devices-api
- collection_type: open
  name: Android Management Android Management API EnrollmentTokens API
  slug: open-google-android-enrollmenttokens-api
- collection_type: open
  name: Android Management Android Management API Enterprises API
  slug: open-google-android-enterprises-api
- collection_type: open
  name: Android Management Android Management API Policies API
  slug: open-google-android-policies-api
- collection_type: open
  name: Android Management Android Management API Policy API
  slug: open-google-android-policy-api
- collection_type: open
  name: Android Management Android Management API WebApps API
  slug: open-google-android-webapps-api
- collection_type: open
  name: Android Management API
  slug: open-google-android
common:
- group: design
  href: https://artifacts.apis.io/google-android/rules/google-android-rules.yml
  title: ''
  type: Spectral
  url: rules/google-android-rules.yml
- group: design
  href: https://artifacts.apis.io/google-android/json-ld/google-android-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-android-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-android/vocabulary/google-android-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-android-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cloud.google.com/security/compliance/offerings
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/products#product-launch-stages
- group: other
  href: https://artifacts.apis.io/google-android/hosts/google-android-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-android-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S524009570:1794455785375453
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-android/plans/google-android-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-android-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-android/rate-limits/google-android-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-android-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-android/finops/google-android-finops.yml
  title: ''
  type: FinOps
  url: finops/google-android-finops.yml
- group: company
  title: ''
  type: Website
  url: https://developers.google.com/android/management
- group: other
  href: https://artifacts.apis.io/google-android/capabilities/google-android-capability-edges.yml
  title: Google Android Business Capability Map
  type: CapabilityMap
  url: capabilities/google-android-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google-android/agentic-access/google-android-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-android-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-android/security/google-android-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-android-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-android/authentication/google-android-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-android-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-android/scopes/google-android-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-android-scopes.yml
- group: build
  href: https://artifacts.apis.io/google-android/packages/google-android-packages.yml
  title: ''
  type: Packages
  url: packages/google-android-packages.yml
- group: agent
  href: https://artifacts.apis.io/google-android/well-known/google-android-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-android-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-android/well-known/google-android-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-android-security.txt
- group: agent
  href: https://artifacts.apis.io/google-android/mcp/google-android-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/google-android-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-android/llms/google-android-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-android-llms.txt
- group: other
  href: https://artifacts.apis.io/google-android/overlays/google-android-android-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-android-android-management-overlay.yaml
- group: design
  href: https://artifacts.apis.io/google-android/conformance/google-android-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-android-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-android/errors/google-android-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-android-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-android/lifecycle/google-android-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-android-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-android/conventions/google-android-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-android-conventions.yml
- group: operate
  href: https://artifacts.apis.io/google-android/changelog/google-android-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-android-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-android/data-model/google-android-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-android-data-model.yml
- group: auth
  href: https://artifacts.apis.io/google-android/security/google-android-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-android-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-android/security/google-android-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/google-android-trust-center.yml
- group: design
  href: https://artifacts.apis.io/google-android/arazzo/google-android-enterprise-onboarding-workflow.yml
  title: Google Android Onboard an Enterprise
  type: Arazzo
  url: arazzo/google-android-enterprise-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-android/arazzo/google-android-device-enrollment-workflow.yml
  title: Google Android Enroll a Device and Confirm It Checked In
  type: Arazzo
  url: arazzo/google-android-device-enrollment-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-android/arazzo/google-android-policy-rollout-workflow.yml
  title: Google Android Roll Out a Policy Change and Verify It Applied
  type: Arazzo
  url: arazzo/google-android-policy-rollout-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-android/arazzo/google-android-remote-device-command-workflow.yml
  title: Google Android Issue a Remote Command and Poll the Device
  type: Arazzo
  url: arazzo/google-android-remote-device-command-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-android/arazzo/google-android-fleet-inventory-audit-workflow.yml
  title: Google Android Audit an Enterprise Fleet
  type: Arazzo
  url: arazzo/google-android-fleet-inventory-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-android/arazzo/google-android-web-app-publishing-workflow.yml
  title: Google Android Publish a Web App and Push It to a Policy
  type: Arazzo
  url: arazzo/google-android-web-app-publishing-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-android/arazzo/google-android-notification-configuration-workflow.yml
  title: Google Android Configure Enterprise Pub/Sub Notifications
  type: Arazzo
  url: arazzo/google-android-notification-configuration-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-android/arazzo/google-android-enterprise-offboarding-workflow.yml
  title: Google Android Offboard an Enterprise
  type: Arazzo
  url: arazzo/google-android-enterprise-offboarding-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/android_by_google
- group: start
  title: ''
  type: Portal
  url: https://developers.android.com/
- group: company
  title: ''
  type: Blog
  url: https://android-developers.googleblog.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/android
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://developer.android.com/support
- group: company
  title: ''
  type: Newsletter
  url: https://developer.android.com/newsletter
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/android
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/androiddevelopers
- group: operate
  title: ''
  type: Support
  url: https://issuetracker.google.com/issues?q=componentid:192735
- group: learn
  title: ''
  type: Training
  url: https://developer.android.com/courses
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-android/terms/google-android-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-android-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-android/privacy/google-android-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-android-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-android/eligibility/google-android-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-android-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-android/ai-preferences/google-android-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-android-ai-preferences.yml
created: '2024-01-01'
description: Android is a mobile operating system developed by Google, based on a modified version of the Linux kernel and other open-source software. It powers billions of devices worldwide including smartphones, tablets, TVs, and wearables.
features:
- description: Remotely manage and configure Android devices with policies for enterprise mobility.
  name: Enterprise Device Management
- description: Publish and manage Android apps on Google Play including in-app purchases and subscriptions.
  name: App Publishing and Distribution
- description: Send cross-platform push notifications to Android devices via Firebase Cloud Messaging.
  name: Push Notifications
- description: Verify that interactions come from genuine app binaries running on genuine Android devices.
  name: Play Integrity
- description: Automate enterprise device provisioning and enrollment at scale.
  name: Zero-Touch Enrollment
- description: Test Android apps on real and virtual devices in Google data centers via Firebase Test Lab.
  name: Cloud Testing
- description: Integrate achievements, leaderboards, and multiplayer features into Android games.
  name: Game Services
- description: Manage system updates and firmware deployments for Android device fleets.
  name: Over-the-Air Updates
finops:
- has_sources: false
  method: generated
  name: Google Android Finops
  primary_unit: request
  service_category: API
  slug: google-android-finops
  template: true
integrations:
- description: Integrate with Firebase for analytics, crashlytics, authentication, and cloud messaging.
  name: Firebase
- description: Connect Android apps to Google Cloud services for storage, ML, and compute.
  name: Google Cloud
- description: Manage app releases, testing tracks, and performance metrics through the Play Console.
  name: Google Play Console
- description: Develop and debug Android apps with the official IDE and its integrated tools.
  name: Android Studio
- description: Use Android Jetpack libraries for architecture, UI, and behavior best practices.
  name: Jetpack Libraries
json_schemas:
- name: AdministratorWebTokenSpec
  property_count: 8
  slug: google-android-administrator-web-token-spec
- name: AppRestrictionsSchema
  property_count: 2
  slug: google-android-app-restrictions-schema
- name: Application
  property_count: 22
  slug: google-android-application
- name: AuthenticationToken
  property_count: 1
  slug: google-android-authentication-token
- name: ClaimDeviceRequest
  property_count: 8
  slug: google-android-claim-device-request
- name: Command
  property_count: 19
  slug: google-android-command
- name: Company
  property_count: 9
  slug: google-android-company
- name: Configuration
  property_count: 11
  slug: google-android-configuration
- name: CustomerApplyConfigurationRequest
  property_count: 2
  slug: google-android-customer-apply-configuration-request
- name: CustomerListCustomersResponse
  property_count: 2
  slug: google-android-customer-list-customers-response
- name: CustomerListDevicesResponse
  property_count: 2
  slug: google-android-customer-list-devices-response
- name: Device
  property_count: 6
  slug: google-android-device
- name: DeviceState
  property_count: 1
  slug: google-android-device-state
- name: DevicesListResponse
  property_count: 1
  slug: google-android-devices-list-response
- name: Empty
  property_count: 0
  slug: google-android-empty
- name: EnrollmentToken
  property_count: 4
  slug: google-android-enrollment-token
- name: Enterprise
  property_count: 7
  slug: google-android-enterprise
- name: Entitlement
  property_count: 2
  slug: google-android-entitlement
- name: EntitlementsListResponse
  property_count: 1
  slug: google-android-entitlements-list-response
- name: FindDevicesByOwnerRequest
  property_count: 5
  slug: google-android-find-devices-by-owner-request
- name: GroupLicense
  property_count: 6
  slug: google-android-group-license
- name: GroupLicenseUsersListResponse
  property_count: 1
  slug: google-android-group-license-users-list-response
- name: GroupLicensesListResponse
  property_count: 1
  slug: google-android-group-licenses-list-response
- name: Install
  property_count: 3
  slug: google-android-install
- name: InstallsListResponse
  property_count: 1
  slug: google-android-installs-list-response
- name: ManagedConfiguration
  property_count: 4
  slug: google-android-managed-configuration
- name: ManagedConfigurationsForDeviceListResponse
  property_count: 1
  slug: google-android-managed-configurations-for-device-list-response
- name: ManagedConfigurationsForUserListResponse
  property_count: 1
  slug: google-android-managed-configurations-for-user-list-response
- name: ManagedConfigurationsSettingsListResponse
  property_count: 1
  slug: google-android-managed-configurations-settings-list-response
- name: NotificationSet
  property_count: 2
  slug: google-android-notification-set
- name: Operation
  property_count: 5
  slug: google-android-operation
- name: Permission
  property_count: 3
  slug: google-android-permission
- name: Policy
  property_count: 104
  slug: google-android-policy
- name: ProductPermissions
  property_count: 2
  slug: google-android-product-permissions
- name: Product
  property_count: 26
  slug: google-android-product
- name: ProductSet
  property_count: 3
  slug: google-android-product-set
- name: ProductsApproveRequest
  property_count: 2
  slug: google-android-products-approve-request
- name: ProductsGenerateApprovalUrlResponse
  property_count: 1
  slug: google-android-products-generate-approval-url-response
- name: ProductsListResponse
  property_count: 3
  slug: google-android-products-list-response
- name: ProvisioningInfo
  property_count: 11
  slug: google-android-provisioning-info
- name: ServiceAccountKey
  property_count: 4
  slug: google-android-service-account-key
- name: ServiceAccountKeysListResponse
  property_count: 1
  slug: google-android-service-account-keys-list-response
- name: ServiceAccount
  property_count: 2
  slug: google-android-service-account
- name: SignupInfo
  property_count: 3
  slug: google-android-signup-info
- name: SignupUrl
  property_count: 2
  slug: google-android-signup-url
- name: StoreCluster
  property_count: 4
  slug: google-android-store-cluster
- name: StoreLayoutClustersListResponse
  property_count: 1
  slug: google-android-store-layout-clusters-list-response
- name: StoreLayoutPagesListResponse
  property_count: 1
  slug: google-android-store-layout-pages-list-response
- name: StoreLayout
  property_count: 2
  slug: google-android-store-layout
- name: StorePage
  property_count: 3
  slug: google-android-store-page
- name: UnclaimDeviceRequest
  property_count: 5
  slug: google-android-unclaim-device-request
- name: User
  property_count: 6
  slug: google-android-user
- name: UsersListResponse
  property_count: 1
  slug: google-android-users-list-response
- name: WebApp
  property_count: 7
  slug: google-android-web-app
- name: WebAppsListResponse
  property_count: 1
  slug: google-android-web-apps-list-response
jsonld:
- class_count: 120
  name: Google Android Context
  property_count: 246
  slug: google-android-context
layout: provider
modified: '2026-09-16'
name: Google Android
nav: Providers
network: true
overview: 'Google Android publishes 23 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Customers API, Devices API, Enrollment Tokens API, and 23 more. Tagged areas include Android, Google, Mobile Development, Mobile Operating System, and Open Source.


  The Google Android catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Android''s developer surface includes sandbox, documentation, authentication, changelog, developer portal, engineering blog, support, and 51 more developer resources.'
plans:
- name: Google Android Plans Pricing
  plan_count: 3
  slug: google-android-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Google Android Rate Limits
  slug: google-android-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Android API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 9
  slug: google-android-rules
scopes:
- name: Google Android Scopes
  scope_count: 9
  slug: google-android-scopes
  summary_line: 9 scopes
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.94
  coverage:
    artifact_dirs: 43
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 79.5
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: derived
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
    score: 11.1
screenshot: https://apis.io/screenshots/google-android/google-android-2026-06-20T182012.png
security:
- kind: authentication
  name: Google Android Authentication
  slug: google-android-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Android Domain Security
  slug: google-android-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Android Vulnerability Disclosure
  slug: google-android-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Google Android Trust Center
  slug: google-android-trust-center
  summary_line: SOC 2, SOC 3, ISO 27001, ISO 27017, ISO 27018, ISO 27701, PCI DSS, HIPAA, FedRAMP, CSA STAR, GDPR
slug: google-android
tags:
- Android
- Google
- Mobile Development
- Mobile Operating System
- Open Source
use_cases:
- description: Deploy and manage corporate Android devices with security policies and app distribution.
  name: Enterprise Mobility Management
- description: Automate app publishing, pricing, and subscription management on Google Play.
  name: App Store Management
- description: Drive user engagement with push notifications, in-app messages, and game achievements.
  name: User Engagement
- description: Manage large fleets of Android devices for retail, logistics, or field operations.
  name: Device Fleet Management
- description: Automate testing of Android apps across device configurations using Cloud Testing.
  name: App Quality Assurance
website: https://developers.google.com/android/management
---
