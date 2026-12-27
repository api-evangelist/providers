---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 228
  human_in_the_loop: 15
  name: Okta Agentic Access
  operation_count: 374
  slug: okta-agentic-access
  summary_line: 374 operations · 228 acting · 15 human-in-the-loop
api_count: 2
apis:
- description: Cross-App Access is Okta's emerging OAuth profile for secure agent-to-app and app-to-app authorization, based on the IETF draft "OAuth Identity Assertion Authorization Grant" (ID-JAG, draft-ietf-oauth
  name: Cross-App Access (XAA)
  slug: okta-cross-app-access
- description: Okta for AI Agents secures the full lifecycle of AI agents — discovery, registration with mandatory human ownership, least-privilege scope enforcement, runtime monitoring, and instant revocation — wit
  name: Okta for AI Agents
  slug: okta-for-ai-agents
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Application API from Okta — 31 operation(s) for application.
  name: Okta Application API
  phrasing_intents:
  - id: listApplications
    intent: List apps in the organization
    question: Which applications are set up in our Okta org?
  - id: createApplication
    intent: Add a new application
    question: How do I register a new app integration in Okta through the API?
  - id: getApplication
    intent: Get an application's details
    question: What settings and sign-on mode does a particular app have?
  - id: updateApplication
    intent: Update an application's configuration
    question: Can I rename an app or change its sign-on settings after it's created?
  - id: deleteApplication
    intent: Delete an inactive application
    question: Can I permanently remove an app I no longer use?
  - id: getDefaultProvisioningConnectionForApplication
    intent: Get an app's default provisioning connection
    question: How is provisioning connected for a given app?
  - id: setDefaultProvisioningConnectionForApplication
    intent: Set an app's default provisioning connection
    question: Can I configure the provisioning connection for an app with a token?
  - id: activateDefaultProvisioningConnectionForApplication
    intent: Activate an app's provisioning connection
    question: How do I turn on provisioning for an app whose connection is already set?
  phrasing_ops: 49
  slug: okta-application-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Authenticator API from Okta — 4 operation(s) for authenticator.
  name: Okta Authenticator API
  phrasing_intents:
  - id: listAuthenticators
    intent: List available authenticators
    question: Which authenticators like password, email or Okta Verify are set up?
  - id: createAuthenticator
    intent: Create an authenticator
    question: How do I add a new authenticator to our org?
  - id: getAuthenticator
    intent: Get an authenticator
    question: What settings does a particular authenticator have?
  - id: updateAuthenticator
    intent: Update an authenticator
    question: Can I change an authenticator's name or settings?
  - id: activateAuthenticator
    intent: Activate an authenticator
    question: How do I make an authenticator available to users?
  - id: deactivateAuthenticator
    intent: Deactivate an authenticator
    question: Can I stop users from using a specific authenticator?
  phrasing_ops: 6
  slug: okta-authenticator-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The AuthorizationServer API from Okta — 21 operation(s) for authorizationserver.
  name: Okta AuthorizationServer API
  phrasing_intents:
  - id: listAuthorizationServers
    intent: List custom authorization servers
    question: Which custom authorization servers exist in my Okta org?
  - id: createAuthorizationServer
    intent: Create a custom authorization server
    question: How do I set up a new custom OAuth authorization server?
  - id: getAuthorizationServer
    intent: Get an authorization server's details
    question: What issuer and audience is a specific authorization server configured with?
  - id: updateAuthorizationServer
    intent: Update an authorization server
    question: Can I change the name or audience of an existing authorization server?
  - id: deleteAuthorizationServer
    intent: Delete an authorization server
    question: How do I permanently remove a custom authorization server?
  - id: listOAuth2Claims
    intent: List custom claims on an authorization server
    question: Which custom token claims are defined on my authorization server?
  - id: createOAuth2Claim
    intent: Add a custom token claim
    question: How do I add a custom claim to access or ID tokens?
  - id: getOAuth2Claim
    intent: Get a custom token claim
    question: What value expression does a particular claim use?
  phrasing_ops: 38
  slug: okta-authorizationserver-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Brand API from Okta — 15 operation(s) for brand.
  name: Okta Brand API
  phrasing_intents:
  - id: listBrands
    intent: List the org's brands
    question: Which brands are configured in my Okta org?
  - id: getBrand
    intent: Get a brand's settings
    question: How can I see a brand's privacy policy URL and Powered by Okta setting?
  - id: updateBrand
    intent: Update a brand's settings
    question: Can I remove the Powered by Okta label from my sign-in pages?
  - id: listEmailTemplates
    intent: List a brand's email templates
    question: Which email templates can I customize for a brand?
  - id: getEmailTemplate
    intent: Get one email template
    question: How can I look at a single email template like the activation email?
  - id: listEmailTemplateCustomizations
    intent: List customizations of an email template
    question: Which language versions of an email template have I customized?
  - id: createEmailTemplateCustomization
    intent: Create an email template customization
    question: How do I add a customized email in another language?
  - id: deleteEmailTemplateCustomizations
    intent: Delete all customizations of an email template
    question: How do I revert an email template to Okta's default in every language?
  phrasing_ops: 24
  slug: okta-brand-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Domain API from Okta — 4 operation(s) for domain.
  name: Okta Domain API
  phrasing_intents:
  - id: listDomains
    intent: List custom domains
    question: Which custom domains are set up on my Okta org?
  - id: createDomain
    intent: Add a custom domain
    question: How do I use my own domain for the Okta sign-in page?
  - id: getDomain
    intent: Get a custom domain
    question: What DNS records do I need to add for a custom domain?
  - id: deleteDomain
    intent: Delete a custom domain
    question: How do I remove a custom domain from my org?
  - id: createCertificate
    intent: Upload a TLS certificate for a domain
    question: How do I upload my own TLS certificate for a custom domain?
  - id: verifyDomain
    intent: Verify a custom domain's DNS
    question: How do I get Okta to check my DNS records for a custom domain?
  phrasing_ops: 6
  slug: okta-domain-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The EventHook API from Okta — 5 operation(s) for eventhook.
  name: Okta EventHook API
  phrasing_intents:
  - id: listEventHooks
    intent: List event hooks
    question: Which event hooks are registered in my Okta org?
  - id: createEventHook
    intent: Create an event hook
    question: How do I send Okta events like user sign-ins to my own endpoint?
  - id: getEventHook
    intent: Get an event hook
    question: Is a specific event hook verified and active?
  - id: updateEventHook
    intent: Update an event hook
    question: Can I change the endpoint or events of an existing hook?
  - id: deleteEventHook
    intent: Delete an event hook
    question: How do I permanently remove an event hook?
  - id: activateEventHook
    intent: Activate an event hook
    question: How do I turn an event hook back on?
  - id: deactivateEventHook
    intent: Deactivate an event hook
    question: How do I pause event deliveries to my endpoint?
  - id: verifyEventHook
    intent: Verify an event hook endpoint
    question: How do I prove to Okta that I own my event hook endpoint?
  phrasing_ops: 8
  slug: okta-eventhook-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Feature API from Okta — 5 operation(s) for feature.
  name: Okta Feature API
  phrasing_intents:
  - id: listFeatures
    intent: List org features
    question: Which self-service features are available in my Okta org?
  - id: getFeature
    intent: Get a feature
    question: Is a particular feature turned on?
  - id: listFeatureDependencies
    intent: List features a feature depends on
    question: What must be enabled before I can turn on a feature?
  - id: listFeatureDependents
    intent: List features that depend on a feature
    question: What else breaks if I disable a feature?
  - id: updateFeatureLifecycle
    intent: Enable or disable a feature
    question: How do I turn a feature on or off?
  phrasing_ops: 5
  slug: okta-feature-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Group API from Okta — 16 operation(s) for group.
  name: Okta Group API
  phrasing_intents:
  - id: listGroups
    intent: List or search groups
    question: Which groups exist in my Okta org?
  - id: createGroup
    intent: Create a group
    question: How do I add a new Okta group for a team?
  - id: listGroupRules
    intent: List group membership rules
    question: What automatic group assignment rules do I have?
  - id: createGroupRule
    intent: Create a group membership rule
    question: How do I automatically add users to a group based on their attributes?
  - id: getGroupRule
    intent: Get a group membership rule
    question: What conditions does a particular group rule use?
  - id: updateGroupRule
    intent: Update a group membership rule
    question: Can I change the conditions of an existing group rule?
  - id: deleteGroupRule
    intent: Delete a group membership rule
    question: How do I delete a group rule, and can I also pull out the users it added?
  - id: activateGroupRule
    intent: Activate a group membership rule
    question: How do I start a group rule assigning users?
  phrasing_ops: 28
  slug: okta-group-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The GroupSchema API from Okta — 1 operation(s) for groupschema.
  name: Okta GroupSchema API
  phrasing_intents:
  - id: getGroupSchema
    intent: Get the group profile schema
    question: What attributes do group profiles have?
  - id: updateGroupSchema
    intent: Update custom group profile attributes
    question: How do I add a custom attribute to groups?
  phrasing_ops: 2
  slug: okta-groupschema-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The InlineHook API from Okta — 5 operation(s) for inlinehook.
  name: Okta InlineHook API
  phrasing_intents:
  - id: listInlineHooks
    intent: List inline hooks
    question: Which inline hooks are registered in my org?
  - id: createInlineHook
    intent: Register a new inline hook
    question: How do I register an inline hook that calls my external service?
  - id: getInlineHook
    intent: Get an inline hook
    question: What endpoint and status does one inline hook have?
  - id: updateInlineHook
    intent: Update an inline hook
    question: How do I change the URL an existing inline hook calls?
  - id: deleteInlineHook
    intent: Delete an inline hook
    question: How do I remove an inline hook I no longer use?
  - id: executeInlineHook
    intent: Test-run an inline hook
    question: Can I trigger an inline hook manually to test my endpoint?
  - id: activateInlineHook
    intent: Activate an inline hook
    question: How do I turn an inline hook back on?
  - id: deactivateInlineHook
    intent: Deactivate an inline hook
    question: How do I pause an inline hook without deleting it?
  phrasing_ops: 8
  slug: okta-inlinehook-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The LinkedObject API from Okta — 2 operation(s) for linkedobject.
  name: Okta LinkedObject API
  phrasing_intents:
  - id: listLinkedObjectDefinitions
    intent: List linked object definitions
    question: Which user relationships like manager and subordinate are defined?
  - id: addLinkedObjectDefinition
    intent: Define a new user relationship
    question: How do I create a manager/report style relationship between users?
  - id: getLinkedObjectDefinition
    intent: Get a linked object definition
    question: What does a specific relationship definition look like?
  - id: deleteLinkedObjectDefinition
    intent: Delete a linked object definition
    question: Can I remove a user relationship type I defined?
  phrasing_ops: 4
  slug: okta-linkedobject-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Log API from Okta — 1 operation(s) for log.
  name: Okta Log API
  phrasing_intents:
  - id: getLogs
    intent: Search the system log
    question: How do I pull audit events from my org's system log?
  phrasing_ops: 1
  slug: okta-log-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The NetworkZone API from Okta — 4 operation(s) for networkzone.
  name: Okta NetworkZone API
  phrasing_intents:
  - id: listNetworkZones
    intent: List network zones
    question: Which IP and dynamic network zones are defined in my org?
  - id: createNetworkZone
    intent: Create a network zone
    question: How do I define a trusted IP range for sign-on policies?
  - id: getNetworkZone
    intent: Get a network zone
    question: What IP ranges does a particular network zone contain?
  - id: updateNetworkZone
    intent: Update a network zone
    question: Can I add IP ranges to an existing network zone?
  - id: deleteNetworkZone
    intent: Delete a network zone
    question: How do I remove a network zone I no longer use?
  - id: activateNetworkZone
    intent: Activate a network zone
    question: How do I turn on a network zone that is inactive?
  - id: deactivateNetworkZone
    intent: Deactivate a network zone
    question: How do I disable a network zone without deleting it?
  phrasing_ops: 7
  slug: okta-networkzone-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Org API from Okta — 14 operation(s) for org.
  name: Okta Org API
  phrasing_intents:
  - id: getOrgSettings
    intent: Get org settings
    question: What company name and address does my Okta org have on file?
  - id: updateOrgSetting
    intent: Replace org settings
    question: How do I replace all of my org's company settings at once?
  - id: partialUpdateOrgSetting
    intent: Partially update org settings
    question: Can I change just one org setting without resending the rest?
  - id: getOrgContactTypes
    intent: List org contact types
    question: What kinds of org contacts can I configure, like billing or technical?
  - id: getOrgContactUser
    intent: Get the user for an org contact type
    question: Who is set as my org's billing contact?
  - id: updateOrgContactUser
    intent: Set the user for an org contact type
    question: How do I change who my org's technical contact is?
  - id: updateOrgLogo
    intent: Upload a new org logo
    question: How do I change the logo shown on my Okta sign-in page?
  - id: getOrgPreferences
    intent: Get org preferences
    question: Is the Okta footer currently shown to end users?
  phrasing_ops: 17
  slug: okta-org-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Policy API from Okta — 8 operation(s) for policy.
  name: Okta Policy API
  phrasing_intents:
  - id: listPolicies
    intent: List policies of a type
    question: Which sign-on or password policies exist in our org?
  - id: createPolicy
    intent: Create a policy
    question: How do I add a new password or sign-on policy?
  - id: getPolicy
    intent: Get a policy
    question: What conditions and priority does a specific policy have?
  - id: updatePolicy
    intent: Update a policy
    question: Can I change a policy's name, priority or conditions?
  - id: deletePolicy
    intent: Delete a policy
    question: Can I permanently remove a policy I no longer need?
  - id: activatePolicy
    intent: Activate a policy
    question: How do I make an inactive policy take effect?
  - id: deactivatePolicy
    intent: Deactivate a policy
    question: Can I switch off a policy without deleting it?
  - id: listPolicyRules
    intent: List a policy's rules
    question: What rules are defined inside a given policy?
  phrasing_ops: 14
  slug: okta-policy-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The ProfileMapping API from Okta — 2 operation(s) for profilemapping.
  name: Okta ProfileMapping API
  phrasing_intents:
  - id: listProfileMappings
    intent: List profile mappings
    question: Which profile mappings exist between apps and Okta user profiles?
  - id: getProfileMapping
    intent: Get a profile mapping
    question: How are attributes mapped in one specific profile mapping?
  - id: updateProfileMapping
    intent: Update a profile mapping's properties
    question: Can I add or remove attribute mappings in an existing profile mapping?
  phrasing_ops: 3
  slug: okta-profilemapping-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Session API from Okta — 3 operation(s) for session.
  name: Okta Session API
  phrasing_intents:
  - id: createSession
    intent: Create a session from a session token
    question: How do I turn a session token into an Okta session?
  - id: getSession
    intent: Get a session's details
    question: Is a particular session still active, and when does it expire?
  - id: endSession
    intent: Close a session
    question: Can I sign a user out by ending one specific session?
  - id: refreshSession
    intent: Refresh a session
    question: Can I extend a session so it doesn't time out?
  phrasing_ops: 4
  slug: okta-session-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Subscription API from Okta — 6 operation(s) for subscription.
  name: Okta Subscription API
  phrasing_intents:
  - id: listRoleSubscriptions
    intent: List a role's notification subscriptions
    question: Which admin notifications is a role subscribed to?
  - id: getRoleSubscriptionByNotificationType
    intent: Get a role's subscription to one notification
    question: Is a role subscribed to a specific notification type?
  - id: subscribeRoleSubscriptionByNotificationType
    intent: Subscribe a role to a notification
    question: How do I make every admin with a role receive a notification type?
  - id: unsubscribeRoleSubscriptionByNotificationType
    intent: Unsubscribe a role from a notification
    question: Can I stop a whole role from receiving a notification type?
  - id: subscribeUserSubscriptionByNotificationType
    intent: Subscribe a user to a notification
    question: Can an individual admin opt in to a notification type for themselves?
  - id: unsubscribeUserSubscriptionByNotificationType
    intent: Unsubscribe a user from a notification
    question: Can an individual admin opt out of a notification type?
  phrasing_ops: 6
  slug: okta-subscription-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The Template API from Okta — 2 operation(s) for template.
  name: Okta Template API
  phrasing_intents:
  - id: listSmsTemplates
    intent: List SMS templates
    question: Which custom SMS message templates do I have?
  - id: createSmsTemplate
    intent: Create an SMS template
    question: How do I customize the text message users get with their code?
  - id: getSmsTemplate
    intent: Get an SMS template
    question: What text does a specific SMS template send?
  - id: updateSmsTemplate
    intent: Replace an SMS template
    question: How do I fully replace an SMS template, clearing old translations?
  - id: partialUpdateSmsTemplate
    intent: Partially update an SMS template
    question: Can I change just one translation of an SMS template without losing the others?
  - id: deleteSmsTemplate
    intent: Delete an SMS template
    question: How do I remove a custom SMS template?
  phrasing_ops: 6
  slug: okta-template-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The ThreatInsight API from Okta — 1 operation(s) for threatinsight.
  name: Okta ThreatInsight API
  phrasing_intents:
  - id: getCurrentConfiguration
    intent: Get ThreatInsight settings
    question: Is ThreatInsight blocking or just logging suspicious IPs?
  - id: updateConfiguration
    intent: Update ThreatInsight settings
    question: How do I make ThreatInsight block suspicious sign-in attempts?
  phrasing_ops: 2
  slug: okta-threatinsight-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The TrustedOrigin API from Okta — 4 operation(s) for trustedorigin.
  name: Okta TrustedOrigin API
  phrasing_intents:
  - id: listOrigins
    intent: List trusted origins
    question: Which origins are trusted for CORS and redirects in my org?
  - id: createOrigin
    intent: Add a trusted origin
    question: How do I allow my web app's domain to make CORS calls?
  - id: getOrigin
    intent: Get a trusted origin
    question: What scopes does one trusted origin allow?
  - id: updateOrigin
    intent: Update a trusted origin
    question: How do I change the URL of an existing trusted origin?
  - id: deleteOrigin
    intent: Delete a trusted origin
    question: How do I stop trusting a domain permanently?
  - id: activateOrigin
    intent: Activate a trusted origin
    question: How do I re-enable a deactivated trusted origin?
  - id: deactivateOrigin
    intent: Deactivate a trusted origin
    question: Can I temporarily stop trusting an origin without deleting it?
  phrasing_ops: 7
  slug: okta-trustedorigin-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The User API from Okta — 36 operation(s) for user.
  name: Okta User API
  phrasing_intents:
  - id: listUsers
    intent: List or search users in the org
    question: How do I list all the users in my Okta org?
  - id: createUser
    intent: Create a new user
    question: How do I add a new person to my directory?
  - id: setLinkedObjectForUser
    intent: Link a user to a primary user
    question: Can I record that one user is another user's manager through a linked-object relationship?
  - id: getUser
    intent: Get a user's details
    question: How do I look up one user's profile and status?
  - id: updateUser
    intent: Replace a user's profile
    question: How do I overwrite a user's whole profile in one call?
  - id: partialUpdateUser
    intent: Partially update a user's profile
    question: Can I change just one field on a user without sending the whole profile?
  - id: deactivateOrDeleteUser
    intent: Delete or deactivate a user
    question: How do I permanently delete a user from Okta?
  - id: listAppLinks
    intent: List a user's assigned app links
    question: Which apps show up on a user's dashboard?
  phrasing_ops: 52
  slug: okta-user-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The UserFactor API from Okta — 7 operation(s) for userfactor.
  name: Okta UserFactor API
  phrasing_intents:
  - id: listFactors
    intent: List a user's enrolled MFA factors
    question: Which MFA factors has a user enrolled?
  - id: enrollFactor
    intent: Enroll a user in an MFA factor
    question: How do I enroll a user in SMS or another MFA factor?
  - id: listSupportedFactors
    intent: List factors a user can enroll
    question: What MFA factors is a user allowed to enroll in?
  - id: listSupportedSecurityQuestions
    intent: List available security questions
    question: Which security questions can a user pick for the question factor?
  - id: getFactor
    intent: Get one of a user's factors
    question: What is the status of one specific factor on a user?
  - id: deleteFactor
    intent: Unenroll one MFA factor
    question: How do I remove a single MFA factor from a user?
  - id: activateFactor
    intent: Activate a pending factor
    question: How do I finish enrolling a factor that is pending activation?
  - id: getFactorTransactionStatus
    intent: Check a push verification's status
    question: Has the user approved the push notification yet?
  phrasing_ops: 9
  slug: okta-userfactor-api
- baseURL: https://your-subdomain.okta.com
  baseurl_source: declared
  description: The UserSchema API from Okta — 2 operation(s) for userschema.
  name: Okta UserSchema API
  phrasing_intents:
  - id: getApplicationUserSchema
    intent: Get an app's user profile schema
    question: Which profile attributes does an app user have?
  - id: updateApplicationUserProfile
    intent: Update an app's user profile schema
    question: How do I add a custom attribute to an app's user profile?
  - id: getUserSchema
    intent: Get the Okta user profile schema
    question: What attributes are in the Okta user profile?
  - id: updateUserProfile
    intent: Update the Okta user profile schema
    question: How do I add a custom attribute to every Okta user profile?
  phrasing_ops: 4
  slug: okta-userschema-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: 'The MyAccount App Authenticators API provides operations to enroll, update, and delete an app authenticator. The API also allows users to view and verify pending notification challenges. The API only '
  name: Okta App Authenticator API
  phrasing_intents:
  - id: createAppAuthenticatorEnrollment
    intent: Enroll a device in an app authenticator
    question: How do I enroll my phone as an app authenticator with push?
  - id: verifyAppAuthenticatorPushNotificationChallenge
    intent: Answer a push notification challenge
    question: How does my authenticator app respond to a push sign-in request?
  - id: updateAppAuthenticatorEnrollment
    intent: Update an app authenticator enrollment
    question: Can I change the push settings or keys on an existing enrollment?
  - id: deleteAppAuthenticatorEnrollment
    intent: Delete an app authenticator enrollment
    question: Can I remove an old phone from my app authenticator enrollments?
  - id: listAppAuthenticatorPendingPushNotificationChallenges
    intent: List pending push challenges
    question: Are there any push sign-in requests waiting for my device?
  phrasing_ops: 5
  slug: okta-appauthenticator-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: <div class="x-lifecycle-container"><x-lifecycle class="lea"></x-lifecycle> <x-lifecycle class="oie"></x-lifecycle></div>The MyAccount Authenticators API provides operations to list all available authe
  name: Okta Authenticators API
  phrasing_intents:
  - id: listAuthenticators
    intent: List my available authenticators
    question: Which authenticators can I use on my Okta account?
  - id: getAuthenticator
    intent: Get one of my authenticators
    question: What are the details of a specific authenticator on my account?
  - id: listEnrollments
    intent: List my enrollments for an authenticator
    question: Which devices or phones have I enrolled for a given authenticator?
  - id: getEnrollment
    intent: Get one of my authenticator enrollments
    question: What are the details of a specific enrolled device?
  - id: updateEnrollment
    intent: Rename an authenticator enrollment
    question: Can I give my enrolled phone or key a nickname?
  phrasing_ops: 5
  slug: okta-authenticators-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: 'The MyAccount Email API provides operations to enroll, update, and delete emails. The API also provides utilities to create, view, and answer verification challenges. ### API versioning A valid API ve'
  name: Okta Email API
  phrasing_intents:
  - id: listEmails
    intent: List my account's email addresses
    question: Which email addresses are on my account?
  - id: createEmail
    intent: Add an email address to my account
    question: How do I add a secondary email address to my own account?
  - id: getEmail
    intent: Get one of my email addresses
    question: What's the status of a specific email on my account?
  - id: deleteEmail
    intent: Delete an email from my account
    question: Can I remove an email address from my account?
  - id: sendEmailChallenge
    intent: Send a verification code to an email
    question: How do I verify a new email address on my account?
  - id: pollChallengeForEmailMagicLink
    intent: Check an email verification challenge
    question: Has the user clicked the magic link in the verification email yet?
  - id: verifyEmailOtp
    intent: Verify an email with its one-time code
    question: How do I confirm an email change with the code I was sent?
  phrasing_ops: 7
  slug: okta-email-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: <div class="x-lifecycle-container"><x-lifecycle class="lea"></x-lifecycle> <x-lifecycle class="oie"></x-lifecycle></div>The MyAccount Profile API provides operations to view the Okta apps list. Okta c
  name: Okta Okta Applications API
  phrasing_intents:
  - id: listOktaApplications
    intent: List my Okta apps
    question: Which Okta apps do I have in my account?
  phrasing_ops: 1
  slug: okta-oktaapplications-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: '<div class="x-lifecycle-container"><x-lifecycle class="lea"></x-lifecycle> <x-lifecycle class="oie"></x-lifecycle></div>The MyAccount Profile API provides operations to view org details. ### API versi'
  name: Okta Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Get my org's details
    question: What organization am I signed in to?
  phrasing_ops: 1
  slug: okta-organization-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: The MyAccount Password API provides operations to enroll, update, and delete passwords. > **Note:** Super admins can enable the IDP MyAccount API password feature. See [Enable self-service features](h
  name: Okta Password API
  phrasing_intents:
  - id: getPassword
    intent: Get my password enrollment
    question: Do I have a password set up on my Okta account?
  - id: createPassword
    intent: Set up a password for my account
    question: How do I add a password if my account doesn't have one yet?
  - id: replacePassword
    intent: Change my existing password
    question: How do I change the password on my own account?
  - id: deletePassword
    intent: Remove my password
    question: How do I remove the password from my account?
  phrasing_ops: 4
  slug: okta-password-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: 'The MyAccount Phone API provides operations to enroll, update, and delete phone numbers. The API also provides utilities to create, view, and answer verification challenges. ### API versioning A valid'
  name: Okta Phone API
  phrasing_intents:
  - id: listPhones
    intent: List my account's phone numbers
    question: Which phone numbers are on my account?
  - id: createPhone
    intent: Add a phone number to my account
    question: How do I add a new phone number to my profile?
  - id: getPhone
    intent: Get one of my phone numbers
    question: What's the status of one phone on my account?
  - id: deletePhone
    intent: Remove a phone number from my account
    question: How do I remove an old phone number from my account?
  - id: sendPhoneChallenge
    intent: Send a verification code to a phone
    question: How do I get a verification code texted or called to my phone?
  - id: verifyPhoneChallenge
    intent: Verify a phone with its code
    question: How do I confirm my phone with the code I received?
  phrasing_ops: 6
  slug: okta-phone-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: 'The MyAccount Profile API provides operations to enroll and update profile fields. The API also allows viewing of all allowed profile fields. ### API versioning A valid API version in the `Accept` hea'
  name: Okta Profile API
  phrasing_intents:
  - id: getProfile
    intent: Get my user profile
    question: What profile details does Okta have for me?
  - id: replaceProfile
    intent: Replace my user profile
    question: How do I update my own name or phone number?
  - id: getProfileSchema
    intent: Get my profile schema
    question: Which profile fields am I allowed to edit?
  phrasing_ops: 3
  slug: okta-profile-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: 'The MyAccount Sessions API provides operations to manage sessions. See [sessions](/openapi/okta-management/management/tag/Session/) for more information. ### API versioning A valid API version in the '
  name: Okta Sessions API
  phrasing_intents:
  - id: deleteSessions
    intent: Sign out of all my sessions
    question: How do I sign myself out everywhere at once?
  phrasing_ops: 1
  slug: okta-sessions-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: The Identity Provider API from Okta — 16 operation(s) for identity provider.
  name: Okta Identity Provider API
  phrasing_intents:
  - id: listIdentityProviders
    intent: List identity providers
    question: Which external identity providers are configured in our org?
  - id: createIdentityProvider
    intent: Add an identity provider
    question: How do I connect an external SAML or social identity provider to Okta?
  - id: listIdentityProviderKeys
    intent: List IdP key store credentials
    question: What X.509 certificates are stored in the shared IdP key store?
  - id: createIdentityProviderKey
    intent: Add an X.509 certificate to the IdP key store
    question: How do I upload a partner IdP's signing certificate?
  - id: getIdentityProviderKey
    intent: Get an IdP key store credential
    question: Can I look up one certificate in the IdP key store by its kid?
  - id: deleteIdentityProviderKey
    intent: Delete an IdP key store credential
    question: Can I delete a certificate from the IdP key store?
  - id: getIdentityProvider
    intent: Get an identity provider
    question: What's the configuration of a specific identity provider?
  - id: updateIdentityProvider
    intent: Update an identity provider
    question: Can I change an IdP's name or account-link policy after creating it?
  phrasing_ops: 25
  slug: okta-identity-provider-api
- baseURL: https://xaa.dev
  baseurl_source: declared
  description: The User Type API from Okta — 2 operation(s) for user type.
  name: Okta User Type API
  phrasing_intents:
  - id: listUserTypes
    intent: List user types
    question: Which user types are defined in my org?
  - id: createUserType
    intent: Create a user type
    question: How do I create a separate user type for contractors?
  - id: getUserType
    intent: Get a user type
    question: What are the details of one user type?
  - id: replaceUserType
    intent: Replace a user type entirely
    question: Can I overwrite a user type's whole definition with PUT?
  - id: updateUserType
    intent: Partially update a user type
    question: How do I change just a user type's display name?
  - id: deleteUserType
    intent: Delete a user type
    question: How do I remove a user type I created?
  phrasing_ops: 6
  slug: okta-user-type-api
arazzos:
- description: Assign an administrator role to a group and verify the assignment.
  name: Okta Assign Admin Role to Group
  slug: okta-assign-admin-role-to-group-workflow
- description: Assign an administrator role to a user and verify the assignment.
  name: Okta Assign Admin Role to User
  slug: okta-assign-admin-role-to-user-workflow
- description: Find a group by name and assign it to an application for bulk access.
  name: Okta Assign Group to Application
  slug: okta-assign-group-to-application-workflow
- description: Create an application in INACTIVE state and then activate it.
  name: Okta Create and Activate Application
  slug: okta-create-and-activate-application-workflow
- description: Add an authenticator to the org and activate it for enrollment.
  name: Okta Create and Activate Authenticator
  slug: okta-create-and-activate-authenticator-workflow
- description: Create a dynamic group rule and activate it so it begins evaluating.
  name: Okta Create and Activate Group Rule
  slug: okta-create-and-activate-group-rule-workflow
- description: Create a session from a session token and extend its lifetime.
  name: Okta Create and Refresh Session
  slug: okta-create-and-refresh-session-workflow
- description: Create an application, assign a user to it, then activate the application.
  name: Okta Create Application, Assign User, and Activate
  slug: okta-create-app-assign-user-and-activate-workflow
- description: Create a new Okta group and add two users to it.
  name: Okta Create Group and Add Members
  slug: okta-create-group-and-add-members-workflow
- description: Create a policy, add a rule to it, and activate the policy.
  name: Okta Create Policy with Rule and Activate
  slug: okta-create-policy-with-rule-workflow
- description: Create a user pre-seeded with groups, then verify their memberships.
  name: Okta Create User with Group Membership
  slug: okta-create-user-with-group-membership-workflow
- description: Deactivate a user and then permanently delete the deprovisioned account.
  name: Okta Deactivate and Delete User
  slug: okta-deactivate-and-delete-user-workflow
- description: Enroll an MFA factor for a user and activate it with a passcode.
  name: Okta Enroll and Activate User Factor
  slug: okta-enroll-and-activate-factor-workflow
- description: Look up a user by login and assign them to an application if found.
  name: Okta Find User and Assign Application
  slug: okta-find-user-and-assign-app-workflow
- description: Look up a user by login and suspend them if an active match exists.
  name: Okta Find User and Suspend
  slug: okta-find-user-and-suspend-workflow
- description: Suspend a user and clear all of their active sessions.
  name: Okta Offboard User and Clear Sessions
  slug: okta-offboard-user-clear-sessions-workflow
- description: Create a user, add them to a group, then assign them to an application.
  name: Okta Onboard User to Group and Application
  slug: okta-onboard-user-to-group-and-app-workflow
- description: Create a user and immediately grant them an administrator role.
  name: Okta Provision Admin User
  slug: okta-provision-admin-user-workflow
- description: Unsuspend a user and verify they are returned to an active state.
  name: Okta Restore Suspended User
  slug: okta-reactivate-suspended-user-workflow
- description: Reset all of a user's MFA factors and enroll a fresh factor.
  name: Okta Reset and Re-enroll User Factor
  slug: okta-reset-and-reenroll-factor-workflow
- description: Deactivate a group rule, update its expression, then reactivate it.
  name: Okta Update Group Rule Expression
  slug: okta-update-group-rule-expression-workflow
artifact_total: 593
asyncapis:
- description: 'AsyncAPI description of Okta''s two outbound event delivery surfaces: 1. **Event Hooks** — Okta POSTs a CloudEvents-style envelope to a customer-owned HTTPS endpoint whenever a subscribed System Log ev'
  name: Okta Event Hooks and Log Streams
  slug: okta-events-asyncapi
collections:
- collection_type: postman
  name: Okta API
  slug: postman-okta-openapi-original
- collection_type: open
  name: Okta Application API
  slug: open-okta-application-api
- collection_type: open
  name: Okta Application Authenticator API
  slug: open-okta-authenticator-api
- collection_type: open
  name: Okta Application AuthorizationServer API
  slug: open-okta-authorizationserver-api
- collection_type: open
  name: Okta Application Brand API
  slug: open-okta-brand-api
- collection_type: open
  name: Okta Application Domain API
  slug: open-okta-domain-api
- collection_type: open
  name: Okta Application EventHook API
  slug: open-okta-eventhook-api
- collection_type: open
  name: Okta Application Feature API
  slug: open-okta-feature-api
- collection_type: open
  name: Okta Application Group API
  slug: open-okta-group-api
- collection_type: open
  name: Okta Application GroupSchema API
  slug: open-okta-groupschema-api
- collection_type: open
  name: Okta Application IdentityProvider API
  slug: open-okta-identityprovider-api
- collection_type: open
  name: Okta Application InlineHook API
  slug: open-okta-inlinehook-api
- collection_type: open
  name: Okta Application LinkedObject API
  slug: open-okta-linkedobject-api
- collection_type: open
  name: Okta Application Log API
  slug: open-okta-log-api
- collection_type: open
  name: Okta Application NetworkZone API
  slug: open-okta-networkzone-api
- collection_type: open
  name: Okta Application Org API
  slug: open-okta-org-api
- collection_type: open
  name: Okta Application Policy API
  slug: open-okta-policy-api
- collection_type: open
  name: Okta Application ProfileMapping API
  slug: open-okta-profilemapping-api
- collection_type: open
  name: Okta Application Session API
  slug: open-okta-session-api
- collection_type: open
  name: Okta Application Subscription API
  slug: open-okta-subscription-api
- collection_type: open
  name: Okta Application Template API
  slug: open-okta-template-api
- collection_type: open
  name: Okta Application ThreatInsight API
  slug: open-okta-threatinsight-api
- collection_type: open
  name: Okta Application TrustedOrigin API
  slug: open-okta-trustedorigin-api
- collection_type: open
  name: Okta Application User API
  slug: open-okta-user-api
- collection_type: open
  name: Okta Application UserFactor API
  slug: open-okta-userfactor-api
- collection_type: open
  name: Okta Application UserSchema API
  slug: open-okta-userschema-api
- collection_type: open
  name: Okta Application UserType API
  slug: open-okta-usertype-api
common:
- group: auth
  href: https://artifacts.apis.io/okta/well-known/okta-bugcrowd-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/okta-bugcrowd-security.txt
- group: build
  href: https://artifacts.apis.io/okta/integrations/okta-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/okta-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/okta/rate-limits/okta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/okta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/okta/finops/okta-finops.yml
  title: ''
  type: FinOps
  url: finops/okta-finops.yml
- group: design
  href: https://artifacts.apis.io/okta/rules/okta-rules.yml
  title: ''
  type: Spectral
  url: rules/okta-rules.yml
- group: design
  href: https://artifacts.apis.io/okta/rules/okta-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/okta-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/okta/rules/okta-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/okta-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/okta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/okta/data-model/okta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/okta-data-model.yml
- group: operate
  href: https://artifacts.apis.io/okta/changelog/okta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/okta-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.okta.com/
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/auth0-okta
- group: design
  href: https://artifacts.apis.io/okta/errors/okta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/okta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/okta/conformance/okta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/okta-conformance.yml
- group: agent
  href: https://artifacts.apis.io/okta/llms/okta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/okta-llms.txt
- group: auth
  href: https://artifacts.apis.io/okta/well-known/okta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/okta-security.txt
- group: agent
  href: https://artifacts.apis.io/okta/well-known/okta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/okta-well-known.yml
- group: other
  href: https://artifacts.apis.io/okta/hosts/okta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okta-hosts.yml
- group: other
  href: https://artifacts.apis.io/okta/vendors/okta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/okta-vendors.yml
- group: build
  href: https://artifacts.apis.io/okta/packages/okta-packages.yml
  title: ''
  type: Packages
  url: packages/okta-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.okta.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.okta.com/company/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.okta.com/identity-101/digital-onboarding-definition-benefits-how-it-works
- group: auth
  href: https://artifacts.apis.io/okta/scopes/okta-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/okta-scopes.yml
- group: other
  href: https://artifacts.apis.io/okta/vendor-facets/okta-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/okta-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/okta/agentic-access/okta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/okta-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/okta/security/okta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/okta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/okta/security/okta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/okta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/okta/security/okta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okta-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/okta/authentication/okta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/okta-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/okta/overview
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-assign-admin-role-to-group-workflow.yml
  title: Okta Assign Admin Role to Group
  type: Arazzo
  url: arazzo/okta-assign-admin-role-to-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-assign-admin-role-to-user-workflow.yml
  title: Okta Assign Admin Role to User
  type: Arazzo
  url: arazzo/okta-assign-admin-role-to-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-assign-group-to-application-workflow.yml
  title: Okta Assign Group to Application
  type: Arazzo
  url: arazzo/okta-assign-group-to-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-create-and-activate-application-workflow.yml
  title: Okta Create and Activate Application
  type: Arazzo
  url: arazzo/okta-create-and-activate-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-create-and-activate-authenticator-workflow.yml
  title: Okta Create and Activate Authenticator
  type: Arazzo
  url: arazzo/okta-create-and-activate-authenticator-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-create-and-activate-group-rule-workflow.yml
  title: Okta Create and Activate Group Rule
  type: Arazzo
  url: arazzo/okta-create-and-activate-group-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-create-and-refresh-session-workflow.yml
  title: Okta Create and Refresh Session
  type: Arazzo
  url: arazzo/okta-create-and-refresh-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-create-app-assign-user-and-activate-workflow.yml
  title: Okta Create Application, Assign User, and Activate
  type: Arazzo
  url: arazzo/okta-create-app-assign-user-and-activate-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-create-group-and-add-members-workflow.yml
  title: Okta Create Group and Add Members
  type: Arazzo
  url: arazzo/okta-create-group-and-add-members-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-create-policy-with-rule-workflow.yml
  title: Okta Create Policy with Rule and Activate
  type: Arazzo
  url: arazzo/okta-create-policy-with-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-create-user-with-group-membership-workflow.yml
  title: Okta Create User with Group Membership
  type: Arazzo
  url: arazzo/okta-create-user-with-group-membership-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-deactivate-and-delete-user-workflow.yml
  title: Okta Deactivate and Delete User
  type: Arazzo
  url: arazzo/okta-deactivate-and-delete-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-enroll-and-activate-factor-workflow.yml
  title: Okta Enroll and Activate User Factor
  type: Arazzo
  url: arazzo/okta-enroll-and-activate-factor-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-find-user-and-assign-app-workflow.yml
  title: Okta Find User and Assign Application
  type: Arazzo
  url: arazzo/okta-find-user-and-assign-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-find-user-and-suspend-workflow.yml
  title: Okta Find User and Suspend
  type: Arazzo
  url: arazzo/okta-find-user-and-suspend-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-offboard-user-clear-sessions-workflow.yml
  title: Okta Offboard User and Clear Sessions
  type: Arazzo
  url: arazzo/okta-offboard-user-clear-sessions-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-onboard-user-to-group-and-app-workflow.yml
  title: Okta Onboard User to Group and Application
  type: Arazzo
  url: arazzo/okta-onboard-user-to-group-and-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-provision-admin-user-workflow.yml
  title: Okta Provision Admin User
  type: Arazzo
  url: arazzo/okta-provision-admin-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-reactivate-suspended-user-workflow.yml
  title: Okta Restore Suspended User
  type: Arazzo
  url: arazzo/okta-reactivate-suspended-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-reset-and-reenroll-factor-workflow.yml
  title: Okta Reset and Re-enroll User Factor
  type: Arazzo
  url: arazzo/okta-reset-and-reenroll-factor-workflow.yml
- group: design
  href: https://artifacts.apis.io/okta/arazzo/okta-update-group-rule-expression-workflow.yml
  title: Okta Update Group Rule Expression
  type: Arazzo
  url: arazzo/okta-update-group-rule-expression-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/okta-inc-
- group: company
  title: ''
  type: Website
  url: https://www.okta.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.okta.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.okta.com/docs/reference/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.okta.com/docs/reference/api/authn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/okta
- group: operate
  title: ''
  type: StatusPage
  url: https://status.okta.com/
- group: operate
  title: ''
  type: Support
  url: https://support.okta.com/
- group: other
  title: ''
  type: Concepts
  url: https://developer.okta.com/docs/concepts/
- group: docs
  title: ''
  type: Guides
  url: https://developer.okta.com/docs/guides/
- group: build
  title: ''
  type: SDKs
  url: https://developer.okta.com/code/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.okta.com/docs/release-notes/
- group: start
  title: ''
  type: Login
  url: https://developer.okta.com/login/
- group: start
  title: ''
  type: Signup
  url: https://developer.okta.com/signup/
- group: company
  title: ''
  type: Blog
  url: https://developer.okta.com/blog/
- group: commercial
  title: ''
  type: Plans
  url: https://www.okta.com/pricing/
- group: operate
  title: ''
  type: Forums
  url: https://devforum.okta.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.okta.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.okta.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://www.okta.com/integrations/
- group: build
  title: ''
  type: OpenIntegrationNetwork
  url: https://www.okta.com/integrations/
- group: agent
  title: Okta MCP Server
  type: MCPServer
  url: https://github.com/okta/okta-mcp-server
- group: build
  title: Okta CLI
  type: CLI
  url: https://github.com/okta/okta-cli
- group: build
  title: Okta CLI Client (Go)
  type: CLI
  url: https://github.com/okta/okta-cli-client
- group: other
  title: Terraform Provider for Okta
  type: Terraform
  url: https://github.com/okta/terraform-provider-okta
- group: other
  title: Terraform Provider for Okta PAM
  type: Terraform
  url: https://github.com/okta/terraform-provider-oktapam
- group: docs
  title: Okta Management OpenAPI Spec
  type: OpenAPISource
  url: https://github.com/okta/okta-management-openapi-spec
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/okta/okta-sdk-java
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/okta/okta-sdk-dotnet
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/okta/okta-sdk-golang
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/okta/okta-sdk-python
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/okta/okta-sdk-nodejs
- group: build
  title: JavaScript Auth SDK
  type: SDKs
  url: https://github.com/okta/okta-auth-js
- group: build
  title: React SDK
  type: SDKs
  url: https://github.com/okta/okta-react
- group: build
  title: Angular SDK
  type: SDKs
  url: https://github.com/okta/okta-angular
- group: build
  title: Vue SDK
  type: SDKs
  url: https://github.com/okta/okta-vue
- group: build
  title: React Native SDK
  type: SDKs
  url: https://github.com/okta/okta-react-native
- group: build
  title: Swift Mobile SDK
  type: SDKs
  url: https://github.com/okta/okta-mobile-swift
- group: build
  title: Kotlin Mobile SDK
  type: SDKs
  url: https://github.com/okta/okta-mobile-kotlin
- group: build
  title: Spring Boot Starter
  type: SDKs
  url: https://github.com/okta/okta-spring-boot
- group: build
  title: Okta Sign-In Widget
  type: SDKs
  url: https://github.com/okta/okta-signin-widget
- group: build
  title: OIDC Middleware (Node)
  type: SDKs
  url: https://github.com/okta/okta-oidc-middleware
- group: build
  title: JWT Verifier (Java)
  type: SDKs
  url: https://github.com/okta/okta-jwt-verifier-java
- group: build
  title: JWT Verifier (Python)
  type: SDKs
  url: https://github.com/okta/okta-jwt-verifier-python
- group: other
  title: Odyssey Design System
  type: DesignSystem
  url: https://github.com/okta/odyssey
- group: build
  title: Workflows Templates
  type: Examples
  url: https://github.com/okta/workflows-templates
- group: build
  title: Customer Detections
  type: Examples
  url: https://github.com/okta/customer-detections
- group: start
  title: Cross-App Access Sandbox
  type: Sandbox
  url: https://xaa.dev/
- group: other
  href: https://artifacts.apis.io/okta/capabilities/okta-capability-edges.yml
  title: Okta Business Capability Map
  type: CapabilityMap
  url: capabilities/okta-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/okta/terms/okta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/okta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/okta/privacy/okta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/okta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/okta/eligibility/okta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/okta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/okta/data-license/okta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/okta-data-license.yml
created: '2023-11-20'
description: Okta is the workforce identity incumbent — its Identity Cloud platform (also called the Okta Workforce Identity Platform) covers Single Sign-On, Adaptive MFA, Universal Directory, Lifecycle Management, Identity Governance, Privileged Access, Device Access, Identity Threat Protection, Identity Security Posture Management, Access Gateway, and API Access Management. Customer identity is handled by Auth0, which Okta acquired in 2021 and now operates as its consumer-facing identity arm. The platform now extends to securing AI agents via Okta for AI Agents and the Cross-App Access (XAA) protocol — an emerging OAuth profile based on the IETF ID-JAG draft for agent-to-app authorization. The Okta Management API is the primary developer surface, with an official MCP server (okta-mcp-server) exposing administrative operations to LLM agents under human-in-the-loop confirmation.
examples:
- key_count: 12
  name: Okta Application Oidc Example
  slug: okta-application-oidc-example
- key_count: 3
  name: Okta Cross App Access Grant Example
  slug: okta-cross-app-access-grant-example
- key_count: 8
  name: Okta Group Example
  slug: okta-group-example
- key_count: 12
  name: Okta User Active Example
  slug: okta-user-active-example
features:
- 'Workforce Identity Starter at $6/user/mo: SSO + MFA + Universal Directory + 5 Workflows ($1,500/yr minimum)'
- 'Core Essentials at $14/user/mo: Adaptive MFA, Privileged Access, Lifecycle Mgmt, Access Governance'
- 'Essentials at $17/user/mo: All Core Essentials + 50 Workflows'
- 'Professional: Device Access, ISPM, Identity Threat Protection, Sandbox, Unlimited Workflows (custom pricing)'
- 'Enterprise: API Access Management, Access Gateway, M2M Tokens (custom pricing)'
- 'Customer Identity (Auth0) Enterprise Base: $3K/mo base + B2C / B2B suites'
- Default rate limits 600 req/min on most endpoints
- OAuth /token at 1,000 req/min
- System Log endpoint capped at 120 req/min
- 'Protocols: OIDC, SAML, WS-Fed, SCIM'
- Universal Directory with custom attributes
- Workflows for no-code automation (5 / 50 / unlimited by SKU)
- Adaptive MFA with risk-based policies
- Identity Threat Protection (Professional+)
- Identity Security Posture Management (Professional+)
- API Access Management (Enterprise) — OAuth as a Service
- 'Okta for AI Agents: agent discovery, registration, ownership, least-privilege, revocation'
- 'Cross-App Access (XAA): OAuth ID-JAG draft for agent-to-app authorization'
- 'Okta MCP Server: Python, LLM-facing admin CRUD with confirmation gates'
finops:
- has_sources: true
  method: derived
  name: Okta Finops
  primary_unit: user
  service_category: ''
  slug: okta-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/okta.png
json_schemas:
- name: AccessPolicy
  property_count: 0
  slug: okta-accesspolicy
- name: AccessPolicyConstraint
  property_count: 3
  slug: okta-accesspolicyconstraint
- name: AccessPolicyConstraints
  property_count: 2
  slug: okta-accesspolicyconstraints
- name: AccessPolicyRule
  property_count: 3
  slug: okta-accesspolicyrule
- name: AccessPolicyRuleActions
  property_count: 1
  slug: okta-accesspolicyruleactions
- name: AccessPolicyRuleApplicationSignOn
  property_count: 2
  slug: okta-accesspolicyruleapplicationsignon
- name: AccessPolicyRuleConditions
  property_count: 3
  slug: okta-accesspolicyruleconditions
- name: AccessPolicyRuleCustomCondition
  property_count: 1
  slug: okta-accesspolicyrulecustomcondition
- name: AcsEndpoint
  property_count: 2
  slug: okta-acsendpoint
- name: ActivateFactorRequest
  property_count: 5
  slug: okta-activatefactorrequest
- name: AllowedForEnum
  property_count: 0
  slug: okta-allowedforenum
- name: AppAndInstanceConditionEvaluatorAppOrInstance
  property_count: 3
  slug: okta-appandinstanceconditionevaluatorapporinstance
- name: AppAndInstancePolicyRuleCondition
  property_count: 2
  slug: okta-appandinstancepolicyrulecondition
- name: AppInstancePolicyRuleCondition
  property_count: 2
  slug: okta-appinstancepolicyrulecondition
- name: Okta Application
  property_count: 13
  slug: okta-application
- name: ApplicationAccessibility
  property_count: 3
  slug: okta-applicationaccessibility
- name: ApplicationCredentials
  property_count: 2
  slug: okta-applicationcredentials
- name: ApplicationCredentialsOAuthClient
  property_count: 5
  slug: okta-applicationcredentialsoauthclient
- name: ApplicationCredentialsScheme
  property_count: 0
  slug: okta-applicationcredentialsscheme
- name: ApplicationCredentialsSigning
  property_count: 5
  slug: okta-applicationcredentialssigning
- name: ApplicationCredentialsSigningUse
  property_count: 0
  slug: okta-applicationcredentialssigninguse
- name: ApplicationCredentialsUsernameTemplate
  property_count: 4
  slug: okta-applicationcredentialsusernametemplate
- name: ApplicationFeature
  property_count: 5
  slug: okta-applicationfeature
- name: ApplicationGroupAssignment
  property_count: 6
  slug: okta-applicationgroupassignment
- name: ApplicationLicensing
  property_count: 1
  slug: okta-applicationlicensing
- name: ApplicationSettings
  property_count: 5
  slug: okta-applicationsettings
- name: ApplicationSettingsApplication
  property_count: 7
  slug: okta-applicationsettingsapplication
- name: ApplicationSettingsNotes
  property_count: 2
  slug: okta-applicationsettingsnotes
- name: ApplicationSettingsNotifications
  property_count: 1
  slug: okta-applicationsettingsnotifications
- name: ApplicationSettingsNotificationsVpn
  property_count: 3
  slug: okta-applicationsettingsnotificationsvpn
- name: ApplicationSettingsNotificationsVpnNetwork
  property_count: 3
  slug: okta-applicationsettingsnotificationsvpnnetwork
- name: ApplicationSignOnMode
  property_count: 0
  slug: okta-applicationsignonmode
- name: ApplicationVisibility
  property_count: 4
  slug: okta-applicationvisibility
- name: ApplicationVisibilityHide
  property_count: 2
  slug: okta-applicationvisibilityhide
- name: AppLink
  property_count: 10
  slug: okta-applink
- name: AppUser
  property_count: 14
  slug: okta-appuser
- name: AppUserCredentials
  property_count: 2
  slug: okta-appusercredentials
- name: AppUserPasswordCredential
  property_count: 1
  slug: okta-appuserpasswordcredential
- name: AssignRoleRequest
  property_count: 1
  slug: okta-assignrolerequest
- name: AuthenticationProvider
  property_count: 2
  slug: okta-authenticationprovider
- name: AuthenticationProviderType
  property_count: 0
  slug: okta-authenticationprovidertype
- name: Authenticator
  property_count: 10
  slug: okta-authenticator
- name: AuthenticatorProvider
  property_count: 2
  slug: okta-authenticatorprovider
- name: AuthenticatorProviderConfiguration
  property_count: 8
  slug: okta-authenticatorproviderconfiguration
- name: AuthenticatorProviderConfigurationUserNamePlate
  property_count: 1
  slug: okta-authenticatorproviderconfigurationusernameplate
- name: AuthenticatorSettings
  property_count: 6
  slug: okta-authenticatorsettings
- name: AuthenticatorStatus
  property_count: 0
  slug: okta-authenticatorstatus
- name: AuthenticatorType
  property_count: 0
  slug: okta-authenticatortype
- name: AuthorizationServer
  property_count: 12
  slug: okta-authorizationserver
- name: AuthorizationServerCredentials
  property_count: 1
  slug: okta-authorizationservercredentials
- name: AuthorizationServerCredentialsRotationMode
  property_count: 0
  slug: okta-authorizationservercredentialsrotationmode
- name: AuthorizationServerCredentialsSigningConfig
  property_count: 5
  slug: okta-authorizationservercredentialssigningconfig
- name: AuthorizationServerCredentialsUse
  property_count: 0
  slug: okta-authorizationservercredentialsuse
- name: AuthorizationServerPolicy
  property_count: 12
  slug: okta-authorizationserverpolicy
- name: AuthorizationServerPolicyRule
  property_count: 10
  slug: okta-authorizationserverpolicyrule
- name: AuthorizationServerPolicyRuleActions
  property_count: 1
  slug: okta-authorizationserverpolicyruleactions
- name: AuthorizationServerPolicyRuleConditions
  property_count: 4
  slug: okta-authorizationserverpolicyruleconditions
- name: AutoLoginApplication
  property_count: 2
  slug: okta-autologinapplication
- name: AutoLoginApplicationSettings
  property_count: 1
  slug: okta-autologinapplicationsettings
- name: AutoLoginApplicationSettingsSignOn
  property_count: 2
  slug: okta-autologinapplicationsettingssignon
- name: BasicApplicationSettings
  property_count: 1
  slug: okta-basicapplicationsettings
- name: BasicApplicationSettingsApplication
  property_count: 2
  slug: okta-basicapplicationsettingsapplication
- name: BasicAuthApplication
  property_count: 3
  slug: okta-basicauthapplication
- name: BeforeScheduledActionPolicyRuleCondition
  property_count: 2
  slug: okta-beforescheduledactionpolicyrulecondition
- name: BookmarkApplication
  property_count: 2
  slug: okta-bookmarkapplication
- name: BookmarkApplicationSettings
  property_count: 1
  slug: okta-bookmarkapplicationsettings
- name: BookmarkApplicationSettingsApplication
  property_count: 2
  slug: okta-bookmarkapplicationsettingsapplication
- name: Brand
  property_count: 5
  slug: okta-brand
- name: BrowserPluginApplication
  property_count: 1
  slug: okta-browserpluginapplication
- name: CallUserFactor
  property_count: 1
  slug: okta-calluserfactor
- name: CallUserFactorProfile
  property_count: 2
  slug: okta-calluserfactorprofile
- name: CapabilitiesCreateObject
  property_count: 1
  slug: okta-capabilitiescreateobject
- name: CapabilitiesObject
  property_count: 2
  slug: okta-capabilitiesobject
- name: CapabilitiesUpdateObject
  property_count: 3
  slug: okta-capabilitiesupdateobject
- name: CatalogApplication
  property_count: 12
  slug: okta-catalogapplication
- name: CatalogApplicationStatus
  property_count: 0
  slug: okta-catalogapplicationstatus
- name: ChangeEnum
  property_count: 0
  slug: okta-changeenum
- name: ChangePasswordRequest
  property_count: 2
  slug: okta-changepasswordrequest
- name: ChannelBinding
  property_count: 2
  slug: okta-channelbinding
- name: ClientPolicyCondition
  property_count: 1
  slug: okta-clientpolicycondition
- name: ClientSecret
  property_count: 7
  slug: okta-clientsecret
- name: ClientSecretMetadata
  property_count: 1
  slug: okta-clientsecretmetadata
- name: Compliance
  property_count: 1
  slug: okta-compliance
- name: ContextPolicyRuleCondition
  property_count: 1
  slug: okta-contextpolicyrulecondition
- name: CreateSessionRequest
  property_count: 1
  slug: okta-createsessionrequest
- name: CreateUserRequest
  property_count: 4
  slug: okta-createuserrequest
- name: Csr
  property_count: 4
  slug: okta-csr
- name: CsrMetadata
  property_count: 2
  slug: okta-csrmetadata
- name: CsrMetadataSubject
  property_count: 6
  slug: okta-csrmetadatasubject
- name: CsrMetadataSubjectAltNames
  property_count: 1
  slug: okta-csrmetadatasubjectaltnames
- name: CustomHotpUserFactor
  property_count: 2
  slug: okta-customhotpuserfactor
- name: CustomHotpUserFactorProfile
  property_count: 1
  slug: okta-customhotpuserfactorprofile
- name: DeviceAccessPolicyRuleCondition
  property_count: 2
  slug: okta-deviceaccesspolicyrulecondition
- name: DevicePolicyRuleCondition
  property_count: 4
  slug: okta-devicepolicyrulecondition
- name: DevicePolicyRuleConditionPlatform
  property_count: 2
  slug: okta-devicepolicyruleconditionplatform
- name: DNSRecord
  property_count: 4
  slug: okta-dnsrecord
- name: DNSRecordType
  property_count: 0
  slug: okta-dnsrecordtype
- name: Domain
  property_count: 6
  slug: okta-domain
- name: DomainCertificate
  property_count: 4
  slug: okta-domaincertificate
- name: DomainCertificateMetadata
  property_count: 3
  slug: okta-domaincertificatemetadata
- name: DomainCertificateSourceType
  property_count: 0
  slug: okta-domaincertificatesourcetype
- name: DomainCertificateType
  property_count: 0
  slug: okta-domaincertificatetype
- name: DomainListResponse
  property_count: 1
  slug: okta-domainlistresponse
- name: DomainValidationStatus
  property_count: 0
  slug: okta-domainvalidationstatus
- name: Duration
  property_count: 2
  slug: okta-duration
- name: EmailTemplate
  property_count: 2
  slug: okta-emailtemplate
- name: EmailTemplateContent
  property_count: 5
  slug: okta-emailtemplatecontent
- name: EmailTemplateCustomization
  property_count: 8
  slug: okta-emailtemplatecustomization
- name: EmailTemplateCustomizationRequest
  property_count: 4
  slug: okta-emailtemplatecustomizationrequest
- name: EmailTemplateTestRequest
  property_count: 1
  slug: okta-emailtemplatetestrequest
- name: EmailTemplateTouchPointVariant
  property_count: 0
  slug: okta-emailtemplatetouchpointvariant
- name: EmailUserFactor
  property_count: 1
  slug: okta-emailuserfactor
- name: EmailUserFactorProfile
  property_count: 1
  slug: okta-emailuserfactorprofile
- name: EnabledStatus
  property_count: 0
  slug: okta-enabledstatus
- name: EndUserDashboardTouchPointVariant
  property_count: 0
  slug: okta-enduserdashboardtouchpointvariant
- name: ErrorPageTouchPointVariant
  property_count: 0
  slug: okta-errorpagetouchpointvariant
- name: EventHook
  property_count: 10
  slug: okta-eventhook
- name: EventHookChannel
  property_count: 3
  slug: okta-eventhookchannel
- name: EventHookChannelConfig
  property_count: 3
  slug: okta-eventhookchannelconfig
- name: EventHookChannelConfigAuthScheme
  property_count: 3
  slug: okta-eventhookchannelconfigauthscheme
- name: EventHookChannelConfigAuthSchemeType
  property_count: 0
  slug: okta-eventhookchannelconfigauthschemetype
- name: EventHookChannelConfigHeader
  property_count: 2
  slug: okta-eventhookchannelconfigheader
- name: EventSubscriptions
  property_count: 2
  slug: okta-eventsubscriptions
- name: FactorProvider
  property_count: 0
  slug: okta-factorprovider
- name: FactorResultType
  property_count: 0
  slug: okta-factorresulttype
- name: FactorStatus
  property_count: 0
  slug: okta-factorstatus
- name: FactorType
  property_count: 0
  slug: okta-factortype
- name: Feature
  property_count: 7
  slug: okta-feature
- name: FeatureStage
  property_count: 2
  slug: okta-featurestage
- name: FeatureStageState
  property_count: 0
  slug: okta-featurestagestate
- name: FeatureStageValue
  property_count: 0
  slug: okta-featurestagevalue
- name: FeatureType
  property_count: 0
  slug: okta-featuretype
- name: FipsEnum
  property_count: 0
  slug: okta-fipsenum
- name: ForgotPasswordResponse
  property_count: 1
  slug: okta-forgotpasswordresponse
- name: GrantTypePolicyRuleCondition
  property_count: 1
  slug: okta-granttypepolicyrulecondition
- name: Okta Group
  property_count: 8
  slug: okta-group
- name: GroupCondition
  property_count: 2
  slug: okta-groupcondition
- name: GroupPolicyRuleCondition
  property_count: 2
  slug: okta-grouppolicyrulecondition
- name: GroupProfile
  property_count: 2
  slug: okta-groupprofile
- name: GroupRule
  property_count: 8
  slug: okta-grouprule
- name: GroupRuleAction
  property_count: 1
  slug: okta-groupruleaction
- name: GroupRuleConditions
  property_count: 2
  slug: okta-groupruleconditions
- name: GroupRuleExpression
  property_count: 2
  slug: okta-groupruleexpression
- name: GroupRuleGroupAssignment
  property_count: 1
  slug: okta-grouprulegroupassignment
- name: GroupRuleGroupCondition
  property_count: 2
  slug: okta-grouprulegroupcondition
- name: GroupRulePeopleCondition
  property_count: 2
  slug: okta-grouprulepeoplecondition
- name: GroupRuleStatus
  property_count: 0
  slug: okta-grouprulestatus
- name: GroupRuleUserCondition
  property_count: 2
  slug: okta-groupruleusercondition
- name: GroupSchema
  property_count: 11
  slug: okta-groupschema
- name: GroupSchemaAttribute
  property_count: 17
  slug: okta-groupschemaattribute
- name: GroupSchemaBase
  property_count: 4
  slug: okta-groupschemabase
- name: GroupSchemaBaseProperties
  property_count: 2
  slug: okta-groupschemabaseproperties
- name: GroupSchemaCustom
  property_count: 4
  slug: okta-groupschemacustom
- name: GroupSchemaDefinitions
  property_count: 2
  slug: okta-groupschemadefinitions
- name: GroupType
  property_count: 0
  slug: okta-grouptype
- name: HardwareUserFactor
  property_count: 1
  slug: okta-hardwareuserfactor
- name: HardwareUserFactorProfile
  property_count: 1
  slug: okta-hardwareuserfactorprofile
- name: IdentityProvider
  property_count: 10
  slug: okta-identityprovider
- name: IdentityProviderApplicationUser
  property_count: 7
  slug: okta-identityproviderapplicationuser
- name: IdentityProviderCredentials
  property_count: 3
  slug: okta-identityprovidercredentials
- name: IdentityProviderCredentialsClient
  property_count: 2
  slug: okta-identityprovidercredentialsclient
- name: IdentityProviderCredentialsSigning
  property_count: 3
  slug: okta-identityprovidercredentialssigning
- name: IdentityProviderCredentialsTrust
  property_count: 5
  slug: okta-identityprovidercredentialstrust
- name: IdentityProviderPolicy
  property_count: 4
  slug: okta-identityproviderpolicy
- name: IdentityProviderPolicyRuleCondition
  property_count: 2
  slug: okta-identityproviderpolicyrulecondition
- name: IdpPolicyRuleAction
  property_count: 1
  slug: okta-idppolicyruleaction
- name: IdpPolicyRuleActionProvider
  property_count: 2
  slug: okta-idppolicyruleactionprovider
- name: IframeEmbedScopeAllowedApps
  property_count: 0
  slug: okta-iframeembedscopeallowedapps
- name: ImageUploadResponse
  property_count: 1
  slug: okta-imageuploadresponse
- name: InactivityPolicyRuleCondition
  property_count: 2
  slug: okta-inactivitypolicyrulecondition
- name: InlineHook
  property_count: 9
  slug: okta-inlinehook
- name: InlineHookChannel
  property_count: 3
  slug: okta-inlinehookchannel
- name: InlineHookChannelConfig
  property_count: 4
  slug: okta-inlinehookchannelconfig
- name: InlineHookChannelConfigAuthScheme
  property_count: 3
  slug: okta-inlinehookchannelconfigauthscheme
- name: InlineHookChannelConfigHeaders
  property_count: 2
  slug: okta-inlinehookchannelconfigheaders
- name: InlineHookPayload
  property_count: 0
  slug: okta-inlinehookpayload
- name: InlineHookResponse
  property_count: 1
  slug: okta-inlinehookresponse
- name: InlineHookResponseCommands
  property_count: 2
  slug: okta-inlinehookresponsecommands
- name: InlineHookResponseCommandValue
  property_count: 3
  slug: okta-inlinehookresponsecommandvalue
- name: InlineHookStatus
  property_count: 0
  slug: okta-inlinehookstatus
- name: InlineHookType
  property_count: 0
  slug: okta-inlinehooktype
- name: IonField
  property_count: 9
  slug: okta-ionfield
- name: IonForm
  property_count: 9
  slug: okta-ionform
- name: JsonWebKey
  property_count: 16
  slug: okta-jsonwebkey
- name: JwkUse
  property_count: 1
  slug: okta-jwkuse
- name: KnowledgeConstraint
  property_count: 0
  slug: okta-knowledgeconstraint
- name: LifecycleCreateSettingObject
  property_count: 1
  slug: okta-lifecyclecreatesettingobject
- name: LifecycleDeactivateSettingObject
  property_count: 1
  slug: okta-lifecycledeactivatesettingobject
- name: LifecycleExpirationPolicyRuleCondition
  property_count: 3
  slug: okta-lifecycleexpirationpolicyrulecondition
- name: LinkedObject
  property_count: 3
  slug: okta-linkedobject
- name: LinkedObjectDetails
  property_count: 4
  slug: okta-linkedobjectdetails
- name: LinkedObjectDetailsType
  property_count: 0
  slug: okta-linkedobjectdetailstype
- name: LogActor
  property_count: 5
  slug: okta-logactor
- name: LogAuthenticationContext
  property_count: 7
  slug: okta-logauthenticationcontext
- name: LogAuthenticationProvider
  property_count: 0
  slug: okta-logauthenticationprovider
- name: LogClient
  property_count: 6
  slug: okta-logclient
- name: LogCredentialProvider
  property_count: 0
  slug: okta-logcredentialprovider
- name: LogCredentialType
  property_count: 0
  slug: okta-logcredentialtype
- name: LogDebugContext
  property_count: 1
  slug: okta-logdebugcontext
- name: LogEvent
  property_count: 16
  slug: okta-logevent
- name: LogGeographicalContext
  property_count: 5
  slug: okta-loggeographicalcontext
- name: LogGeolocation
  property_count: 2
  slug: okta-loggeolocation
- name: LogIpAddress
  property_count: 4
  slug: okta-logipaddress
- name: LogIssuer
  property_count: 2
  slug: okta-logissuer
- name: LogOutcome
  property_count: 2
  slug: okta-logoutcome
- name: LogRequest
  property_count: 1
  slug: okta-logrequest
- name: LogSecurityContext
  property_count: 5
  slug: okta-logsecuritycontext
- name: LogSeverity
  property_count: 0
  slug: okta-logseverity
- name: LogTarget
  property_count: 5
  slug: okta-logtarget
- name: LogTransaction
  property_count: 3
  slug: okta-logtransaction
- name: LogUserAgent
  property_count: 3
  slug: okta-loguseragent
- name: MDMEnrollmentPolicyRuleCondition
  property_count: 2
  slug: okta-mdmenrollmentpolicyrulecondition
- name: MultifactorEnrollmentPolicy
  property_count: 2
  slug: okta-multifactorenrollmentpolicy
- name: MultifactorEnrollmentPolicyAuthenticatorSettings
  property_count: 3
  slug: okta-multifactorenrollmentpolicyauthenticatorsettings
- name: MultifactorEnrollmentPolicyAuthenticatorStatus
  property_count: 0
  slug: okta-multifactorenrollmentpolicyauthenticatorstatus
- name: MultifactorEnrollmentPolicyAuthenticatorType
  property_count: 0
  slug: okta-multifactorenrollmentpolicyauthenticatortype
- name: MultifactorEnrollmentPolicySettings
  property_count: 2
  slug: okta-multifactorenrollmentpolicysettings
- name: MultifactorEnrollmentPolicySettingsType
  property_count: 0
  slug: okta-multifactorenrollmentpolicysettingstype
- name: NetworkZone
  property_count: 14
  slug: okta-networkzone
- name: NetworkZoneAddress
  property_count: 2
  slug: okta-networkzoneaddress
- name: NetworkZoneAddressType
  property_count: 0
  slug: okta-networkzoneaddresstype
- name: NetworkZoneLocation
  property_count: 2
  slug: okta-networkzonelocation
- name: NetworkZoneStatus
  property_count: 0
  slug: okta-networkzonestatus
- name: NetworkZoneType
  property_count: 0
  slug: okta-networkzonetype
- name: NetworkZoneUsage
  property_count: 0
  slug: okta-networkzoneusage
- name: NotificationType
  property_count: 0
  slug: okta-notificationtype
- name: OAuth2Actor
  property_count: 2
  slug: okta-oauth2actor
- name: OAuth2Claim
  property_count: 11
  slug: okta-oauth2claim
- name: OAuth2ClaimConditions
  property_count: 1
  slug: okta-oauth2claimconditions
- name: OAuth2Client
  property_count: 5
  slug: okta-oauth2client
- name: OAuth2RefreshToken
  property_count: 12
  slug: okta-oauth2refreshtoken
- name: OAuth2Scope
  property_count: 8
  slug: okta-oauth2scope
- name: OAuth2ScopeConsentGrant
  property_count: 12
  slug: okta-oauth2scopeconsentgrant
- name: OAuth2ScopeConsentGrantSource
  property_count: 0
  slug: okta-oauth2scopeconsentgrantsource
- name: OAuth2ScopeConsentGrantStatus
  property_count: 0
  slug: okta-oauth2scopeconsentgrantstatus
- name: OAuth2ScopesMediationPolicyRuleCondition
  property_count: 1
  slug: okta-oauth2scopesmediationpolicyrulecondition
- name: OAuth2Token
  property_count: 11
  slug: okta-oauth2token
- name: OAuthApplicationCredentials
  property_count: 1
  slug: okta-oauthapplicationcredentials
- name: OAuthAuthorizationPolicy
  property_count: 0
  slug: okta-oauthauthorizationpolicy
- name: OAuthEndpointAuthenticationMethod
  property_count: 0
  slug: okta-oauthendpointauthenticationmethod
- name: OAuthGrantType
  property_count: 0
  slug: okta-oauthgranttype
- name: OAuthResponseType
  property_count: 0
  slug: okta-oauthresponsetype
- name: OktaSignOnPolicy
  property_count: 1
  slug: okta-oktasignonpolicy
- name: OktaSignOnPolicyConditions
  property_count: 1
  slug: okta-oktasignonpolicyconditions
- name: OktaSignOnPolicyRule
  property_count: 3
  slug: okta-oktasignonpolicyrule
- name: OktaSignOnPolicyRuleActions
  property_count: 1
  slug: okta-oktasignonpolicyruleactions
- name: OktaSignOnPolicyRuleConditions
  property_count: 3
  slug: okta-oktasignonpolicyruleconditions
- name: OktaSignOnPolicyRuleSignonActions
  property_count: 6
  slug: okta-oktasignonpolicyrulesignonactions
- name: OktaSignOnPolicyRuleSignonSessionActions
  property_count: 3
  slug: okta-oktasignonpolicyrulesignonsessionactions
- name: OpenIdConnectApplication
  property_count: 3
  slug: okta-openidconnectapplication
- name: OpenIdConnectApplicationConsentMethod
  property_count: 0
  slug: okta-openidconnectapplicationconsentmethod
- name: OpenIdConnectApplicationIdpInitiatedLogin
  property_count: 2
  slug: okta-openidconnectapplicationidpinitiatedlogin
- name: OpenIdConnectApplicationIssuerMode
  property_count: 0
  slug: okta-openidconnectapplicationissuermode
- name: OpenIdConnectApplicationSettings
  property_count: 1
  slug: okta-openidconnectapplicationsettings
- name: OpenIdConnectApplicationSettingsClient
  property_count: 16
  slug: okta-openidconnectapplicationsettingsclient
- name: OpenIdConnectApplicationSettingsClientKeys
  property_count: 1
  slug: okta-openidconnectapplicationsettingsclientkeys
- name: OpenIdConnectApplicationSettingsRefreshToken
  property_count: 2
  slug: okta-openidconnectapplicationsettingsrefreshtoken
- name: OpenIdConnectApplicationType
  property_count: 0
  slug: okta-openidconnectapplicationtype
- name: OpenIdConnectRefreshTokenRotationType
  property_count: 0
  slug: okta-openidconnectrefreshtokenrotationtype
- name: Org2OrgApplication
  property_count: 2
  slug: okta-org2orgapplication
- name: Org2OrgApplicationSettings
  property_count: 1
  slug: okta-org2orgapplicationsettings
- name: Org2OrgApplicationSettingsApp
  property_count: 3
  slug: okta-org2orgapplicationsettingsapp
- name: OrgContactType
  property_count: 0
  slug: okta-orgcontacttype
- name: OrgContactTypeObj
  property_count: 2
  slug: okta-orgcontacttypeobj
- name: OrgContactUser
  property_count: 2
  slug: okta-orgcontactuser
- name: OrgOktaCommunicationSetting
  property_count: 2
  slug: okta-orgoktacommunicationsetting
- name: OrgOktaSupportSetting
  property_count: 0
  slug: okta-orgoktasupportsetting
- name: OrgOktaSupportSettingsObj
  property_count: 3
  slug: okta-orgoktasupportsettingsobj
- name: OrgPreferences
  property_count: 2
  slug: okta-orgpreferences
- name: OrgSetting
  property_count: 18
  slug: okta-orgsetting
- name: PasswordCredential
  property_count: 3
  slug: okta-passwordcredential
- name: PasswordCredentialHash
  property_count: 5
  slug: okta-passwordcredentialhash
- name: PasswordCredentialHashAlgorithm
  property_count: 0
  slug: okta-passwordcredentialhashalgorithm
- name: PasswordCredentialHook
  property_count: 1
  slug: okta-passwordcredentialhook
- name: PasswordDictionary
  property_count: 1
  slug: okta-passworddictionary
- name: PasswordDictionaryCommon
  property_count: 1
  slug: okta-passworddictionarycommon
- name: PasswordExpirationPolicyRuleCondition
  property_count: 2
  slug: okta-passwordexpirationpolicyrulecondition
- name: PasswordPolicy
  property_count: 2
  slug: okta-passwordpolicy
- name: PasswordPolicyAuthenticationProviderCondition
  property_count: 2
  slug: okta-passwordpolicyauthenticationprovidercondition
- name: PasswordPolicyConditions
  property_count: 2
  slug: okta-passwordpolicyconditions
- name: PasswordPolicyDelegationSettings
  property_count: 1
  slug: okta-passwordpolicydelegationsettings
- name: PasswordPolicyDelegationSettingsOptions
  property_count: 1
  slug: okta-passwordpolicydelegationsettingsoptions
- name: PasswordPolicyPasswordSettings
  property_count: 3
  slug: okta-passwordpolicypasswordsettings
- name: PasswordPolicyPasswordSettingsAge
  property_count: 4
  slug: okta-passwordpolicypasswordsettingsage
- name: PasswordPolicyPasswordSettingsComplexity
  property_count: 8
  slug: okta-passwordpolicypasswordsettingscomplexity
- name: PasswordPolicyPasswordSettingsLockout
  property_count: 4
  slug: okta-passwordpolicypasswordsettingslockout
- name: PasswordPolicyRecoveryEmail
  property_count: 2
  slug: okta-passwordpolicyrecoveryemail
- name: PasswordPolicyRecoveryEmailProperties
  property_count: 1
  slug: okta-passwordpolicyrecoveryemailproperties
- name: PasswordPolicyRecoveryEmailRecoveryToken
  property_count: 1
  slug: okta-passwordpolicyrecoveryemailrecoverytoken
- name: PasswordPolicyRecoveryFactors
  property_count: 4
  slug: okta-passwordpolicyrecoveryfactors
- name: PasswordPolicyRecoveryFactorSettings
  property_count: 1
  slug: okta-passwordpolicyrecoveryfactorsettings
- name: PasswordPolicyRecoveryQuestion
  property_count: 2
  slug: okta-passwordpolicyrecoveryquestion
- name: PasswordPolicyRecoveryQuestionComplexity
  property_count: 1
  slug: okta-passwordpolicyrecoveryquestioncomplexity
- name: PasswordPolicyRecoveryQuestionProperties
  property_count: 1
  slug: okta-passwordpolicyrecoveryquestionproperties
- name: PasswordPolicyRecoverySettings
  property_count: 1
  slug: okta-passwordpolicyrecoverysettings
- name: PasswordPolicyRule
  property_count: 3
  slug: okta-passwordpolicyrule
- name: PasswordPolicyRuleAction
  property_count: 1
  slug: okta-passwordpolicyruleaction
- name: PasswordPolicyRuleActions
  property_count: 3
  slug: okta-passwordpolicyruleactions
- name: PasswordPolicyRuleConditions
  property_count: 2
  slug: okta-passwordpolicyruleconditions
- name: PasswordPolicySettings
  property_count: 3
  slug: okta-passwordpolicysettings
- name: PasswordSettingObject
  property_count: 3
  slug: okta-passwordsettingobject
- name: PlatformConditionEvaluatorPlatform
  property_count: 2
  slug: okta-platformconditionevaluatorplatform
- name: PlatformConditionEvaluatorPlatformOperatingSystem
  property_count: 3
  slug: okta-platformconditionevaluatorplatformoperatingsystem
- name: PlatformConditionEvaluatorPlatformOperatingSystemVersion
  property_count: 2
  slug: okta-platformconditionevaluatorplatformoperatingsystemversion
- name: PlatformPolicyRuleCondition
  property_count: 2
  slug: okta-platformpolicyrulecondition
- name: Policy
  property_count: 12
  slug: okta-policy
- name: PolicyAccountLink
  property_count: 2
  slug: okta-policyaccountlink
- name: PolicyAccountLinkFilter
  property_count: 1
  slug: okta-policyaccountlinkfilter
- name: PolicyAccountLinkFilterGroups
  property_count: 1
  slug: okta-policyaccountlinkfiltergroups
- name: PolicyNetworkCondition
  property_count: 3
  slug: okta-policynetworkcondition
- name: PolicyPeopleCondition
  property_count: 2
  slug: okta-policypeoplecondition
- name: PolicyRule
  property_count: 10
  slug: okta-policyrule
- name: PolicyRuleActions
  property_count: 6
  slug: okta-policyruleactions
- name: PolicyRuleActionsEnroll
  property_count: 1
  slug: okta-policyruleactionsenroll
- name: PolicyRuleActionsEnrollSelf
  property_count: 0
  slug: okta-policyruleactionsenrollself
- name: PolicyRuleAuthContextCondition
  property_count: 1
  slug: okta-policyruleauthcontextcondition
- name: PolicyRuleConditions
  property_count: 21
  slug: okta-policyruleconditions
- name: PolicySubject
  property_count: 5
  slug: okta-policysubject
- name: PolicySubjectMatchType
  property_count: 0
  slug: okta-policysubjectmatchtype
- name: PolicyType
  property_count: 0
  slug: okta-policytype
- name: PolicyUserNameTemplate
  property_count: 1
  slug: okta-policyusernametemplate
- name: PossessionConstraint
  property_count: 4
  slug: okta-possessionconstraint
- name: PreRegistrationInlineHook
  property_count: 1
  slug: okta-preregistrationinlinehook
- name: ProfileEnrollmentPolicy
  property_count: 0
  slug: okta-profileenrollmentpolicy
- name: ProfileEnrollmentPolicyRule
  property_count: 2
  slug: okta-profileenrollmentpolicyrule
- name: ProfileEnrollmentPolicyRuleAction
  property_count: 7
  slug: okta-profileenrollmentpolicyruleaction
- name: ProfileEnrollmentPolicyRuleActions
  property_count: 1
  slug: okta-profileenrollmentpolicyruleactions
- name: ProfileEnrollmentPolicyRuleActivationRequirement
  property_count: 1
  slug: okta-profileenrollmentpolicyruleactivationrequirement
- name: ProfileEnrollmentPolicyRuleProfileAttribute
  property_count: 3
  slug: okta-profileenrollmentpolicyruleprofileattribute
- name: ProfileMapping
  property_count: 5
  slug: okta-profilemapping
- name: ProfileMappingProperty
  property_count: 2
  slug: okta-profilemappingproperty
- name: ProfileMappingPropertyPushStatus
  property_count: 0
  slug: okta-profilemappingpropertypushstatus
- name: ProfileMappingSource
  property_count: 4
  slug: okta-profilemappingsource
- name: ProfileSettingObject
  property_count: 1
  slug: okta-profilesettingobject
- name: Protocol
  property_count: 8
  slug: okta-protocol
- name: ProtocolAlgorithms
  property_count: 2
  slug: okta-protocolalgorithms
- name: ProtocolAlgorithmType
  property_count: 1
  slug: okta-protocolalgorithmtype
- name: ProtocolAlgorithmTypeSignature
  property_count: 2
  slug: okta-protocolalgorithmtypesignature
- name: ProtocolEndpoint
  property_count: 4
  slug: okta-protocolendpoint
- name: ProtocolEndpoints
  property_count: 8
  slug: okta-protocolendpoints
- name: ProtocolRelayState
  property_count: 1
  slug: okta-protocolrelaystate
- name: ProtocolRelayStateFormat
  property_count: 0
  slug: okta-protocolrelaystateformat
- name: ProtocolSettings
  property_count: 1
  slug: okta-protocolsettings
- name: Provisioning
  property_count: 4
  slug: okta-provisioning
- name: ProvisioningConditions
  property_count: 2
  slug: okta-provisioningconditions
- name: ProvisioningConnection
  property_count: 3
  slug: okta-provisioningconnection
- name: ProvisioningConnectionAuthScheme
  property_count: 0
  slug: okta-provisioningconnectionauthscheme
- name: ProvisioningConnectionProfile
  property_count: 2
  slug: okta-provisioningconnectionprofile
- name: ProvisioningConnectionRequest
  property_count: 1
  slug: okta-provisioningconnectionrequest
- name: ProvisioningConnectionStatus
  property_count: 0
  slug: okta-provisioningconnectionstatus
- name: ProvisioningDeprovisionedCondition
  property_count: 1
  slug: okta-provisioningdeprovisionedcondition
- name: ProvisioningGroups
  property_count: 4
  slug: okta-provisioninggroups
- name: ProvisioningSuspendedCondition
  property_count: 1
  slug: okta-provisioningsuspendedcondition
- name: PushUserFactor
  property_count: 3
  slug: okta-pushuserfactor
- name: PushUserFactorProfile
  property_count: 6
  slug: okta-pushuserfactorprofile
- name: RecoveryQuestionCredential
  property_count: 2
  slug: okta-recoveryquestioncredential
- name: RequiredEnum
  property_count: 0
  slug: okta-requiredenum
- name: ResetPasswordToken
  property_count: 1
  slug: okta-resetpasswordtoken
- name: ResponseLinks
  property_count: 1
  slug: okta-responselinks
- name: RiskPolicyRuleCondition
  property_count: 1
  slug: okta-riskpolicyrulecondition
- name: RiskScorePolicyRuleCondition
  property_count: 1
  slug: okta-riskscorepolicyrulecondition
- name: Role
  property_count: 10
  slug: okta-role
- name: RoleAssignmentType
  property_count: 0
  slug: okta-roleassignmenttype
- name: RoleStatus
  property_count: 0
  slug: okta-rolestatus
- name: RoleType
  property_count: 0
  slug: okta-roletype
- name: SamlApplication
  property_count: 1
  slug: okta-samlapplication
- name: SamlApplicationSettings
  property_count: 1
  slug: okta-samlapplicationsettings
- name: SamlApplicationSettingsSignOn
  property_count: 27
  slug: okta-samlapplicationsettingssignon
- name: SamlAttributeStatement
  property_count: 6
  slug: okta-samlattributestatement
- name: ScheduledUserLifecycleAction
  property_count: 1
  slug: okta-scheduleduserlifecycleaction
- name: SchemeApplicationCredentials
  property_count: 5
  slug: okta-schemeapplicationcredentials
- name: Scope
  property_count: 3
  slug: okta-scope
- name: ScopeType
  property_count: 0
  slug: okta-scopetype
- name: SecurePasswordStoreApplication
  property_count: 3
  slug: okta-securepasswordstoreapplication
- name: SecurePasswordStoreApplicationSettings
  property_count: 1
  slug: okta-securepasswordstoreapplicationsettings
- name: SecurePasswordStoreApplicationSettingsApplication
  property_count: 9
  slug: okta-securepasswordstoreapplicationsettingsapplication
- name: SecurityQuestion
  property_count: 3
  slug: okta-securityquestion
- name: SecurityQuestionUserFactor
  property_count: 1
  slug: okta-securityquestionuserfactor
- name: SecurityQuestionUserFactorProfile
  property_count: 3
  slug: okta-securityquestionuserfactorprofile
- name: SeedEnum
  property_count: 0
  slug: okta-seedenum
- name: Session
  property_count: 11
  slug: okta-session
- name: SessionAuthenticationMethod
  property_count: 0
  slug: okta-sessionauthenticationmethod
- name: SessionIdentityProvider
  property_count: 2
  slug: okta-sessionidentityprovider
- name: SessionIdentityProviderType
  property_count: 0
  slug: okta-sessionidentityprovidertype
- name: SessionStatus
  property_count: 0
  slug: okta-sessionstatus
- name: SignInPageTouchPointVariant
  property_count: 0
  slug: okta-signinpagetouchpointvariant
- name: SignOnInlineHook
  property_count: 1
  slug: okta-signoninlinehook
- name: SingleLogout
  property_count: 3
  slug: okta-singlelogout
- name: SmsTemplate
  property_count: 7
  slug: okta-smstemplate
- name: SmsTemplateTranslations
  property_count: 0
  slug: okta-smstemplatetranslations
- name: SmsTemplateType
  property_count: 0
  slug: okta-smstemplatetype
- name: SmsUserFactor
  property_count: 1
  slug: okta-smsuserfactor
- name: SmsUserFactorProfile
  property_count: 1
  slug: okta-smsuserfactorprofile
- name: SocialAuthToken
  property_count: 6
  slug: okta-socialauthtoken
- name: SpCertificate
  property_count: 1
  slug: okta-spcertificate
- name: Subscription
  property_count: 4
  slug: okta-subscription
- name: SubscriptionStatus
  property_count: 0
  slug: okta-subscriptionstatus
- name: SwaApplication
  property_count: 2
  slug: okta-swaapplication
- name: SwaApplicationSettings
  property_count: 1
  slug: okta-swaapplicationsettings
- name: SwaApplicationSettingsApplication
  property_count: 7
  slug: okta-swaapplicationsettingsapplication
- name: SwaThreeFieldApplication
  property_count: 2
  slug: okta-swathreefieldapplication
- name: SwaThreeFieldApplicationSettings
  property_count: 1
  slug: okta-swathreefieldapplicationsettings
- name: SwaThreeFieldApplicationSettingsApplication
  property_count: 7
  slug: okta-swathreefieldapplicationsettingsapplication
- name: TempPassword
  property_count: 1
  slug: okta-temppassword
- name: Theme
  property_count: 10
  slug: okta-theme
- name: ThemeResponse
  property_count: 13
  slug: okta-themeresponse
- name: ThreatInsightConfiguration
  property_count: 5
  slug: okta-threatinsightconfiguration
- name: TokenAuthorizationServerPolicyRuleAction
  property_count: 4
  slug: okta-tokenauthorizationserverpolicyruleaction
- name: TokenAuthorizationServerPolicyRuleActionInlineHook
  property_count: 1
  slug: okta-tokenauthorizationserverpolicyruleactioninlinehook
- name: TokenUserFactor
  property_count: 1
  slug: okta-tokenuserfactor
- name: TokenUserFactorProfile
  property_count: 1
  slug: okta-tokenuserfactorprofile
- name: TotpUserFactor
  property_count: 1
  slug: okta-totpuserfactor
- name: TotpUserFactorProfile
  property_count: 1
  slug: okta-totpuserfactorprofile
- name: TrustedOrigin
  property_count: 10
  slug: okta-trustedorigin
- name: U2fUserFactor
  property_count: 1
  slug: okta-u2fuserfactor
- name: U2fUserFactorProfile
  property_count: 1
  slug: okta-u2fuserfactorprofile
- name: Okta User
  property_count: 12
  slug: okta-user
- name: UserActivationToken
  property_count: 2
  slug: okta-useractivationtoken
- name: UserCondition
  property_count: 2
  slug: okta-usercondition
- name: UserCredentials
  property_count: 3
  slug: okta-usercredentials
- name: UserFactor
  property_count: 9
  slug: okta-userfactor
- name: UserIdentifierConditionEvaluatorPattern
  property_count: 2
  slug: okta-useridentifierconditionevaluatorpattern
- name: UserIdentifierPolicyRuleCondition
  property_count: 3
  slug: okta-useridentifierpolicyrulecondition
- name: UserIdentityProviderLinkRequest
  property_count: 1
  slug: okta-useridentityproviderlinkrequest
- name: UserIdString
  property_count: 1
  slug: okta-useridstring
- name: UserLifecycleAttributePolicyRuleCondition
  property_count: 2
  slug: okta-userlifecycleattributepolicyrulecondition
- name: UserNextLogin
  property_count: 0
  slug: okta-usernextlogin
- name: UserPolicyRuleCondition
  property_count: 6
  slug: okta-userpolicyrulecondition
- name: UserProfile
  property_count: 31
  slug: okta-userprofile
- name: UserSchema
  property_count: 10
  slug: okta-userschema
- name: UserSchemaAttribute
  property_count: 18
  slug: okta-userschemaattribute
- name: UserSchemaAttributeEnum
  property_count: 2
  slug: okta-userschemaattributeenum
- name: UserSchemaAttributeItems
  property_count: 3
  slug: okta-userschemaattributeitems
- name: UserSchemaAttributeMaster
  property_count: 2
  slug: okta-userschemaattributemaster
- name: UserSchemaAttributeMasterPriority
  property_count: 2
  slug: okta-userschemaattributemasterpriority
- name: UserSchemaAttributeMasterType
  property_count: 0
  slug: okta-userschemaattributemastertype
- name: UserSchemaAttributePermission
  property_count: 2
  slug: okta-userschemaattributepermission
- name: UserSchemaAttributeScope
  property_count: 0
  slug: okta-userschemaattributescope
- name: UserSchemaAttributeType
  property_count: 0
  slug: okta-userschemaattributetype
- name: UserSchemaAttributeUnion
  property_count: 0
  slug: okta-userschemaattributeunion
- name: UserSchemaBase
  property_count: 4
  slug: okta-userschemabase
- name: UserSchemaBaseProperties
  property_count: 31
  slug: okta-userschemabaseproperties
- name: UserSchemaDefinitions
  property_count: 2
  slug: okta-userschemadefinitions
- name: UserSchemaProperties
  property_count: 1
  slug: okta-userschemaproperties
- name: UserSchemaPropertiesProfile
  property_count: 1
  slug: okta-userschemapropertiesprofile
- name: UserSchemaPropertiesProfileItem
  property_count: 1
  slug: okta-userschemapropertiesprofileitem
- name: UserSchemaPublic
  property_count: 4
  slug: okta-userschemapublic
- name: UserStatus
  property_count: 0
  slug: okta-userstatus
- name: UserStatusPolicyRuleCondition
  property_count: 1
  slug: okta-userstatuspolicyrulecondition
- name: UserType
  property_count: 10
  slug: okta-usertype
- name: UserTypeCondition
  property_count: 2
  slug: okta-usertypecondition
- name: UserVerificationEnum
  property_count: 0
  slug: okta-userverificationenum
- name: VerificationMethod
  property_count: 5
  slug: okta-verificationmethod
- name: VerifyFactorRequest
  property_count: 8
  slug: okta-verifyfactorrequest
- name: VerifyUserFactorResponse
  property_count: 5
  slug: okta-verifyuserfactorresponse
- name: WebAuthnUserFactor
  property_count: 1
  slug: okta-webauthnuserfactor
- name: WebAuthnUserFactorProfile
  property_count: 2
  slug: okta-webauthnuserfactorprofile
- name: WebUserFactor
  property_count: 1
  slug: okta-webuserfactor
- name: WebUserFactorProfile
  property_count: 1
  slug: okta-webuserfactorprofile
- name: WsFederationApplication
  property_count: 2
  slug: okta-wsfederationapplication
- name: WsFederationApplicationSettings
  property_count: 1
  slug: okta-wsfederationapplicationsettings
- name: WsFederationApplicationSettingsApplication
  property_count: 12
  slug: okta-wsfederationapplicationsettingsapplication
json_structures:
- name: Okta Structure
  property_count: 0
  slug: okta-structure
- name: Okta User Structure
  property_count: 0
  slug: okta-user-structure
jsonld:
- class_count: 30
  name: Okta Context
  property_count: 15
  slug: okta-context
layout: provider
mcp_servers:
- description: ''
  name: Okta MCP Server
  slug: okta-mcp-server
- description: Remote MCP server at mcp.okta.com over HTTP.
  name: Okta MCP Server
  slug: okta
modified: '2026-05-30'
name: Okta
nav: Providers
network: true
overview: 'Okta publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Application API, Authenticator API, AuthorizationServer API, and 34 more. Tagged areas include SSO, Okta, Identity, Workforce Identity, and Customer Identity.


  The Okta catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Okta''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, support, signup flow, and 98 more developer resources.'
plans:
- name: Okta Plans Pricing
  plan_count: 8
  slug: okta-plans-pricing
- name: Okta Price Estimates
  plan_count: 0
  slug: okta-price-estimates
random_paper: 31
rate_limits:
- limit_count: 5
  name: Okta Rate Limits
  slug: okta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Okta — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: okta-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Okta — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: okta-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Okta API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: okta-rules
scopes:
- name: Okta Scopes
  scope_count: 17
  slug: okta-scopes
  summary_line: 17 scopes · authorizationCode
score:
  band: exemplar
  composite: 79.3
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
    base: 75.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.25
  coverage:
    artifact_dirs: 49
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 45.5
    contract_quality: 79.2
    developer_ergonomics: 84.3
    discoverability: 80.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 74.3
      total: 35
    mcp: first-party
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
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/okta/okta-2026-08-07T190056.png
security:
- kind: authentication
  name: Okta Authentication
  slug: okta-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Okta Domain Security
  slug: okta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Okta Vulnerability Disclosure
  slug: okta-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Okta Trust Center
  slug: okta-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR, FIPS 140
skill_count: 4
skills:
- name: okta-create-and-activate-authorization-server
  slug: okta-create-and-activate-authorization-server
  url: https://artifacts.apis.io/okta/skills/okta-create-and-activate-authorization-server.md
- name: okta-create-and-retrieve-application
  slug: okta-create-and-retrieve-application
  url: https://artifacts.apis.io/okta/skills/okta-create-and-retrieve-application.md
- name: okta-create-and-retrieve-user
  slug: okta-create-and-retrieve-user
  url: https://artifacts.apis.io/okta/skills/okta-create-and-retrieve-user.md
- name: okta-create-group-and-assign-role
  slug: okta-create-group-and-assign-role
  url: https://artifacts.apis.io/okta/skills/okta-create-group-and-assign-role.md
slug: okta
tags:
- SSO
- Okta
- Identity
- Workforce Identity
- Customer Identity
- Authentication
- Authorization
- Multi-Factor Authentication
- Identity Governance
- Privileged Access Management
- AI Agents
- Cross-App Access
- MCP
- Platform
- Identity Federation
- OpenID Connect
- Identity and Access Management
website: https://www.okta.com/
---
